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
        self.stats_label = tk.Label(self.root, text="")
        self.stats_label.pack()
        self.log_text = tk.Text(
            self.root, height=8, width=60, state="disabled", bg="#f0f0f0"
        )
        self.log_text.pack()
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
        # Update stats
        n_heroes = len(self.sim.heroes)
        n_bridges = len(self.sim.bridges)
        n_complete = sum(1 for b in self.sim.bridges if b.complete)
        n_damaged = sum(1 for b in self.sim.bridges if b.damaged)
        n_surfer = 1 if self.sim.surfer else 0
        n_galactus = 1 if self.sim.galactus else 0
        self.stats_label.config(
            text=f"Heroes: {n_heroes} | Bridges: {n_bridges} (Complete: {n_complete}, Damaged: {n_damaged}) | Surfer: {n_surfer} | Galactus: {n_galactus}"
        )

    def step(self):
        status = self.sim.step()
        self.draw()
        self.log(f"Turn {self.sim.turn}: {status}")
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
            self.log(f"Turn {self.sim.turn}: {status}")
            if status == "Continue":
                self.root.after(300, self._run_loop)
            else:
                self.status_label.config(text=status)
                self.running = False

    def log(self, msg):
        self.log_text.config(state="normal")
        self.log_text.insert("end", msg + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def stop(self):
        self.running = False

    def on_close(self):
        self.running = False
        self.root.destroy()


def draw_grid(grid):
    # For backward compatibility: do nothing
    pass
