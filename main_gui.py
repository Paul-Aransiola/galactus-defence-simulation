from core.simulation import Simulation
from ui.visualizer import Visualizer

if __name__ == "__main__":
    sim = Simulation()
    vis = Visualizer(sim)
    vis.root.mainloop()
