from numpy import array
from scipy.sparse import csr_array, linalg

from utils.grid import Position
from utils.run import run


def parse_input(text: str) -> set[str]:
    return {line.strip() for line in text.strip().splitlines()}


def part1(text: str) -> str:
    instructions = {line.strip().split()[0]: line.strip() for line in text.strip().splitlines()}

    locations = {}

    def _find(location: str) -> Position:
        if location in locations:
            return locations[location]

        instruction = instructions[location]
        position = None

        if "at" in instruction:
            position = instruction.split()[-1]
            position = Position(int(position.split(',')[0]), int(position.split(',')[1]))
        elif "from" in instruction:
            reference = _find(instruction.split()[-1])
            offset_instruction = instruction.split()[-3]

            offsets = []
            for offset in offset_instruction.split(','):
                if offset[0] == '+':
                    offsets.append(int(offset[1:]))
                elif offset[0] == '-':
                    offsets.append(int(offset))
                else:
                    assert False

            position = Position(reference.row + offsets[0], reference.column + offsets[1])
        elif "between" in instruction:
            first = _find(instruction.split()[-3])
            second = _find(instruction.split()[-1])
            position = Position((first.row + second.row) // 2, (first.column + second.column) // 2)
        else:
            assert False

        locations[location] = position
        return position

    return f"{_find("SHOVEL")}".replace(' ', '')[1:-1]


def part2(text: str) -> str:
    instructions = parse_input(text)

    location_indices = {}

    variable_data = []
    variable_row_indices = []
    variable_column_indices = []
    constant_data = []

    def _location_index(location: str) -> int:
        if location in location_indices:
            return location_indices[location]

        location_indices[location] = len(location_indices)
        return location_indices[location]

    for instruction_index, instruction in enumerate(instructions):
        if "at" in instruction:
            position = instruction.split()[-1]

            location_index = _location_index(instruction.split()[0])

            variable_row_indices.append(2 * instruction_index)
            variable_column_indices.append(2 * location_index)
            variable_data.append(1)
            constant_data.append(int(position.split(',')[0]))

            variable_row_indices.append(2 * instruction_index + 1)
            variable_column_indices.append(2 * location_index + 1)
            variable_data.append(1)
            constant_data.append(int(position.split(',')[1]))
        elif "from" in instruction:
            first_location_index = _location_index(instruction.split()[-1])
            second_location_index = _location_index(instruction.split()[0])

            offset_instruction = instruction.split()[-3]
            offsets = []
            for offset in offset_instruction.split(','):
                if offset[0] == '+':
                    offsets.append(int(offset[1:]))
                elif offset[0] == '-':
                    offsets.append(int(offset))
                else:
                    assert False

            variable_row_indices.append(2 * instruction_index)
            variable_column_indices.append(2 * first_location_index)
            variable_data.append(-1)
            variable_row_indices.append(2 * instruction_index)
            variable_column_indices.append(2 * second_location_index)
            variable_data.append(1)
            constant_data.append(offsets[0])

            variable_row_indices.append(2 * instruction_index + 1)
            variable_column_indices.append(2 * first_location_index + 1)
            variable_data.append(-1)
            variable_row_indices.append(2 * instruction_index + 1)
            variable_column_indices.append(2 * second_location_index + 1)
            variable_data.append(1)
            constant_data.append(offsets[1])
        elif "between" in instruction:
            middle_location_index = _location_index(instruction.split()[0])
            first_location_index = _location_index(instruction.split()[-3])
            second_location_index = _location_index(instruction.split()[-1])

            variable_row_indices.append(2 * instruction_index)
            variable_column_indices.append(2 * first_location_index)
            variable_data.append(1)
            variable_row_indices.append(2 * instruction_index)
            variable_column_indices.append(2 * second_location_index)
            variable_data.append(1)
            variable_row_indices.append(2 * instruction_index)
            variable_column_indices.append(2 * middle_location_index)
            variable_data.append(-2)
            constant_data.append(0)

            variable_row_indices.append(2 * instruction_index + 1)
            variable_column_indices.append(2 * first_location_index + 1)
            variable_data.append(1)
            variable_row_indices.append(2 * instruction_index + 1)
            variable_column_indices.append(2 * second_location_index + 1)
            variable_data.append(1)
            variable_row_indices.append(2 * instruction_index + 1)
            variable_column_indices.append(2 * middle_location_index + 1)
            variable_data.append(-2)
            constant_data.append(0)
        else:
            assert False

    variable_matrix = csr_array(
        (array(variable_data), (array(variable_row_indices), array(variable_column_indices)))
    )
    constant_matrix = array(constant_data)

    solution_matrix = linalg.lsqr(variable_matrix, constant_matrix, atol=1e-10, btol=1e-10)
    return f"{round(solution_matrix[0][2 * location_indices["X"]])},{round(solution_matrix[0][2 * location_indices["X"] + 1])}"


if __name__ == "__main__":
    run(part1, part2)
