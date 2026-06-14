def generate_tree(board, depth=2):

    tree = []

    empty_cells = []

    for i in range(9):

        if board[i] == "":
            empty_cells.append(i)

    for move in empty_cells:

        children = []

        temp_board = board.copy()
        temp_board[move] = "O"

        if depth > 1:

            for j in range(9):

                if temp_board[j] == "":
                    children.append(j)

        tree.append({
            "move": move,
            "children": children
        })

    return tree