from collections import defaultdict

from utils.run import run


def parse_input(text: str) -> list[str]:
    return text.splitlines()


def part1(text: str) -> str:
    ids = parse_input(text)
    id_counts = defaultdict(int)

    for id in ids:
        id_counts[id] += 1

    ids_sorted = sorted(set(ids), key=lambda id: id_counts[id], reverse=True)
    return str(int(ids_sorted[0]) * int(ids_sorted[1]) * int(ids_sorted[2]))


def part2(text: str) -> str:
    ids = parse_input(text)
    id_counts = defaultdict(int)

    for id in ids:
        id_counts[id] += 1

    ids_sorted = sorted(set(ids), key=lambda id: id_counts[id])
    return str(int(ids_sorted[0]) * int(ids_sorted[1]) * int(ids_sorted[2]))


if __name__ == "__main__":
    run(part1, part2)
