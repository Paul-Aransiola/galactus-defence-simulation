# Galactus Defence Simulation

## Overview

A sophisticated AI simulation implementing Earth's defense against Galactus using professional MVC architecture. Features autonomous heroes with advanced AI, interactive visualization, and comprehensive testing framework. Demonstrates distinction-level programming with modular design, real-time UI updates, and ethical decision-making scenarios.


## Project Structure

```
galactus_defence/
├── model/              # Business Logic (M in MVC)
│   ├── entity.py      # Base entity class
│   ├── hero.py        # Hero classes (Fantastic Four)
│   ├── galactus.py    # Main threat entity
│   ├── silver_surfer.py # Herald entity
│   ├── bridge.py      # Infrastructure entities
│   ├── grid.py        # Grid system and toroidal logic
│   ├── simulation.py  # Core simulation state management
│   ├── decision.py    # AI decision-making logic
│   └── pathfinding.py # A* pathfinding algorithm
├── view/              # User Interface (V in MVC)
│   └── gui.py         # Tkinter-based GUI
├── controller/        # Application Logic (C in MVC)
│   ├── config.py      # Configuration settings
│   └── simulator.py   # Simulation orchestration
├── tests/             # Unit tests
├── docs/              # UML diagram
└── performance_metrics.py     # performance metrics logic
└── main.py            # Single entry point
```

## Features

- **MVC Architecture**: Professional Model-View-Controller design pattern
- **Toroidal Grid**: 2D wraparound grid representing Earth's surface
- **Interactive UI**: Tkinter-based visualization with real-time updates
- **Autonomous Heroes**: The Fantastic Four with unique abilities and AI
- **Advanced AI**: A* pathfinding, threat assessment, and decision-making
- **Cosmic Threats**: Galactus and Silver Surfer as intelligent adversaries
- **Public Sentiment**: Dynamic system affecting hero effectiveness
- **Energy Management**: Strategic resource allocation and movement costs
- **Real-time Controls**: Interactive placement, commands, and dynamic events
- **Comprehensive Testing**: Full unit test coverage for core logic
- **Performance metrics**: Analysis of system performance

## Installing Dependencies

```sh
pip install -r requirements.txt
```

## Setup

1. Clone the repository or unzip and navigate to the project directory
2. Install dependencies: `pip install -r requirements.txt`
3. Run the simulation: `python main.py`

## Running Tests

```sh
python -m unittest tests.test_grid tests.test_hero -v
```