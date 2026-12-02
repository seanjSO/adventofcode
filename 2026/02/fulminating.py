#!/usr/bin/env uv run -s
# -*- coding: utf-8 -*-
# vim: set ai et ts=4 sts=4 sw=4 syntax=python:

import argparse
import io
import itertools
import sys
from collections import deque
from typing import Iterator, Iterable

_waypoints = "roygbv"
_waypoints_weighted = {
    waypoint: (weight or 6)
    for weight, waypoint in enumerate(_waypoints)
}


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fulminating",
    )
    parser.add_argument("input")

    return parser


def get_waypoints() -> Iterator[str]:
    return itertools.cycle(list(_waypoints))


def get_input_locations(program: Iterable[str]) -> Iterator[int]:
    instructions = deque(program)
    waypoints = get_waypoints()
    for idx, waypoint in enumerate(waypoints):
        if idx == 0:
            continue

        if len(instructions) == 0:
            break

        if waypoint == instructions[0]:
            instructions.popleft()
            yield idx
        else:
            continue


def main():
    args = parser().parse_args(sys.argv[1:])
    input_programs = []
    with io.open(args.input, "r") as infile:
        for line in infile.readlines():
            line = line.strip()
            if line == "":
                break

            input_programs.append(line)

    if len(input_programs) == 0:
        raise RuntimeError("Could not read robot programs")

    for program in input_programs:
        locations = get_input_locations(program)
        print("part 1", program, list(locations)[-1])

        sorted_program = ''.join(sorted(
            program,
            key=lambda inst: _waypoints_weighted[inst],
            reverse=True,
        ))
        locations = get_input_locations(sorted_program)
        print(f"part 2 {program} -> {sorted_program}", list(locations)[-1])


main()
