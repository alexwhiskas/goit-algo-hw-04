import random
import timeit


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


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort(arr):
    return sorted(arr)


# ~~~ Benchmark function ~~~ #
def benchmark():
    sizes = [100, 1000, 10000]  # diff arrays sizes

    algorithms = {
        "Insertion Sort": "insertion_sort(data)",
        "Merge Sort": "merge_sort(data)",
        "Timsort (Python built-in)": "timsort(data)",
    }

    setup_code = (
        "from __main__ import insertion_sort, merge_sort, timsort, random; "
        "data = [random.randint(0, 10000) for _ in range(SIZE)]"
    )

    for size in sizes:
        print(f"\n=== Розмір масиву: {size} ===")
        for name, stmt in algorithms.items():
            time = timeit.timeit(
                stmt=stmt,
                setup=setup_code.replace("SIZE", str(size)),
                number=3,  # multiple tries configured for better precision
            )

            # nice printing :D
            print(f"{name:25s}: {time:.5f} сек")


if __name__ == "__main__":
    benchmark()