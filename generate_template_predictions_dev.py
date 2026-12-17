"""Run the HW2 model on Junhao's English development-set sentences."""

import csv
import sys
from pathlib import Path

from evaluation_functions.labels import is_reversible_label, reverse_label

ROOT = Path(__file__).resolve().parent
SENTENCES = ROOT / "template_generate/output/sentences_dev_track1.csv"
SUBMISSION = ROOT / "final_data/dev/dico_nli_dev_track1_submission_template.csv"
OUTPUT = ROOT / "experiment_data/template_nli"

LABELS = {
    (True, True): "EQUIVALENCE",
    (True, False): "FORWARD_ENTAILMENT",
    (False, True): "BACKWARD_ENTAILMENT",
    (False, False): "NEGATIVE_OTHER",
}


def pair_labels(nli_ab, nli_ba, hint):
    ab = nli_ab == "entailment"
    ba = nli_ba == "entailment"
    model_label = LABELS[ab, ba]
    if hint == "PP_ENTAILS_OBJECT:a":
        return model_label, LABELS[ab, False]
    if hint == "PP_ENTAILS_OBJECT:b":
        return model_label, LABELS[False, ba]
    if hint:
        raise ValueError(f"Unknown rule hint: {hint}")
    return model_label, model_label


def submission_label(label, direction):
    if direction == "flipped" and is_reversible_label(label):
        return reverse_label(label)
    return label


def write_rows(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main():
    sys.path.insert(0, str(ROOT / "task4"))
    from predict import read_rows, run_hw2

    rows = read_rows(SENTENCES)
    ids = [row["instance_id"] for row in read_rows(SUBMISSION)]
    instances = [(item, *item.rsplit("__en-en__", 1)) for item in ids]
    pair_ids = {row["pair_id"] for row in rows}
    originals = {pair_id for _, pair_id, direction in instances if direction == "original"}
    if len(pair_ids) != len(rows) or pair_ids != originals:
        raise ValueError("The sentence table must have one row per original phrase pair.")
    if len(ids) != len(set(ids)) or any(
        pair_id not in pair_ids or direction not in {"original", "flipped"}
        for _, pair_id, direction in instances
    ):
        raise ValueError("The submission template contains a duplicate or invalid instance ID.")

    inputs = []
    for row in rows:
        a = row["sent_a"].strip()
        b = row["sent_b"].strip()
        if not a or not b:
            raise ValueError(f"Missing sentence for {row['pair_id']}.")
        inputs.extend(((a, b), (b, a)))

    print(f"Running {len(inputs)} ordered sentence pairs from {len(rows)} phrase pairs.", flush=True)
    labels = run_hw2(inputs)
    details = {}
    for row, ab, ba in zip(rows, labels[::2], labels[1::2]):
        model_label, pp_label = pair_labels(ab, ba, row["rule_hint"])
        details[row["pair_id"]] = dict(row, nli_ab=ab, nli_ba=ba,
                                       model_label=model_label, pp_label=pp_label)

    OUTPUT.mkdir(parents=True, exist_ok=True)
    write_rows(OUTPUT / "dev_diagnostics.csv", list(next(iter(details.values()))), details.values())
    for filename, column in (("dev_model_only.csv", "model_label"), ("dev_pp_rule.csv", "pp_label")):
        predictions = [dict(instance_id=item, label=submission_label(details[pair_id][column], direction))
                       for item, pair_id, direction in instances]
        write_rows(OUTPUT / filename, ["instance_id", "label"], predictions)
        print(f"\nWrote {len(predictions)} predictions to {filename}.", flush=True)


if __name__ == "__main__":
    main()
