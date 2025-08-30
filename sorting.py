from typing import List, Tuple


def bubble_sort(arr:List[int]) ->List[int]:
    n = len (arr)
    for i in range(n):
        swapped = False
        for j in range(n - 1 -i):
            if arr[j] > arr[j+1]:
                swapped = True
                arr[j], arr[j+1] = arr[j+1], arr[j]
        if not swapped:
            return arr
    return arr

def bubble_sort_optimized(arr: List[int]) -> List[int]:
    n = len(arr)
    while n > 1:
        last_swap = 0
        for j in range(1, n):
            if arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
                last_swap = j
        n = last_swap  # следующий проход — только до последнего обмена
    return arr

def selection_sort(arr:List[int]) ->List[int]:
    n = len (arr)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if arr[j]<arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

def insertion_sort(arr:List[int]) ->List[int]:
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i
        while j > 0 and key < arr[j-1]:
            arr[j]= arr[j-1]
            j -=1

        arr[j] = key
    return arr

def split_arr(arr:List[int]) ->Tuple[List[int], List[int], List[int]]:
    pivot = arr[len(arr)//2]
    left = []
    mid = []
    right = []
    for n in arr:
        if n < pivot:
            left.append(n)
        elif n == pivot:
            mid.append(n)
        else:
            right.append(n)
    return left, mid, right

def quick_sort(arr:List[int]) ->List[int]:
    """Чистая, функциональная версия Quick Sort. Хороша для понимания."""
    if len(arr) <= 1:
        return arr
    left, mid, right = split_arr(arr)
    return quick_sort(left) + mid + quick_sort(right)

def swap_items(arr, ind_1, ind_2):
    arr[ind_1], arr[ind_2] = arr[ind_2], arr[ind_1]

def partition_arr(arr:List[int], low:int, high:int) -> Tuple[int, int]:
    pivot_ind = (low+high)//2
    pivot = arr[pivot_ind]
    left_part_ind = low - 1
    right_part_ind = high + 1
    i = low
    while i < right_part_ind:
        if arr[i] < pivot:
            left_part_ind += 1
            swap_items(arr, left_part_ind, i)
            i += 1
        elif arr[i] > pivot:
            right_part_ind -= 1
            swap_items(arr, right_part_ind, i)
        else:
            i += 1
    return left_part_ind, right_part_ind

def quick_sort_helper(arr:List[int], low:int, high:int):
    if low >= high:
        return
    left_ind, right_ind = partition_arr(arr, low, high)
    quick_sort_helper(arr, low, left_ind)
    quick_sort_helper(arr, right_ind, high)
    return

def quick_sort_inplace(arr:List[int]) -> List[int]:
    quick_sort_helper(arr, 0, len(arr)-1)
    return arr


def merging(arr1:List[int], arr2:List[int])->List[int]:
    ind1 = 0
    ind2 = 0
    merged_arr:List[int] = []
    while ind1 < len(arr1) and ind2 < len(arr2):
        if arr1[ind1] <= arr2[ind2]:
            merged_arr.append(arr1[ind1])
            ind1 += 1
        else:
            merged_arr.append(arr2[ind2])
            ind2 +=1

    if ind1 < len(arr1):
        merged_arr.extend(arr1[ind1:len(arr1)])
    if ind2 < len(arr2):
        merged_arr.extend(arr2[ind2:len(arr2)])
    return merged_arr


def merge_sort(arr:List[int]) ->List[int]:
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left_part, right_part = arr[0:mid], arr[mid:len(arr)]
    return  merging(merge_sort(left_part), merge_sort(right_part))


def merge_sort_optimize(arr:List[int])->List[int]:
    temp_bur = [0] * (len(arr)//2+1)
    merge_sort_helper(arr, temp_bur,  0, len(arr) -1)
    return arr


def merging_optimize(arr:List[int], temp_buf:List[int], low, mid, high):

    for idx in range(low, mid + 1):
        temp_buf[idx - low] = arr[idx]

    i = low
    left_idx = low
    right_idx = mid + 1

    while left_idx <= mid and right_idx <= high:
        if temp_buf[left_idx - low] <= arr[right_idx]:
            arr[i] = temp_buf[left_idx - low]
            left_idx += 1
        else:
            arr[i] = arr[right_idx]
            right_idx += 1
        i += 1

    while left_idx <= mid:
        arr[i] = temp_buf[left_idx - low]
        left_idx +=1
        i += 1



def merge_sort_helper(arr:List[int], temp_bur:List[int], low:int, high:int ):
    if low >= high:
        return
    mid = (low+high)//2
    merge_sort_helper(arr, temp_bur, low, mid)
    merge_sort_helper(arr, temp_bur, mid + 1, high)
    merging_optimize(arr, temp_bur, low, mid, high )




def heap_sort(arr:List[int]) ->List[int]:
    n = len(arr)
    build_max_heap(arr)

    for i in range(n-1, 0,  -1):
        swap_items(arr, i, 0)
        heapify(arr, 0, i)
    return arr

def build_max_heap(arr:List[int]):
    n = len(arr)
    start = n//2 - 1
    for i in range(start, -1, -1):
        heapify(arr, i, n)


def heapify_recursion(arr:List[int], i:int, heap_size):
    left = 2 * i + 1
    right = 2 * i + 2
    largest = i

    if left < heap_size and arr[largest] < arr[left]:
        largest = left
    if right < heap_size and arr[largest] < arr[right]:
        largest = right


    if largest != i:
        swap_items(arr, largest, i)
        heapify_recursion(arr, largest, heap_size)
    return

def heapify(arr:List[int], i:int, heap_size):
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i

        if right < heap_size and arr[largest] < arr[right]:
            largest = right
        if left < heap_size and arr[largest] < arr[left]:
            largest = left

        if largest == i:
            break

        swap_items(arr, largest, i)
        i = largest




if __name__ == "__main__":
    arr = list(list(range(10)) + list(range(5)))
    heap_sort(arr)
    print(arr)