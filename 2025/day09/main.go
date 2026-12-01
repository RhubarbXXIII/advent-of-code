package main

import (
	"flag"
	"strconv"
	"strings"

	"aoc/utils"
)

func parseInput(input string) []utils.Position {
	lines := strings.Fields(strings.TrimSpace(input))

	redTiles := make([]utils.Position, len(lines))
	for i, line := range lines {
		lineSplit := strings.Split(line, ",")

		row, _ := strconv.Atoi(lineSplit[1])
		column, _ := strconv.Atoi(lineSplit[0])

		redTiles[i] = utils.NewPosition(row, column)
	}

	return redTiles
}

func area(first, second utils.Position) int {
	return (utils.Abs(first.Row()-second.Row()) + 1) * (utils.Abs(first.Column()-second.Column()) + 1)
}

func part1(input string) string {
	redTiles := parseInput(input)

	maximumArea := 0
	for i, first := range redTiles {
		for _, second := range redTiles[i:] {
			maximumArea = utils.Max(maximumArea, area(first, second))
		}
	}

	return strconv.Itoa(maximumArea)
}

func part2(input string) string {
	input = `7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3`
	redTiles := parseInput(input)

	maximumArea := 0
	for i, first := range redTiles {
		for _, second := range redTiles[i:] {
			maximumArea = utils.Max(maximumArea, area(first, second))
		}
	}

	return strconv.Itoa(maximumArea)
}

func main() {
	submit := flag.Bool("submit", false, "Submit answers to Advent of Code")
	flag.Parse()

	utils.Run(part1, part2, *submit)
}
