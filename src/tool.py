"""Точка входа: stdin на учебном языке, YAML в stdout."""

import argparse
import sys

from cfgparse import ConfigError, parse
from model import evaluate
from yaml_emit import dump


def build_parser():
    """Создать парсер ключей командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного языка в YAML")
    parser.add_argument("--constants", default="off",
                        choices=("on", "off"),
                        help="on: добавить таблицу констант")
    return parser


def translate(text, show_constants=False):
    """Преобразовать текст конфигурации в текст YAML."""
    constants, results = evaluate(parse(text))
    return dump(constants, results, show_constants)


def main(argv=None):
    """Прочитать stdin, вывести YAML, сообщить об ошибках."""
    args = build_parser().parse_args(argv)
    try:
        show = args.constants == "on"
        sys.stdout.write(translate(sys.stdin.read(), show))
    except ConfigError as err:
        print("ошибка: %s" % err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
