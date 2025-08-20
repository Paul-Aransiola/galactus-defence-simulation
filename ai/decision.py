# Placeholder for hero and saboteur AI decision logic


from ai.pathfinding import a_star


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
            path = a_star((hero.x, hero.y), (hq_cell.x, hq_cell.y), grid)
            if path and len(path) > 1:
                return ("move", path[1][0], path[1][1])
    # Avoid threats (Silver Surfer, Galactus)
    threat_cells = [(t.x, t.y) for t in threats]
    # Threat prediction for Reed Richards: avoid predicted threat next step
    if hasattr(hero, "abilities") and "predict_threats" in hero.abilities and threats:
        # Predict threat next move (assume threats move toward bridges)
        predicted = []
        for t in threats:
            if hasattr(t, "target_bridge") and t.target_bridge:
                tx, ty = t.target_bridge.x, t.target_bridge.y
                dx = tx - t.x
                dy = ty - t.y
                px, py = (
                    t.x + (1 if dx > 0 else -1 if dx < 0 else 0),
                    t.y + (1 if dy > 0 else -1 if dy < 0 else 0),
                )
                predicted.append((px % grid.width, py % grid.height))
        threat_cells += predicted
    # Find bridges that need multiple heroes (simulate complex repairs)
    complex_bridges = [b for b in bridges if b.damaged and b.energy < 50]
    if complex_bridges:
        # Collaborate: move to same bridge as another hero if not already there
        for b in complex_bridges:
            # If another hero is present, move to help
            cell = grid.get_cell(b.x, b.y)
            if (
                cell.entity
                and hasattr(cell.entity, "name")
                and cell.entity.name != hero.name
            ):
                path = a_star((hero.x, hero.y), (b.x, b.y), grid)
                if path and len(path) > 1:
                    return ("move", path[1][0], path[1][1])
    # Find nearest safe bridge
    safe_bridges = [
        b
        for b in bridges
        if (b.x, b.y) not in threat_cells and (b.damaged or not b.complete)
    ]
    if safe_bridges:
        target = min(safe_bridges, key=lambda b: abs(b.x - hero.x) + abs(b.y - hero.y))
        path = a_star((hero.x, hero.y), (target.x, target.y), grid)
        if path and len(path) > 1:
            return ("move", path[1][0], path[1][1])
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
                    path = a_star((surfer.x, surfer.y), (cell.x, cell.y), grid)
                    if path and len(path) > 1:
                        return ("move", path[1][0], path[1][1])
        path = a_star((surfer.x, surfer.y), (target.x, target.y), grid)
        if path and len(path) > 1:
            return ("move", path[1][0], path[1][1])
    return ("wait",)
