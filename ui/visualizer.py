# Placeholder for Tkinter-based grid visualizer


import tkinter as tk

CELL_SIZE = 25
COLORS = {
    "EMPTY": "white",
    "BRIDGE": "orange",
    "HERO": "blue",
    "SILVER_SURFER": "silver",
    "GALACTUS": "purple",
    "HQ": "green",
}


class Visualizer:
    def __init__(self, sim):
        self.sim = sim
        self.root = tk.Tk()
        self.root.title("Galactus Defence Grid")
        self.canvas = tk.Canvas(
            self.root,
            width=sim.grid.width * CELL_SIZE,
            height=sim.grid.height * CELL_SIZE,
        )
        self.canvas.pack()
        self.status_label = tk.Label(self.root, text="Turn: 0")
        self.status_label.pack()
        self.running = False
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.create_controls()
        self.draw()

    def create_controls(self):
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Button(frame, text="Step", command=self.step).pack(side=tk.LEFT)
        tk.Button(frame, text="Run", command=self.run).pack(side=tk.LEFT)
        tk.Button(frame, text="Stop", command=self.stop).pack(side=tk.LEFT)

    def draw(self):
        self.canvas.delete("all")
        for x in range(self.sim.grid.width):
            for y in range(self.sim.grid.height):
                cell = self.sim.grid.get_cell(x, y)
                color = COLORS.get(cell.cell_type.name, "white")
                self.canvas.create_rectangle(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    (x + 1) * CELL_SIZE,
                    (y + 1) * CELL_SIZE,
                    fill=color,
                    outline="black",
                )
                # Show entity initial and energy if present
                if cell.entity and hasattr(cell.entity, "name"):
                    text = cell.entity.name[0]
                    if hasattr(cell.entity, "energy"):
                        text += f"\n{cell.entity.energy}"
                    self.canvas.create_text(
                        x * CELL_SIZE + CELL_SIZE // 2,
                        y * CELL_SIZE + CELL_SIZE // 2,
                        text=text,
                        fill="black",
                        font=("Arial", 8, "bold"),
                    )
                # Show bridge status
                if cell.cell_type.name == "BRIDGE" and cell.entity:
                    bridge = cell.entity
                    status = (
                        "C"
                        if getattr(bridge, "complete", False)
                        else ("D" if getattr(bridge, "damaged", False) else "I")
                    )
                    self.canvas.create_text(
                        x * CELL_SIZE + CELL_SIZE // 2,
                        y * CELL_SIZE + CELL_SIZE // 2 + 10,
                        text=status,
                        fill="red"
                        if status == "D"
                        else "green"
                        if status == "C"
                        else "orange",
                        font=("Arial", 7, "bold"),
                    )
        self.status_label.config(text=f"Turn: {self.sim.turn}")

    def step(self):
        status = self.sim.step()
        self.draw()
        if status != "Continue":
            self.status_label.config(text=status)
            self.running = False

    def run(self):
        self.running = True
        self._run_loop()

    def _run_loop(self):
        if self.running:
            status = self.sim.step()
            self.draw()
            if status == "Continue":
                self.root.after(300, self._run_loop)
            else:
                self.status_label.config(text=status)
                self.running = False

    def stop(self):
        self.running = False

    def on_close(self):
        self.running = False
        self.root.destroy()


def draw_grid(grid):
    # For backward compatibility: do nothing
    pass
