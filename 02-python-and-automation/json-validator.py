i
import json
from pathlib import Path

# Locate the dataset in the repository
ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "01-text-annotation" / "datasets" / "batch-001.json"

# Approved Version 1.1 labels
SENTIMENTS = {
    "POSITIVE", "NEGATIVE", "NEUTRAL", "MIXED"
}

INTENTS = {
    "PRICE INQUIRY",
    "PLACE ORDER",
    "ORDER TRACKING",
    "PAYMENT CONFIRMATION",
    "COMPLAINT",
    "HUMAN ASSISTANCE",
    "REFUND REQUEST",
    "GENERAL INFORMATION",
    "POSITIVE FEEDBACK"
}

STATUSES = {
    "PENDING", "REVIEWED", "APPROVED", "NEEDS_CORRECTION"
}

REQUIRED_FIELDS = {
    "record_id",
    "message",
    "language",
    "sentiment",
    "primary_intent",
    "secondary_intents",
    "annotator_justification",
    "review_status"
}


def validate_dataset():
    try:
        with open(DATASET, "r", encoding="utf-8") as file:
            records = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError) as error:
        print("DATASET ERROR:", error)
        return

    if not isinstance(records, list):
        print("ERROR: Dataset root must be a list.")
        return

    errors = []
    seen_ids = set()

    for number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"Record {number}: Must be an object.")
            continue

        missing = REQUIRED_FIELDS - record.keys()
        if missing:
            errors.append(
                f"Record {number}: Missing fields {sorted(missing)}"
            )
            continue

        record_id = record["record_id"]

        if not isinstance(record_id, str) or not record_id:
            errors.append(f"Record {number}: Invalid record ID.")
        elif record_id in seen_ids:
            errors.append(f"{record_id}: Duplicate record ID.")
        else:
            seen_ids.add(record_id)

        if record["sentiment"] not in SENTIMENTS:
            errors.append(f"{record_id}: Invalid sentiment.")

        if record["primary_intent"] not in INTENTS:
            errors.append(f"{record_id}: Invalid primary intent.")

        secondary = record["secondary_intents"]

        if not isinstance(secondary, list):
            errors.append(f"{record_id}: Secondary intents must be a list.")
        else:
            for intent in secondary:
                if intent not in INTENTS:
                    errors.append(
                        f"{record_id}: Invalid secondary intent {intent}"
                    )

        if record["review_status"] not in STATUSES:
            errors.append(f"{record_id}: Invalid review status.")

    print("Records checked:", len(records))

    if errors:
        print("\nQA RESULT: ISSUES FOUND")
        for error in errors:
            print("-", error)
    else:
        print("\nQA RESULT: STRUCTURAL CHECKS PASSED")


if __name__ == "__main__":
    validate_dataset()
