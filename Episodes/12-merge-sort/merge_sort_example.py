def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    merged = merge(left, right)
    print(f"  merge {left} + {right} -> {merged}")
    return merged


if __name__ == "__main__":
    print("sort [38, 27, 43, 3, 9, 82, 10]:")
    print("result:", merge_sort([38, 27, 43, 3, 9, 82, 10]))

    # Edge cases
    print("one item ->", merge_sort([5]))
    print("empty ->", merge_sort([]))
