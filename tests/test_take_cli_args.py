import sys
import pytest
from main import take_cli_args


def test_take_cli_args_valid(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--file", "file.log", "--report", "average"])
    result = take_cli_args()
    assert result.file == ["file.log"]
    assert result.report == "average"
    assert result.date is None


def test_take_cli_args_valid_many_files(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--file", "file.log", "file2.log", "--report", "average"])
    result = take_cli_args()
    assert result.file == ["file.log", "file2.log"]
    assert result.report == "average"
    assert result.date is None


def test_take_cli_args_with_date(monkeypatch):
    monkeypatch.setattr(sys, "argv",
                        ["prog", "--file", "file.log", "--report", "average", "--date", "2025-06-22"])
    result = take_cli_args()
    assert result.file == ["file.log"]
    assert result.report == "average"
    assert result.date == "2025-06-22"


def test_take_cli_args_default_report(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--file", "file.log"])
    result = take_cli_args()
    assert result.report == "average"


def test_take_cli_args_missing_file(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog"])
    with pytest.raises(SystemExit):
        take_cli_args()
