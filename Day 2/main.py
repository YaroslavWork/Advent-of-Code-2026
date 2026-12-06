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


def rearrange_path(sample: str, sequence: str = 'roygbv') -> str:
    old_path: list[str] = list(sample)
    new_path: str = ""

    while len(old_path) > 0:
        now_letter = ''
        if len(new_path) == 0:
            now_letter = sequence[0]
        else:
            now_letter = new_path[-1]

        best_index = 0
        best_step = make_step(now_letter, old_path[0], sequence)
        for i in range(1, len(old_path)):
            current_step = make_step(now_letter, old_path[i], sequence)
            if current_step > best_step:
                best_index = i
                best_step = current_step

        new_path += old_path[best_index]
        del old_path[best_index]

    return new_path


if __name__ == '__main__':
    path: str = ""

    with open('input.txt', 'r') as file:
        path = file.read().rstrip('\n')

    output = steps(path)
    print(f"Part 1: {output}")

    output2 = steps(rearrange_path(path))
    print(f"Part 2: {output2}")