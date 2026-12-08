"""Тесты значений: числа, строки, словари, комментарии."""
import pytest

from errors import ConfigError
from converter import convert


@pytest.mark.parametrize(
    "text, expected",
    [("42", 42), ("+7", 7), ("-3", -3), ("0", 0)],
)
def test_numbers(text, expected):
    """Целые числа со знаком и без."""
    assert convert(text) == expected


def test_string():
    """Строка возвращается без кавычек."""
    assert convert("'привет мир'") == "привет мир"


def test_empty_string():
    """Пустая строка."""
    assert convert("''") == ""


def test_empty_dictionary():
    """Пустой словарь."""
    assert convert("@{ }") == {}


def test_dictionary():
    """Словарь с числом и строкой."""
    assert convert("@{ a = 1; b = 'x'; }") == {"a": 1, "b": "x"}


def test_nested_dictionary():
    """Вложенные словари."""
    text = "@{ a = @{ b = @{ c = 1; }; d = 2; }; }"
    assert convert(text) == {"a": {"b": {"c": 1}, "d": 2}}


def test_duplicate_key():
    """Повторяющийся ключ - ошибка."""
    with pytest.raises(ConfigError):
        convert("@{ a = 1; a = 2; }")


def test_single_line_comment():
    """Комментарий до конца строки игнорируется."""
    expected = 5
    assert convert("*> привет\n5") == expected


def test_comments_inside_dictionary():
    """Комментарии между элементами словаря."""
    text = "@{ *> один\n a = 1; *> два\n b = 2; }"
    assert convert(text) == {"a": 1, "b": 2}


def test_comment_does_not_touch_string():
    """Символы комментария внутри строки остаются строкой."""
    assert convert("'a *> b'") == "a *> b"
