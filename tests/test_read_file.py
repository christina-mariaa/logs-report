import json
import pytest
from main import read_file


def test_read_file_reads_valid_lines(tmp_path):
    p = tmp_path / "test_example.log"
    lines = [
        json.dumps({"url": "/test_endpoint", "response_time": 0.1}),
        "",
        json.dumps({"url": "/test_endpoint2", "response_time": 0.2}),
        "not_a_json",
        json.dumps({"url": "/test_endpoint3", "response_time": 0.3})
    ]

    p.write_text("\n".join(lines), encoding='utf-8')

    result = list(read_file([(str(p))]))

    assert result == [
        {"url": "/test_endpoint", "response_time": 0.1},
        {"url": "/test_endpoint2", "response_time": 0.2},
        {"url": "/test_endpoint3", "response_time": 0.3}
    ]


def test_read_file_many_existing_files(tmp_path):
    p1 = tmp_path / "test_example_1.log"
    lines1 = [
        json.dumps({"url": "/test_endpoint1", "response_time": 0.1}),
        json.dumps({"url": "/test_endpoint2", "response_time": 0.2}),
    ]
    p1.write_text("\n".join(lines1))

    p2 = tmp_path / "test_example_2.log"
    lines2 = [
        json.dumps({"url": "/test_endpoint2", "response_time": 0.1}),
    ]
    p2.write_text("\n".join(lines2))

    result = list(read_file([str(p1), str(p2)]))

    assert result == [
        {"url": "/test_endpoint1", "response_time": 0.1},
        {"url": "/test_endpoint2", "response_time": 0.2},
        {"url": "/test_endpoint2", "response_time": 0.1}
    ]


def test_read_file_one_file_not_exist(tmp_path, capsys):
    p1 = tmp_path / "test_example_1.log"
    lines1 = [
        json.dumps({"url": "/test_endpoint1", "response_time": 0.1}),
        json.dumps({"url": "/test_endpoint2", "response_time": 0.2}),
    ]
    p1.write_text("\n".join(lines1))

    p_not_exist = tmp_path / "test_example_not_exist.log"

    p2 = tmp_path / "test_example_2.log"
    lines2 = [
        json.dumps({"url": "/test_endpoint2", "response_time": 0.1}),
    ]
    p2.write_text("\n".join(lines2))

    result = list(read_file([str(p1), str(p_not_exist), str(p2)]))
    out = capsys.readouterr().out

    assert result == [
        {"url": "/test_endpoint1", "response_time": 0.1},
        {"url": "/test_endpoint2", "response_time": 0.2},
        {"url": "/test_endpoint2", "response_time": 0.1}
    ]

    assert f"Файл не найден и пропущен: {p_not_exist}" in out


def test_read_file_all_not_exist(tmp_path, capsys):
    p_not_exist_1 = tmp_path / "test_example_not_exist_1.log"
    p_not_exist_2 = tmp_path / "test_example_not_exist_2.log"

    with pytest.raises(FileNotFoundError):
        result = list(read_file([str(p_not_exist_1), str(p_not_exist_2)]))
        out = capsys.readouterr().out

        assert result == []
        assert (f"Файл не найден и пропущен: {p_not_exist_1}" in out and
                f"Файл не найден и пропущен: {p_not_exist_2}" in out)
