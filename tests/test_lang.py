"""Тесты вычисления констант и выражений."""

import unittest

from cfgparse import ConfigError, parse
from model import evaluate


def run(text):
    """Разобрать и вычислить текст, вернуть константы и итоги."""
    return evaluate(parse(text))


class TestValues(unittest.TestCase):
    """Числа, строки и словари вычисляются."""

    def test_number(self):
        """Число даёт целое значение."""
        consts, _ = run("42 -> answer\n")
        self.assertEqual(consts, {"answer": 42})

    def test_nested(self):
        """Вложенный словарь вычисляется."""
        _, out = run('{ a : { b : 1 } } -> data\n?[data]\n')
        self.assertEqual(out, [{"a": {"b": 1}}])

    def test_forward_ref(self):
        """Ссылка вперёд разрешается двухпроходно."""
        _, out = run("?[later]\n7 -> later\n")
        self.assertEqual(out, [7])


class TestErrors(unittest.TestCase):
    """Ошибки вычисления понятны."""

    def test_unknown_name(self):
        """Неизвестное имя даёт ошибку."""
        with self.assertRaises(ConfigError):
            run("?[ghost]\n")

    def test_redefine(self):
        """Повторное объявление запрещено."""
        with self.assertRaises(ConfigError):
            run("1 -> a\n2 -> a\n")

    def test_cycle(self):
        """Кольцевая ссылка обнаруживается."""
        with self.assertRaises(ConfigError):
            run("?[a]\n?[b] -> a\n?[a] -> b\n")


if __name__ == "__main__":
    unittest.main()
