
import argparse
import csv
import logging
from pathlib import Path

from src.api_client import fetch_records, ApiClientError
from src.data_processor import process_records


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

DEFAULT_API_URL = "https://jsonplaceholder.typicode.com/posts"


def save_to_csv(records, output_file):
    """Save processed records to a CSV file."""

    if not records:
        logger.warning("No valid records available to export.")
        return

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    logger.info("Exported %s records to %s", len(records), output_path)


def main():
    parser = argparse.ArgumentParser(
        description="Retrieve, validate and export API data."
    )

    parser.add_argument(
        "--url",
        default=DEFAULT_API_URL,
        help="REST API endpoint URL"
    )

    parser.add_argument(
        "--output",
        default="output/processed_records.csv",
        help="CSV output file path"
    )

    args = parser.parse_args()

    try:
        records = fetch_records(args.url)
        processed_records = process_records(records)
        save_to_csv(processed_records, args.output)

    except ApiClientError as error:
        logger.error("Application failed: %s", error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
