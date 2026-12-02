"""Тесты YAML-вывода и интерфейса командной строки."""

import unittest

from yaml_emit import dump
from tool import translate


class TestYaml(unittest.TestCase):
    """Формат выходного YAML."""

    def test_layout(self):
        """Итоги идут первыми, таблица констант второй."""
        text = dump({"a": 1}, [1, {"b": 2}])
        self.assertTrue(text.startswith("results:"))
        self.assertIn("constants:", text)

    def test_string(self):
        """Строка со двоеточием выводится в кавычках."""
        self.assertIn('"a: b"', dump({"s": "a: b"}, []))


class TestTool(unittest.TestCase):
    """Сквозные прогоны через translate."""

    def test_empty(self):
        """Пустой ввод даёт пустые разделы."""
        out = translate("")
        self.assertIn("results:", out)
        self.assertIn("constants:", out)

    def test_demo(self):
        """Пример из двух областей преобразуется."""
        text = ('@"Иван" -> user\n'
                '{ name : ?[user], level : 5 } -> hero\n'
                '?[hero]\n')
        out = translate(text)
        self.assertIn("user: Иван", out)
        self.assertIn("level: 5", out)


if __name__ == "__main__":
    unittest.main()
