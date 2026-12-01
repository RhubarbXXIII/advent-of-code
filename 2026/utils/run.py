import argparse
import inspect
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from pathlib import Path

DEFAULT_USER_AGENT = "advent-of-code harness (python urllib)"


def run(part1: Callable[[str], str], part2: Callable[[str], str]) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--submit", action="store_true", help="Submit answers to Advent of Code")
    parser.add_argument("--example", action="store_true", help="Run on test.txt instead of input.txt")
    args = parser.parse_args()

    script_directory = Path(inspect.stack(context=0)[1].filename).resolve().parent
    repository_root = script_directory.parent.parent

    year = parse_year(script_directory)
    day = parse_day(script_directory)

    load_env_file(repository_root / ".env")

    input_directory = repository_root / "input" / year / day
    if args.example:
        input_text = read_example(input_directory)
    else:
        input_text = fetch_input(input_directory, year, day)

    print(f"Running Day {int(day)}{' (example)' if args.example else ''}:")

    for part, solve in (("1", part1), ("2", part2)):
        result = solve(input_text)
        print(f"  Part {part} Answer: {result}")

        if args.submit and not args.example and result != "":
            correct, response = submit_answer(year, day, part, result, require_env("SESSION_COOKIE"))
            print(f"    {response}", file=sys.stdout if correct else sys.stderr)


def parse_year(script_directory: Path) -> str:
    """Parse the year from the folder above the day folder, e.g. '2026'."""
    year = script_directory.parent.name
    if not year.isdigit():
        sys.exit(f"Failed to parse year from directory: {year}")

    return year


def parse_day(script_directory: Path) -> str:
    """Parse the day from the day folder, e.g. 'day01' -> '01'."""
    day_directory = script_directory.name
    day = day_directory.removeprefix("day")
    if day == day_directory or not day.isdigit():
        sys.exit(f"Failed to parse day from directory: {day_directory}")

    return day


def load_env_file(env_path: Path) -> None:
    """Load KEY=VALUE lines from a .env file. Variables already in the environment take precedence."""
    if not env_path.is_file():
        return

    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("'\""))


def require_env(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        sys.exit(f"{name} is not set (in the environment or the repository's .env file)")

    return value


def read_example(input_directory: Path) -> str:
    example_path = input_directory / "test.txt"
    if not example_path.is_file():
        sys.exit(f"Example input not found: {example_path}")

    return example_path.read_text()


def fetch_input(input_directory: Path, year: str, day: str) -> str:
    """Read the input from the input file if there is one, or fetch it from the website and cache it if not."""
    input_path = input_directory / "input.txt"

    if input_path.is_file():
        try:
            return input_path.read_text()
        except OSError as error:
            print(f"Failed to read from input file, retrieving input from website: {error}", file=sys.stderr)

    input_text = request(f"https://adventofcode.com/{year}/day/{int(day)}/input", require_env("SESSION_COOKIE"))

    try:
        input_directory.mkdir(parents=True, exist_ok=True)
        input_path.write_text(input_text)
    except OSError as error:
        print(f"Failed to write to input file: {error}", file=sys.stderr)

    return input_text


def submit_answer(year: str, day: str, part: str, answer: str, session_cookie: str) -> tuple[bool, str]:
    """Submit an answer to the website. Returns whether it was correct and a message to show."""
    form = urllib.parse.urlencode({"level": part, "answer": answer}).encode()
    result = request(f"https://adventofcode.com/{year}/day/{int(day)}/answer", session_cookie, form).lower()

    if "that's the right answer" in result:
        return True, "Submitted correct answer!"
    elif "too low" in result:
        return False, "Submitted answer was too low."
    elif "too high" in result:
        return False, "Submitted answer was too high."
    elif "not the right answer" in result:
        return False, "Submitted answer was incorrect."
    elif "too recently" in result:
        return False, "Submitted answer too recently."
    elif "already got" in result or "solving the right level" in result:
        return True, "Already submitted correct answer."
    else:
        return False, f"Unrecognized response message: {result}"


def request(url: str, session_cookie: str, form: bytes | None = None) -> str:
    """Send a GET (or a form POST if form is given) to Advent of Code and return the response body."""
    headers = {
        "Cookie": f"session={session_cookie}",
        "User-Agent": os.environ.get("AOC_USER_AGENT") or DEFAULT_USER_AGENT,
    }
    if form is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"

    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=form, headers=headers)) as response:
            return response.read().decode()
    except urllib.error.HTTPError as error:
        sys.exit(f"Unexpected status {error.code} from {url}: {error.read().decode(errors='replace').strip()}")
    except urllib.error.URLError as error:
        sys.exit(f"Failed to send request to {url}: {error.reason}")
