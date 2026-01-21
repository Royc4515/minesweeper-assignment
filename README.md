# 🚩 Minesweeper

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green?style=for-the-badge)
![Unittest](https://img.shields.io/badge/Testing-Unittest-orange?style=for-the-badge)

> **Assignment 7** - A Python Tkinter implementation of the classic Minesweeper game.

## 📖 Overview

Minesweeper is a classic puzzle game where the objective is to clear a rectangular board containing hidden "mines" or bombs without detonating any of them, with help from clues about the number of neighboring mines in each field.

 This project implements the game using Python and Tkinter, featuring a clean GUI, recursive logic for clearing empty cells, and flag functionality.

---

## ✨ Features

*   **Interactive GUI:** Smooth and responsive interface built with Tkinter.
*   **Smart Revealing:** Implements flood-fill algorithms to automatically reveal safe neighboring cells.
*   **Flagging System:** Right-click to flag potential suspected mines.
*   **Win/Loss Detection:** Automatic game-over and win states with clear messaging.
*   **Dynamic Board:** Configurable board size and mine count (via code/input).

---

## 🛠️ Skills Demonstrated

This project showcases several advanced programming concepts and technical skills:

| Skill | Description |
| :--- | :--- |
| **Object-Oriented Programming** | Modular design with `Minesweeper` (Controller), `Board` (Model), and `Cell` classes for maintainable code. |
| **GUI Development** | Event-driven programming using **Tkinter**, handling mouse events (binds) and grid layout management. |
| **Algorithms** | Recursive **DFS/Flood Fill** algorithm to clear empty areas efficiently. |
| **Logic & State Management** | Complex state tracking for game logic (win conditions, neighbor calculations, game over states). |
| **Unit Testing** | Robust test suite using `unittest` to validate game logic and edge cases. |

---

## 🚀 Getting Started

### Prerequisites

*   Python 3.x installed on your machine.

### Installation & Run

1.  **Clone the repository** (or download the files).
2.  **Navigate to the project directory**.
3.  **Run the game**:

    ```bash
    python src/main.py
    ```

    *Follow the on-screen prompts to set the board size and number of bombs!*

---

## 🧪 Testing

This project includes a comprehensive test suite to ensure everything works as expected.

To run the tests:
```bash
python test_minesweeper.py
```

---

## 📂 Project Structure

```text
📦 ass7
 ┣ 📂 src
 ┃ ┣ 📜 board.py        # Logic for the game board
 ┃ ┣ 📜 cell.py         # Individual cell properties and methods
 ┃ ┗ 📜 main.py         # Entry point and GUI controller
 ┣ 📜 test_minesweeper.py # Unit tests
 ┣ 📜 .gitignore
 ┗ 📜 README.md
```

## 👤 Author

**Roy Carmelli**
