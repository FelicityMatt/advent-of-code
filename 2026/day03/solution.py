PART_ONE_SAMPLE_ANSWER = 1
PART_TWO_SAMPLE_ANSWER = 196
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


def is_tree(char: str):
    return char == "#"

def is_square(lines, i, j, dist):
    if len(lines) <= i + dist:
        return False

    if len(lines[0]) <= j + dist:
        return False

    points = [
        (i, j),
        (i + dist, j),
        (i + dist, j + dist),
        (i, j + dist),
    ]

    for point in points:
        if not is_tree(lines[point[0]][point[1]]):
            return False

    return True


def part_one_code(lines: list):
    assert len(lines) == len(lines[0])

    count = 0
    for dist in range(1, len(lines)):
        for i in range(len(lines)):
            for j in range(len(lines[i])):
                if is_square(lines, i, j, dist):
                    # print("found square:", i, j, dist)
                    count +=1

    return count

def is_square_2(lines, i, j, dist):
    if not is_tree(lines[i][j]):
        return False

    if len(lines) <= i + dist:
        return False

    # if len(lines[0]) <= j + dist:
    #     return False


    count = 0
    for k in range(dist):
        points = [
            (i, j),
            (i + dist - k, j - k),
            (i + dist, j + dist - (k * 2)),
            (i + k, j + dist - k),
        ]

        is_s = True
        for point in points:
            if len(lines) <= point[0] or point[0] < 0:
                is_s = False
                break
            if len(lines[0]) <= point[1] or point[1] < 0:
                is_s = False
                break
            if not is_tree(lines[point[0]][point[1]]):
                is_s = False
        # print("(", i, j, ")", dist, k, points)
        # print_points(len(lines), points)
        if is_s:
            # print("found:" "(", i, j, ")", dist, points)
            count += 1

    return count

def part_two_code(lines: list):
    assert len(lines) == len(lines[0])
    print(len(lines))

    count = 0
    for dist in range(1, len(lines)):
        print(dist)
        for i in range(len(lines)):
            for j in range(len(lines[i])):
                count += is_square_2(lines, i, j, dist)

    return count

def print_points(size, points):
    # print(points)
    dots = [["."] * size for _ in range(size)]
    for i, j in points:
        if i < 0 or j < 0:
            return
        if i >= size or j >= size:
            return
        dots[i][j] = "?"

    for l in dots:
        print("".join(l))


if __name__ == '__main__':
    # print('--------- part one ---------')
    # compute_answer(SAMPLE_FILENAME, part_one_code, PART_ONE_SAMPLE_ANSWER)
    # print("part one answer:", compute_answer(REAL_DATA_FILENAME, part_one_code))
    print('--------- part two ---------')
    compute_answer(SAMPLE_FILENAME, part_two_code, PART_TWO_SAMPLE_ANSWER)
    print("part two answer:", compute_answer(REAL_DATA_FILENAME, part_two_code))
    print('----------------------------')

