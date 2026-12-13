"""Проверка консольных программ через стандартный ввод и вывод."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(folder, number, data=''):
    path = ROOT / folder / f'task-{number}.py'
    return subprocess.check_output(
        [sys.executable, path], input=data, text=True, timeout=5
    ).strip()


class Scripts(unittest.TestCase):
    def test_basics(self):
        folder = 'practice-1'
        self.assertIn('273.15K', run(folder, 1, '0'))
        self.assertIn('50 принадлежит', run(folder, 2, '50'))
        password = run(folder, 3)
        self.assertEqual(len(password), 8)
        self.assertEqual(sum(c.isupper() for c in password), 3)
        self.assertEqual(sum(c.isdigit() for c in password), 3)
        self.assertIn('а: 3', run(folder, 4, 'аАаб'))
        self.assertIn('[2, 3, 5, 7]', run(folder, 5, '10'))

    def test_digit_positions(self):
        for pos, digit in [(10, 1), (15, 2), (189, 9), (190, 1), (10**9, 1)]:
            with self.subTest(position=pos):
                self.assertEqual(run('practice-1', 6, str(pos)), str(digit))

    def test_functions(self):
        folder = 'practice-2/part-2'
        self.assertIn('Аa!', run(folder, 1, '1\nЯz!\n1'))
        self.assertIn('Вы в тройке', run(folder, 2, '10 18 2 4\n4'))
        self.assertIn('15 - расфасуем по 3 или по 5', run(folder, 3, '15'))
        self.assertRegex(run(folder, 4, '6\nн\nн\nн\nд'), r'пароль: [0-9]{6}$')
        self.assertTrue(run(folder, 5, 'XLII').endswith('42'))
        self.assertTrue(run(folder, 5, '42').endswith('XLII'))
        self.assertIn('Буква', run(folder, 6, '0'))
