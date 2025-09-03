import tkinter as tk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controller import config

CELL_SIZE = config.CELL_SIZE
COLORS = config.COLORS
HERO_COLORS = {
    "Reed Richards": "#1f77b4",
    "Sue Storm": "#2ca02c",
    "Johnny Storm": "#ff7f0e",
    "Ben Grimm": "#8c564b",
}
FRANKLIN_COLOR = "#ffff00"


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
        self.selected_hero = None
        self.create_hero_command_panel()
        self.create_event_panel()

    def create_hero_command_panel(self):
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Label(frame, text="Hero Commands:").pack(side=tk.LEFT)
        self.hero_var = tk.StringVar()
        hero_names = [h.name for h in self.sim.heroes]
        if hero_names:
            self.hero_var.set(hero_names[0])
        self.hero_menu = tk.OptionMenu(frame, self.hero_var, *hero_names)
        self.hero_menu.pack(side=tk.LEFT)
        tk.Button(frame, text="Select", command=self.select_hero).pack(side=tk.LEFT)
        tk.Button(frame, text="Move", command=self.command_hero_move).pack(side=tk.LEFT)
        tk.Button(frame, text="Recharge", command=self.command_hero_recharge).pack(
            side=tk.LEFT
        )
        # Hero-specific abilities
        tk.Button(frame, text="Ability", command=self.command_hero_ability).pack(
            side=tk.LEFT
        )

    def select_hero(self):
        name = self.hero_var.get()
        for h in self.sim.heroes:
            if h.name == name:
                self.selected_hero = h
                self.log(f"Selected hero: {h.name}")
                return
        self.selected_hero = None

    def command_hero_move(self):
        if not self.selected_hero:
            self.log("No hero selected.")
            return
        self.log(f"Click a cell to move {self.selected_hero.name} there.")
        self.canvas.bind("<Button-1>", self._hero_move_click)

    def _hero_move_click(self, event):
        x = event.x // CELL_SIZE
        y = event.y // CELL_SIZE
        if self.selected_hero:
            # Decrement energy for movement
            if self.selected_hero.energy > 0:
                self.selected_hero.energy -= 1
            self.selected_hero.x, self.selected_hero.y = x, y
            self.sim.grid.set_cell(x, y, "HERO", self.selected_hero)
            self.log(
                f"Moved {self.selected_hero.name} to ({x},{y}), energy now {self.selected_hero.energy}"
            )
            self.draw()
        self.canvas.bind("<Button-1>", self.on_canvas_click)

    def command_hero_recharge(self):
        if not self.selected_hero:
            self.log("No hero selected.")
            return
        self.selected_hero.energy = 100
        self.log(f"{self.selected_hero.name} fully recharged!")
        self.draw()

    def command_hero_ability(self):
        if not self.selected_hero:
            self.log("No hero selected.")
            return
        name = self.selected_hero.name
        if name == "Reed Richards":
            # Predict threats: log predicted next threat positions
            threats = []
            if self.sim.surfer:
                threats.append(self.sim.surfer)
            if self.sim.galactus:
                threats.append(self.sim.galactus)
            preds = []
            for t in threats:
                if hasattr(t, "x") and hasattr(t, "y"):
                    tx, ty = t.x, t.y
                    if hasattr(t, "target_bridge") and t.target_bridge:
                        bx, by = t.target_bridge.x, t.target_bridge.y
                        dx, dy = bx - tx, by - ty
                        px, py = (
                            tx + (1 if dx > 0 else -1 if dx < 0 else 0),
                            ty + (1 if dy > 0 else -1 if dy < 0 else 0),
                        )
                        preds.append((px, py))
            self.log(f"Reed predicts threats will move to: {preds}")
        elif name == "Sue Storm":
            # Shield: make all heroes immune for 1 turn
            self.log("Sue shields all heroes for 1 turn!")
            for h in self.sim.heroes:
                h.shielded = True
        elif name == "Johnny Storm":
            # Attack: damage Silver Surfer if adjacent
            if (
                self.sim.surfer
                and abs(self.sim.surfer.x - self.selected_hero.x) <= 1
                and abs(self.sim.surfer.y - self.selected_hero.y) <= 1
            ):
                self.sim.surfer.energy = max(0, self.sim.surfer.energy - 30)
                self.log("Johnny attacks Silver Surfer!")
            else:
                self.log("No threat adjacent to attack.")
        elif name == "Ben Grimm":
            # Repair: instantly repair bridge if on one
            for b in self.sim.bridges:
                if b.x == self.selected_hero.x and b.y == self.selected_hero.y:
                    b.damaged = False
                    b.complete = True
                    b.energy = 100
                    self.log("Ben repairs the bridge instantly!")
                    self.draw()
                    return
            self.log("Ben is not on a bridge to repair.")
        else:
            self.log("No special ability for this hero.")
        self.draw()

    def create_event_panel(self):
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Label(frame, text="Dynamic Events:").pack(side=tk.LEFT)
        tk.Button(
            frame, text="Damage Random Bridge", command=self.damage_random_bridge
        ).pack(side=tk.LEFT)
        tk.Button(
            frame, text="Heal Random Bridge", command=self.heal_random_bridge
        ).pack(side=tk.LEFT)
        tk.Button(frame, text="Spawn Threat", command=self.spawn_threat).pack(
            side=tk.LEFT
        )

    def damage_random_bridge(self):
        import random

        bridges = [b for b in self.sim.bridges if not b.damaged]
        if not bridges:
            self.log("No undamaged bridges to damage.")
            return
        b = random.choice(bridges)
        b.damage()
        self.log(f"Dynamic Event: Bridge at ({b.x},{b.y}) damaged!")
        self.draw()

        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<Button-3>", self.on_canvas_right_click)
        self.rally_point = None
        self._rally_set = False

    def heal_random_bridge(self):
        import random

        bridges = [b for b in self.sim.bridges if b.damaged]
        if not bridges:
            self.log("No damaged bridges to heal.")
            return
        b = random.choice(bridges)
        b.damaged = False
        b.energy = 100
        self.log(f"Dynamic Event: Bridge at ({b.x},{b.y}) healed!")
        self.draw()

    def spawn_threat(self):
        cell = self.sim.grid.random_empty_cell()
        if not cell:
            self.log("No empty cell to spawn threat.")
            return
        # Alternate between Silver Surfer and Galactus projection
        if not self.sim.surfer:
            from model.silver_surfer import SilverSurfer

            self.sim.surfer = SilverSurfer(cell.x, cell.y)
            self.sim.grid.set_cell(cell.x, cell.y, "SILVER_SURFER", self.sim.surfer)
            self.log(f"Dynamic Event: Silver Surfer spawned at ({cell.x},{cell.y})!")
        elif not self.sim.galactus:
            from model.galactus import Galactus

            self.sim.galactus = Galactus(cell.x, cell.y)
            self.sim.grid.set_cell(cell.x, cell.y, "GALACTUS", self.sim.galactus)
            self.log(
                f"Dynamic Event: Galactus projection spawned at ({cell.x},{cell.y})!"
            )
        else:
            self.log("Both threats already present.")
        self.draw()

    def on_canvas_right_click(self, event):
        x = event.x // CELL_SIZE
        y = event.y // CELL_SIZE
        if not self._rally_set:
            self.rally_point = (x, y)
            self.log(
                f"Rally point set at ({x},{y}). Right-click again to command all heroes to move there."
            )
            self._rally_set = True
        else:
            for hero in self.sim.heroes:
                hero.x, hero.y = self.rally_point
                self.sim.grid.set_cell(hero.x, hero.y, "HERO", hero)
            self.log(f"All heroes commanded to rally at {self.rally_point}!")
            self._rally_set = False
            self.rally_point = None
            self.draw()
        self.draw()

    def on_canvas_click(self, event):
        x = event.x // CELL_SIZE
        y = event.y // CELL_SIZE
        self.show_cell_info(x, y)

    def show_cell_info(self, x, y):
        cell = self.sim.grid.get_cell(x, y)
        info = f"Cell ({x},{y}): {cell.cell_type.name}"
        if cell.entity:
            info += f" | Entity: {getattr(cell.entity, 'name', str(cell.entity))}"
            if hasattr(cell.entity, "energy"):
                info += f" | Energy: {cell.entity.energy}"
            if cell.cell_type.name == "BRIDGE":
                status = (
                    "Complete"
                    if getattr(cell.entity, "complete", False)
                    else (
                        "Damaged"
                        if getattr(cell.entity, "damaged", False)
                        else "Incomplete"
                    )
                )
                info += f" | Status: {status}"
        self.log(info)

    def create_controls(self):
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Button(frame, text="Step", command=self.step).pack(side=tk.LEFT)
        tk.Button(frame, text="Run", command=self.run).pack(side=tk.LEFT)
        tk.Button(frame, text="Stop", command=self.stop).pack(side=tk.LEFT)

    def draw(self):
        self.canvas.delete("all")
        franklin = getattr(self.sim, "franklin", None)
        for x in range(self.sim.grid.width):
            for y in range(self.sim.grid.height):
                cell = self.sim.grid.get_cell(x, y)
                # Franklin marker
                is_franklin = franklin and (x, y) == franklin
                # Hero color
                hero_color = None
                if (
                    cell.cell_type.name == "HERO"
                    and cell.entity
                    and hasattr(cell.entity, "name")
                ):
                    hero_color = HERO_COLORS.get(cell.entity.name, COLORS["HERO"])
                color = (
                    FRANKLIN_COLOR
                    if is_franklin
                    else hero_color
                    if hero_color
                    else COLORS.get(cell.cell_type.name, "white")
                )
                self.canvas.create_rectangle(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    (x + 1) * CELL_SIZE,
                    (y + 1) * CELL_SIZE,
                    fill=color,
                    outline="black",
                )
                # Franklin label
                if is_franklin:
                    self.canvas.create_text(
                        x * CELL_SIZE + CELL_SIZE // 2,
                        y * CELL_SIZE + CELL_SIZE // 2,
                        text="F",
                        fill="black",
                        font=("Arial", 10, "bold"),
                    )
                # Show entity initial and energy if present
                elif cell.entity and hasattr(cell.entity, "name"):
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
        sentiment = getattr(self.sim, "public_sentiment", 1.0)
        self.stats_label.config(
            text=f"Heroes: {n_heroes} | Bridges: {n_bridges} (Complete: {n_complete}, Damaged: {n_damaged}) | Surfer: {n_surfer} | Galactus: {n_galactus} | Sentiment: {sentiment:.2f}"
        )
        self.draw_legend()

    def draw_legend(self):
        # Draw a legend at the bottom of the canvas
        legend_items = [
            ("Empty", COLORS["EMPTY"]),
            ("Bridge", COLORS["BRIDGE"]),
            ("HQ", COLORS["HQ"]),
            ("Silver Surfer", COLORS["SILVER_SURFER"]),
            ("Galactus", COLORS["GALACTUS"]),
            ("Franklin", FRANKLIN_COLOR),
            ("Reed", HERO_COLORS["Reed Richards"]),
            ("Sue", HERO_COLORS["Sue Storm"]),
            ("Johnny", HERO_COLORS["Johnny Storm"]),
            ("Ben", HERO_COLORS["Ben Grimm"]),
        ]
        y0 = self.sim.grid.height * CELL_SIZE + 10
        for i, (label, color) in enumerate(legend_items):
            x0 = 10 + i * 90
            self.canvas.create_rectangle(
                x0, y0, x0 + 20, y0 + 20, fill=color, outline="black"
            )
            self.canvas.create_text(
                x0 + 30, y0 + 10, text=label, anchor="w", font=("Arial", 9)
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
