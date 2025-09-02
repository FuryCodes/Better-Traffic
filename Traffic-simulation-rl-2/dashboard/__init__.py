#!/usr/bin/env python3
"""
Dashboard Package - Real-time traffic monitoring and control
==========================================================

This package contains all dashboard-related functionality for the traffic simulation system.

Modules:
- live_dashboard: Main dashboard GUI application
- live_metrics: Real-time metrics collection and processing
- traci_manager: SUMO simulation connection and management
- signal_controller: Intelligent traffic signal control
"""

from .live_dashboard import LiveDashboard
from .live_metrics import MetricsCollector, LiveMetrics
from .traci_manager import TraciManager, TrafficState, SimulationState
from .signal_controller import SignalController, SignalDecision, SignalPhase

__all__ = [
    'LiveDashboard',
    'MetricsCollector', 
    'LiveMetrics',
    'TraciManager',
    'TrafficState',
    'SimulationState',
    'SignalController',
    'SignalDecision',
    'SignalPhase'
]

__version__ = "1.0.0"
__author__ = "Traffic Simulation Team"
