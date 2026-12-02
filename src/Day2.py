from pathlib import Path


waypoint_pattern = "roygbv"

def read_txt_file(file):
    with open(file) as f:
        string = f.read()
        return string


def get_distance_travelled(robot_program):
    distance_travelled = 0
    last_pos = 0
    # print(robot_program)
    for point in robot_program:
        new_pos = waypoint_pattern.find(point)
        if last_pos >= new_pos:
            distance_travelled += len(waypoint_pattern) + new_pos - last_pos
        else:
            distance_travelled += new_pos - last_pos
        last_pos = new_pos
    return distance_travelled


def get_distance_travelled_step(last_point, robot_program):
    distance_travelled = 0
    last_pos = waypoint_pattern.find(last_point)
    for point in robot_program:
        new_pos = waypoint_pattern.find(point)
        if last_pos >= new_pos:
            distance_travelled += len(waypoint_pattern) + new_pos - last_pos
        else:
            distance_travelled += new_pos - last_pos
        last_pos = new_pos
    return distance_travelled


if __name__ == '__main__':
    filename = Path("../Inputs/Day2.txt")
    robot_program = read_txt_file(filename)

    # Part 1 ---- Answer: 3544
    print(f"{get_distance_travelled(robot_program)}")

    # Part 2
    distance_travelled = 0
    new_program = ""
    instruction_count = {i: robot_program.count(i) for i in robot_program}
    for _ in robot_program:
        if new_program == "":
            last_point = 'r'
        else:
            last_point = new_program[-1]
        distances_to_next_step = [get_distance_travelled_step(last_point, instruction) for instruction in instruction_count.keys()]
        best_distance = max(distances_to_next_step)
        best_distance_index = distances_to_next_step.index(best_distance)
        best_instruction = list(instruction_count.keys())[best_distance_index]

        new_program += best_instruction
        distance_travelled += best_distance
        if instruction_count[best_instruction] - 1 == 0:
            instruction_count.pop(best_instruction)
        else:
            instruction_count.update({best_instruction:instruction_count[best_instruction] - 1})

    # Part 2 ---- Answer: 5683
    print(f"distance travelled: {distance_travelled}")