"""Тесты вычисления констант и выражений."""

import unittest

from cfgparse import ConfigError, parse
from model import evaluate


def run(text):
    """Разобрать и вычислить текст, вернуть именованные итоги."""
    return evaluate(parse(text))


class TestValues(unittest.TestCase):
    """Числа, строки и словари вычисляются."""

    def test_named(self):
        """Ссылка на константу даёт переменную с её именем."""
        out = run("42 -> answer\n?[answer]\n")
        self.assertEqual(out, [("answer", 42)])

    def test_nested(self):
        """Вложенный словарь вычисляется."""
        out = run('{ a : { b : 1 } } -> data\n?[data]\n')
        self.assertEqual(out, [("data", {"a": {"b": 1}})])

    def test_forward_ref(self):
        """Ссылка вперёд разрешается двухпроходно."""
        out = run("?[later]\n7 -> later\n")
        self.assertEqual(out, [("later", 7)])

    def test_anonymous(self):
        """Безымянное выражение получает имя result_N."""
        out = run("7\n{ a : 1 }\n")
        self.assertEqual(out, [("result_1", 7),
                               ("result_2", {"a": 1})])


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

    def test_double_name(self):
        """Два итога с одним именем запрещены."""
        with self.assertRaises(ConfigError):
            run("1 -> a\n?[a]\n?[a]\n")


if __name__ == "__main__":
    unittest.main()
