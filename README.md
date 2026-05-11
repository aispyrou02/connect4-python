# 🔴🟡 Connect 4 Python

A lightweight local two-player **Connect 4** desktop game built with **Python** and **Tkinter**.

## 📚 Table of Contents

- [📌 About](#-about)
- [✨ Features](#-features)
- [🛠️ Technologies Used](#️-technologies-used)
- [📁 Project Structure](#-project-structure)
- [📸 Screenshots](#-screenshots)
- [▶️ How to Run](#️-how-to-run)
- [🎮 How to Play](#-how-to-play)
- [🧩 Game Rules](#-game-rules)
- [🏆 Win Detection](#-win-detection)
- [🔄 Example Gameplay Flow](#-example-gameplay-flow)
- [👤 Author](#-author)
- [📄 License](#-license)

---

## 📌 About

**Connect 4 Python** is a small desktop game that recreates the classic Connect 4 board game using Python.

The game is designed for **two local players** playing on the same computer. Players take turns dropping red and yellow pieces into a 7-column board, trying to connect four pieces horizontally, vertically, or diagonally.

This project uses only Python’s built-in **Tkinter** library, so it does not require external dependencies.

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
screenshots/c4.png
```

Then display it in the README like this:

```markdown
![Connect 4 Game Screenshot](screenshots/connect4-game.png)
```

Example:

![Connect 4 Game Screenshot](screenshots/connect4-game.png)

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

## 👤 Author

**Agamemnon-Ioannis Spyrou**

---

## 📄 License

This project is open-source and available under the MIT License.
