def find_common_numbers(samples: list[int], cut_to: int) -> list[int]:
    count_samples: dict = {}
    for sample in samples:
        if sample in count_samples:
            count_samples[sample] += 1
        else:
            count_samples[sample] = 1

    sorted_by_amount: list[set[int, int]] = sorted(count_samples.items(), key=lambda item: item[1], reverse=True)

    filtered_numbers: list[int] = []
    for i in range(cut_to):
        filtered_numbers.append(int(sorted_by_amount[i][0]))

    return filtered_numbers


def multiply_list(numbers: list[int]) -> int:
    output: int = 1
    for number in numbers:
        output *= number

    return output


if __name__ == '__main__':
    numbers: list[int] = []

    with open('input.txt', 'r') as file:
        numbers = [line.rstrip('\n') for line in file]

    common_numbers = find_common_numbers(numbers, cut_to=3)
    output = multiply_list(common_numbers)

    print(output)