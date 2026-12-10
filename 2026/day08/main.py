import math

from utils.run import run


def parse_input(text: str):
    text_lines = text.strip().splitlines()

    seed = text_lines[0][6:]
    password_start = int(text_lines[1][16:])
    password_length = int(text_lines[2][17:])

    return seed, password_start, password_length


def part1(text: str) -> str:
    seed, password_start, password_length = parse_input(text)

    current_password = seed

    iteration_count = 0
    while len(current_password) < password_start + password_length:
        current_password += current_password[iteration_count:2 * iteration_count + 1][::-1]
        
        iteration_count += 1

    return current_password[password_start - 1:password_start - 1 + password_length]


def part2(text: str) -> str:
    seed, password_start, password_length = parse_input(text)
    password_start += 100000000000000

    extended_seed = seed

    iteration_count = 0
    while len(extended_seed) < 3 * math.ceil((-1 + math.sqrt(1 + 8 * (password_start + password_length))) / 2):
        extended_seed += extended_seed[iteration_count:2 * iteration_count + 1][::-1]

        iteration_count += 1

    seed_index = 0
    password_index = len(seed)

    while password_index + seed_index + 1 <= password_start - 1:
        seed_index += 1
        password_index += seed_index

    seed_segment_index = seed_index
    while password_index < password_start - 1:
        password_index += 1
        seed_segment_index -= 1

    password = ""
    for _ in range(password_length):
        password += extended_seed[seed_index + seed_segment_index]

        seed_segment_index -= 1
        if seed_segment_index < 0:
            seed_index += 1
            seed_segment_index = seed_index

    return password


if __name__ == "__main__":
    run(part1, part2)
