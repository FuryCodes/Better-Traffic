# Dashboard Package

Real-time traffic monitoring and control dashboard for the traffic simulation system.

## Overview

This package contains all dashboard-related functionality for monitoring and controlling traffic simulations in real-time. It provides a graphical user interface for:

- Real-time traffic metrics visualization
- Interactive signal control
- Performance monitoring
- Simulation management

## Components

### 1. LiveDashboard (`live_dashboard.py`)
Main GUI application that provides:
- Real-time metrics display
- Interactive charts and graphs
- Simulation control panel
- Manual signal control buttons
- Scenario selection

### 2. MetricsCollector (`live_metrics.py`)
Real-time data collection and processing:
- Traffic state monitoring
- Performance metrics calculation
- Efficiency scoring
- Congestion level detection
- Historical data management

### 3. TraciManager (`traci_manager.py`)
SUMO simulation interface:
- SUMO connection management
- Traffic state extraction
- Simulation control
- Edge and lane monitoring

### 4. SignalController (`signal_controller.py`)
Intelligent traffic signal control:
- Adaptive signal timing
- Emergency vehicle detection
- Queue-based optimization
- Performance-based decisions

## Usage

### Running the Dashboard

```bash
# Basic usage
python dashboard/run_dashboard.py

# With custom parameters
python dashboard/run_dashboard.py --scenario tidal --duration 2000 --control-mode adaptive

# Available options
python dashboard/run_dashboard.py --help
```

### Programmatic Usage

```python
from dashboard import LiveDashboard, MetricsCollector, TraciManager

# Create dashboard
dashboard = LiveDashboard()

# Run dashboard
dashboard.run()
```

## Features

### Real-time Monitoring
- Live vehicle count tracking
- Average waiting time calculation
- Queue length monitoring
- Speed and efficiency metrics
- Congestion level detection

### Interactive Control
- Manual signal phase control
- Phase extension/skip functionality
- Scenario switching
- Real-time parameter adjustment

### Visualization
- Efficiency score charts
- Waiting time graphs
- Vehicle count trends
- Queue length monitoring
- Performance history

### Adaptive Control
- Intelligent signal timing
- Traffic-responsive decisions
- Emergency vehicle priority
- Performance optimization

## Configuration

The dashboard supports multiple traffic scenarios:
- **Uniform**: Balanced traffic flow
- **Tidal**: Morning/evening rush patterns
- **Asymmetric**: Uneven directional flow
- **Congested**: High-density traffic

Control modes:
- **Static**: Fixed timing patterns
- **Adaptive**: Intelligent optimization
- **Manual**: User-controlled signals

## Dependencies

- `tkinter` - GUI framework
- `matplotlib` - Chart visualization
- `traci` - SUMO interface
- `numpy` - Numerical computations
- `threading` - Concurrent operations

## File Structure

```
dashboard/
├── __init__.py              # Package initialization
├── README.md               # This file
├── run_dashboard.py        # Main entry point
├── live_dashboard.py       # Main GUI application
├── live_metrics.py         # Metrics collection
├── traci_manager.py        # SUMO interface
└── signal_controller.py    # Signal control logic
```

## Troubleshooting

### Common Issues

1. **SUMO not found**: Ensure SUMO is installed and in PATH
2. **Config file missing**: Check scenario configuration files exist
3. **GUI not starting**: Verify tkinter is available
4. **Metrics not updating**: Check traci connection status

### Debug Mode

Run with verbose output:
```bash
python dashboard/run_dashboard.py --debug
```

## Contributing

When adding new features to the dashboard:
1. Update the relevant module
2. Add tests if applicable
3. Update this README
4. Ensure backward compatibility
