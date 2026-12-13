"""Run HW2's RoBERTa on the 60 directed Task 4 sentence pairs."""
import argparse
import csv
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parent / "final_data/dev/dico_nli_dev_track1_reference.csv"
MODEL = "ynie/roberta-large-snli_mnli_fever_anli_R1_R2_R3-nli"


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, strict=True))


def validate_sample(rows, reference):
    gold = {row["instance_id"]: row for row in reference}
    ids = {row["instance_id"] for row in rows}
    if len(rows) != 60 or len(ids) != 60 or len({r["pair_id"] for r in rows}) != 30:
        raise ValueError("Expected 30 unique phrase pairs and 60 unique directions.")
    counts = Counter()
    for row in rows:
        item = row["instance_id"]
        src = gold.get(item)
        if src is None or (src["text1_lang"], src["text2_lang"]) != ("en", "en"):
            raise ValueError(f"{item}: missing from the English development set.")
        reverse = src["reverse_pair_id"]
        if reverse not in ids or gold[reverse]["reverse_pair_id"] != item:
            raise ValueError(f"{item}: reverse direction missing or mismatched.")
        direction = "A->B" if item.endswith("__original") else "B->A"
        expected = [src["pair_id"], direction, src["text1"], src["text2"], src["label"], reverse]
        fields = ["pair_id", "direction", "premise_phrase", "hypothesis_phrase", "gold_relation", "reverse_pair_id"]
        if [row[field] for field in fields] != expected:
            raise ValueError(f"{item}: a source field has changed. Only edit premise_sentence.")
        if None in row or row.get("premise_sentence") is None:
            raise ValueError(f"{item}: check the CSV columns and quotes around your sentence.")
        if direction == "A->B":
            counts[src["label"]] += 1
    if counts["EQUIVALENCE"] != 10 or counts["FORWARD_ENTAILMENT"] + counts["BACKWARD_ENTAILMENT"] != 20:
        raise ValueError("Expected 20 one-way groups and 10 equivalence groups.")


def run_hw2(sentence_pairs):
    import torch
    from hw2.deep_nli import batch_predict_nli, load_tok_model

    tokenizer, model = load_tok_model(MODEL)
    model.eval()
    with torch.inference_mode():
        predictions = batch_predict_nli(tokenizer, model, sentence_pairs, batch_size=8)
    labels = [str(p["label"]).lower() for p in predictions]
    if len(labels) != len(sentence_pairs) or not set(labels) <= {"entailment", "neutral", "contradiction"}:
        raise ValueError("The HW2 model returned an unexpected number of predictions or label names.")
    return labels


def score(rows, sentence_pairs, labels):
    by_id = {row["instance_id"]: label for row, label in zip(rows, labels)}
    relations = {(True, False): "FORWARD_ENTAILMENT", (False, True): "BACKWARD_ENTAILMENT",
                 (True, True): "EQUIVALENCE", (False, False): "NEGATIVE_OTHER"}
    results = []
    for row, (premise, hypothesis), label in zip(rows, sentence_pairs, labels):
        entails = label == "entailment"
        reverse_entails = by_id[row["reverse_pair_id"]] == "entailment"
        relation = relations[entails, reverse_entails]
        gold = row["gold_relation"]
        results.append({
            "instance_id": row["instance_id"], "pair_id": row["pair_id"], "direction": row["direction"],
            "premise": premise, "hypothesis": hypothesis, "hw2_label": label, "gold_relation": gold,
            "direction_correct": entails == (gold in {"FORWARD_ENTAILMENT", "EQUIVALENCE"}),
            "predicted_relation": relation, "relation_correct": relation == gold,
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the table without loading the model.")
    args = parser.parse_args()
    rows = read_rows(HERE / "sentences.csv")
    validate_sample(rows, read_rows(REFERENCE))
    sentences = {r["instance_id"]: r["premise_sentence"].strip() for r in rows}
    filled = sum(bool(s) for s in sentences.values())
    print(f"30 phrase pairs verified (20 one-way, 10 equivalent). Sentences filled: {filled}/60.")
    if args.check:
        return
    if filled != 60:
        raise SystemExit("Fill all 60 premise_sentence cells before prediction. No results were written.")
    sentence_pairs = [(sentences[r["instance_id"]], sentences[r["reverse_pair_id"]]) for r in rows]
    results = score(rows, sentence_pairs, run_hw2(sentence_pairs))
    output = HERE / "predictions.csv"
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=HERE, delete=False) as tmp:
        writer = csv.DictWriter(tmp, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    Path(tmp.name).replace(output)
    print(f"Directed entailment decisions correct: {sum(r['direction_correct'] for r in results)}/60.")
    print(f"Exact DiCo-NLI relations correct: {sum(r['relation_correct'] for r in results)}/60.")
    print(f"Phrase pairs with the exact relation: {sum(r['relation_correct'] for r in results if r['direction']=='A->B')}/30.")
    print(f"Predictions saved to {output}")


if __name__ == "__main__":
    main()
