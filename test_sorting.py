# test_sorting.py

import pytest
from sorting import (
    bubble_sort,
    bubble_sort_optimized,
    selection_sort,
    insertion_sort,
    quick_sort,
    quick_sort_inplace,
    merge_sort,
    merge_sort_optimize,
    heap_sort,
)
import random
import time

# Все алгоритмы в одном списке для удобства
SORTING_ALGORITHMS = [
    bubble_sort,
    bubble_sort_optimized,
    selection_sort,
    insertion_sort,
    quick_sort,
    quick_sort_inplace,
    merge_sort,
    merge_sort_optimize,
    heap_sort,
]

# Фикстуры для данных
@pytest.fixture(params=[
    ([3, 1, 4, 1, 5, 9, 2, 6], "random"),
    (list(range(100)), "sorted"),
    (list(range(100, 0, -1)), "reversed"),
    ([5] * 50, "all_equal"),
    (list(range(10)) + list(range(5)), "small"),
    ([random.randint(-1000, 1000) for _ in range(1000)], "random_big"),
])
def data(request):
    arr, name = request.param
    expected = sorted(arr)  # ← вычисляем ОДИН раз при создании фикстуры
    return arr, expected, name

# Общий тест: все алгоритмы должны правильно сортировать
@pytest.mark.parametrize("sort_func", SORTING_ALGORITHMS)
def test_correctness(sort_func, data):
    original_arr, expected,  name = data
    arr_copy = original_arr.copy()
    result = sort_func(arr_copy)
    print (f"имя функции {sort_func.__name__}")
    assert result == expected, f"{sort_func.__name__} failed on {name}"


# Тест с замером времени
@pytest.mark.parametrize("sort_func", SORTING_ALGORITHMS)
def test_performance(sort_func, data, capsys):
    arr, expected,  name = data
    start = time.perf_counter()
    result = sort_func(arr)
    end = time.perf_counter()
    duration = (end - start) * 1000  # в миллисекундах

    # Выводим время в консоль (pytest покажет при запуске с -s)
    print(f"{sort_func.__name__:15} | {name:10} | {duration:8.4f} ms")

    # Проверим, что результат правильный
    assert result == expected

def test_benchmark_all(benchmark, data):
    arr, expected,  name = data
    benchmark.group = name  # группировка по типу данных

    result = benchmark(quick_sort, arr)
    assert result == expected

