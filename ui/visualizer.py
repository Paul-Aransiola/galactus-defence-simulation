# Placeholder for Tkinter-based grid visualizer


import tkinter as tk

CELL_SIZE = 25
COLORS = {
    'EMPTY': 'white',
    'BRIDGE': 'orange',
    'HERO': 'blue',
    'SILVER_SURFER': 'silver',
    'GALACTUS': 'purple',
    'HQ': 'green',
}

def draw_grid(grid):
    root = tk.Tk()
    root.title('Galactus Defence Grid')
    canvas = tk.Canvas(root, width=grid.width*CELL_SIZE, height=grid.height*CELL_SIZE)
    canvas.pack()
    for x in range(grid.width):
        for y in range(grid.height):
            cell = grid.get_cell(x, y)
            color = COLORS.get(cell.cell_type.name, 'white')
            canvas.create_rectangle(
                x*CELL_SIZE, y*CELL_SIZE, (x+1)*CELL_SIZE, (y+1)*CELL_SIZE,
                fill=color, outline='black'
            )
            if cell.entity and hasattr(cell.entity, 'name'):
                canvas.create_text(
                    x*CELL_SIZE+CELL_SIZE//2, y*CELL_SIZE+CELL_SIZE//2,
                    text=cell.entity.name[0], fill='black', font=('Arial', 10, 'bold')
                )
    root.mainloop()
