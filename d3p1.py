## similar to: https://leetcode.com/problems/detect-squares/description/

from itertools import combinations

def count_squares_from_grid(grid: list[list[str]], target: str = "#") -> int:
    # grid traverse
    points = {
        (r, c)
        for r, row in enumerate(grid)
        for c, val in enumerate(row)
        if val == target
    }

    total_squares = 0

    # check diagonals
    for (r1, c1), (r2, c2) in combinations(points, 2):
        # check non 0 sqaure
        if abs(r1 - r2) == abs(c1 - c2) and r1 != r2:
            # 2 corners exist in the set 
            if (r1, c2) in points and (r2, c1) in points:
                total_squares += 1

    # div by 2 for 2 diagonals per square
    return total_squares // 2

with open("inputs/d3_input.txt", "r", encoding="utf-8") as f:
    squares_map = [list(line.strip()) for line in f if line.strip()]

print(count_squares_from_grid(squares_map))
