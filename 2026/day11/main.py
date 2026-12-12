from utils.run import run


def parse_input(text: str):
    pass


def part1(text: str) -> str:
    instructions = [line.strip() for line in text.strip().splitlines()]

    accumulator = 2026

    for instruction in instructions:
        instruction_split = instruction.split()

        if len(instruction_split) > 5:
            if instruction_split[7] == '<':
                if accumulator >= int(instruction_split[8]):
                    continue
            elif instruction_split[7] == '>':
                if accumulator <= int(instruction_split[8]):
                    continue
            else:
                assert False

        if instruction_split[3] == '+':
            accumulator += int(instruction_split[4])
        elif instruction_split[3] == '-':
            accumulator = int(instruction_split[2]) - accumulator
        else:
            assert False

    return str(accumulator)


def part2(text: str) -> str:
    instructions = [line.strip() for line in text.strip().splitlines()]

    candidate_ranges = [(2026, 2026)]
    
    for instruction in instructions[::-1]:
        instruction_split = instruction.split()

        new_candidate_ranges = []
        for candidate_range in candidate_ranges:
            new_candidate_range = []
            for candidate in candidate_range:
                if instruction_split[3] == '+':
                    new_candidate_range.append(candidate - int(instruction_split[4]))
                elif instruction_split[3] == '-':
                    new_candidate_range.append(int(instruction_split[2]) - candidate)
                else:
                    assert False

            new_candidate_range.sort()

            if len(instruction_split) <= 5:
                new_candidate_ranges.append(tuple(new_candidate_range))
                continue

            conditional_operator = instruction_split[7]
            conditional_value = int(instruction_split[8])

            if conditional_operator == '<':
                if new_candidate_range[1] < conditional_value:
                    new_candidate_ranges.append(tuple(new_candidate_range))
                elif new_candidate_range[1] >= conditional_value and new_candidate_range[0] < conditional_value:
                    new_candidate_ranges.append((new_candidate_range[0], conditional_value - 1))

                if candidate_range[0] >= conditional_value:
                    new_candidate_ranges.append(tuple(candidate_range))
                elif candidate_range[0] < conditional_value and candidate_range[1] >= conditional_value:
                    new_candidate_ranges.append((conditional_value, candidate_range[1]))
            elif conditional_operator == '>':
                if new_candidate_range[0] > conditional_value:
                    new_candidate_ranges.append(tuple(new_candidate_range))
                elif new_candidate_range[0] <= conditional_value and new_candidate_range[1] > conditional_value:
                    new_candidate_ranges.append((conditional_value + 1, new_candidate_range[1]))

                if candidate_range[1] <= conditional_value:
                    new_candidate_ranges.append(tuple(candidate_range))
                elif candidate_range[1] > conditional_value and candidate_range[0] <= conditional_value:
                    new_candidate_ranges.append((candidate_range[0], conditional_value))
            else:
                assert False

        if len(new_candidate_ranges) <= 1:
            candidate_ranges = new_candidate_ranges
            continue

        new_candidate_ranges.sort(key=lambda range: range[0])
        candidate_ranges.clear()

        current_candidate_range = new_candidate_ranges[0]
        for i in range(1, len(new_candidate_ranges)):
            next_candidate_range = new_candidate_ranges[i]

            if next_candidate_range[0] - current_candidate_range[1] > 1:
                candidate_ranges.append(current_candidate_range)
                current_candidate_range = next_candidate_range
            else:
                current_candidate_range = (current_candidate_range[0], next_candidate_range[1])

            if i == len(new_candidate_ranges) - 1:
                candidate_ranges.append(current_candidate_range)

    return str(sum(range[1] - range[0] + 1 for range in candidate_ranges))


if __name__ == "__main__":
    run(part1, part2)
