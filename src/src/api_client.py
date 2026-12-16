
import logging
import requests

logger = logging.getLogger(__name__)


class ApiClientError(Exception):
    """Custom exception for API client errors."""


def fetch_records(url):
    """
    Retrieve records from a REST API.

    Args:
        url: API endpoint URL.

    Returns:
        List of records returned by the API.
    """
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        records = response.json()

        if not isinstance(records, list):
            raise ApiClientError("Expected the API to return a list of records.")

        logger.info("Successfully retrieved %s records.", len(records))
        return records

    except requests.exceptions.RequestException as error:
        logger.error("API request failed: %s", error)
        raise ApiClientError("Unable to retrieve data from the API.") from error

    except ValueError as error:
        logger.error("Invalid JSON response: %s", error)
        raise ApiClientError("The API returned invalid JSON.") from error
