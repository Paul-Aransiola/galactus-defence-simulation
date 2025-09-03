from model.simulation import Simulation
from view.gui import Visualizer

if __name__ == "__main__":
    sim = Simulation()
    vis = Visualizer(sim)
    vis.root.mainloop()
