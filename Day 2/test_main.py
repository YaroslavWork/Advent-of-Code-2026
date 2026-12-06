from main import steps, make_step, rearrange_path


samples = ['roygbv', 'vbgyor', 'vvvvvv']
answers = [11, 30, 35]


def test_examples():
    # Part 1
    for i in range(len(samples)):
        assert steps(samples[i]) == answers[i]

    # Part 2
    assert rearrange_path('vrvbvg') == 'rvvvbg'
    assert steps(rearrange_path('groovyyoyo')) == 55
    assert steps(rearrange_path('roygbvroygbvroygbv')) == 103


def test_additional():
    assert make_step(start='r', end='r') == 6
    assert make_step(start='r', end='o') == 1
    assert make_step(start='g', end='v') == 2
    assert make_step(start='b', end='o') == 3
    assert make_step(start='v', end='b') == 5