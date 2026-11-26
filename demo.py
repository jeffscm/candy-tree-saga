"""Find legal match-three swaps on a settled rectangular board."""

BOARD = ["ABCA", "BACB", "ABAC", "CBCA"]


def run_length(board, row, col, dr, dc):
    count = 1
    for direction in (-1, 1):
        r, c = row + direction * dr, col + direction * dc
        while 0 <= r < len(board) and 0 <= c < len(board[0]):
            if board[r][c] != board[row][col]:
                break
            count += 1
            r, c = r + direction * dr, c + direction * dc
    return count


def legal_swaps(rows):
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Supply a nonempty rectangular board.")
    board = [list(row) for row in rows]
    for r in range(len(board)):
        for c in range(len(board[0])):
            for rr, cc in ((r + 1, c), (r, c + 1)):
                if rr >= len(board) or cc >= len(board[0]) or board[r][c] == board[rr][cc]:
                    continue
                board[r][c], board[rr][cc] = board[rr][cc], board[r][c]
                matched = any(run_length(board, y, x, dy, dx) >= 3
                              for y, x in ((r, c), (rr, cc))
                              for dy, dx in ((0, 1), (1, 0)))
                board[r][c], board[rr][cc] = board[rr][cc], board[r][c]
                if matched:
                    yield (r + 1, c + 1), (rr + 1, cc + 1)


if __name__ == "__main__":
    print(*(" ".join(row) for row in BOARD), sep="\n")
    moves = list(legal_swaps(BOARD))
    print(f"\n{len(moves)} legal swaps")
    for start, end in moves:
        print(start, "↔", end)
