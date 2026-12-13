# Рабочее окружение и функции

## Калькулятор

В активированном окружении из папки `practice-2` выполните

```bash
python -m pip install -r calculator/requirements.txt
python calculator/numpy_demo.py
python -m unittest discover -s calculator -v
```

[Калькулятор](calculator/calculator.py) складывает и делит числа. [Тесты](calculator/test_calculator.py) проверяют дробную сумму, порядок аргументов при делении и обработку нулевого делителя.

## Функции

Каждый скрипт запускается отдельно, например `python part-2/task-1.py`.

1. [Шифр Цезаря](part-2/task-1.py) для русского и английского текста.
2. [Тройка победителей олимпиады](part-2/task-2.py).
3. [Отчёт о фасовке пирожных](part-2/task-3.py).
4. [Генератор паролей](part-2/task-4.py) с выбором длины и символов.
5. [Перевод чисел в римскую запись и обратно](part-2/task-5.py).
6. [Виселица](part-2/task-6.py). Введите букву или 0 для выхода.
