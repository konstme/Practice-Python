# Практикум по Python

| Практика | Решения |
| --- | --- |
| [1. Основы Python](practice-1/) | Ввод и вывод, коллекции, циклы, решето Эратосфена |
| [2. Настройка рабочего места](practice-2/) | Калькулятор, NumPy, тесты и шесть задач на функции |
| [3. ООП](practice-3/) | Книги, сотрудники, транспорт, магазин и космический корабль |
| [4. Шаблоны Django](practice-4/) | Каталог книг, PokéAPI и Dog API |

## Запуск

Команды выполняются из корня репозитория. Проверено на Python 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r practice-2/calculator/requirements.txt -r practice-4/django_project/requirements.txt
python practice-1/task-1.py
```

В Windows для активации окружения в PowerShell выполните `.venv\Scripts\Activate.ps1`.

## Проверка

```bash
python -m unittest discover -s tests
python -m unittest discover -s practice-2/calculator
(cd practice-4/django_project && python manage.py test)
```
