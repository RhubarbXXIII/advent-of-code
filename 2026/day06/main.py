from collections import defaultdict
from queue import Queue

from utils.grid import Direction, Position
from utils.run import run


def parse_input(text: str) -> dict[str, set[str]]:
    lights = defaultdict(set)

    for line in text.strip().splitlines():
        origin = line.split('-')[0]
        destinations = line.split('-')[1]

        for destination in destinations.split(','):
            lights[origin].add(destination)
            lights[destination].add(origin)

    return lights


def part1(text: str) -> str:
    lights = parse_input(text)

    while len(lights) > 1:
        edge_lights = set()
        for light in lights.keys():
            if len(lights[light]) < 4:
                edge_lights.add(light)

        for light in lights:
            if light in edge_lights:
                continue

            lights[light] = lights[light].difference(edge_lights)

        for light in edge_lights:
            lights.pop(light)

    return next(iter(lights.keys()))


def part2(text: str) -> str:
    lights = parse_input(text)

    def _find_path_to_light(origin: str, destination: str) -> list[str]:
        queue = Queue()
        queue.put((origin, []))

        visited_lights = set()

        while queue.not_empty:
            current_light_path = queue.get()
            current_light = current_light_path[0]
            current_path = current_light_path[1]

            if current_light in visited_lights:
                continue

            next_path = current_path + [current_light]

            if current_light == destination:
                return next_path

            for next_light in lights[current_light]:
                if next_light in visited_lights:
                    continue

                queue.put((next_light, next_path))

            visited_lights.add(current_light)

        assert False

    light_locations = {
        "1": Position(47, 30),
        "2": Position(29, 59),
        "3": Position(56, 35),
    }

    starting_light_path_lengths = {destination: len(_find_path_to_light("1", destination)) for destination in ("2", "3")}

    for adjacent_light in lights["1"]:
        adjacent_light_path_lengths = {destination: len(_find_path_to_light(adjacent_light, destination)) for destination in ("2", "3")}

        if adjacent_light_path_lengths["2"] > starting_light_path_lengths["2"] and adjacent_light_path_lengths["3"] > starting_light_path_lengths["3"]:
            light_locations[adjacent_light] = light_locations["1"] + Direction.LEFT
        elif adjacent_light_path_lengths["2"] < starting_light_path_lengths["2"] and adjacent_light_path_lengths["3"] < starting_light_path_lengths["3"]:
            light_locations[adjacent_light] = light_locations["1"] + Direction.RIGHT
        elif adjacent_light_path_lengths["2"] < starting_light_path_lengths["2"] and adjacent_light_path_lengths["3"] > starting_light_path_lengths["3"]:
            light_locations[adjacent_light] = light_locations["1"] + Direction.UP
        elif adjacent_light_path_lengths["2"] > starting_light_path_lengths["2"] and adjacent_light_path_lengths["3"] < starting_light_path_lengths["3"]:
            light_locations[adjacent_light] = light_locations["1"] + Direction.DOWN
        else:
            assert False

    while len(light_locations) < len(lights):
        for light in lights:
            adjacent_light_locations = {
                adjacent_light: light_locations[adjacent_light] 
                for adjacent_light in lights[light] 
                if adjacent_light in light_locations
            }

            if light in light_locations:
                if len(lights[light]) < 4:
                    continue

                if len(adjacent_light_locations) != 3:
                    continue

                new_light = None

                possible_light_locations = {light_locations[light] + direction for direction in Direction}
                for possible_light in lights[light]:
                    if possible_light in light_locations:
                        possible_light_locations.remove(light_locations[possible_light])
                    else:
                        new_light = possible_light

                assert len(possible_light_locations) == 1
                light_locations[new_light] = next(iter(possible_light_locations))

            else:
                if len(adjacent_light_locations) != 2:
                    continue

                new_light = None

                existing_lights = [existing_light for existing_light in adjacent_light_locations.keys()]
                existing_light_locations = [existing_light_location for existing_light_location in adjacent_light_locations.values()]
                possible_light_locations = {
                    Position(existing_light_locations[0].row, existing_light_locations[1].column), 
                    Position(existing_light_locations[1].row, existing_light_locations[0].column),
                }

                for possible_light in lights[existing_lights[0]].intersection(lights[existing_lights[1]]):
                    if possible_light not in light_locations:
                        new_light = possible_light
                    elif light_locations[possible_light] in possible_light_locations:
                        possible_light_locations.remove(light_locations[possible_light])

                assert len(possible_light_locations) == 1
                light_locations[new_light] = next(iter(possible_light_locations))

        # Some edge cases not handled; return as soon as the goal is found.
        if "2026" in light_locations:
            return f"{str(light_locations["2026"]).replace(' ', '')[1:-1]}"

    assert False


if __name__ == "__main__":
    run(part1, part2)
