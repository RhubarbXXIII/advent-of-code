from collections import Counter

from utils.run import run


_WAYPOINTS = "roygbv"
_WAYPOINT_INDICES = {color: _WAYPOINTS.index(color) for color in _WAYPOINTS}

def parse_input(text: str) -> list[str]:
    return list(text.strip())


def part1(text: str) -> str:
    program = parse_input(text)

    current_waypoint = "r"
    current_distance = 0

    for waypoint in program:
        if waypoint == current_waypoint:
            current_distance += len(_WAYPOINTS)
        else:
            current_distance += (_WAYPOINT_INDICES[waypoint] - _WAYPOINT_INDICES[current_waypoint] + len(_WAYPOINTS)) % len(_WAYPOINTS)
            current_waypoint = waypoint

    return str(current_distance)


def part2(text: str) -> str:
    program = parse_input(text)
    program_counts = Counter(program)

    current_waypoint = "r"
    current_distance = 0

    for waypoint in "rvbgyo":
        waypoint_count = program_counts[waypoint]
        if waypoint_count == 0:
            continue

        if waypoint == current_waypoint:
            current_distance += len(_WAYPOINTS)
        else:
            current_distance += (_WAYPOINT_INDICES[waypoint] - _WAYPOINT_INDICES[current_waypoint] + len(_WAYPOINTS)) % len(_WAYPOINTS)
            current_waypoint = waypoint

        current_distance += len(_WAYPOINTS) * (waypoint_count - 1)

    return str(current_distance)


if __name__ == "__main__":
    run(part1, part2)
