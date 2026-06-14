from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

from minimax import find_best_move
from minimax import find_best_move_alpha_beta

from game_tree import generate_tree

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ai-move", methods=["POST"])
def ai_move():

    data = request.get_json()

    board = data["board"]

    mode = data.get("mode", "minimax")

    if mode == "alphabeta":

        move, nodes = find_best_move_alpha_beta(board)

    else:

        move, nodes = find_best_move(board)

    return jsonify({
        "move": move,
        "nodes": nodes
    })

@app.route("/tree", methods=["POST"])
def tree():

    data = request.get_json()

    board = data["board"]

    tree_data = generate_tree(board)

    return jsonify(tree_data)


if __name__ == "__main__":
    app.run(debug=True)