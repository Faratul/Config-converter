"""Тесты командной строки."""
import io
import json

import pytest

import cli


def run_cli(monkeypatch, text, output):
    """Запускает cli с заданным stdin и выходным файлом."""
    monkeypatch.setattr("sys.stdin", io.StringIO(text))
    return cli.main(["--output", str(output)])


def test_writes_json_file(monkeypatch, tmp_path):
    """Результат записывается в файл в формате JSON."""
    output = tmp_path / "out.json"
    code = run_cli(monkeypatch, "@{ a = [+ 1 2]; s = 'ы'; }", output)
    assert code == 0
    text = output.read_text(encoding="utf-8")
    assert json.loads(text) == {"a": 3, "s": "ы"}
    assert "ы" in text


def test_short_key(monkeypatch, tmp_path):
    """Работает короткий ключ -o."""
    output = tmp_path / "out.json"
    monkeypatch.setattr("sys.stdin", io.StringIO("5"))
    assert cli.main(["-o", str(output)]) == 0
    expected = 5
    assert json.loads(output.read_text(encoding="utf-8")) == expected


def test_error_message(monkeypatch, tmp_path, capsys):
    """При ошибке печатается сообщение, файл не создаётся."""
    output = tmp_path / "out.json"
    code = run_cli(monkeypatch, "@{ a = ; }", output)
    assert code == 1
    assert "Ошибка" in capsys.readouterr().err
    assert not output.exists()


def test_output_key_is_required():
    """Без ключа --output программа завершается с ошибкой."""
    with pytest.raises(SystemExit):
        cli.parse_args([])
