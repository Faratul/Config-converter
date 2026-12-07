"""Вычисление дерева разбора: константы, выражения, словари."""
import json
import math
import operator

from errors import ConfigError


def print_value(value):
    """Печатает значение в стандартный вывод и возвращает его."""
    print(json.dumps(value, ensure_ascii=False))
    return value


def square_root(value):
    """Возвращает корень числа (целое, если извлекается нацело)."""
    try:
        result = math.sqrt(value)
    except ValueError as error:
        raise ValueError("корень из отрицательного числа") from error
    return int(result) if result.is_integer() else result


FUNCTIONS = {
    "+": (operator.add, 2, True),
    "-": (operator.sub, 2, True),
    "sqrt": (square_root, 1, True),
    "print": (print_value, 1, False),
}


def is_number(value):
    """Проверяет, что значение является числом."""
    return isinstance(value, (int, float))


def apply_function(token, values):
    """Применяет операцию или функцию к уже вычисленным аргументам."""
    name = str(token)
    where = f"строка {token.line}"
    if name not in FUNCTIONS:
        raise ConfigError(f"{where}: неизвестная операция '{name}'")
    function, arity, only_numbers = FUNCTIONS[name]
    if len(values) != arity:
        raise ConfigError(
            f"{where}: '{name}' принимает аргументов: {arity}, "
            f"получено: {len(values)}"
        )
    if only_numbers and not all(is_number(item) for item in values):
        raise ConfigError(f"{where}: '{name}' работает только с числами")
    try:
        return function(*values)
    except (ValueError, OverflowError) as error:
        raise ConfigError(f"{where}: {error}") from error


def eval_number(node, constants):
    """Число."""
    return int(node.children[0])


def eval_string(node, constants):
    """Строка без обрамляющих кавычек."""
    return node.children[0][1:-1]


def eval_dictionary(node, constants):
    """Словарь: вычисляет значения всех элементов."""
    result = {}
    for entry in node.children:
        key, value_node = entry.children
        if str(key) in result:
            raise ConfigError(f"строка {key.line}: повторяется ключ '{key}'")
        result[str(key)] = evaluate_node(value_node, constants)
    return result


def eval_reference(node, constants):
    """Обращение к константе по имени."""
    name = node.children[0]
    if str(name) not in constants:
        raise ConfigError(f"строка {name.line}: нет константы '{name}'")
    return constants[str(name)]


def eval_expression(node, constants):
    """Константное выражение в префиксной форме."""
    token, *operands = node.children
    values = [evaluate_node(item, constants) for item in operands]
    return apply_function(token, values)


HANDLERS = {
    "number": eval_number,
    "string": eval_string,
    "dictionary": eval_dictionary,
    "reference": eval_reference,
    "expression": eval_expression,
}


def evaluate_node(node, constants):
    """Вычисляет один узел дерева разбора."""
    return HANDLERS[node.data](node, constants)


def declare_constant(node, constants):
    """Объявляет константу: имя <- значение;"""
    name, value_node = node.children
    if str(name) in constants:
        raise ConfigError(f"строка {name.line}: '{name}' уже объявлена")
    constants[str(name)] = evaluate_node(value_node, constants)


def evaluate(tree):
    """Вычисляет всю программу и возвращает итоговое значение."""
    *declarations, value = tree.children
    constants = {}
    for declaration in declarations:
        declare_constant(declaration, constants)
    return evaluate_node(value, constants)
