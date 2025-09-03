# Configuration settings for Galactus Defence simulation

# Grid settings
GRID_WIDTH = 20
GRID_HEIGHT = 15
CELL_SIZE = 30

# Simulation settings
MAX_TURNS = 100
SIMULATION_SPEED = 1000  # milliseconds between turns

# Hero settings
HERO_STARTING_ENERGY = 10
ENERGY_COST_MOVEMENT = 1
ENERGY_COST_ABILITY = 2

# Public sentiment settings
INITIAL_PUBLIC_SENTIMENT = 50
SENTIMENT_CIVILIAN_SAVE = 10
SENTIMENT_CIVILIAN_LOSS = -15
SENTIMENT_FRANKLIN_SAVE = 20
SENTIMENT_FRANKLIN_LOSS = -30

# UI settings
COLORS = {
    'EMPTY': 'white',
    'CIVILIAN': 'lightblue',
    'BRIDGE': 'brown',
    'HERO': 'green',
    'GALACTUS': 'purple',
    'SILVER_SURFER': 'silver',
    'FRANKLIN': 'gold',
    'HQ': 'darkgreen'
}

# Game balance settings
GALACTUS_HEALTH = 100
GALACTUS_DAMAGE = 25
BRIDGE_HEALTH = 50

# AI settings
THREAT_RADIUS = 5
MIN_COORDINATION_DISTANCE = 3
PATHFINDING_MAX_ITERATIONS = 1000
