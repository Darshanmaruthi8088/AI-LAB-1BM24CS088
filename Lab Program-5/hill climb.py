import random

def heuristic(board):
    h = 0
    for i in range(8):
        for j in range(i+1, 8):
            if board[i] == board[j] or abs(board[i]-board[j]) == abs(i-j):
                h += 1
    return h

while True:
    board = [random.randint(0, 7) for i in range(8)]

    while heuristic(board) != 0:
        best = board[:]
        best_h = heuristic(board)

        for i in range(8):
            for j in range(8):
                temp = board[:]
                temp[i] = j
                h = heuristic(temp)

                if h < best_h:
                    best = temp[:]
                    best_h = h

        if best == board:
            break

        board = best

    if heuristic(board) == 0:
        break

print("Solution found!")
print("Heuristic:", heuristic(board))

for i in range(8):
    for j in range(8):
        print("Q" if board[j] == i else ".", end=" ")
    print()