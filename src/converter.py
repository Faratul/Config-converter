"""Преобразование текста конфигурации в данные для вывода."""
from evaluator import evaluate
from syntax import parse


def convert(text):
    """Разбирает и вычисляет текст конфигурации, возвращает данные."""
    return evaluate(parse(text))
