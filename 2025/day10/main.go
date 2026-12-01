package main

import (
	"flag"

	"aoc/utils"
)

func parseInput(input string) {

}

func part1(input string) string {
	return ""
}

func part2(input string) string {
	return ""
}

func main() {
	submit := flag.Bool("submit", false, "Submit answers to Advent of Code")
	flag.Parse()

	utils.Run(part1, part2, *submit)
}
