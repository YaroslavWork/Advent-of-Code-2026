def convert_grid_into_coordinates(grid: list[str], target: str = '#') -> list[int]:
    target_positions: list[list[int]] = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == '#':
                target_positions.append([x, y])

    return target_positions


def how_many_squares(coordinates: list[list[int]]) -> int:
    grid_length: int = max([max([coordinates[i][0] for i in range(len(coordinates))]), max([coordinates[i][1] for i in range(len(coordinates))])])
    squares_counter: int = 0

    for i in range(len(coordinates)):
        current_coords: list[int] = coordinates[i]
        closest_coord: int = current_coords[0] if current_coords[0] > current_coords[1] else current_coords[1]
        for d in range(1, grid_length-closest_coord+1):
            if [current_coords[0]+d, current_coords[1]] not in coordinates:
                continue
            if [current_coords[0], current_coords[1]+d] not in coordinates:
                continue
            if [current_coords[0]+d, current_coords[1]+d] not in coordinates:
                continue
            squares_counter += 1

    return squares_counter


if __name__ == '__main__':
    tree_positions: list[list[int]] = []

    with open('input.txt', 'r') as file:
        forest_area: list[str] = [line.rstrip('\n') for line in file]
        tree_positions = convert_grid_into_coordinates(forest_area)

    output: int = how_many_squares(tree_positions)
    print(f"Part 1: {output}")