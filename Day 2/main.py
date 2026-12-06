def make_step(start: str, end: str, sequence: str = 'roygbv') -> int:
    if start == end:
        return len(sequence)
    else:
        start_index: int = -1
        end_index: int = -1

        # Find start index
        for i in range(len(sequence)):
            if start == sequence[i]:
                start_index = i
                break

        # Find end index
        for i in range(len(sequence)):
            if end == sequence[i]:
                end_index = i

        if start_index < end_index:
            return end_index - start_index
        return len(sequence) - start_index + end_index


def steps(sample: str, sequence: str = 'roygbv') -> int:
    step_counter: int = 0

    for i in range(len(sample)):
        if i == 0:
            step_counter += make_step(sequence[0], sample[0], sequence)
        else:
            step_counter += make_step(sample[i-1], sample[i], sequence)

    return step_counter


if __name__ == '__main__':
    path: str = ""

    with open('input.txt', 'r') as file:
        path = file.read().rstrip('\n')

    print(f"Part 1: {steps(path)}")
