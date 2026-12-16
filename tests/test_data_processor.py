
from src.data_processor import process_records


def test_process_valid_record():
    records = [
        {
            "id": 1,
            "userId": 10,
            "title": "Sample record"
        }
    ]

    result = process_records(records)

    assert len(result) == 1
    assert result[0]["record_id"] == 1
    assert result[0]["owner_id"] == 10
    assert result[0]["title"] == "Sample record"
    assert result[0]["title_length"] == 13


def test_skip_record_with_missing_fields():
    records = [
        {
            "id": 1,
            "title": "Missing user ID"
        }
    ]

    result = process_records(records)

    assert result == []


def test_skip_record_with_invalid_title():
    records = [
        {
            "id": 1,
            "userId": 10,
            "title": ""
        }
    ]

    result = process_records(records)

    assert result == []


def test_process_empty_list():
    result = process_records([])

    assert result == []
