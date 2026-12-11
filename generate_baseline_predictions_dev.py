import csv
from pathlib import Path

from word_deletion import predict as predict_word_deletion
from wordnet_transitive_closure_hypernymy import predict as predict_hypernym_closure


def main():
    project_dir = Path(__file__).resolve().parent
    dev_path = project_dir / "final_data/dev/dico_nli_dev_track1_participant_labeled.csv"

    word_deletion_predictions = []
    hypernym_closure_predictions = []
    with dev_path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            instance_id = row["instance_id"]
            premise, hypothesis = row["text1"], row["text2"]
            word_deletion_predictions.append(
                (instance_id, predict_word_deletion(premise, hypothesis))
            )
            hypernym_closure_predictions.append(
                (instance_id, predict_hypernym_closure(premise, hypothesis))
            )

    for filename, predictions in (
        ("word_deletion_dev.csv", word_deletion_predictions),
        ("hypernym_closure_dev.csv", hypernym_closure_predictions),
    ):
        output_path = project_dir / filename
        with output_path.open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["instance_id", "label"])
            writer.writerows(predictions)

        print(f"Wrote {len(predictions)} predictions to {output_path}")


if __name__ == "__main__":
    main()
