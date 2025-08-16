from main import make_table_rows, Stat


def test_make_table_rows():
    stats = {
        "/test_endpoint": Stat(count=2, sum_response_time=0.301),
        "/test_endpoint2": Stat(count=1, sum_response_time=0.5),
        "/test_endpoint3": Stat(count=1, sum_response_time=0.0),
    }

    rows = make_table_rows(stats)

    assert rows == [
        ("/test_endpoint", 2, 0.15),
        ("/test_endpoint2", 1, 0.5),
        ("/test_endpoint3", 1, 0.0)
    ]
