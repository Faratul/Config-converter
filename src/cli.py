"""Инструмент командной строки: учебный конфигурационный язык -> JSON."""
import argparse
import json
import sys

from converter import convert
from errors import ConfigError


def parse_args(argv=None):
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Читает конфигурацию из stdin и пишет JSON в файл."
    )
    parser.add_argument(
        "-o", "--output", required=True, help="путь к выходному JSON-файлу"
    )
    return parser.parse_args(argv)


def main(argv=None):
    """Запускает преобразование и возвращает код завершения."""
    args = parse_args(argv)
    try:
        data = convert(sys.stdin.read())
    except ConfigError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    with open(args.output, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
