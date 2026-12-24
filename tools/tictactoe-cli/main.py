def print_board(b):
    for i in range(0, 9, 3):
        print(f" {b[i]} | {b[i+1]} | {b[i+2]} ")
        if i < 6:
            print("---+---+---")

def winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for x, y, z in wins:
        if b[x] == b[y] == b[z] and b[x] in ("X", "O"):
            return b[x]
    return None

def main():
    board = [str(i + 1) for i in range(9)]
    turn = "X"
    for _ in range(9):
        print_board(board)
        mv = input(f"Player {turn} (1-9): ").strip()
        if not mv.isdigit() or not (1 <= int(mv) <= 9) or board[int(mv)-1] in ("X", "O"):
            print("Invalid move.")
            continue
        board[int(mv)-1] = turn
        w = winner(board)
        if w:
            print_board(board)
            print(f"Player {w} wins!")
            return
        turn = "O" if turn == "X" else "X"
    print_board(board)
    print("Draw!")

if __name__ == "__main__":
    main()
