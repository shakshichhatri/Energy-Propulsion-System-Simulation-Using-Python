# Energy Propulsion System Simulation Using Python

A physics-based simulation of a rocket's flight trajectory using propulsion system dynamics, including thrust, drag, and gravitational forces.

## Project Description

This project simulates the flight of a rocket from launch until it returns to ground level. It models the energy propulsion system with realistic physics calculations including:
- Thrust generation from fuel combustion
- Atmospheric drag forces
- Gravitational acceleration
- Fuel consumption over time

The simulation provides detailed analysis of rocket performance and visualizes the results through graphs and animation.

## Features

- **Realistic Physics Simulation**: Incorporates thrust, drag, and gravity in motion calculations
- **User Input Control**: Customizable fuel mass, burn rate, exhaust velocity, and rocket dry mass
- **Real-time Tracking**: Records height, velocity, and time data throughout the flight
- **Data Visualization**: 
  - Height vs Time graph
  - Velocity vs Time graph
  - Real-time rocket animation showing flight path
- **Performance Metrics**: Outputs maximum height, maximum velocity, and total flight time

## Requirements

```
matplotlib
```

Install via pip:
```bash
pip install matplotlib
```

## Project Structure

### Classes

#### `PropulsionSystem`
Manages the rocket's fuel and thrust generation.

**Attributes:**
- `fuel_mass` (float): Current fuel mass in kg
- `burn_rate` (float): Fuel consumption rate in kg/s
- `exhaust_velocity` (float): Velocity of expelled exhaust in m/s

**Methods:**
- `thrust()`: Calculate current thrust force (N)
- `burn(dt)`: Consume fuel over time interval dt

#### `Rocket`
Simulates the rocket's motion and dynamics.

**Attributes:**
- `dry_mass` (float): Rocket mass without fuel in kg
- `propulsion` (PropulsionSystem): Propulsion system instance
- `velocity` (float): Current velocity in m/s
- `height` (float): Current altitude in m
- Physics constants:
  - `g`: Gravitational acceleration (9.81 m/s²)
  - `Cd`: Drag coefficient (0.5)
  - `rho`: Air density (1.225 kg/m³)
  - `A`: Cross-sectional area (1.0 m²)

**Methods:**
- `total_mass()`: Calculate total rocket mass (dry mass + fuel)
- `drag_force()`: Calculate atmospheric drag force
- `step(dt)`: Advance simulation by time interval dt

## Physics Equations

The simulation uses standard aerodynamics and mechanics equations:

**Thrust:**
$$F_{thrust} = \dot{m} \cdot v_e$$
where $\dot{m}$ is burn rate and $v_e$ is exhaust velocity

**Drag Force:**
$$F_{drag} = \frac{1}{2} \rho v^2 C_d A$$
where $\rho$ is air density, $v$ is velocity, $C_d$ is drag coefficient, and $A$ is cross-sectional area

**Net Acceleration:**
$$a = \frac{F_{thrust}}{m} - g + \frac{F_{drag}}{m}$$

**Kinematics:**
$$v_{t+1} = v_t + a \cdot dt$$
$$h_{t+1} = h_t + v_t \cdot dt$$

## How to Run

1. Run the script:
```bash
python project.py
```

2. Enter the requested parameters:
   - Fuel mass (kg)
   - Burn rate (kg/s)
   - Exhaust velocity (m/s)
   - Dry mass of rocket (kg)

3. The simulation will:
   - Execute the flight simulation
   - Display results (max height, max velocity, total flight time)
   - Show three visualization windows:
     - Height vs Time graph
     - Velocity vs Time graph
     - Rocket flight animation

## Example Input

```
=== Energy Propulsion System Simulation ===
Enter fuel mass (kg): 100
Enter burn rate (kg/s): 5
Enter exhaust velocity (m/s): 3000
Enter dry mass of rocket (kg): 50
```

## Example Output

```
=== Simulation Results ===
Maximum Height: 1523.45 m
Maximum Velocity: 234.67 m/s
Total Flight Time: 45.23 s
```

## Simulation Details

- **Time Step**: 0.1 seconds (dt = 0.1 s)
- **Termination Condition**: Simulation stops when rocket returns to ground level (height ≤ 0) after 1 second of flight
- **Data Collection**: Height, velocity, and time are recorded for each time step

## Visualization

The animation shows:
- X-axis: Fixed horizontal position (simplified 2D view)
- Y-axis: Rocket altitude
- Red dot: Rocket position at each frame
- Frame update interval: 50 milliseconds

## Physical Assumptions

1. Earth's gravity is constant at 9.81 m/s²
2. Air density is constant at 1.225 kg/m³ (sea level approximation)
3. Rocket has a fixed cross-sectional area of 1.0 m²
4. Drag coefficient is constant at 0.5
5. Exhaust velocity is constant throughout combustion
6. No rotation or attitude effects considered
7. One-dimensional vertical motion (height axis dominant)

## License

This project is available on GitHub: [Energy-Propulsion-System-Simulation-Using-Python](https://github.com/shakshichhatri/Energy-Propulsion-System-Simulation-Using-Python)

## Author

Developed for educational purposes to demonstrate physics simulation and visualization using Python.
