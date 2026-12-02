"""Тесты грамматики: разбор без вычисления значений."""

import unittest

from cfgparse import ConfigError, parse


class TestParse(unittest.TestCase):
    """Дерево строится для всех конструкций языка."""

    def test_all_constructs(self):
        """Число, строка, словарь и ссылка разбираются."""
        text = ('; комментарий\n'
                '42 -> answer\n'
                '@"текст" -> word\n'
                '{ a : 1, b : ?[answer] } -> data\n'
                '?[data]\n')
        tree = parse(text)
        self.assertEqual(tree.data, "start")

    def test_nested_dicts(self):
        """Вложенные словари разбираются."""
        tree = parse('{ a : { b : 1 } } -> data\n')
        self.assertEqual(tree.data, "start")

    def test_comment_only(self):
        """Файл из одних комментариев разбирается."""
        self.assertEqual(parse("; один\n; два\n").children, [])

    def test_empty_ok(self):
        """Пустой ввод разбирается в пустое дерево."""
        self.assertEqual(parse("").children, [])

    def test_broken_input(self):
        """Обрыв словаря даёт понятную ошибку."""
        with self.assertRaises(ConfigError):
            parse("{ a : 1\n")


if __name__ == "__main__":
    unittest.main()
