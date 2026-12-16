
import logging

logger = logging.getLogger(__name__)


def process_records(records):
    """
    Validate and transform API records into a standard structure.
    """
    processed_records = []

    for record in records:

        if not isinstance(record, dict):
            logger.warning("Skipping invalid record.")
            continue

        if not all(key in record for key in ("id", "userId", "title")):
            logger.warning("Skipping record with missing fields.")
            continue

        if not isinstance(record["id"], int):
            logger.warning("Skipping record with invalid ID.")
            continue

        if not isinstance(record["userId"], int):
            logger.warning("Skipping record with invalid user ID.")
            continue

        if not isinstance(record["title"], str) or not record["title"].strip():
            logger.warning("Skipping record with invalid title.")
            continue

        processed_records.append({
            "record_id": record["id"],
            "owner_id": record["userId"],
            "title": record["title"].strip(),
            "title_length": len(record["title"].strip())
        })

    logger.info(
        "Processed %s valid records out of %s.",
        len(processed_records),
        len(records)
    )

    return processed_records
