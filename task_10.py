# Завдання 2

import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Генератор дійсних чисел із тексту.

    Аргументи:
        text (str): рядок, що містить числа.

    Повертає:
        Генератор чисел типу float, знайдених у тексті.
    """
    # Паттерн для дійсних чисел (цілі + дробові)
    pattern = r'\b\d+\.\d+\b|\b\d+\b'

    # Проходимо по всіх співпадіннях у тексті
    for match in re.finditer(pattern, text):
        # yield повертає значення генератора
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Обчислює суму всіх чисел у тексті.

    Аргументи:
        text (str): рядок, що містить числа.
        func (Callable): функція-генератор, яка повертає числа.

    Повертає:
        float: загальна сума чисел.
    """
    return sum(func(text))

if __name__ == '__main__':
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 і 324.00 доларів."
    )

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")