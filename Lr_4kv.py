"""Решение квадратного уравнения вида ax^2 + bx + c = 0.

Версия: 1.0
Автор: Рыльков Евгений
Дата: 01.10.2026
"""

import math


def get_discriminant(coef_a, coef_b, coef_c):
    """Вычисляет дискриминант квадратного уравнения."""
    return coef_b * coef_b - 4 * coef_a * coef_c


def find_roots(coef_a, coef_b, coef_c):
    """Находит и выводит корни квадратного уравнения."""
    # При нулевом коэффициенте a уравнение является линейным
    if coef_a == 0:
        print("Уравнение не является квадратным")
        return

    disc = get_discriminant(coef_a, coef_b, coef_c)
    if disc > 0:
        x1 = (-coef_b + math.sqrt(disc)) / (2 * coef_a)
        x2 = (-coef_b - math.sqrt(disc)) / (2 * coef_a)
        print("Найдены два корня:", x1, "и", x2)
    elif disc == 0:
        x = -coef_b / (2 * coef_a)
        print("Найден один корень:", x)
    else:
        print("Действительных корней нет")


find_roots(1, -7, 12)

# TODO: добавить ввод коэффициентов пользователем через input()
# FIXME: обработать ошибку ValueError при вводе некорректных символов
