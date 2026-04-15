import time
import random


# 1. Рекурсивная функция для вычисления n-го числа Фибоначчи
def fibonacci(n):
    """
    Рекурсивно вычисляет n-е число Фибоначчи.
    """
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Анализ стека вызовов для n = 5 (выводится для наглядности)
def fibonacci_with_trace(n, indent=0):
    """
    Рекурсивная функция Фибоначчи с выводом стека вызовов.
    """
    print("  " * indent + f"fibonacci({n})")
    if n <= 1:
        print("  " * (indent + 1) + f"return {n}")
        return n
    left = fibonacci_with_trace(n - 1, indent + 1)
    right = fibonacci_with_trace(n - 2, indent + 1)
    result = left + right
    print("  " * (indent + 1) + f"return {result}")
    return result


# 2. Рекурсивная функция для нахождения максимального элемента в списке (Разделяй и властвуй)
def max_element_divide_conquer(lst):
    """
    Находит максимальный элемент в списке с помощью подхода "Разделяй и властвуй".
    """
    if len(lst) == 1:
        return lst[0]
    mid = len(lst) // 2
    left_max = max_element_divide_conquer(lst[:mid])
    right_max = max_element_divide_conquer(lst[mid:])
    return max(left_max, right_max)


# 3. Быстрая сортировка (QuickSort)
def quicksort(arr):
    """
    Реализация алгоритма быстрой сортировки.
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)


# 4. Сортировка вставками (для сравнения)
def insertion_sort(arr):
    """
    Реализация сортировки вставками.
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# Функция для замера времени выполнения сортировки
def measure_sort_time(sort_func, arr):
    arr_copy = arr.copy()
    start = time.time()
    sort_func(arr_copy)
    end = time.time()
    return end - start


# --- Демонстрация работы ---

print("=== Задача 1: Числа Фибоначчи ===")
print("fibonacci(5) =", fibonacci(5))
print("\nАнализ стека вызовов для n=5:")
fibonacci_with_trace(5)

print("\n=== Задача 2: Максимальный элемент (Разделяй и властвуй) ===")
sample_list = [3, 8, 1, 5, 9, 2, 7]
print(f"Список: {sample_list}")
print("Максимальный элемент:", max_element_divide_conquer(sample_list))

print("\n=== Задача 3: Быстрая сортировка ===")
arr = [3, 6, 8, 10, 1, 2, 1]
print(f"Исходный массив: {arr}")
sorted_arr = quicksort(arr)
print(f"Отсортированный массив: {sorted_arr}")

print("\n=== Задача 4: Сравнение времени сортировок ===")
lengths = [10, 100, 1000]
for n in lengths:
    test_arr = [random.randint(0, 1000) for _ in range(n)]

    qs_time = measure_sort_time(quicksort, test_arr)

    # Для сортировки вставками используем копию, так как она сортирует по месту
    ins_time = measure_sort_time(insertion_sort, test_arr)

    print(f"Длина списка: {n}")
    print(f"Быстрая сортировка: {qs_time:.6f} сек")
    print(f"Сортировка вставками: {ins_time:.6f} сек")