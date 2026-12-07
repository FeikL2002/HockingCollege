from random import choice


def display_board(board):
    print("+-------+-------+-------+")
    for row in board:
        print("|       |       |       |")
        print(f"|   {row[0]}   |   {row[1]}   |   {row[2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")


def enter_move(board):
    while True:
        move = input("Choose an empty square (1–9): ").strip()
        if len(move) != 1 or move not in "123456789":
            print("Enter a number from 1 to 9.")
            continue
        row, column = divmod(int(move) - 1, 3)
        if board[row][column] in ("X", "O"):
            print("That square is taken. Choose an empty one.")
            continue
        board[row][column] = "O"
        return


def make_list_of_free_fields(board):
    free_fields = []
    for row_index, row in enumerate(board):
        for column_index, square in enumerate(row):
            if square not in ("X", "O"):
                free_fields.append((row_index, column_index))
    return free_fields


def draw_move(board):
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        row, column = choice(free_fields)
        board[row][column] = "X"


def victory_for(board, sign):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == sign:
            return True
        if board[0][i] == board[1][i] == board[2][i] == sign:
            return True
    return (
        board[0][0] == board[1][1] == board[2][2] == sign
        or board[0][2] == board[1][1] == board[2][0] == sign
    )


def main():
    board = [
        [1, 2, 3],
        [4, "X", 6],
        [7, 8, 9],
    ]
    display_board(board)
    sign = "O"
    while True:
        if sign == "O":
            enter_move(board)
        else:
            print("Computer's turn:")
            draw_move(board)
        display_board(board)

        if victory_for(board, sign):
            print("You win!" if sign == "O" else "The computer wins!")
            return
        if not make_list_of_free_fields(board):
            print("It's a tie!")
            return
        sign = "X" if sign == "O" else "O"


if __name__ == "__main__":
    main()
