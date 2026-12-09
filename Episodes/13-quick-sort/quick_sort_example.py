def partition(arr, low, high):
    pivot = arr[high]
    i = low
    for j in range(low, high):
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[high] = arr[high], arr[i]
    return i


def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        p = partition(arr, low, high)
        print(f"  pivot {arr[p]} -> {arr}")
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)
    return arr


if __name__ == "__main__":
    print("sort [10, 80, 30, 90, 40, 50, 70]:")
    print("result:", quick_sort([10, 80, 30, 90, 40, 50, 70]))

    # Edge cases
    print("all equal ->", quick_sort([2, 2, 2]))
    print("empty ->", quick_sort([]))
