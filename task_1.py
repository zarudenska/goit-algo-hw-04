import random
import timeit


def insertion_sort(arr):
    arr = arr[:]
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
        return arr[:]

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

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


def measure_time(func, arr, repeats=5):
    return timeit.timeit(lambda: func(arr), number=repeats)


def main():
    small_random = [random.randint(0, 1000) for _ in range(100)]
    medium_random = [random.randint(0, 10000) for _ in range(1000)]
    large_random = [random.randint(0, 100000) for _ in range(5000)]

    datasets = {
        "Малий випадковий набір": small_random,
        "Середній випадковий набір": medium_random,
        "Великий випадковий набір": large_random,
    }

    for name, data in datasets.items():
        print(f"\n{name}:")
        insertion_time = measure_time(insertion_sort, data)
        merge_time = measure_time(merge_sort, data)
        timsort_time = measure_time(timsort, data)

        print(f"Сортування вставками: {insertion_time:.6f} секунд")
        print(f"Сортування злиттям:   {merge_time:.6f} секунд")
        print(f"Timsort:              {timsort_time:.6f} секунд")

    print("\nВисновок:")
    print("Сортування вставками найповільніше на великих наборах даних.")
    print("Сортування злиттям працює значно швидше та стабільніше.")
    print("Timsort показує найкращі результати, тому вбудовані методи Python ефективніші у більшості випадків.")


if __name__ == "__main__":
    main()