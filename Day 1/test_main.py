from main import find_common_numbers, multiply_list

samples = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

def test_example():
    assert sorted(find_common_numbers(samples, cut_to=3)) == sorted([76, 57, 43])
    assert multiply_list([76, 57, 43]) == 186276