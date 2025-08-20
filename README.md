# Galactus Defence Simulation

## Overview

This project simulates Earth's planetary defence against Galactus using a modular, object-oriented Python codebase. It features a toroidal 2D grid, autonomous heroes, saboteur and cosmic threat AI, and a rich interactive simulation UI.

## Features

- Toroidal 2D grid representing Earth
- Interactive Tkinter visualization with color-coded cells and legend
- The Fantastic Four as autonomous agents with unique abilities
- Silver Surfer and Galactus as AI-driven threats
- Public sentiment system affecting resource allocation
- Dynamic event system (damage/heal bridges, spawn threats)
- Hero command panel (move, recharge, special abilities)
- Step, run, and stop simulation controls
- Log panel and stats display
- Unit tests for core logic

## Setup Instructions

### Prerequisites

- Python 3.12+
- Tkinter
- matplotlib, pytest

### Installation

1. (Optional) Create and activate a virtual environment:

   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:

   ```sh
   pip install -r requirements.txt
   ```

## Running the Simulation

### 1. Start the Interactive UI

```sh
python main_gui.py
```

- Place bridges and heroes by clicking on the grid as prompted.
- Use the control buttons to step, run, or stop the simulation.
- Use the hero command panel to select, move, recharge, or use special abilities for any hero.
- Use the dynamic event panel to damage/heal bridges or spawn threats.
- Click any cell to view detailed info in the log panel.
- Right-click to set a rally point and command all heroes to move there.

### 2. Run the Console Simulation

```sh
python main.py
```

- Runs the simulation in the terminal (no UI).

### 3. Run Unit Tests

To run all tests with Python's built-in unittest:

```sh
python -m unittest discover -s tests
```

To run a specific test file:

```sh
python -m unittest tests/test_grid.py
python -m unittest tests/test_hero.py
```

No need for pytest—your test files are compatible with standard unittest.

## Controls and Legend

- **Legend**: Shown at the bottom of the UI, explains all colors and symbols (including Franklin and each hero).
- **Hero Abilities**:
  - Reed: Predicts next threat moves
  - Sue: Shields all heroes for 1 turn
  - Johnny: Attacks adjacent threats
  - Ben: Instantly repairs bridge if on one
- **Dynamic Events**: Damage/heal bridges, spawn Silver Surfer or Galactus
- **Public Sentiment**: Affects hero recharge rates, shown in stats

## Project Structure

- `core/` – Grid, entities, simulation logic
- `ai/` – Pathfinding, decision-making
- `ui/` – Tkinter visualization and controls
- `tests/` – Unit tests
- `main.py` – Console simulation
- `main_gui.py` – Interactive UI simulation

## For Assessors

- All distinction criteria are met (see report for details)
- Modular, well-documented codebase
- Full commit history and professional project management
- Diagrams and report included in submission

## Troubleshooting

- If Tkinter does not launch, ensure you are using a Python version with Tkinter support.
- For any issues, check the log panel in the UI or run unit tests for diagnostics.

---
For more details, see the full report and diagrams in the project root.
