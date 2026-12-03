from utils.run import run


def parse_input(text: str) -> list[list[str]]:
    return [list(row.strip()) for row in text.strip().splitlines()]


def part1(text: str) -> str:
    grid = parse_input(text)

    square_count = 0

    for row_index, row in enumerate(grid):
        for column_index, cell in enumerate(row):
            if cell != '#':
                continue

            for size in range(1, min(len(grid) - row_index, len(row) - column_index)):
                if (
                    grid[row_index + size][column_index] != '#' or
                    grid[row_index + size][column_index + size] != '#' or
                    grid[row_index][column_index + size] != '#' 
                ):
                    continue

                square_count += 1

    return str(square_count)


def part2(text: str) -> str:
    grid = parse_input(text)

    square_count = 0

    for row_index, row in enumerate(grid):
        for column_index, cell in enumerate(row):
            if cell != '#':
                continue

            for size in range(1, min(len(grid) - row_index, len(row) - column_index)):
                if (
                    grid[row_index + size][column_index] != '#' or
                    grid[row_index + size][column_index + size] != '#' or
                    grid[row_index][column_index + size] != '#' 
                ):
                    continue

                square_count += 1

            for next_column_index in range(column_index + 1, len(row)):
                for next_row_index in range(row_index + 1, len(grid)):
                    if grid[next_row_index][next_column_index] != '#':
                        continue

                    row_distance = next_row_index - row_index
                    column_distance = next_column_index - column_index

                    next_next_row_index = next_row_index + column_distance
                    next_next_column_index = next_column_index - row_distance

                    if (
                        next_next_row_index >= len(grid) or
                        next_next_column_index >= len(row) or
                        grid[next_next_row_index][next_next_column_index] != '#'
                    ):
                        continue

                    next_next_next_row_index = next_next_row_index - row_distance
                    next_next_next_column_index = next_next_column_index - column_distance

                    if (
                        next_next_next_row_index < 0 or
                        next_next_next_column_index < 0 or
                        grid[next_next_next_row_index][next_next_next_column_index] != '#'
                    ):
                        continue

                    square_count += 1

    return str(square_count)


if __name__ == "__main__":
    run(part1, part2)
