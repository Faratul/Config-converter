"""Синтаксический разбор учебного конфигурационного языка (вариант 16)."""
from lark import Lark
from lark.exceptions import UnexpectedInput

from errors import ConfigError

GRAMMAR = r"""
start: declaration* value

declaration: NAME "<-" value ";"

?value: NUMBER -> number
      | STRING -> string
      | dictionary
      | expression

dictionary: "@{" entry* "}"
entry: NAME "=" value ";"

expression: "[" operator operand* "]"
?operator: PLUS | MINUS | NAME
?operand: value
        | NAME -> reference

NAME: /[_a-zA-Z][_a-zA-Z0-9]*/
NUMBER: /[+-]?\d+/
STRING: /'[^']*'/
PLUS: "+"
MINUS: "-"
COMMENT: /\*>[^\n]*/

%import common.WS
%ignore WS
%ignore COMMENT
"""

PARSER = Lark(GRAMMAR, parser="lalr")


def describe_error(error, text):
    """Формирует понятное сообщение о синтаксической ошибке."""
    context = error.get_context(text).rstrip()
    return (
        f"синтаксическая ошибка: строка {error.line}, "
        f"столбец {error.column}\n{context}"
    )


def parse(text):
    """Разбирает текст и возвращает дерево разбора.

    При синтаксической ошибке бросает ConfigError.
    """
    try:
        return PARSER.parse(text)
    except UnexpectedInput as error:
        raise ConfigError(describe_error(error, text)) from error
