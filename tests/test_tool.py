"""Тесты YAML-вывода и интерфейса командной строки."""

import unittest

from yaml_emit import dump
from tool import translate


class TestYaml(unittest.TestCase):
    """Формат выходного YAML."""

    def test_layout(self):
        """Каждый итог — переменная YAML с именем."""
        text = dump([("a", 1), ("b", {"c": 2})])
        self.assertEqual(text, "a: 1\nb:\n  c: 2\n")

    def test_string(self):
        """Строка со двоеточием выводится в кавычках."""
        self.assertIn('"a: b"', dump([("s", "a: b")]))


class TestTool(unittest.TestCase):
    """Сквозные прогоны через translate."""

    def test_empty(self):
        """Пустой ввод даёт пустой выход."""
        self.assertEqual(translate(""), "")

    def test_demo(self):
        """Пример из двух областей преобразуется."""
        text = ('@"Иван" -> user\n'
                '{ name : ?[user], level : 5 } -> hero\n'
                '?[hero]\n')
        out = translate(text)
        self.assertIn("hero:", out)
        self.assertIn("level: 5", out)


if __name__ == "__main__":
    unittest.main()
