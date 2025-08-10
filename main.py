from argparse import ArgumentParser
from copy import deepcopy
import random


def clear_box(box_no, board):
    y_offset = ((box_no - 1) // 3) * 3
    x_offset = ((box_no + 2) % 3) * 3

    for y in range(3):
        for x in range(3):
            board[y + y_offset][x + x_offset] = ''

    return board


def set_box(box_no, board):
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    y_offset = ((box_no - 1) // 3) * 3
    x_offset = ((box_no + 2) % 3) * 3

    for y in range(3):
        for x in range(3):
            active_numbers = numbers.copy()

            for item in board[y + y_offset]:
                if str(item).isnumeric() and item in active_numbers:
                    active_numbers.remove(item)
            for i in range(9):
                item = board[i][x + x_offset]
                if str(item).isnumeric() and item in active_numbers:
                    active_numbers.remove(item)

            selected_num = random.choice(active_numbers)
            board[y + y_offset][x + x_offset] = selected_num
            numbers.remove(selected_num)

    return board


def generate_solution(board):
    box_no = 0

    while box_no < 9:
        try:
            board = set_box(box_no+1, board)
            box_no += 1
        except IndexError:
            board = clear_box(box_no + 1, board)
            board = clear_box(box_no, board)
            box_no -= 1

    return board


def get_unique_principals(board):
    unique_squares = []
    for y in range(9):
        for x in range(9):
            for number in range(1, 9, 1):
                skip = False
                if number != board[y][x]:
                    second_x = board[y].index(number)
                    for i in range(len(board)-y):
                        if board[i][x] == number:
                            second_y = i
                else:
                    skip = True

                if board[y][x] == board[second_y][second_x] and not skip:
                    unique_squares.append([(x, y), (x, second_y), (second_x, y), (second_x, second_y)])

    return unique_squares


def remove_coord(coord, unique_principals):
    for principal in unique_principals:
        if coord in principal:
            principal.remove(coord)


def create_gaps(difficulty, board):
    difficulty_dict = {'easy': 2, 'medium': 3, 'hard': 4}
    no_gaps = (1/10) * difficulty_dict.get(difficulty.lower()) * 81
    no_gaps = int(no_gaps)
    print(no_gaps)
    unique_principals = get_unique_principals(board)
    gaps = 0

    while gaps < no_gaps:
        x_coord = random.randint(0, 8)
        y_coord = random.randint(0, 8)

        can_remove = True
        for principal in unique_principals:
            if (x_coord, y_coord) in principal and len(principal) == 1:
                can_remove = False

        if board[y_coord][x_coord] != '' and can_remove:
            remove_coord((x_coord, y_coord), unique_principals)
            board[y_coord][x_coord] = ''
            gaps += 1

    return board


def main():
    parser = ArgumentParser()
    parser.add_argument('--difficulty', type=str, help='Difficulty of generated sudoku', default='hard')
    args = parser.parse_args()

    board = [['' for i in range(9)] for i in range(9)]
    board = generate_solution(board)
    solution = deepcopy(board)
    board = create_gaps(args.difficulty, board)

    print("Sudoku puzzle:")
    for y in range(9):
        print(board[y])
    print()
    print("Solution:")
    for y in range(9):
        print(solution[y])
    print()
    input("Press enter to exit.")
    exit()


if __name__ == "__main__":
    main()
