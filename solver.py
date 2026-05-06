import sys


def parse(filename):
    try:
        with open(filename) as f:
            lines = [l.rstrip('\n') for l in f.readlines()]
    except FileNotFoundError:
        sys.exit(f"Error: file not found: {filename}")

    lines = [l for l in lines if l.strip()]
    if len(lines) != 9:
        sys.exit(f"Error: expected 9 rows, got {len(lines)}")

    board = []
    for i, line in enumerate(lines):
        if len(line) != 9:
            sys.exit(f"Error: row {i+1} has {len(line)} characters, expected 9")
        row = []
        for ch in line:
            if ch == '_':
                row.append(0)
            elif ch.isdigit() and ch != '0':
                row.append(int(ch))
            else:
                sys.exit(f"Error: invalid character '{ch}' in row {i+1}")
        board.append(row)
    return board


def format_board(board):
    lines = []
    for r in range(9):
        parts = []
        for c in range(9):
            parts.append(str(board[r][c]) if board[r][c] else '.')
        row = ' '.join(parts[0:3]) + ' | ' + ' '.join(parts[3:6]) + ' | ' + ' '.join(parts[6:9])
        lines.append(row)
        if r in (2, 5):
            lines.append('------+-------+------')
    return '\n'.join(lines)


def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def is_valid(board, row, col, num):
    if num in board[row]:
        return False
    if num in (board[r][col] for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num:
                return False
    return True


def solve(board):
    cell = find_empty(board)
    if cell is None:
        return True
    row, col = cell
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0
    return False


def main():
    if len(sys.argv) != 2:
        sys.exit(f"Usage: python {sys.argv[0]} <puzzle_file>")

    board = parse(sys.argv[1])

    print("Puzzle:")
    print(format_board(board))
    print()

    if solve(board):
        print("Solution:")
        print(format_board(board))
    else:
        print("No solution found.")


if __name__ == '__main__':
    main()
