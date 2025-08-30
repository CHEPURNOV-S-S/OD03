import pytest
from sorting import heapify, build_max_heap


# Вспомогательная функция: проверка, что массив — max-heap
def is_max_heap(arr, heap_size):
    for i in range(heap_size):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < heap_size and arr[i] < arr[left]:
            return False
        if right < heap_size and arr[i] < arr[right]:
            return False
    return True


# ———————————————————————
# Тесты для heapify
# ———————————————————————

class TestHeapify:
    def test_heapify_single_node(self):
        arr = [5]
        heapify(arr, 0, 1)
        assert arr == [5]
        assert is_max_heap(arr, 1)

    def test_heapify_leaf_in_large_array(self):
        arr = [10, 5, 3, 1, 2, 6]  # heap_size = 3, индекс 2 — лист
        heapify(arr, 2, 3)  # ничего не должно измениться
        assert arr == [10, 5, 3, 1, 2, 6]

    def test_heapify_root_becomes_smaller(self):
        arr = [1, 8, 5, 7, 3]  # heap_size = 5, индекс 0
        heapify(arr, 0, 5)
        # После heapify: должен стать [8, 7, 5, 1, 3]
        assert arr == [8, 7, 5, 1, 3]
        assert is_max_heap(arr, 5)

    def test_heapify_no_change_needed(self):
        arr = [10, 5, 8]
        heapify(arr, 0, 3)
        assert arr == [10, 5, 8]  # уже max-heap

    def test_heapify_with_equal_elements(self):
        arr = [2, 2, 2, 2]
        heapify(arr, 0, 4)
        assert arr == [2, 2, 2, 2]
        assert is_max_heap(arr, 4)

    def test_heapify_deep_swap_needed(self):
        # Поддеревья — max-кучи, корень — мусор
        arr = [1, 8, 9, 7, 6, 5, 4]  # левое: [8,7,6], правое: [9,5,4]
        heapify(arr, 0, 7)
        assert arr[0] == 9
        assert is_max_heap(arr, 7)

    def test_heapify_with_heap_size_smaller_than_array(self):
        arr = [1, 3, 2, 8, 5]  # heap_size = 3 → [1,3,2]
        heapify(arr, 0, 3)
        assert arr == [3, 1, 2, 8, 5]  # только первые 3 меняются
        assert is_max_heap(arr, 3)


# ———————————————————————
# Тесты для build_max_heap
# ———————————————————————

class TestBuildMaxHeap:
    def test_build_empty_array(self):
        arr = []
        build_max_heap(arr)
        assert arr == []
        assert is_max_heap(arr, 0)

    def test_build_single_element(self):
        arr = [42]
        build_max_heap(arr)
        assert arr == [42]
        assert is_max_heap(arr, 1)

    def test_build_two_elements(self):
        arr = [1, 2]
        build_max_heap(arr)
        assert arr == [2, 1]
        assert is_max_heap(arr, 2)

    def test_build_already_heap(self):
        arr = [10, 8, 9, 5, 6, 3]
        expected = arr[:]
        build_max_heap(arr)
        assert arr == expected
        assert is_max_heap(arr, len(arr))

    def test_build_reverse_sorted(self):
        arr = [1, 2, 3, 4, 5]
        build_max_heap(arr)
        assert arr[0] == 5  # максимум в корне
        assert is_max_heap(arr, 5)

    def test_build_random_case(self):
        arr = [3, 7, 1, 9, 2]
        build_max_heap(arr)
        assert arr[0] == 9
        assert is_max_heap(arr, 5)

    def test_build_all_equal(self):
        arr = [4, 4, 4, 4]
        build_max_heap(arr)
        assert arr == [4, 4, 4, 4]
        assert is_max_heap(arr, 4)

    def test_build_min_heap_like(self):
        arr = [1, 2, 3, 4, 5, 6, 7]  # почти min-heap
        build_max_heap(arr)
        assert arr[0] == 7
        assert is_max_heap(arr, 7)


# ———————————————————————
# Общий тест: build + heapify работают вместе
# ———————————————————————

def build_and_heapify_coherence():
    arr = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]
    build_max_heap(arr)
    assert is_max_heap(arr, len(arr))
    # Проверим, что это действительно max-heap
    assert arr[0] == 16