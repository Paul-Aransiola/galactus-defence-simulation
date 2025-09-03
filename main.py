from model.simulation import Simulation
from view.gui import Visualizer

if __name__ == "__main__":
    # Initialize simulation with performance tracking enabled
    sim = Simulation()
    
    # Start GUI with performance tracking enabled
    vis = Visualizer(sim)
    
    print("Galactus Defence Simulation Started")
    print("Performance tracking is enabled - metrics will be collected during gameplay")
    print("Close the window to see performance summary...")
    
    # Run the GUI
    vis.root.mainloop()
    
    # After GUI closes, show performance metrics and save data
    print("\n" + "="*50)
    print("PERFORMANCE SUMMARY")
    print("="*50)
    
    metrics = sim.tracker.get_performance_metrics()
    
    if metrics['timings'].get('step_duration'):
        step_times = metrics['timings']['step_duration']
        print(f"Total steps executed: {len(step_times)}")
        print(f"Average step time: {sum(step_times)/len(step_times):.4f} seconds")
        print(f"Fastest step: {min(step_times):.4f} seconds")
        print(f"Slowest step: {max(step_times):.4f} seconds")
    
    if metrics['game_states']:
        print(f"Total turns simulated: {len(metrics['game_states'])}")
        final_state = metrics['game_states'][-1]
        print(f"Final public sentiment: {final_state['public_sentiment']:.3f}")
        print(f"Final heroes active: {final_state['heroes_active']}")
        print(f"Final bridges intact: {final_state['bridges_intact']}")
    
    # Automatically save performance metrics to JSON file
    sim.tracker.save_metrics("gui_session_performance_metrics.json")
    
    print("\nPerformance data collection complete!")
