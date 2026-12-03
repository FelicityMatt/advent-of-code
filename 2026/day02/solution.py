PART_ONE_SAMPLE_ANSWER = 16
PART_TWO_SAMPLE_ANSWER = 32
SAMPLE_FILENAME = "sample.txt"
REAL_DATA_FILENAME = "data.txt"

def compute_answer(filename: str, func, answer: int = None):
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f]
    
    res = func(lines)

    if answer is not None:
        print("sample answer is:", res)
        assert res == answer

    return res


def part_one_code(lines: list):
    points = "roygbv"
    dist = [
        [6, 1, 2, 3, 4, 5],
        [5, 6, 1, 2, 3, 4],
        [4, 5, 6, 1, 2, 3],
        [3, 4, 5, 6, 1, 2],
        [2, 3, 4, 5, 6, 1],
        [1, 2, 3, 4, 5, 6],
    ]

    total = 0
    cur = 0
    for dest in lines[0]:
        i = points.index(dest)
        total += dist[cur][i]
        cur = i

    return total


def part_two_code(lines: list):
    points = "roygbv"
    maxing = "rvbgyo"
    dist = [
        [6, 1, 2, 3, 4, 5],
        [5, 6, 1, 2, 3, 4],
        [4, 5, 6, 1, 2, 3],
        [3, 4, 5, 6, 1, 2],
        [2, 3, 4, 5, 6, 1],
        [1, 2, 3, 4, 5, 6],
    ]

    # transform
    maxed = []
    for char in maxing:
        for _ in range(lines[0].count(char)):
            maxed.append(char)


    total = 0
    cur = 0
    for dest in "".join(maxed):
        i = points.index(dest)
        total += dist[cur][i]
        cur = i

    return total


if __name__ == '__main__':
    print('--------- part one ---------')
    compute_answer(SAMPLE_FILENAME, part_one_code, PART_ONE_SAMPLE_ANSWER)
    print("part one answer:", compute_answer(REAL_DATA_FILENAME, part_one_code))
    print('--------- part two ---------')
    compute_answer(SAMPLE_FILENAME, part_two_code, PART_TWO_SAMPLE_ANSWER)
    print("part two answer:", compute_answer(REAL_DATA_FILENAME, part_two_code))
    print('----------------------------')

