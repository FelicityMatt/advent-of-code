PART_ONE_SAMPLE_ANSWER = 186276
PART_TWO_SAMPLE_ANSWER = 193050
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
    # one line (almost)
    top = list(map(lambda x: int(x[0]), sorted([(num, lines.count(num)) for num in set(lines)], key=lambda x: x[1])[-3:]))
    total = 1
    for t in top:
        total *= t

    return total


    # verbose alt
    no_dupes = []
    for line in lines:
        if line not in no_dupes:
            no_dupes.append(line)

    count = []
    for num in no_dupes:
        count.append(lines.count(num))

    total = 1
    for _ in range(3):
        mx = max(count)
        i = count.index(mx)
        total *= int(no_dupes[i])
        count.remove(mx)
        no_dupes.remove(no_dupes[i])

    return total


def part_two_code(lines: list):
    # dedupe list
    no_dupes = []
    for line in lines:
        if line not in no_dupes:
            no_dupes.append(line)

    count = []
    for num in no_dupes:
        count.append(lines.count(num))

    total = 1
    for _ in range(3):
        mx = min(count)
        i = count.index(mx)
        total *= int(no_dupes[i])
        count.remove(mx)
        no_dupes.remove(no_dupes[i])

    return total


if __name__ == '__main__':
    print('--------- part one ---------')
    compute_answer(SAMPLE_FILENAME, part_one_code, PART_ONE_SAMPLE_ANSWER)
    print("part one answer:", compute_answer(REAL_DATA_FILENAME, part_one_code))
    print('--------- part two ---------')
    compute_answer(SAMPLE_FILENAME, part_two_code, PART_TWO_SAMPLE_ANSWER)
    print("part two answer:", compute_answer(REAL_DATA_FILENAME, part_two_code))
    print('----------------------------')

