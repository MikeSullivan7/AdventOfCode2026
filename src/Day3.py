from pathlib import Path

import numpy as np


def part_1():
    num_tree_squares = 0
    for tree_y, tree_positions in tree_dict.items():
        for tree_corner_test_x in tree_positions:
            for tree_x in tree_positions:
                tree_x_dist = abs(tree_corner_test_x - tree_x)
                if tree_x <= tree_corner_test_x:
                    pass
                else:
                    if (tree_corner_test_x, tree_y + tree_x_dist) in tree_coords and (tree_corner_test_x + tree_x_dist, tree_y + tree_x_dist) in tree_coords:
                        num_tree_squares += 1
                        print(f"{(tree_corner_test_x, tree_y), (tree_x, tree_y), (tree_corner_test_x, tree_y + tree_x_dist)}, {(tree_corner_test_x + tree_x_dist, tree_y + tree_x_dist)}")
    print(f"{num_tree_squares=}")


def part_2():
    num_tree_squares = 0
    found_squares = []
    for corner_tree in tree_coords:
        for tree_number in range(len(tree_coords)):
            x_dist, y_dist = tuple(map(lambda i, j: i - j, tree_coords[tree_number], corner_tree))
            corner_2 = (tree_coords[tree_number][0], tree_coords[tree_number][1])
            if (x_dist <= 0 and y_dist <= 0):
                continue
            else:
                coord_3 = (corner_tree[0] - y_dist, corner_tree[1] + x_dist)
                coord_4 = (corner_tree[0] - y_dist + x_dist, corner_tree[1] + x_dist + y_dist)
                if coord_3 in tree_coords and coord_4 in tree_coords:
                    square_coords = sorted([corner_tree, corner_2, coord_3, coord_4], key=lambda k: [k[1], k[0]])
                    if square_coords not in found_squares:
                        found_squares.append(sorted(square_coords, key=lambda k: [k[1], k[0]]))
                        num_tree_squares += 1
    print(f"{num_tree_squares=}")


def read_txt_file(file):
    with open(file) as f:
        string = f.read()
        return string

if __name__ == '__main__':
    filename = Path("../Inputs/Day3.txt")
    forest_map = read_txt_file(filename).split()
    map_array = np.array(forest_map)
    tree_coords = []
    tree_dict = {}

    for row_ind, row in enumerate(forest_map):
        positions = [i for i in range(len(row)) if row.startswith('#', i)]
        tree_dict[row_ind] = positions
        for pos in positions:
            tree_coords.append((pos, row_ind))

    # Part 1
    # Scan across rows and assume tree is top-left corner and search for potential squares
    part_1()

    # Part 2
    part_2()



