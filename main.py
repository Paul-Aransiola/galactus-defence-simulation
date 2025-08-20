from core.simulation import Simulation

if __name__ == "__main__":
    sim = Simulation()
    result = None
    while not result:
        status = sim.step()
        print(f"Turn {sim.turn}: {status}")
        if status != "Continue":
            print(status)
            break
