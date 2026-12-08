"""Тесты константных выражений в префиксной форме."""
import math

import pytest

from errors import ConfigError
from converter import convert


@pytest.mark.parametrize(
    "text, expected",
    [
        ("[+ 1 2]", 3),
        ("[+ -1 -2]", -3),
        ("[- 5 3]", 2),
        ("[- 3 5]", -2),
        ("[sqrt 16]", 4),
        ("[sqrt 0]", 0),
        ("[+ [- 10 4] [+ 1 2]]", 9),
        ("[- [+ 1 [+ 2 3]] [sqrt 9]]", 3),
    ],
)
def test_arithmetic(text, expected):
    """Сложение, вычитание, sqrt и вложенные выражения."""
    assert convert(text) == expected


def test_sqrt_not_integer():
    """Корень, не извлекающийся нацело, - вещественное число."""
    assert convert("[sqrt 2]") == math.sqrt(2)


def test_print_returns_value(capsys):
    """print печатает значение и возвращает его."""
    expected = 6
    assert convert("[+ [print 5] 1]") == expected
    assert capsys.readouterr().out.strip() == "5"


def test_print_dictionary(capsys):
    """print печатает словарь в формате JSON."""
    assert convert("[print @{ a = 1; }]") == {"a": 1}
    assert capsys.readouterr().out.strip() == '{"a": 1}'


@pytest.mark.parametrize(
    "text, message",
    [
        ("[mul 1 2]", "неизвестная операция"),
        ("[+ 1]", "принимает аргументов"),
        ("[+ 1 2 3]", "принимает аргументов"),
        ("[sqrt 1 2]", "принимает аргументов"),
        ("[print]", "принимает аргументов"),
        ("[+ 'a' 'b']", "только с числами"),
        ("[sqrt 'a']", "только с числами"),
        ("[+ @{ } 1]", "только с числами"),
        ("[sqrt -4]", "корень из отрицательного"),
    ],
)
def test_expression_errors(text, message):
    """Ошибки вычисления выражений."""
    with pytest.raises(ConfigError) as info:
        convert(text)
    assert message in str(info.value)
