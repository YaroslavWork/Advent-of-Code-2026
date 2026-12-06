from main import find_common_numbers, multiply_list

samples = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

def test_example():
    # Part 1
    assert sorted(find_common_numbers(samples, cut_to=3, most_common=True)) == sorted([76, 57, 43])
    assert multiply_list([76, 57, 43]) == 186_276

    # Part 2
    assert sorted(find_common_numbers(samples, cut_to=3, most_common=False)) == sorted([45, 78, 55])
    assert multiply_list([45, 78, 55]) == 193_050