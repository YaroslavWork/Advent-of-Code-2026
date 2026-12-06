from main import steps, make_step


samples = ['roygbv', 'vbgyor', 'vvvvvv']
answers = [11, 30, 35]


def test_examples():
    for i in range(len(samples)):
        assert steps(samples[i]) == answers[i]


def test_additional():
    assert make_step(start='r', end='r') == 6
    assert make_step(start='r', end='o') == 1
    assert make_step(start='g', end='v') == 2
    assert make_step(start='b', end='o') == 3
    assert make_step(start='v', end='b') == 5