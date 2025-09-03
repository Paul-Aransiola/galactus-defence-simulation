"""
Main simulator controller for Galactus Defence.
Coordinates between model and view components.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controller import config
from model.simulation import Simulation
from view.gui import Visualizer


class SimulatorController:
    """Main controller that orchestrates the simulation."""
    
    def __init__(self):
        self.simulation = None
        self.gui = None
        self.running = False
    
    def initialize(self):
        """Initialize the simulation and GUI."""
        self.simulation = Simulation(config.GRID_WIDTH, config.GRID_HEIGHT)
        self.gui = Visualizer(self.simulation)
        
        # Configure simulation with settings from config
        self.simulation.max_turns = config.MAX_TURNS
        self.simulation.public_sentiment = config.INITIAL_PUBLIC_SENTIMENT
        
        return True
    
    def start_simulation(self):
        """Start the simulation."""
        if not self.simulation:
            self.initialize()
        
        self.running = True
        return self.simulation.start()
    
    def stop_simulation(self):
        """Stop the simulation."""
        self.running = False
        # Note: Simulation class doesn't have a stop method, just set running to False
    
    def step_simulation(self):
        """Execute one step of the simulation."""
        if self.simulation and self.running:
            return self.simulation.step()
        return False
    
    def reset_simulation(self):
        """Reset the simulation to initial state."""
        if self.simulation:
            self.simulation.reset()
            self.running = False
    
    def get_simulation_state(self):
        """Get current simulation state."""
        if self.simulation:
            return {
                'turn': self.simulation.turn,
                'public_sentiment': self.simulation.public_sentiment,
                'heroes_alive': len([h for h in self.simulation.heroes if h.energy > 0]),
                'civilians_saved': self.simulation.civilians_saved,
                'running': self.running
            }
        return None
    
    def place_hero(self, hero_type, x, y):
        """Place a hero at the specified position."""
        if self.simulation:
            return self.simulation.place_hero(hero_type, x, y)
        return False
    
    def move_hero(self, hero, x, y):
        """Move a hero to the specified position."""
        if self.simulation:
            return self.simulation.move_hero(hero, x, y)
        return False
    
    def trigger_event(self, event_type, **kwargs):
        """Trigger a dynamic event in the simulation."""
        if self.simulation:
            return self.simulation.trigger_event(event_type, **kwargs)
        return False
    
    def run_gui(self):
        """Run the graphical user interface."""
        if not self.gui:
            self.initialize()
        
        self.gui.run()
    
    def cleanup(self):
        """Clean up resources."""
        self.stop_simulation()
        # Note: GUI cleanup handled automatically


def main():
    """Main entry point for the simulation."""
    controller = SimulatorController()
    
    try:
        controller.run_gui()
    except KeyboardInterrupt:
        print("\nSimulation interrupted by user")
    except Exception as e:
        print(f"Error running simulation: {e}")
    finally:
        controller.cleanup()


if __name__ == "__main__":
    main()
