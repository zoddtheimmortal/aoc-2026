from collections import Counter
from pathlib import Path


def part1(data: str) -> int:
    path = "roygbv"
    n = len(path)
    ans = 0
    i = 0
    for c in data:
        target = path.index(c)
        ans += (target - i) % n or n
        i = target
    return ans


def part2(data: str) -> int:
    freq = Counter(data)
    reordered = "".join(c * freq[c] for c in "rvbgyo")
    return part1(reordered)


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"
    data = input_path.read_text().strip()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
