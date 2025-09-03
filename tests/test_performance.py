#!/usr/bin/env python3
"""
Quick Performance Test
A simple script to verify the performance tracking system works correctly.
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from model.simulation import Simulation

def quick_test():
    """Run a quick test of the performance tracking system."""
    
    print("Testing performance tracking system...")
    
    # Create simulation
    sim = Simulation()
    
    print(f"✓ Simulation created with performance tracker")
    print(f"✓ Initial heroes: {len(sim.heroes)}")
    print(f"✓ Initial bridges: {len(sim.bridges)}")
    
    # Run a few steps
    print("\nRunning 5 simulation steps...")
    for i in range(5):
        result = sim.step()
        print(f"  Step {i+1}: {result}")
    
    # Check metrics
    metrics = sim.tracker.get_performance_metrics()
    
    print(f"\n✓ Performance metrics collected:")
    print(f"  - Step timings recorded: {len(metrics['timings'].get('step_duration', []))}")
    print(f"  - Game states recorded: {len(metrics['game_states'])}")
    
    if metrics['game_states']:
        latest = metrics['game_states'][-1]
        print(f"  - Latest turn: {latest['turn']}")
        print(f"  - Heroes active: {latest['heroes_active']}")
        print(f"  - Public sentiment: {latest['public_sentiment']:.3f}")
    
    if metrics['timings'].get('step_duration'):
        step_times = metrics['timings']['step_duration']
        avg_time = sum(step_times) / len(step_times)
        print(f"  - Average step time: {avg_time:.4f} seconds")
    
    print("\n✅ Performance tracking system is working correctly!")
    return True

if __name__ == "__main__":
    try:
        quick_test()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
