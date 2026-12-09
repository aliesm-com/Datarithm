def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        print(f"  left={left} right={right} mid={mid} value={arr[mid]}")
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    arr = [1, 3, 5, 7, 9, 12, 15, 18, 21, 24, 27, 30, 33]

    print("search 12:")
    print("result:", binary_search(arr, 12))

    # Edge cases
    print("search 10 (not in the array):")
    print("result:", binary_search(arr, 10))
    print("empty array ->", binary_search([], 12))
