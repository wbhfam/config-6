"""Точка входа: stdin на учебном языке, YAML в stdout."""

import sys

from cfgparse import ConfigError, parse
from model import evaluate
from yaml_emit import dump


def translate(text):
    """Преобразовать текст конфигурации в текст YAML."""
    constants, results = evaluate(parse(text))
    return dump(constants, results)


def main():
    """Прочитать stdin, вывести YAML, сообщить об ошибках."""
    try:
        sys.stdout.write(translate(sys.stdin.read()))
    except ConfigError as err:
        print("ошибка: %s" % err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
