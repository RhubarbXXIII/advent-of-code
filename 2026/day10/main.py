from dataclasses import dataclass
from queue import PriorityQueue
from typing import Self

from utils.grid import AStarPathNode, Direction, Position
from utils.run import run


def parse_input(text: str) -> list[list[list[str]]]:
    grids = [[]]

    for line in text.strip().splitlines():
        if line.strip() == "":
            grids.append([])
            continue

        grids[-1].append(list(line.strip()))

    return grids


def part1(text: str) -> str:
    grids = parse_input(text)

    instruction_product = 1

    for grid in grids:
        robots = []
        for row_index, row in enumerate(grid):
            for column_index, cell in enumerate(row):
                if cell == '@':
                    robots.append(Position(row_index, column_index))

        instruction_count = 0

        for robot in robots:
            queue = PriorityQueue()
            queue.put((0, AStarPathNode(robot, 0, 0, None)))

            visited = set()

            shelter = None
            while not queue.empty():
                if shelter:
                    break

                _, current_node = queue.get()
                if current_node.position in visited:
                    continue

                visited.add(current_node.position)

                for direction in Direction:
                    next_position = current_node.position + direction
                    if (
                        next_position.row < 0 or
                        next_position.row >= len(grid) or
                        next_position.column < 0 or
                        next_position.column >= len(grid[0])
                    ):
                        continue

                    if next_position in visited:
                        continue

                    next_node = AStarPathNode(next_position, current_node.g + 1, 0, current_node)
                    if grid[next_position.row][next_position.column] == 'S':
                        shelter = next_node
                        break

                    if grid[next_position.row][next_position.column] == '#':
                        continue

                    queue.put((next_node.g, next_node))

            instruction_count += next_node.g

        instruction_product *= instruction_count            

    return str(instruction_product)


def part2(text: str) -> str:
    grids = parse_input(text)

    instruction_product = 1

    @dataclass(frozen=True)
    class AStarMultiPathNode:
        positions: tuple[Position]
        g: int
        h: int

        previous_node: Self | None = None

        def f(self) -> int:
            return self.g + self.h

        def __lt__(self, other):
            return self.f() < other.f()

    for grid in grids:
        robots = []
        shelters = []

        for row_index, row in enumerate(grid):
            for column_index, cell in enumerate(row):
                if cell == '@':
                    robots.append(Position(row_index, column_index))
                elif cell == 'S':
                    shelters.append(Position(row_index, column_index))
        
        queue = PriorityQueue()
        queue.put((
            0, 
            AStarMultiPathNode(
                tuple(robots), 
                0, 
                sum(robot.manhattan_distance_to(shelter) for robot, shelter in zip(robots, shelters)), 
                None,
            ),
        ))

        visited = set()
        
        while not queue.empty():
            _, current_node = queue.get()
            if current_node.positions in visited:
                continue
            
            if all(robot == shelter for robot, shelter in zip(current_node.positions, shelters)):
                instruction_product *= current_node.g // len(robots)
                break

            visited.add(current_node.positions)

            for direction in Direction:
                next_positions = []
                for position in current_node.positions:
                    next_position = position + direction
                    if grid[next_position.row][next_position.column] != '#':
                        next_positions.append(next_position)
                    else:
                        next_positions.append(position)

                if tuple(next_positions) in visited:
                    continue

                next_node = AStarMultiPathNode(
                    tuple(next_positions), 
                    current_node.g + len(robots), 
                    sum(robot.manhattan_distance_to(shelter) for robot, shelter in zip(next_positions, shelters)), 
                    current_node,
                )

                queue.put((next_node.f(), next_node))         
    
    return str(instruction_product)


if __name__ == "__main__":
    run(part1, part2)
