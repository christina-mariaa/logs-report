from main import find_statistics, Stat
import pytest


def test_find_statistics():
    records = [
        {"url": "/test_endpoint", "response_time": 0.1},
        {"url": "/test_endpoint", "response_time": "0.2"},
        {"url": "/test_endpoint2", "response_time": 1},
    ]

    stats = find_statistics(records)

    assert "/test_endpoint" in stats and "/test_endpoint2" in stats
    assert isinstance(stats["/test_endpoint"], Stat)

    assert stats["/test_endpoint"].count == 2
    assert stats["/test_endpoint"].sum_response_time == pytest.approx(0.3, abs=1e-12)
    assert round(stats["/test_endpoint"].avg_response_time, 3) == 0.150

    assert stats["/test_endpoint2"].count == 1
    assert stats["/test_endpoint2"].sum_response_time == 1.0
    assert round(stats["/test_endpoint2"].avg_response_time, 3) == 1.0


@pytest.mark.parametrize(
    "records", [
        [{"response_time": 0.1}],
        [{"url": "/test_endpoint"}],
        [{"url": "/test_endpoint", "response_time": "not_a_number"}]
    ],
    ids=["no url in record", "no response time in record", "response time is not a number"]
)
def test_find_statistics_skip_invalid_records(records):
    stats = find_statistics(records)
    assert stats == {}


def test_find_statistics_mixed_records():
    records = [
        {"url": "/test_endpoint", "response_time": 0.1},  # валидно
        {"response_time": 0.2},  # нет url
        {"url": "/test_endpoint"},  # нет response_time
        {"url": "/test_endpoint", "response_time": "bad"},  # не число
        {"url": "/test_endpoint2", "response_time": 0.05},  # валидно
    ]

    stats = find_statistics(records)

    assert "/test_endpoint" in stats and "/test_endpoint2" in stats
    assert stats["/test_endpoint"].count == 1
    assert stats["/test_endpoint2"].count == 1

    assert stats["/test_endpoint"].sum_response_time == pytest.approx(0.1)
    assert stats["/test_endpoint2"].sum_response_time == pytest.approx(0.05)


def test_find_statistics_empty():
    assert find_statistics([]) == {}
