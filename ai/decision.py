# Placeholder for hero and saboteur AI decision logic


def hero_decision(hero, grid, bridges, threats):
    # Advanced AI: prioritize damaged bridges, avoid threats, recharge if low
    if hero.energy < 20:
        # Seek HQ for recharge
        hq_cell = None
        for row in grid.cells:
            for cell in row:
                if cell.cell_type.name == 'HQ':
                    hq_cell = cell
                    break
        if hq_cell:
            return ('move', hq_cell.x, hq_cell.y)
    # Avoid threats (Silver Surfer, Galactus)
    threat_cells = [(t.x, t.y) for t in threats]
    # Find nearest damaged/incomplete bridge not near threat
    safe_bridges = [b for b in bridges if (b.x, b.y) not in threat_cells and (b.damaged or not b.complete)]
    if safe_bridges:
        target = min(safe_bridges, key=lambda b: abs(b.x - hero.x) + abs(b.y - hero.y))
        return ('move', target.x, target.y)
    # If no safe bridges, help teammate or recharge
    return ('wait',)


def surfer_decision(surfer, grid, bridges):
    # Advanced AI: target most critical bridge, avoid heroes
    incomplete = [b for b in bridges if not b.complete]
    if incomplete:
        # Target bridge with most progress (energy closest to 100 but not complete)
        target = max(incomplete, key=lambda b: b.energy)
        return ('move', target.x, target.y)
    return ('wait',)
