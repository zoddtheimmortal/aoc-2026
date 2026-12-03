from pathlib import Path
from collections import Counter

def part1(nums: list[int]):
    freq = Counter(nums)
    N = 3
    top_N = freq.most_common(N)

    ans = 1
    for x in top_N:
        ans*=x[0]
    return ans


def part2(nums: list[int]):
    freq = Counter(nums)
    N = 3
    top_N = (freq).most_common()[-N:]
    
    ans = 1
    for x in top_N:
        ans *= x[0]
    return ans


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"
    nums = [int(line) for line in input_path.read_text().splitlines() if line.strip()]
    print(f"Part 1: {part1(nums)}")
    print(f"Part 2: {part2(nums)}")


if __name__ == "__main__":
    main()
