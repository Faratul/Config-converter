"""Тесты объявления и использования констант."""
import pytest

from errors import ConfigError
from converter import convert


def test_constant_in_expression():
    """Константа используется в выражении."""
    expected = 6
    assert convert("x <- 5; [+ x 1]") == expected


def test_constant_from_expression():
    """Значение константы может быть выражением."""
    expected = 3
    assert convert("a <- [+ 1 2]; [+ a 0]") == expected


def test_chain_of_constants():
    """Константа ссылается на ранее объявленную константу."""
    text = "a <- 1; b <- [+ a 1]; c <- [+ b 1]; [+ c 0]"
    expected = 3
    assert convert(text) == expected


def test_constant_in_dictionary():
    """Константа используется внутри вложенного словаря."""
    text = "x <- 10; @{ a = @{ b = [+ x 5]; }; }"
    assert convert(text) == {"a": {"b": 15}}


def test_dictionary_constant(capsys):
    """Константа может хранить словарь."""
    text = "d <- @{ k = 1; }; @{ v = [print d]; }"
    assert convert(text) == {"v": {"k": 1}}
    assert capsys.readouterr().out.strip() == '{"k": 1}'


def test_string_constant(capsys):
    """Константа может хранить строку."""
    assert convert("s <- 'abc'; [print s]") == "abc"
    assert capsys.readouterr().out.strip() == '"abc"'


def test_redeclaration():
    """Повторное объявление константы - ошибка."""
    with pytest.raises(ConfigError) as info:
        convert("x <- 1; x <- 2; [+ x 0]")
    assert "уже объявлена" in str(info.value)


def test_undefined_constant():
    """Обращение к неизвестной константе - ошибка."""
    with pytest.raises(ConfigError) as info:
        convert("[+ y 1]")
    assert "нет константы 'y'" in str(info.value)


def test_use_before_declaration():
    """Константу нельзя использовать до объявления."""
    with pytest.raises(ConfigError):
        convert("a <- [+ b 1]; b <- 1; [+ a 0]")
