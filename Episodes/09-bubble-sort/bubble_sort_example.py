def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        print(f"  pass {i + 1}: {arr}")
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    print("sort [5, 1, 4, 2, 8]:")
    print("result:", bubble_sort([5, 1, 4, 2, 8]))

    # Edge cases
    print("already sorted [1, 2, 3]:")
    print("result:", bubble_sort([1, 2, 3]))
    print("empty ->", bubble_sort([]))
