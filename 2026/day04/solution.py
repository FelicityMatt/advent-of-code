PART_ONE_SAMPLE_ANSWER = 31
PART_TWO_SAMPLE_ANSWER = 16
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

def permutations(l):
    total = []
    if len(l) == 1:
        return l
    for i in range(len(l)):
        first = l[i]
        rest =  permutations(l[:i] + l[i+1:])
        for r in rest:
            total.append(first + r)
    return total


def find_smallest_pattern(code: str) -> int:
    # check for each length
    for k in range(1, len(code)):
        all_match = True
        chunk = code[:k]
        # check along
        for i in range(k, len(code), k):
            print(i, chunk, code[i:i+k])
            end = i + k if i+k < len(code) else len(code)
            com = code[i:end]

            for j in range(len(com)):
                if chunk[j] == com[j]:
                    continue

                if com[j] == "?":
                    continue

                if chunk[j] == "?":
                    chunk = chunk[:j] + com[j] + chunk[j+1:]
                    print("updated chunk:", chunk)
                    continue

                all_match = False
                break

        if all_match:
            return k
    return len(code)

def part_one_code(lines: list):
    options = "roygbv"
    total = 0

    # each barcode
    for code in lines:
        print(">", code, "<")
        # each possible length
        if "?" not in code:
            total += find_smallest_pattern(code)
            continue

        # find all possible combinations otherwise
        # early exits:
        marks = code.count("?")
        if marks == len(code) or marks == len(code)-1:
            total += 1
            continue

        total += find_smallest_pattern(code)

    return total

def part_two_code(lines: list):
    return part_one_code(["".join(lines)])


if __name__ == '__main__':
    print('--------- part one ---------')
    print("fist sample answer:", part_one_code(["rgbrgbrgbr"]))
    compute_answer(SAMPLE_FILENAME, part_one_code, PART_ONE_SAMPLE_ANSWER)
    print("part one answer:", compute_answer(REAL_DATA_FILENAME, part_one_code))
    print('--------- part two ---------')
    compute_answer(SAMPLE_FILENAME, part_two_code, PART_TWO_SAMPLE_ANSWER)
    print("part two answer:", compute_answer(REAL_DATA_FILENAME, part_two_code))
    print('----------------------------')

