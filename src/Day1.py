import math
from pathlib import Path


def read_txt_file(file):
    with open(file) as f:
        string = f.read()
        return string

def count_nums(list):
    number_dict = {}
    for number in list:
        if number not in number_dict:
            number_dict[number] = 1
        else:
            number_dict.update({number: number_dict[number] + 1})
    return number_dict

if __name__ == '__main__':
    filename = Path("./Inputs/Day1.txt")
    number_list = read_txt_file(filename).split()
    number_list = [int(num) for num in number_list]
    num_dict = count_nums(number_list)
    print(num_dict)
    num_dict_sorted = {k: v for k, v in sorted(num_dict.items(), key=lambda item: item[1], reverse=True)}
    print(num_dict_sorted)
    print(math.prod(list(num_dict_sorted.keys())[0:3]))
    print(list(num_dict_sorted.keys())[-3:])
    print(math.prod(list(num_dict_sorted.keys())[-3:]))