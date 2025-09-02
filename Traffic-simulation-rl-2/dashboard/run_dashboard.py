#!/usr/bin/env python3
"""
Dashboard Runner - Main entry point for the dashboard application
===============================================================

This script provides a convenient way to launch the traffic simulation dashboard.
"""

import sys
import os
import argparse
from pathlib import Path

# Add the parent directory to the path so we can import from the main project
sys.path.append(str(Path(__file__).parent.parent))

from dashboard import LiveDashboard

def main():
    """Main entry point for the dashboard application"""
    parser = argparse.ArgumentParser(description="Traffic Simulation Dashboard")
    parser.add_argument(
        "--scenario", 
        default="uniform",
        choices=["uniform", "tidal", "asymmetric", "congested"],
        help="Traffic scenario to simulate"
    )
    parser.add_argument(
        "--duration", 
        type=int, 
        default=1000,
        help="Simulation duration in steps"
    )
    parser.add_argument(
        "--control-mode", 
        default="adaptive",
        choices=["static", "adaptive", "manual"],
        help="Signal control mode"
    )
    parser.add_argument(
        "--update-interval", 
        type=int, 
        default=1000,
        help="Dashboard update interval in milliseconds"
    )
    
    args = parser.parse_args()
    
    print("🚦 Traffic Simulation Dashboard")
    print("=" * 40)
    print(f"Scenario: {args.scenario}")
    print(f"Duration: {args.duration} steps")
    print(f"Control Mode: {args.control_mode}")
    print(f"Update Interval: {args.update_interval}ms")
    print("=" * 40)
    
    try:
        # Create and run dashboard
        dashboard = LiveDashboard()
        
        # Set initial values
        dashboard.scenario_var.set(args.scenario)
        dashboard.duration_var.set(str(args.duration))
        dashboard.control_mode_var.set(args.control_mode)
        dashboard.update_interval = args.update_interval
        
        print("🎯 Starting dashboard...")
        dashboard.run()
        
    except KeyboardInterrupt:
        print("\n🛑 Dashboard stopped by user")
    except Exception as e:
        print(f"❌ Error running dashboard: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
