from __future__ import annotations

import pathlib
from collections import Counter

from aoc.common.decorators import timeit
from aoc.common.storage import get_data_path, get_lines

DATA_PATH = get_data_path(__file__)


@timeit
def go(path: pathlib.Path = DATA_PATH) -> int:
    lines = get_lines(path)

    counter = Counter(lines)

    count = 1
    for _ in range(3):
        v = min(counter, key=counter.get)
        del counter[v]
        count *= int(v)

    return count
