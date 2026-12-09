"""
Episode 01 — Analyzing Algorithms: Intro
مقدمهٔ تحلیل الگوریتم‌ها

Why does algorithm analysis matter?
Two solutions can solve the same problem — but one may grow
dramatically slower as the input size increases.
"""

from __future__ import annotations

import time
from typing import Callable


def find_max_linear(nums: list[int]) -> int:
    """Find the maximum with a single pass — O(n)."""
    if not nums:
        raise ValueError("nums must not be empty")

    best = nums[0]
    for value in nums[1:]:
        if value > best:
            best = value
    return best


def find_max_quadratic(nums: list[int]) -> int:
    """
    Find the maximum by comparing every element with every other —
    correct, but O(n²). Useful only as a contrast for analysis.
    """
    if not nums:
        raise ValueError("nums must not be empty")

    for candidate in nums:
        is_max = True
        for other in nums:
            if other > candidate:
                is_max = False
                break
        if is_max:
            return candidate

    raise RuntimeError("unreachable")


def measure(label: str, fn: Callable[[list[int]], int], data: list[int]) -> None:
    started = time.perf_counter()
    result = fn(data)
    elapsed_ms = (time.perf_counter() - started) * 1000
    print(f"{label:<28} result={result:<8} time={elapsed_ms:8.3f} ms")


def main() -> None:
    sizes = (1_000, 5_000, 10_000)

    print("Comparing two correct algorithms on growing inputs\n")
    for size in sizes:
        data = list(range(size))  # worst-ish case for the quadratic scan
        print(f"— n = {size:,}")
        measure("linear  O(n)", find_max_linear, data)
        measure("quadratic O(n²)", find_max_quadratic, data)
        print()


if __name__ == "__main__":
    main()
