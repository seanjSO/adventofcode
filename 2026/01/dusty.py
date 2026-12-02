#!/usr/bin/env uv run -s
# -*- coding: utf-8 -*-
# vim: set ai et ts=4 sts=4 sw=4 syntax=python:

import argparse
import io
import itertools
import operator
import sys
from typing import List


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dusty",
    )
    parser.add_argument("input")

    return parser


def occurrence_ordering(inputs: List[int]) -> List[int]:
    counts = {}
    for num in inputs:
        counts.setdefault(num, 0)
        counts[num] += 1

    return sorted(
        counts.keys(),
        key=lambda k: counts[k],
        reverse=True,
    )


def topk(inputs: List[int], k: int) -> List[int]:
    return occurrence_ordering(inputs)[:k]


def bottomk(inputs: List[int], k: int) -> List[int]:
    ordered = occurrence_ordering(inputs)
    olen = len(ordered)
    return ordered[olen-k:olen]


listmul = lambda l: list(itertools.accumulate(l, operator.mul))[-1]


def main():
    args = parser().parse_args(sys.argv[1:])
    inputs = []
    with io.open(args.input, "r") as infile:
        for line in infile.readlines():
            inputs.append(int(line.strip()))

    top3_common = topk(inputs, 3)
    first_answer = listmul(top3_common)
    print(f"{top3_common=}, {first_answer=}")

    bottom3_common = bottomk(inputs, 3)
    second_answer = listmul(bottom3_common)
    print(f"{bottom3_common=}, {second_answer=}")


main()
