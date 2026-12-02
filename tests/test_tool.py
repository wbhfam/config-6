"""Тесты YAML-вывода и интерфейса командной строки."""

import unittest

from yaml_emit import dump
from tool import translate


class TestYaml(unittest.TestCase):
    """Формат выходного YAML."""

    def test_layout(self):
        """По умолчанию только итоги: значения без таблицы."""
        text = dump({"a": 1}, [1, {"b": 2}])
        self.assertNotIn("constants:", text)
        self.assertTrue(text.startswith("results:"))

    def test_constants_key(self):
        """Ключ constants добавляет таблицу констант."""
        text = dump({"a": 1}, [1], True)
        self.assertIn("constants:", text)
        self.assertIn("a: 1", text)

    def test_string(self):
        """Строка со двоеточием выводится в кавычках."""
        self.assertIn('"a: b"', dump({"s": "a: b"}, [], True))


class TestTool(unittest.TestCase):
    """Сквозные прогоны через translate."""

    def test_empty(self):
        """Пустой ввод даёт пустые итоги без таблицы."""
        out = translate("")
        self.assertEqual(out, "results:\n  []\n")

    def test_demo(self):
        """Пример из двух областей преобразуется."""
        text = ('@"Иван" -> user\n'
                '{ name : ?[user], level : 5 } -> hero\n'
                '?[hero]\n')
        out = translate(text, True)
        self.assertIn("user: Иван", out)
        self.assertIn("level: 5", out)


if __name__ == "__main__":
    unittest.main()
