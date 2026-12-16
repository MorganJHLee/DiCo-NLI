import csv
from functools import partial
from pathlib import Path

from baselines import combined, hypernym_closure, word_deletion


def main():
    project_dir = Path(__file__).resolve().parent
    dev_path = project_dir / "final_data/dev/dico_nli_dev_track1_participant_labeled.csv"
    output_dir = project_dir / "experiment_data" / "baselines"
    output_dir.mkdir(parents=True, exist_ok=True)

    with dev_path.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    for filename, predict in (
        ("word_deletion_dev.csv", word_deletion.predict),
        ("hypernym_closure_dev.csv", hypernym_closure.predict),
        ("combined_dev.csv", partial(combined.predict, stage="original")),
        ("combined_synonyms_dev.csv", partial(combined.predict, stage="synonyms")),
        ("combined_plurals_dev.csv", partial(combined.predict, stage="plurals")),
        ("combined_multiword_dev.csv", partial(combined.predict, stage="multiword")),
        ("combined_articles_dev.csv", partial(combined.predict, stage="articles")),
        ("combined_verbs_dev.csv", partial(combined.predict, stage="verbs")),
        ("combined_progressive_dev.csv", partial(combined.predict, stage="progressive")),
        ("combined_coordination_dev.csv", partial(combined.predict, stage="coordination")),
        ("combined_counts_dev.csv", partial(combined.predict, stage="counts")),
    ):
        predictions = [(row["instance_id"], predict(row["text1"], row["text2"])) for row in rows]
        output_path = output_dir / filename
        with output_path.open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["instance_id", "label"])
            writer.writerows(predictions)

        print(f"Wrote {len(predictions)} predictions to {output_path}")


if __name__ == "__main__":
    main()
