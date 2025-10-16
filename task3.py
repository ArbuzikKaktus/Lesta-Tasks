import sys
from collections import Counter
import numpy as np

"""
    По скольку каждый алгоритм сортировок хорош по своему, я буду использовать каждую сортировку.
    Сделаю Адаптивный алгоритм сортировки, который выбирает оптимальный алгоритм в зависимости от ситуации
"""
def fast_sort(arr):
    if not arr:
        return arr
    
    n = len(arr)
    
    if n <= 10:
        return insertion_sort(arr)
    
    if is_sorted(arr):
        return arr.copy()
    
    if is_reverse_sorted(arr):
        return arr[::-1]
    
    if is_almost_sorted(arr):
        return timsort_optimized(arr)
    
    min_val, max_val = min(arr), max(arr)
    range_val = max_val - min_val
    
    if range_val > 0 and n / range_val > 10:
        return counting_sort(arr, min_val, max_val)
    
    if n > 1000:
        return hybrid_quick_sort(arr)
    
    return sorted(arr)

def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def is_sorted(arr):
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))

def is_reverse_sorted(arr):
    return all(arr[i] >= arr[i + 1] for i in range(len(arr) - 1))

def is_almost_sorted(arr, threshold=0.1):
    inversions = 0
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            inversions += 1
    return inversions <= len(arr) * threshold

def timsort_optimized(arr):
    return sorted(arr)

def counting_sort(arr, min_val, max_val):
    if min_val < 0:
        shift = -min_val
        counts = [0] * (max_val - min_val + 1)
        for num in arr:
            counts[num + shift] += 1
        
        result = []
        for i, count in enumerate(counts):
            result.extend([i - shift] * count)
        return result
    else:
        counts = [0] * (max_val - min_val + 1)
        for num in arr:
            counts[num - min_val] += 1
        
        result = []
        for i, count in enumerate(counts):
            result.extend([i + min_val] * count)
        return result

def hybrid_quick_sort(arr):
    if len(arr) <= 10:
        return insertion_sort(arr)
    
    # Выбор медианы из трех для опорного элемента
    first, middle, last = arr[0], arr[len(arr)//2], arr[-1]
    pivot = sorted([first, middle, last])[1]
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return hybrid_quick_sort(left) + middle + hybrid_quick_sort(right)

def numpy_sort(arr):
    return np.sort(arr).tolist()

"""
    Асимптотики
        Лучший случай: O(n) для отсортированных данных
        Средний случай: O(n log n)
        Худший случай: O(n log n)
"""