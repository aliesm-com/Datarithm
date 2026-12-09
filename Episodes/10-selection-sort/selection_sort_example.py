def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
        print(f"  step {i + 1}: min={arr[i]} -> {arr}")
    return arr


if __name__ == "__main__":
    print("sort [64, 25, 12, 22, 11]:")
    print("result:", selection_sort([64, 25, 12, 22, 11]))

    # Edge cases
    print("one item ->", selection_sort([7]))
    print("empty ->", selection_sort([]))
