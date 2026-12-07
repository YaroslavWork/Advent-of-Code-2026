from main import how_many_squares, convert_grid_into_coordinates

samples = [
    [   '#...#',
        '.....',
        '.....',
        '.....',
        '#...#'
    ],
    [
        '.#..#',
        '.....',
        '.....',
        '.#..#',
        '.....'
    ],
    [
        '.....',
        '.....',
        '.##..',
        '.##..',
        '.....'
    ],
    [
        '#.###',
        '.##.#',
        '##.##',
        '.#.#.',
        '.##.#'
    ],
    [
        '#..#',
        '.##.',
        '.##.',
        '#..#'
    ],
    [
        '#...#',
        '.....',
        '..#.#',
        '.....',
        '#.#.#'
    ],
    [
        '#...#..',
        '.......',
        '..#...#',
        '.......',
        '#...#..',
        '.......',
        '..#...#'
    ],
    [
        '.##..',
        '.##.#',
        '.....',
        '#.##.',
        '..##.'
    ],
    [
        '#.#.#',
        '.....',
        '#.#.#',
        '.....',
        '#.#.#'
    ],
    [
        '#####',
        '#####',
        '#####',
        '#####',
        '#####'
    ]
]

def test_examples():
    # Part 1
    assert how_many_squares(convert_grid_into_coordinates(samples[0])) == 1
    assert how_many_squares(convert_grid_into_coordinates(samples[1])) == 1
    assert how_many_squares(convert_grid_into_coordinates(samples[2])) == 1
    assert how_many_squares(convert_grid_into_coordinates(samples[3])) == 1
    assert how_many_squares(convert_grid_into_coordinates(samples[4])) == 2
    assert how_many_squares(convert_grid_into_coordinates(samples[5])) == 2
    assert how_many_squares(convert_grid_into_coordinates(samples[6])) == 2
    assert how_many_squares(convert_grid_into_coordinates(samples[7])) == 2
    assert how_many_squares(convert_grid_into_coordinates(samples[8])) == 5
    assert how_many_squares(convert_grid_into_coordinates(samples[9])) == 30

def test_additional():
    assert convert_grid_into_coordinates(samples[0]) == [[0, 0], [4, 0], [0, 4], [4, 4]]
    assert convert_grid_into_coordinates(samples[1]) == [[1, 0], [4, 0], [1, 3], [4, 3]]
    assert convert_grid_into_coordinates(samples[2]) == [[1, 2], [2, 2], [1, 3], [2, 3]]


if __name__ == '__main__':
    test_examples()