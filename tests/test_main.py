import sys
import json
from main import main


def test_main_end_to_end_success(tmp_path, monkeypatch, capsys):
    p = tmp_path / "test_example.log"
    lines = [
        json.dumps({"url": "/test_endpoint", "response_time": 0.1}),
        json.dumps({"url": "/test_endpoint2", "response_time": 0.2}),
        json.dumps({"url": "/test_endpoint2", "response_time": 0.3})
    ]
    p.write_text("\n".join(lines))

    monkeypatch.setattr(sys, "argv", ["prog", "--file", str(p), "--report", "average"])

    result = main()
    out = capsys.readouterr().out

    assert result == 0
    assert "/test_endpoint" in out and "/test_endpoint2" in out
    assert "1" in out and "2" in out
    assert "0.1" in out and "0.25" in out


def test_main_file_not_found(tmp_path, monkeypatch, capsys):
    p = tmp_path / "wrong.log"
    monkeypatch.setattr(sys, "argv", ["prog", "--file", str(p), "--report", "average"])
    result = main()
    out = capsys.readouterr().out

    assert result == 2
    assert "Файл не найден" in out


def test_main_unknown_report(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["prog", "--file", "file.log", "--report", "weird"])
    result = main()
    out = capsys.readouterr().out

    assert result == 1
    assert "Неизвестный тип отчета: weird" in out
