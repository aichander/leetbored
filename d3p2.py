from itertools import permutations

def count_all_squares(grid: list[list[str]], target: str = "#") -> int:
    points = {
        (r, c)
        for r, row in enumerate(grid)
        for c, val in enumerate(row)
        if val == target
    }

    total_directed_edges = 0

    for (r1, c1), (r2, c2) in permutations(points, 2):
        dr = r2 - r1
        dc = c2 - c1

        p3 = (r1 - dc, c1 + dr)
        p4 = (r2 - dc, c2 + dr)

        if p3 in points and p4 in points:
            total_directed_edges += 1

    return total_directed_edges // 4

with open("inputs/d3_input.txt", "r", encoding="utf-8") as f:
    squares_map = [list(line.strip()) for line in f if line.strip()]

print(count_all_squares(squares_map))
