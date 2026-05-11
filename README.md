# 🔴🟡 Connect 4 Python

A lightweight local two-player **Connect 4** desktop game built with **Python** and **Tkinter**.

## 📚 Table of Contents

- [📌 About](#-about)
- [🧾 Repository Description](#-repository-description)
- [✨ Features](#-features)
- [🛠️ Technologies Used](#️-technologies-used)
- [📁 Project Structure](#-project-structure)
- [📸 Screenshots](#-screenshots)
- [🚀 Getting Started](#-getting-started)
- [✅ Prerequisites](#-prerequisites)
- [📥 Installation](#-installation)
- [▶️ How to Run](#️-how-to-run)
- [🎮 How to Play](#-how-to-play)
- [🧩 Game Rules](#-game-rules)
- [🧠 Implementation Details](#-implementation-details)
- [🏆 Win Detection](#-win-detection)
- [🤝 Draw Detection](#-draw-detection)
- [🧱 Code Overview](#-code-overview)
- [🔄 Example Gameplay Flow](#-example-gameplay-flow)
- [🌱 Possible Future Improvements](#-possible-future-improvements)
- [📚 What I Learned](#-what-i-learned)
- [🏷️ Suggested GitHub Topics](#️-suggested-github-topics)
- [💼 Portfolio Description](#-portfolio-description)
- [👤 Author](#-author)
- [📄 License](#-license)

---

## 📌 About

**Connect 4 Python** is a small desktop game that recreates the classic Connect 4 board game using Python.

The game is designed for **two local players** playing on the same computer. Players take turns dropping red and yellow pieces into a 7-column board, trying to connect four pieces horizontally, vertically, or diagonally.

This project uses only Python’s built-in **Tkinter** library, so it does not require external dependencies.

---

## 🧾 Repository Description

A lightweight local two-player Connect 4 desktop game built with Python and Tkinter, featuring an interactive GUI, turn management, win detection, draw handling, and restart functionality.

---

## ✨ Features

- 🎮 Local two-player gameplay
- 🖱️ Clickable graphical board
- 🔴 Player 1 red pieces
- 🟡 Player 2 yellow pieces
- 🔁 Player turn management
- ✅ Move validation for full columns
- 🏆 Automatic win detection
- ↔️ Horizontal win checking
- ↕️ Vertical win checking
- 🔀 Diagonal win checking
- 🤝 Draw detection
- 🔄 Restart game button
- 📦 No external dependencies required

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter**

Tkinter is included with most standard Python installations, so no extra packages are required.

---

## 📁 Project Structure

```text
connect4-python/
│
├── connect4.py      # Main game file
├── README.md        # Project documentation
├── LICENSE          # License file
├── .gitignore       # Git ignored files
└── screenshots/     # Project screenshots
    └── connect4-game.png
```

---

## 📸 Screenshots

Add your screenshots inside the `screenshots` folder.

Recommended image path:

```text
screenshots/connect4-game.png
```

Then display it in the README like this:

```markdown
![Connect 4 Game Screenshot](screenshots/connect4-game.png)
```

Example:

![Connect 4 Game Screenshot](screenshots/connect4-game.png)

---

## 🚀 Getting Started

Follow the steps below to run the project locally on your computer.

---

## ✅ Prerequisites

Make sure you have **Python 3** installed.

Check your Python version:

```bash
python --version
```

On Windows, you can also use:

```bash
py --version
```

On macOS/Linux, you may need:

```bash
python3 --version
```

If Python is installed correctly, you should see something like:

```text
Python 3.11.0
```

---

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/aispyrou02/connect4-python.git
```

Move into the project folder:

```bash
cd connect4-python
```

No package installation is required because the project only uses Python’s standard library.

---

## ▶️ How to Run

Run the game from inside the project folder.

### 🪟 Windows

```bash
py connect4.py
```

or:

```bash
python connect4.py
```

### 🍎 macOS

```bash
python3 connect4.py
```

### 🐧 Linux

```bash
python3 connect4.py
```

After running the command, a desktop window will open with the Connect 4 board.

---

## 🎮 How to Play

1. 🔴 Player 1 uses the red pieces.
2. 🟡 Player 2 uses the yellow pieces.
3. Players take turns clicking on a column.
4. The selected piece falls to the lowest available position in that column.
5. The first player to connect four pieces wins.
6. If the board fills up and nobody wins, the game ends in a draw.
7. Click the **Restart Game** button to start a new game.

---

## 🧩 Game Rules

Connect 4 is played on a grid with:

```text
6 rows
7 columns
```

Each player drops one piece into a column during their turn.

The goal is to connect four pieces in one of the following ways:

### ↔️ Horizontal Win

```text
🔴 🔴 🔴 🔴
```

### ↕️ Vertical Win

```text
🟡
🟡
🟡
🟡
```

### 🔀 Diagonal Win

```text
🔴
  🔴
    🔴
      🔴
```

or:

```text
      🟡
    🟡
  🟡
🟡
```

---

## 🧠 Implementation Details

The game board is stored as a two-dimensional Python list:

```python
self.board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
```

The board size is defined using constants:

```python
ROWS = 6
COLS = 7
CELL_SIZE = 80
```

Each cell can contain one of three values:

```python
EMPTY = 0
PLAYER_1 = 1
PLAYER_2 = 2
```

The piece colors are mapped like this:

```python
COLORS = {
    EMPTY: "white",
    PLAYER_1: "red",
    PLAYER_2: "yellow"
}
```

The graphical board is drawn using a Tkinter `Canvas`. Each board slot is represented as a circle.

When a player clicks on the board, the application calculates the selected column:

```python
col = event.x // CELL_SIZE
```

Then the game places the player’s piece in the lowest available row of that column.

---

## 🏆 Win Detection

After every move, the game checks whether the current player has connected four pieces.

The game checks four directions:

```python
directions = [
    (0, 1),    # Horizontal
    (1, 0),    # Vertical
    (1, 1),    # Diagonal down-right
    (1, -1)    # Diagonal down-left
]
```

For each direction, the game counts matching pieces in both opposite directions.

For example, for a horizontal check, the program checks both left and right from the latest move.

If the total number of connected pieces is at least four, the current player wins.

---

## 🤝 Draw Detection

A draw happens when the board is full and no player has won.

The game checks the top row of the board:

```python
def is_draw(self):
    for col in range(COLS):
        if self.board[0][col] == EMPTY:
            return False
    return True
```

If every column has a piece in the top row, the board is full.

---

## 🧱 Code Overview

The game is built around one main class:

```python
class Connect4:
```

This class controls the full game, including the window, board, turns, move handling, win detection, draw detection, and restart functionality.

### Main Methods

| Method | Description |
|---|---|
| `draw_board()` | Draws the game board on the Tkinter canvas |
| `handle_click(event)` | Handles mouse clicks from the players |
| `get_available_row(col)` | Finds the lowest empty row in a selected column |
| `switch_player()` | Switches the active player after a valid move |
| `check_winner(row, col)` | Checks whether the latest move created a winning line |
| `count_direction(...)` | Counts matching pieces in a specific direction |
| `is_draw()` | Checks if the board is full |
| `reset_game()` | Clears the board and starts a new game |

---

## 🔄 Example Gameplay Flow

```text
Player 1 starts.
Player 1 clicks a column.
A red piece is placed on the board.
The game checks if Player 1 won.
The game checks if the board is full.
The turn changes to Player 2.

Player 2 clicks a column.
A yellow piece is placed on the board.
The same process repeats until a player wins or the game ends in a draw.
```

---

## 🌱 Possible Future Improvements

- 👤 Add player name input
- 📊 Add score tracking
- 🎬 Add piece drop animations
- 🔊 Add sound effects
- 🏆 Highlight the winning four pieces
- 🎨 Improve the visual design
- 🤖 Add an AI opponent
- 🧠 Add difficulty levels
- 💾 Add save/load game functionality
- ⌨️ Add keyboard controls
- 🌐 Convert the game into a web version
- 🕹️ Add online multiplayer support

---

## 📚 What I Learned

Through this project, I practiced:

- Python GUI development
- Tkinter canvas drawing
- Mouse event handling
- Game state management
- Turn-based game logic
- Working with two-dimensional lists
- Move validation
- Win-condition checking
- Draw-condition checking
- Structuring a small Python project for GitHub
- Writing clean project documentation

---

## 🏷️ Suggested GitHub Topics

```text
python
tkinter
connect4
connect-four
game
desktop-app
gui
two-player-game
beginner-project
python-game
```

---

## 💼 Portfolio Description

```text
Connect 4 Game | Python, Tkinter

Developed a local two-player Connect 4 desktop game using Python and Tkinter. Implemented an interactive graphical board, player turn management, move validation, win detection for horizontal, vertical and diagonal combinations, draw handling, and restart functionality.
```

---

## 👤 Author

**Agamemnon-Ioannis Spyrou**

GitHub: [aispyrou02](https://github.com/aispyrou02)

---

## 📄 License

This project is open-source and available under the MIT License.
