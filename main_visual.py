from core.simulation import Simulation
from ui.visualizer import draw_grid
import time

if __name__ == "__main__":
    sim = Simulation()
    while True:
        status = sim.step()
        print(f"Turn {sim.turn}: {status}")
        draw_grid(sim.grid)
        if status != "Continue":
            print(status)
            break
