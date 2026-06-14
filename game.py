class TicTacToe:
    def __init__(self):
        self.board = [""] * 9

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ""]

    def make_move(self, position, player):
        if self.board[position] == "":
            self.board[position] = player
            return True
        return False

    def winner(self):
        wins = [
            [0,1,2],
            [3,4,5],
            [6,7,8],
            [0,3,6],
            [1,4,7],
            [2,5,8],
            [0,4,8],
            [2,4,6]
        ]

        for combo in wins:
            a,b,c = combo

            if (
                self.board[a] != "" and
                self.board[a] == self.board[b] ==
                self.board[c]
            ):
                return self.board[a]

        return None

    def is_draw(self):
        return "" not in self.board and self.winner() is None