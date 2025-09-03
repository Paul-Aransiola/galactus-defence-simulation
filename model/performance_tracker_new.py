"""
Performance Metrics Tracking System for Galactus Defence Simulation
This module provides real-time performance monitoring and data collection.
"""

import time
import json
from datetime import datetime
from typing import Dict, List, Any


class PerformanceTracker:
    """Tracks and analyzes simulation performance metrics."""
    
    def __init__(self):
        self.start_time = None
        self.timings = {}
        self.game_states = []
        
    def start_timer(self, timer_name):
        """Start a named timer and return the start time."""
        return time.time()
        
    def end_timer(self, timer_name, start_time):
        """End a named timer and record the duration."""
        duration = time.time() - start_time
        if timer_name not in self.timings:
            self.timings[timer_name] = []
        self.timings[timer_name].append(duration)
        
    def record_turn_metrics(self, turn, heroes_active, bridges_intact, bridges_damaged, public_sentiment):
        """Record game state metrics for the current turn."""
        self.game_states.append({
            'turn': turn,
            'heroes_active': heroes_active,
            'bridges_intact': bridges_intact,
            'bridges_damaged': bridges_damaged,
            'public_sentiment': public_sentiment,
            'timestamp': time.time()
        })
        
    def get_performance_metrics(self):
        """Get all collected performance metrics."""
        return {
            'timings': self.timings,
            'game_states': self.game_states
        }
        
    def print_summary(self):
        """Print a summary of performance metrics."""
        metrics = self.get_performance_metrics()
        
        print("Performance Summary:")
        print("=" * 40)
        
        if 'step_duration' in metrics['timings']:
            step_times = metrics['timings']['step_duration']
            print(f"Step execution statistics:")
            print(f"  Total steps: {len(step_times)}")
            print(f"  Average time: {sum(step_times)/len(step_times):.4f}s")
            print(f"  Min time: {min(step_times):.4f}s")
            print(f"  Max time: {max(step_times):.4f}s")
        
        if metrics['game_states']:
            print(f"\nGame progression:")
            print(f"  Total turns: {len(metrics['game_states'])}")
            final_state = metrics['game_states'][-1]
            print(f"  Final sentiment: {final_state['public_sentiment']:.3f}")
            print(f"  Final heroes: {final_state['heroes_active']}")
            print(f"  Final bridges: {final_state['bridges_intact']}")
            
    def save_metrics(self, filename="performance_metrics.json"):
        """Save metrics to a JSON file."""
        try:
            with open(filename, 'w') as f:
                json.dump(self.get_performance_metrics(), f, indent=2)
            print(f"Metrics saved to {filename}")
        except Exception as e:
            print(f"Error saving metrics: {e}")
