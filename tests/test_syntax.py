"""Тесты синтаксического разбора."""
import pytest

from errors import ConfigError
from syntax import parse

VALID = [
    "1",
    "+5",
    "-5",
    "'строка'",
    "@{ }",
    "@{ a = 1; }",
    "@{ a = 1; b = 'x'; }",
    "@{ a = @{ b = @{ c = 1; }; }; }",
    "x <- 1; 2",
    "x <- 1; y <- 2; @{ a = [+ x y]; }",
    "[+ 1 2]",
    "[- 1 [+ 2 3]]",
    "[sqrt 4]",
    "[print 'x']",
    "_name1 <- 1; [+ _name1 0]",
    "*> комментарий\n1",
    "1 *> комментарий в конце",
    "@{ *> внутри\n a = 1; *> после\n }",
]

INVALID = [
    "",
    "x <- 1;",
    "@{ a = 1 }",
    "@{ a = 1;",
    "@{ a 1; }",
    "'без конца",
    "1.5",
    "x = 1; 2",
    "x <- 1 2",
    "[+ 1 2",
    "[ ]",
    "$",
    "@{ 1 = 2; }",
]


@pytest.mark.parametrize("text", VALID)
def test_valid_program_is_parsed(text):
    """Корректные программы разбираются без ошибок."""
    assert parse(text) is not None


@pytest.mark.parametrize("text", INVALID)
def test_invalid_program_raises_error(text):
    """Некорректные программы дают сообщение о синтаксической ошибке."""
    with pytest.raises(ConfigError) as info:
        parse(text)
    assert "синтаксическая ошибка" in str(info.value)


def test_error_message_has_line_number():
    """В сообщении об ошибке указана строка."""
    with pytest.raises(ConfigError) as info:
        parse("@{\n  a = 1;\n  b = ;\n}")
    assert "строка 3" in str(info.value)
