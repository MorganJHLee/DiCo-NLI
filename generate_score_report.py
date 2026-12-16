"""Generate a Markdown report from one DiCo-NLI scorer JSON file."""

import argparse
import csv
import json
from pathlib import Path


LABELS = {
    "FORWARD_ENTAILMENT": "Forward",
    "BACKWARD_ENTAILMENT": "Backward",
    "EQUIVALENCE": "Equivalent",
    "NEGATIVE_OTHER": "Negative / other",
}


def table(headers, rows, alignment):
    def row(cells):
        return "| " + " | ".join(str(cell) for cell in cells) + " |"

    return "\n".join([row(headers), row(alignment), *(row(cells) for cells in rows)])


def markdown_text(text: str) -> str:
    text = " ".join(text.splitlines())
    for char in "\\`*_[]<>|":
        text = text.replace(char, "\\" + char)
    return text


def reference_candidates(source: Path):
    root = Path(__file__).resolve().parent
    score_dir = source.resolve().parent
    directories = [
        score_dir, score_dir.parent, root / "final_data/dev",
        root / "final_data/train", root / "experiment_data",
    ]
    for directory in dict.fromkeys(path.resolve() for path in directories):
        yield from sorted(directory.glob("*reference.csv"))


def lookup_text(source: Path, errors: list, reference: Path | None):
    """Find one reference covering both directions of every recorded error."""
    expected = {}
    for error in errors:
        first, second = error["first_id"], error["second_id"]
        expected[first] = (second, error["first_gold"])
        expected[second] = (first, error["second_gold"])

    candidates = [reference] if reference else reference_candidates(source)
    for path in candidates:
        phrases = {}
        with path.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if not {"instance_id", "text1", "text2"}.issubset(reader.fieldnames or []):
                continue
            for row in reader:
                instance = row["instance_id"]
                if instance not in expected:
                    continue
                reverse, gold = expected[instance]
                if (
                    instance in phrases
                    or row.get("reverse_pair_id", reverse) != reverse
                    or row.get("label", gold) != gold
                    or not row["text1"] or not row["text2"]
                ):
                    break
                phrases[instance] = (row["text1"], row["text2"])
            else:
                if phrases.keys() == expected.keys():
                    return path, phrases
    if reference:
        raise ValueError(f"{reference} must contain matching instance IDs, text1 and text2 for all pair errors")
    return None, {}


def pair_errors(source: Path, consistency: dict, reference: Path | None) -> str:
    errors = consistency.get("pair_errors", [])
    total = consistency["reversible_pairs"] - consistency["hard_correct_pairs"]
    if not total:
        return "## Pair errors\n\nBoth directions were correct for every reversible pair."
    blocks = [
        "## Pair errors",
        f"The scorer recorded details for **{len(errors):,} of {total:,}** incorrectly classified pairs.",
    ]
    if not errors:
        return "\n\n".join(blocks)

    path, phrases = lookup_text(source, errors, reference)
    if path:
        blocks.append(f"Phrase text comes from {markdown_text(path.name)}.")
    else:
        blocks.append("Phrase text unavailable. Supply the matching CSV with `--reference`.")

    for number, error in enumerate(errors, start=1):
        # The scorer serializes these flags as the strings "true" and "false".
        soft = int(error["soft_consistent"] in ("true", True))
        hard = int(error["hard_correct"] in ("true", True))
        blocks.append(f"**Pair {number}** · SoftCons {soft} · HardCons {hard}")
        rows = []
        for side in ("first", "second"):
            instance = error[f"{side}_id"]
            premise, hypothesis = phrases.get(instance, ("—", "—"))
            instance_id = instance.replace("|", "\\|")
            if "`" in instance:
                instance_id = markdown_text(instance)
            else:
                instance_id = f"`{instance_id}`"
            rows.append([
                instance_id, markdown_text(premise), markdown_text(hypothesis),
                LABELS[error[f"{side}_gold"]], LABELS[error[f"{side}_prediction"]],
            ])
        blocks.append(table(
            ["Instance ID", "Premise", "Hypothesis", "Gold", "Predicted"], rows, ["---"] * 5,
        ))
    return "\n\n".join(blocks)


def read_notes(output: Path) -> str:
    """Keep the editable Markdown between the Notes and Scores headings."""
    if not output.is_file():
        return ""
    previous = output.read_text(encoding="utf-8")
    _, heading, rest = previous.partition("\n## Notes\n")
    if not heading:
        return ""
    notes, boundary, _ = rest.partition("\n## Scores\n")
    if not boundary:
        raise ValueError(f"Restore the '## Scores' heading in {output} to protect your notes.")
    return notes.strip("\n")


def make_report(source: Path, reference: Path | None = None, *, notes: str = "") -> str:
    with source.open(encoding="utf-8-sig") as file:
        scores = json.load(file)

    classification = scores["classification"]
    per_label = classification["per_label"]
    consistency = scores["consistency"]
    total = classification["total_instances"]
    pairs = consistency["reversible_pairs"]
    compatible = consistency["soft_consistent_pairs"]
    both_correct = consistency["hard_correct_pairs"]
    correct = sum(per_label[label]["true_positive"] for label in LABELS)
    if sum(per_label[label]["support"] for label in LABELS) != total:
        raise ValueError("Gold label counts do not sum to the instance total")
    if pairs <= 0 or not 0 <= both_correct <= compatible <= pairs:
        raise ValueError("Inconsistent reversible-pair counts")

    summary = [
        ["Weighted F1", f"{scores['weighted_f1']:.3f}", "Label F1 weighted by gold frequency"],
        ["SoftCons", f"{scores['soft_cons']:.3f}", f"Compatible predictions on {compatible:,} of {pairs:,} reversible pairs"],
        ["HardCons", f"{scores['hard_cons']:.3f}", f"Both directions correct on {both_correct:,} of {pairs:,} reversible pairs"],
        ["Macro F1", f"{classification['macro_f1']:.3f}", "Mean F1 across labels present in the reference"],
        ["Accuracy", f"{classification['accuracy']:.1%}", f"{correct:,} of {total:,} instances labeled correctly"],
    ]

    label_rows = []
    matrix_rows = []
    for label, name in LABELS.items():
        item = per_label[label]
        label_rows.append([
            name, item["support"], item["predicted"], item["true_positive"],
            item["false_positive"], item["false_negative"],
            f"{item['precision']:.3f}", f"{item['recall']:.3f}", f"{item['f1']:.3f}",
        ])
        counts = classification["confusion_matrix"][label]
        matrix_rows.append([name, *(counts[predicted] for predicted in LABELS)])

    # Include the run directory to distinguish files all named scores.json.
    run_file = Path(source.parent.resolve().name) / source.name
    caption = markdown_text(run_file.as_posix())

    return "\n\n".join([
        "# DiCo-NLI evaluation",
        f"Results from {caption}",
        "## Notes",
        notes or "<!-- Add your notes here. -->",
        "## Scores",
        table(["Metric", "Score", "Interpretation"], summary, ["---", "---:", "---"]),
        "## Directional consistency",
        table(
            ["Pair outcome", "Count", "Share of reversible pairs"],
            [
                ["Both directions correct", both_correct, f"{both_correct / pairs:.1%}"],
                ["Consistent but incorrect", compatible - both_correct, f"{(compatible - both_correct) / pairs:.1%}"],
                ["Failed reversal", pairs - compatible, f"{(pairs - compatible) / pairs:.1%}"],
                ["**Total**", pairs, "100%"],
            ],
            ["---", "---:", "---:"],
        ),
        "## Results by label",
        "Support counts gold instances. TP, FP and FN denote true positives, false positives and false negatives.",
        table(
            ["Label", "Support", "Predicted", "TP", "FP", "FN", "Precision", "Recall", "F1"],
            label_rows, ["---"] + ["---:"] * 8,
        ),
        "## Confusion matrix",
        table(
            ["Gold ↓ / Predicted →", *LABELS.values()], matrix_rows,
            ["---"] + ["---:"] * len(LABELS),
        ),
        pair_errors(source, consistency, reference),
    ]) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("score_file", type=Path, help="One JSON file produced by the DiCo-NLI scorer")
    parser.add_argument(
        "--reference", type=Path,
        help="CSV with phrase text (default: find a matching reference in the project)",
    )
    parser.add_argument(
        "-o", "--output", type=Path, default=Path("score_report.md"),
        help="Output Markdown path (default: score_report.md)",
    )
    args = parser.parse_args()
    try:
        if not args.score_file.is_file():
            raise ValueError(f"Expected a score JSON file at {args.score_file}")
        if args.output.resolve() == args.score_file.resolve() or (
            args.reference and args.output.resolve() == args.reference.resolve()
        ):
            raise ValueError("The output path must differ from the input paths")
        report = make_report(args.score_file, args.reference, notes=read_notes(args.output))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
