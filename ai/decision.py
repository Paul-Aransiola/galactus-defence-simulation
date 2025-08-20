# Placeholder for hero and saboteur AI decision logic


def hero_decision(hero, grid, bridges, threats):
    # Advanced AI: prioritize damaged bridges, avoid threats, recharge if low
    if hero.energy < 20:
        # Seek HQ for recharge
        hq_cell = None
        for row in grid.cells:
            for cell in row:
                if cell.cell_type.name == "HQ":
                    hq_cell = cell
                    break
        if hq_cell:
            return ("move", hq_cell.x, hq_cell.y)
    # Avoid threats (Silver Surfer, Galactus)
    threat_cells = [(t.x, t.y) for t in threats]
    # Find bridges that need multiple heroes (simulate complex repairs)
    complex_bridges = [b for b in bridges if b.damaged and b.energy < 50]
    if complex_bridges:
        # Collaborate: move to same bridge as another hero if not already there
        for b in complex_bridges:
            for teammate in [
                h
                for h in grid.cells[b.x][b.y].entity
                if hasattr(h, "name") and h.name != hero.name
            ]:
                if teammate:
                    return ("move", b.x, b.y)
    # Find nearest safe bridge
    safe_bridges = [
        b
        for b in bridges
        if (b.x, b.y) not in threat_cells and (b.damaged or not b.complete)
    ]
    if safe_bridges:
        target = min(safe_bridges, key=lambda b: abs(b.x - hero.x) + abs(b.y - hero.y))
        return ("move", target.x, target.y)
    # If no safe bridges, help teammate or recharge
    return ("wait",)


def surfer_decision(surfer, grid, bridges):
    # Enhanced AI: avoid heroes, retreat if surrounded, target critical bridges
    hero_cells = [
        (cell.x, cell.y)
        for row in grid.cells
        for cell in row
        if cell.cell_type.name == "HERO"
    ]
    incomplete = [b for b in bridges if not b.complete and (b.x, b.y) not in hero_cells]
    if incomplete:
        # Target bridge with most progress (energy closest to 100 but not complete)
        target = max(incomplete, key=lambda b: b.energy)
        # If hero is adjacent, retreat
        for hx, hy in hero_cells:
            if abs(hx - surfer.x) <= 1 and abs(hy - surfer.y) <= 1:
                # Retreat to random empty cell
                empties = [
                    cell
                    for row in grid.cells
                    for cell in row
                    if cell.cell_type.name == "EMPTY"
                ]
                if empties:
                    cell = empties[0]
                    return ("move", cell.x, cell.y)
        return ("move", target.x, target.y)
    return ("wait",)
