node_counter = 0


def check_winner(board):

    wins = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combo in wins:

        a, b, c = combo

        if board[a] != "" and board[a] == board[b] == board[c]:
            return board[a]

    return None


def minimax(board, depth, is_max, max_depth):

    global node_counter
    node_counter += 1

    winner = check_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if "" not in board:
        return 0

    if depth >= max_depth:
        return 0

    if is_max:

        best = -1000

        for i in range(9):

            if board[i] == "":

                board[i] = "O"

                score = minimax(
                    board,
                    depth + 1,
                    False,
                    max_depth
                )

                board[i] = ""

                best = max(best, score)

        return best

    else:

        best = 1000

        for i in range(9):

            if board[i] == "":

                board[i] = "X"

                score = minimax(
                    board,
                    depth + 1,
                    True,
                    max_depth
                )

                board[i] = ""

                best = min(best, score)

        return best


def find_best_move(board, max_depth=3):

    global node_counter
    node_counter = 0

    best_score = -1000
    best_move = -1

    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            score = minimax(
                board,
                0,
                False,
                max_depth
            )

            board[i] = ""

            if score > best_score:

                best_score = score
                best_move = i

    return best_move, node_counter


def alpha_beta(
    board,
    depth,
    alpha,
    beta,
    is_max,
    max_depth
):

    global node_counter
    node_counter += 1

    winner = check_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if "" not in board:
        return 0

    if depth >= max_depth:
        return 0

    if is_max:

        value = -1000

        for i in range(9):

            if board[i] == "":

                board[i] = "O"

                score = alpha_beta(
                    board,
                    depth + 1,
                    alpha,
                    beta,
                    False,
                    max_depth
                )

                board[i] = ""

                value = max(value, score)

                alpha = max(alpha, value)

                if alpha >= beta:
                    break

        return value

    else:

        value = 1000

        for i in range(9):

            if board[i] == "":

                board[i] = "X"

                score = alpha_beta(
                    board,
                    depth + 1,
                    alpha,
                    beta,
                    True,
                    max_depth
                )

                board[i] = ""

                value = min(value, score)

                beta = min(beta, value)

                if beta <= alpha:
                    break

        return value


def find_best_move_alpha_beta(
    board,
    max_depth=3
):

    global node_counter
    node_counter = 0

    best_score = -1000
    best_move = -1

    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            score = alpha_beta(
                board,
                0,
                -1000,
                1000,
                False,
                max_depth
            )

            board[i] = ""

            if score > best_score:

                best_score = score
                best_move = i

    return best_move, node_counter