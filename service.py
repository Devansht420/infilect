from typing import List
from collections import defaultdict


def largest_rectangle_in_histogram(heights: List[int]) -> int:
    stack = []
    max_area = 0
    n = len(heights)

    for i in range(n + 1):
        current_height = heights[i] if i < n else 0
        while stack and heights[stack[-1]] > current_height:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area


def largest_rectangle(matrix: List[List[int]]) -> tuple:
    if not matrix or not matrix[0]:
        return (0, 0)

    rows = len(matrix)
    cols = max(len(row) for row in matrix)

    padded = [row + [None] * (cols - len(row)) for row in matrix]

    count = defaultdict(int)
    for row in matrix:
        for val in row:
            count[val] += 1

    best_area = 0
    best_number = None

    for num in sorted(count, key=lambda x: -count[x]):
        if count[num] <= best_area:
            continue

        heights = [0] * cols

        for r in range(rows):
            for c in range(cols):
                heights[c] = heights[c] + 1 if padded[r][c] == num else 0

            area = largest_rectangle_in_histogram(heights)

            if area > best_area or (area == best_area and (best_number is None or num < best_number)):
                best_area = area
                best_number = num

    return (best_number, best_area)