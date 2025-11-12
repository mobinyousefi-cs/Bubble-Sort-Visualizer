# Bubble Sort Visualizer in Python using PyGame

A clean, modular Bubble Sort visualizer implemented in Python using [PyGame](https://www.pygame.org/). The application renders an array of values as vertical bars and animates the Bubble Sort process step by step.

https://github.com/mobinyousefi-cs

---

## ✨ Features

- Interactive Bubble Sort visualization
- Highlighted comparisons and swaps
- Live statistics (comparisons, swaps, current pass)
- Keyboard controls:
  - `R` – Randomize data
  - `S` – Start sorting
  - `SPACE` – Pause / resume
  - `UP / DOWN` – Increase / decrease steps-per-frame (speed)
  - `ESC` – Quit
- Clean, testable architecture (sorting logic fully unit-tested)
- Modern Python package layout (`src/` structure) with CI workflow

---

## 📦 Project Structure

```text
bubble-sort-visualizer/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .editorconfig
├── .gitignore
├── LICENSE
├── pyproject.toml
├── README.md
├── requirements.txt
├── src/
│   └── bubble_sort_visualizer/
│       ├── __init__.py
│       ├── config.py
│       ├── sorting.py
│       ├── visualizer.py
│       └── main.py
└── tests/
    └── test_sorting.py
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/mobinyousefi-cs/bubble-sort-visualizer.git
cd bubble-sort-visualizer
```

### 2. (Recommended) Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # On Linux/macOS
# OR
.venv\Scripts\activate     # On Windows
```

### 3. Install dependencies

Using `pip`:

```bash
pip install -r requirements.txt
```

Or using the package metadata:

```bash
pip install .
```

---

## ▶️ Usage

Run the visualizer as a module (recommended):

```bash
python -m bubble_sort_visualizer
```

Or use the installed console script (after `pip install .`):

```bash
bubble-sort-visualizer
```

### Keyboard Controls

- `R` – Randomize the array and reset statistics
- `S` – Start Bubble Sort animation
- `SPACE` – Pause / resume animation
- `UP` / `DOWN` – Adjust steps-per-frame (visualization speed)
- `ESC` – Exit the application

---

## 🧠 Implementation Notes

- **Sorting algorithm** is implemented as a **Python generator** in `sorting.py`, yielding state after each comparison/swap. This makes the visualization loop simple and deterministic.
- **Rendering** is handled by `visualizer.py` using PyGame primitives (rectangles, text rendering).
- **Configuration** (window size, colors, defaults) is centralized in `config.py` for easy tuning.
- **Entry point** lives in `main.py` and is wired via `pyproject.toml` under `[project.scripts]`.

---

## 🧪 Running Tests

```bash
pytest
```

Tests focus on verifying the correctness of the Bubble Sort implementation (not the GUI).

---

## 📝 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.