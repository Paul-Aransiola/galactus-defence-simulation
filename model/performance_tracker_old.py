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
            print(f"Game progression:")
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


# Legacy support for the original implementation
class LegacyPerformanceTracker:
    """Legacy performance tracker for backwards compatibility."""
    
    def __init__(self):
        self.start_time = None
        self.metrics = {
            'simulation_runs': 0,
            'hero_survival_data': [],
            'bridge_protection_data': [],
            'energy_efficiency_data': [],
            'response_times': [],
            'civilian_rescue_data': []
        }
        self.current_run = {}
    
    def start_simulation(self, initial_heroes, initial_bridges, initial_civilians):
        """Initialize metrics for a new simulation run."""
        self.start_time = time.time()
        self.current_run = {
            'start_time': datetime.now().isoformat(),
            'initial_heroes': initial_heroes,
            'initial_bridges': initial_bridges, 
            'initial_civilians': initial_civilians,
            'heroes_alive': initial_heroes,
            'bridges_intact': initial_bridges,
            'civilians_saved': 0,
            'total_energy_spent': 0,
            'total_movements': 0,
            'ui_response_times': []
        }
    
    def record_hero_defeat(self):
        """Record when a hero is defeated."""
        if 'heroes_alive' in self.current_run:
            self.current_run['heroes_alive'] -= 1
    
    def record_bridge_damage(self):
        """Record when a bridge is damaged."""
        if 'bridges_intact' in self.current_run:
            self.current_run['bridges_intact'] -= 1
    
    def record_civilian_rescue(self):
        """Record when a civilian is rescued."""
        if 'civilians_saved' in self.current_run:
            self.current_run['civilians_saved'] += 1
    
    def record_energy_expenditure(self, amount):
        """Record energy expenditure."""
        if 'total_energy_spent' in self.current_run:
            self.current_run['total_energy_spent'] += amount
    
    def record_movement(self):
        """Record a movement action."""
        if 'total_movements' in self.current_run:
            self.current_run['total_movements'] += 1
    
    def record_ui_response_time(self, start_time, end_time):
        """Record UI response time."""
        response_time = end_time - start_time
        if 'ui_response_times' in self.current_run:
            self.current_run['ui_response_times'].append(response_time)
    
    def end_simulation(self):
        """Finalize current simulation run and compile metrics."""
        if not self.start_time:
            return
            
        end_time = time.time()
        simulation_duration = end_time - self.start_time
        
        # Calculate derived metrics
        energy_efficiency = 0
        if self.current_run.get('total_energy_spent', 0) > 0:
            energy_efficiency = self.current_run.get('civilians_saved', 0) / self.current_run['total_energy_spent']
        
        hero_survival_rate = 0
        if self.current_run.get('initial_heroes', 0) > 0:
            hero_survival_rate = self.current_run.get('heroes_alive', 0) / self.current_run['initial_heroes']
        
        bridge_protection_rate = 0
        if self.current_run.get('initial_bridges', 0) > 0:
            bridge_protection_rate = self.current_run.get('bridges_intact', 0) / self.current_run['initial_bridges']
        
        avg_response_time = 0
        response_times = self.current_run.get('ui_response_times', [])
        if response_times:
            avg_response_time = sum(response_times) / len(response_times)
        
        # Store final metrics
        run_summary = {
            'simulation_duration': simulation_duration,
            'hero_survival_rate': hero_survival_rate,
            'bridge_protection_rate': bridge_protection_rate,
            'energy_efficiency': energy_efficiency,
            'avg_response_time': avg_response_time,
            'total_movements': self.current_run.get('total_movements', 0),
            'civilians_saved': self.current_run.get('civilians_saved', 0)
        }
        
        # Append to historical data
        self.metrics['simulation_runs'] += 1
        self.metrics['hero_survival_data'].append(hero_survival_rate)
        self.metrics['bridge_protection_data'].append(bridge_protection_rate)
        self.metrics['energy_efficiency_data'].append(energy_efficiency)
        self.metrics['response_times'].append(avg_response_time)
        self.metrics['civilian_rescue_data'].append(self.current_run.get('civilians_saved', 0))
        
        return run_summary
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get comprehensive performance analysis."""        
        def safe_avg(data_list):
            return sum(data_list) / len(data_list) if data_list else 0
        
        def safe_min_max(data_list):
            if not data_list:
                return 0, 0
            return min(data_list), max(data_list)
        
        # Calculate aggregate statistics
        avg_hero_survival = safe_avg(self.metrics['hero_survival_data'])
        min_hero_survival, max_hero_survival = safe_min_max(self.metrics['hero_survival_data'])
        
        avg_bridge_protection = safe_avg(self.metrics['bridge_protection_data'])
        min_bridge_protection, max_bridge_protection = safe_min_max(self.metrics['bridge_protection_data'])
        
        avg_energy_efficiency = safe_avg(self.metrics['energy_efficiency_data'])
        min_energy_efficiency, max_energy_efficiency = safe_min_max(self.metrics['energy_efficiency_data'])
        
        avg_response_time = safe_avg(self.metrics['response_times'])
        min_response_time, max_response_time = safe_min_max(self.metrics['response_times'])
        
        total_civilians_saved = sum(self.metrics['civilian_rescue_data'])
        avg_civilians_per_run = safe_avg(self.metrics['civilian_rescue_data'])
        
        return {
            'total_simulations': self.metrics['simulation_runs'],
            'hero_survival_stats': {
                'average': avg_hero_survival,
                'minimum': min_hero_survival,
                'maximum': max_hero_survival
            },
            'bridge_protection_stats': {
                'average': avg_bridge_protection,
                'minimum': min_bridge_protection,
                'maximum': max_bridge_protection
            },
            'energy_efficiency_stats': {
                'average': avg_energy_efficiency,
                'minimum': min_energy_efficiency,
                'maximum': max_energy_efficiency
            },
            'response_time_stats': {
                'average': avg_response_time,
                'minimum': min_response_time,
                'maximum': max_response_time
            },
            'civilian_rescue_stats': {
                'total_saved': total_civilians_saved,
                'average_per_run': avg_civilians_per_run
            }
        }
    
    def save_metrics(self, filename="performance_metrics.json"):
        """Save collected metrics to file."""
        try:
            with open(filename, 'w') as f:
                json.dump({
                    'raw_metrics': self.metrics,
                    'performance_summary': self.get_performance_summary()
                }, f, indent=2)
            print(f"Performance metrics saved to {filename}")
        except Exception as e:
            print(f"Error saving performance metrics: {e}")
    
    def print_summary(self):
        """Print a human-readable performance summary."""
        summary = self.get_performance_summary()
        
        print("\n" + "="*60)
        print("PERFORMANCE ANALYSIS SUMMARY")
        print("="*60)
        print(f"Total Simulations Run: {summary['total_simulations']}")
        print()        
        print("Hero Survival Analysis:")
        hero_stats = summary['hero_survival_stats']
        print(f"  Average Survival Rate: {hero_stats['average']:.1%}")
        print(f"  Best Performance: {hero_stats['maximum']:.1%}")
        print(f"  Worst Performance: {hero_stats['minimum']:.1%}")
        print()        
        print("Bridge Protection Analysis:")
        bridge_stats = summary['bridge_protection_stats']
        print(f"  Average Protection Rate: {bridge_stats['average']:.1%}")
        print(f"  Best Performance: {bridge_stats['maximum']:.1%}")
        print(f"  Worst Performance: {bridge_stats['minimum']:.1%}")
        print()        
        print("Energy Efficiency Analysis:")
        energy_stats = summary['energy_efficiency_stats']
        print(f"  Average Efficiency: {energy_stats['average']:.3f} civilians/energy")
        print(f"  Best Efficiency: {energy_stats['maximum']:.3f} civilians/energy")
        print(f"  Worst Efficiency: {energy_stats['minimum']:.3f} civilians/energy")
        print()        
        print("Response Time Analysis:")
        response_stats = summary['response_time_stats']
        print(f"  Average Response Time: {response_stats['average']:.4f} seconds")
        print(f"  Fastest Response: {response_stats['minimum']:.4f} seconds")
        print(f"  Slowest Response: {response_stats['maximum']:.4f} seconds")
        print()        
        print("Civilian Rescue Analysis:")
        rescue_stats = summary['civilian_rescue_stats']
        print(f"  Total Civilians Saved: {rescue_stats['total_saved']}")
        print(f"  Average per Simulation: {rescue_stats['average_per_run']:.1f}")
        print()

import time
import json
from datetime import datetime
from typing import Dict, List, Any


class PerformanceTracker:
    """Tracks and analyzes simulation performance metrics."""
    
    def __init__(self):
        self.start_time = None
        self.metrics = {
            'simulation_runs': 0,
            'hero_survival_data': [],
            'bridge_protection_data': [],
            'energy_efficiency_data': [],
            'response_times': [],
            'civilian_rescue_data': []
        }
        self.current_run = {}
    
    def start_simulation(self, initial_heroes, initial_bridges, initial_civilians):
        """Initialize metrics for a new simulation run."""
        self.start_time = time.time()
        self.current_run = {
            'start_time': datetime.now().isoformat(),
            'initial_heroes': initial_heroes,
            'initial_bridges': initial_bridges, 
            'initial_civilians': initial_civilians,
            'heroes_alive': initial_heroes,
            'bridges_intact': initial_bridges,
            'civilians_saved': 0,
            'total_energy_spent': 0,
            'total_movements': 0,
            'ui_response_times': []
        }
    
    def record_hero_defeat(self):
        """Record when a hero is defeated."""
        if 'heroes_alive' in self.current_run:
            self.current_run['heroes_alive'] -= 1
    
    def record_bridge_damage(self):
        """Record when a bridge is damaged."""
        if 'bridges_intact' in self.current_run:
            self.current_run['bridges_intact'] -= 1
    
    def record_civilian_rescue(self):
        """Record when a civilian is rescued."""
        if 'civilians_saved' in self.current_run:
            self.current_run['civilians_saved'] += 1
    
    def record_energy_expenditure(self, amount):
        """Record energy usage."""
        if 'total_energy_spent' in self.current_run:
            self.current_run['total_energy_spent'] += amount
    
    def record_movement(self):
        """Record hero movement for efficiency calculation."""
        if 'total_movements' in self.current_run:
            self.current_run['total_movements'] += 1
    
    def record_ui_response_time(self, start_time, end_time):
        """Record UI response time in milliseconds."""
        response_time = (end_time - start_time) * 1000
        if 'ui_response_times' in self.current_run:
            self.current_run['ui_response_times'].append(response_time)
    
    def end_simulation(self):
        """Finalize metrics for the current simulation run."""
        if not self.current_run:
            return
        
        # Calculate survival rate
        survival_rate = (self.current_run['heroes_alive'] / 
                        self.current_run['initial_heroes']) * 100
        
        # Calculate bridge protection rate
        protection_rate = (self.current_run['bridges_intact'] / 
                          self.current_run['initial_bridges']) * 100
        
        # Calculate civilian rescue rate
        rescue_rate = (self.current_run['civilians_saved'] / 
                      self.current_run['initial_civilians']) * 100
        
        # Calculate energy efficiency (lower is better)
        energy_efficiency = (self.current_run['total_energy_spent'] / 
                           max(1, self.current_run['total_movements']))
        
        # Store results
        self.metrics['hero_survival_data'].append(survival_rate)
        self.metrics['bridge_protection_data'].append(protection_rate)
        self.metrics['civilian_rescue_data'].append(rescue_rate)
        self.metrics['energy_efficiency_data'].append(energy_efficiency)
        
        if self.current_run['ui_response_times']:
            avg_response = sum(self.current_run['ui_response_times']) / len(self.current_run['ui_response_times'])
            self.metrics['response_times'].append(avg_response)
        
        self.metrics['simulation_runs'] += 1
        
        # Reset for next run
        self.current_run = {}
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Generate comprehensive performance summary."""
        if self.metrics['simulation_runs'] == 0:
            return {"error": "No simulation data available"}
        
        def safe_avg(data_list):
            return sum(data_list) / len(data_list) if data_list else 0
        
        def safe_min_max(data_list):
            if not data_list:
                return 0, 0
            return min(data_list), max(data_list)
        
        summary = {
            'total_runs': self.metrics['simulation_runs'],
            'hero_survival': {
                'average': safe_avg(self.metrics['hero_survival_data']),
                'min': safe_min_max(self.metrics['hero_survival_data'])[0],
                'max': safe_min_max(self.metrics['hero_survival_data'])[1]
            },
            'bridge_protection': {
                'average': safe_avg(self.metrics['bridge_protection_data']),
                'min': safe_min_max(self.metrics['bridge_protection_data'])[0],
                'max': safe_min_max(self.metrics['bridge_protection_data'])[1]
            },
            'civilian_rescue': {
                'average': safe_avg(self.metrics['civilian_rescue_data']),
                'min': safe_min_max(self.metrics['civilian_rescue_data'])[0],
                'max': safe_min_max(self.metrics['civilian_rescue_data'])[1]
            },
            'energy_efficiency': {
                'average': safe_avg(self.metrics['energy_efficiency_data']),
                'min': safe_min_max(self.metrics['energy_efficiency_data'])[0],
                'max': safe_min_max(self.metrics['energy_efficiency_data'])[1]
            },
            'response_time_ms': {
                'average': safe_avg(self.metrics['response_times']),
                'min': safe_min_max(self.metrics['response_times'])[0],
                'max': safe_min_max(self.metrics['response_times'])[1]
            }
        }
        
        return summary
    
    def save_metrics(self, filename="performance_metrics.json"):
        """Save metrics to file for analysis."""
        with open(filename, 'w') as f:
            json.dump({
                'metrics': self.metrics,
                'summary': self.get_performance_summary(),
                'export_time': datetime.now().isoformat()
            }, f, indent=2)
    
    def print_summary(self):
        """Print formatted performance summary."""
        summary = self.get_performance_summary()
        
        print("\n" + "="*50)
        print("GALACTUS DEFENCE PERFORMANCE SUMMARY")
        print("="*50)
        print(f"Total Simulation Runs: {summary['total_runs']}")
        print("\nHero Survival Rate:")
        print(f"  Average: {summary['hero_survival']['average']:.1f}%")
        print(f"  Range: {summary['hero_survival']['min']:.1f}% - {summary['hero_survival']['max']:.1f}%")
        
        print("\nBridge Protection Rate:")
        print(f"  Average: {summary['bridge_protection']['average']:.1f}%")
        print(f"  Range: {summary['bridge_protection']['min']:.1f}% - {summary['bridge_protection']['max']:.1f}%")
        
        print("\nCivilian Rescue Rate:")
        print(f"  Average: {summary['civilian_rescue']['average']:.1f}%")
        print(f"  Range: {summary['civilian_rescue']['min']:.1f}% - {summary['civilian_rescue']['max']:.1f}%")
        
        print("\nEnergy Efficiency (energy/movement):")
        print(f"  Average: {summary['energy_efficiency']['average']:.2f}")
        print(f"  Range: {summary['energy_efficiency']['min']:.2f} - {summary['energy_efficiency']['max']:.2f}")
        
        print("\nUI Response Time:")
        print(f"  Average: {summary['response_time_ms']['average']:.1f}ms")
        print(f"  Range: {summary['response_time_ms']['min']:.1f}ms - {summary['response_time_ms']['max']:.1f}ms")
        print("="*50)


# Example usage in simulation:
"""
# In your simulation class:
from performance_tracker import PerformanceTracker

class Simulation:
    def __init__(self):
        self.tracker = PerformanceTracker()
        # ... existing code ...
    
    def start(self):
        hero_count = len(self.heroes)
        bridge_count = len(self.bridges)
        civilian_count = self.count_civilians()
        self.tracker.start_simulation(hero_count, bridge_count, civilian_count)
        # ... existing code ...
    
    def move_hero(self, hero, x, y):
        start_time = time.time()
        # ... movement logic ...
        end_time = time.time()
        
        self.tracker.record_movement()
        self.tracker.record_energy_expenditure(1)  # Assuming 1 energy per move
        self.tracker.record_ui_response_time(start_time, end_time)
    
    def hero_defeated(self, hero):
        self.tracker.record_hero_defeat()
        # ... existing defeat logic ...
    
    def bridge_damaged(self, bridge):
        self.tracker.record_bridge_damage()
        # ... existing damage logic ...
    
    def civilian_saved(self, civilian):
        self.tracker.record_civilian_rescue()
        # ... existing rescue logic ...
    
    def end_simulation(self):
        self.tracker.end_simulation()
        self.tracker.print_summary()
        self.tracker.save_metrics()
"""
