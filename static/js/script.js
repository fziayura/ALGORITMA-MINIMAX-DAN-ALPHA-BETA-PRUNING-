const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const nodeCounter = document.getElementById("nodes");
const resetBtn = document.getElementById("reset");
const algorithm = document.getElementById("algorithm");
const depth = document.getElementById("depth");
const treeView = document.getElementById("tree-view");


let board = [
    "", "", "",
    "", "", "",
    "", "", ""
];

let gameOver = false;
let aiThinking = false;

const wins = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
];

function checkWinner(player) {

    for (let combo of wins) {

        const [a, b, c] = combo;

        if (
            board[a] === player &&
            board[b] === player &&
            board[c] === player
        ) {
            return true;
        }
    }

    return false;
}

function checkDraw() {
    return !board.includes("");
}

async function aiMove() {

    aiThinking = true;

    statusText.textContent = "AI sedang berpikir...";

    try {

        const response = await fetch("/ai-move", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                board: board,
                mode: algorithm.value
            })
        });

        const data = await response.json();

        const move = data.move;

        nodeCounter.textContent = data.nodes;

        if (move !== -1) {

            board[move] = "O";

            cells[move].textContent = "O";
        }

        if (checkWinner("O")) {

            statusText.textContent = "AI Menang!";
            gameOver = true;
            aiThinking = false;

            return;
        }

        if (checkDraw()) {

            statusText.textContent = "Seri!";
            gameOver = true;
            aiThinking = false;

            return;
        }

        statusText.textContent = "Giliran Pemain";

    } catch (error) {

        console.error(error);

        statusText.textContent = "Terjadi Error";

    } finally {

        aiThinking = false;
    }
}

cells.forEach(cell => {

    cell.addEventListener("click", async () => {

        const index = Number(cell.dataset.index);

        if (gameOver) return;

        if (aiThinking) return;

        if (board[index] !== "") return;

        board[index] = "X";

        cell.textContent = "X";

        if (checkWinner("X")) {

            statusText.textContent = "Pemain Menang!";
            gameOver = true;

            return;
        }

        if (checkDraw()) {

            statusText.textContent = "Seri!";
            gameOver = true;

            return;
        }

        await aiMove();

    });

});

async function updateTree(){

    const response = await fetch("/tree",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            board:board
        })
    });

    const tree = await response.json();

    let html = "";

    tree.forEach(node=>{

        html += `
        <div class="tree-node">
            ├─ Move ${node.move}
        `;

        node.children.forEach(child=>{

            html += `
            <div class="tree-node">
                &nbsp;&nbsp;&nbsp;└─ ${child}
            </div>
            `;
        });

        html += "</div>";
    });

    treeView.innerHTML = html;
}

resetBtn.addEventListener("click", () => {

    board = [
        "", "", "",
        "", "", "",
        "", "", ""
    ];

    gameOver = false;
    aiThinking = false;

    nodeCounter.textContent = "0";

    statusText.textContent = "Giliran Pemain";

    cells.forEach(cell => {
        cell.textContent = "";
    });

});