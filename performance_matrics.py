#!/usr/bin/env python3
"""
Performance Tracking Example
This script demonstrates how to run the Galactus Defence simulation
with performance tracking enabled and how to view the results.
"""

import sys
import os
import time

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from model.simulation import Simulation

def run_simulation_with_performance_tracking():
    """Run a complete simulation and display performance metrics."""
    
    print("=" * 60)
    print("GALACTUS DEFENCE SIMULATION - PERFORMANCE TRACKING")
    print("=" * 60)
    
    # Initialize simulation
    sim = Simulation()
    
    print(f"Starting simulation with {len(sim.heroes)} heroes...")
    print(f"Silver Surfer appears on turn: {sim.surfer_appears}")
    print(f"Galactus appears on turn: {sim.galactus_appears}")
    print()
    
    # Run simulation
    start_time = time.time()
    turn_count = 0
    max_turns = 100  # Prevent infinite loops
    
    while turn_count < max_turns:
        result = sim.step()
        turn_count += 1
        
        # Print progress every 10 turns
        if turn_count % 10 == 0:
            print(f"Turn {turn_count}: {len([h for h in sim.heroes if h.energy > 0])} heroes active, "
                  f"Public sentiment: {sim.public_sentiment:.2f}")
        
        # Check if simulation ended
        if result != "Continue":
            print(f"\nSimulation ended on turn {turn_count}: {result}")
            break
    
    total_time = time.time() - start_time
    
    # Display performance metrics
    print("\n" + "=" * 60)
    print("PERFORMANCE METRICS")
    print("=" * 60)
    
    # Get performance report
    metrics = sim.tracker.get_performance_metrics()
    
    print(f"Total simulation time: {total_time:.3f} seconds")
    print(f"Total turns executed: {turn_count}")
    print(f"Average time per turn: {total_time/turn_count:.4f} seconds")
    print()
    
    # Performance timings
    if 'step_duration' in metrics['timings']:
        step_times = metrics['timings']['step_duration']
        print(f"Step execution statistics:")
        print(f"  - Total steps measured: {len(step_times)}")
        print(f"  - Average step time: {sum(step_times)/len(step_times):.4f} seconds")
        print(f"  - Fastest step: {min(step_times):.4f} seconds")
        print(f"  - Slowest step: {max(step_times):.4f} seconds")
        print()
    
    # Game state metrics
    if metrics['game_states']:
        print("Game state progression:")
        for i, state in enumerate(metrics['game_states'][-5:], len(metrics['game_states'])-4):
            print(f"  Turn {state['turn']}: {state['heroes_active']} heroes, "
                  f"{state['bridges_intact']} bridges intact, "
                  f"sentiment {state['public_sentiment']:.2f}")
        print()
    
    # Final statistics
    final_state = metrics['game_states'][-1] if metrics['game_states'] else None
    if final_state:
        print("Final game state:")
        print(f"  - Heroes still active: {final_state['heroes_active']}")
        print(f"  - Bridges completed: {final_state['bridges_intact']}")
        print(f"  - Bridges damaged: {final_state['bridges_damaged']}")
        print(f"  - Public sentiment: {final_state['public_sentiment']:.2f}")
    
    print("\nPerformance tracking complete!")
    return sim.tracker

def run_multiple_simulations(num_runs=5):
    """Run multiple simulations to gather statistical data."""
    
    print(f"\n{'=' * 60}")
    print(f"RUNNING {num_runs} SIMULATIONS FOR STATISTICAL ANALYSIS")
    print(f"{'=' * 60}")
    
    all_metrics = []
    
    for run in range(num_runs):
        print(f"\nRun {run + 1}/{num_runs}...")
        
        sim = Simulation()
        
        turn_count = 0
        max_turns = 100
        
        while turn_count < max_turns:
            result = sim.step()
            turn_count += 1
            
            if result != "Continue":
                break
        
        metrics = sim.tracker.get_performance_metrics()
        all_metrics.append({
            'turns': turn_count,
            'result': result,
            'step_times': metrics['timings'].get('step_duration', []),
            'final_sentiment': metrics['game_states'][-1]['public_sentiment'] if metrics['game_states'] else 0
        })
        
        print(f"  - Completed in {turn_count} turns: {result}")
    
    # Statistical analysis
    print(f"\n{'=' * 60}")
    print("STATISTICAL ANALYSIS")
    print(f"{'=' * 60}")
    
    total_turns = [m['turns'] for m in all_metrics]
    avg_step_times = [sum(m['step_times'])/len(m['step_times']) if m['step_times'] else 0 for m in all_metrics]
    final_sentiments = [m['final_sentiment'] for m in all_metrics]
    
    print(f"Average turns per simulation: {sum(total_turns)/len(total_turns):.1f}")
    print(f"Average step execution time: {sum(avg_step_times)/len(avg_step_times):.4f} seconds")
    print(f"Average final public sentiment: {sum(final_sentiments)/len(final_sentiments):.3f}")
    
    success_rate = len([m for m in all_metrics if "Success" in m['result']]) / len(all_metrics)
    print(f"Mission success rate: {success_rate:.1%}")
    
    return all_metrics

if __name__ == "__main__":
    print("Choose an option:")
    print("1. Run single simulation with detailed performance tracking")
    print("2. Run multiple simulations for statistical analysis")
    print("3. Both")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice in ['1', '3']:
        tracker = run_simulation_with_performance_tracking()
    
    if choice in ['2', '3']:
        stats = run_multiple_simulations()
    
    print(f"\n{'=' * 60}")
    print("PERFORMANCE ANALYSIS COMPLETE")
    print(f"{'=' * 60}")
