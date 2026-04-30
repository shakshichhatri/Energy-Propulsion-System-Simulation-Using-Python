import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# -------------------------------
# Propulsion System Class
# -------------------------------
class PropulsionSystem:
    def __init__(self, fuel_mass, burn_rate, exhaust_velocity):
        self.fuel_mass = fuel_mass
        self.burn_rate = burn_rate
        self.exhaust_velocity = exhaust_velocity

    def thrust(self):
        return self.burn_rate * self.exhaust_velocity

    def burn(self, dt):
        if self.fuel_mass > 0:
            fuel_used = self.burn_rate * dt
            self.fuel_mass -= fuel_used
            if self.fuel_mass < 0:
                self.fuel_mass = 0


# -------------------------------
# Rocket Class
# -------------------------------
class Rocket:
    def __init__(self, dry_mass, propulsion):
        self.dry_mass = dry_mass
        self.propulsion = propulsion
        self.velocity = 0
        self.height = 0

        # constants
        self.g = 9.81
        self.Cd = 0.5
        self.rho = 1.225
        self.A = 1.0

    def total_mass(self):
        return self.dry_mass + self.propulsion.fuel_mass

    def drag_force(self):
        return 0.5 * self.Cd * self.rho * self.A * self.velocity**2

    def step(self, dt):
        if self.propulsion.fuel_mass > 0:
            thrust = self.propulsion.thrust()
        else:
            thrust = 0

        drag = self.drag_force()
        mass = self.total_mass()

        # drag direction (opposes velocity)
        drag_direction = -1 if self.velocity > 0 else 1

        acceleration = (thrust / mass) - self.g + (drag_direction * drag / mass)

        self.velocity += acceleration * dt
        self.height += self.velocity * dt

        self.propulsion.burn(dt)

        return self.height, self.velocity


# -------------------------------
# USER INPUT
# -------------------------------
print("=== Energy Propulsion System Simulation ===")

fuel_mass = float(input("Enter fuel mass (kg): "))
burn_rate = float(input("Enter burn rate (kg/s): "))
exhaust_velocity = float(input("Enter exhaust velocity (m/s): "))
dry_mass = float(input("Enter dry mass of rocket (kg): "))

# -------------------------------
# INITIALIZATION
# -------------------------------
propulsion = PropulsionSystem(fuel_mass, burn_rate, exhaust_velocity)
rocket = Rocket(dry_mass, propulsion)

# -------------------------------
# SIMULATION LOOP
# -------------------------------
dt = 0.1
time = 0

time_data = []
height_data = []
velocity_data = []

max_height = 0
max_velocity = 0

while True:
    h, v = rocket.step(dt)

    time_data.append(time)
    height_data.append(h)
    velocity_data.append(v)

    max_height = max(max_height, h)
    max_velocity = max(max_velocity, abs(v))

    time += dt

    # stop when rocket hits ground
    if h <= 0 and time > 1:
        break

# -------------------------------
# OUTPUT RESULTS
# -------------------------------
print("\n=== Simulation Results ===")
print(f"Maximum Height: {max_height:.2f} m")
print(f"Maximum Velocity: {max_velocity:.2f} m/s")
print(f"Total Flight Time: {time:.2f} s")

# -------------------------------
# PLOT GRAPHS
# -------------------------------
plt.figure()
plt.plot(time_data, height_data)
plt.title("Height vs Time")
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.grid()

plt.figure()
plt.plot(time_data, velocity_data)
plt.title("Velocity vs Time")
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.grid()

# -------------------------------
# ANIMATION (FIXED)
# -------------------------------
fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, max(height_data) * 1.2)

ax.set_title("Rocket Animation")
ax.set_xlabel("X Position")
ax.set_ylabel("Height")

rocket_dot, = ax.plot([], [], 'ro', markersize=8)

def update(frame):
    x = [5]  # must be list
    y = [height_data[frame]]  # must be list
    rocket_dot.set_data(x, y)
    return rocket_dot,

ani = FuncAnimation(fig, update, frames=len(height_data), interval=50)

plt.show()