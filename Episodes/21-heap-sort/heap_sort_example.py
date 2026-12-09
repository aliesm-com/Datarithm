def heapify(arr, size, i):
    largest = i
    left, right = 2 * i + 1, 2 * i + 2
    if left < size and arr[left] > arr[largest]:
        largest = left
    if right < size and arr[right] > arr[largest]:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, size, largest)


def heap_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    print("  max-heap:", arr)
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        heapify(arr, end, 0)
        print(f"  move {arr[end]} to the end -> {arr}")
    return arr


if __name__ == "__main__":
    print("sort [4, 10, 3, 5, 1]:")
    print("result:", heap_sort([4, 10, 3, 5, 1]))

    # Edge cases
    print("empty ->", heap_sort([]))
