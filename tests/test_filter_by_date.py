from main import filter_by_date


def test_filter_by_date_valid_and_existing():
    records = [
        {"url": "/test_endpoint", "response_time": 0.1, "@timestamp": "2025-06-22T13:57:32+00:00"},
        {"url": "/test_endpoint2", "response_time": 0.1, "@timestamp": "2025-06-22T13:57:32+00:00"},
        {"url": "/test_endpoint", "response_time": 0.1, "@timestamp": "2025-06-23T13:57:32+00:00"},
    ]

    result = list(filter_by_date(records, "2025-06-22"))
    assert result == [
        {"url": "/test_endpoint", "response_time": 0.1, "@timestamp": "2025-06-22T13:57:32+00:00"},
        {"url": "/test_endpoint2", "response_time": 0.1, "@timestamp": "2025-06-22T13:57:32+00:00"},
    ]


def test_filter_by_date_invalid_records():
    records = [
        {"url": "/test_endpoint", "response_time": 0.1},
        {"url": "/test_endpoint2", "response_time": 0.1},
    ]

    result = list(filter_by_date(records, "2025-06-22"))
    assert result == []


def test_filter_by_date_invalid_date():
    records = [
        {"url": "/test_endpoint", "response_time": 0.1, "@timestamp": "2025-06-22T13:57:32+00:00"},
        {"url": "/test_endpoint2", "response_time": 0.1, "@timestamp": "2025-06-22T13:57:32+00:00"},
        {"url": "/test_endpoint", "response_time": 0.1, "@timestamp": "2025-06-23T13:57:32+00:00"},
    ]

    result = list(filter_by_date(records, "not_a_date"))
    assert result == []
