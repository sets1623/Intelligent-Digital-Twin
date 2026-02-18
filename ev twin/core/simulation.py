import matplotlib.pyplot as plt

from core.battery import Battery
from core.motor import Motor
from core.vehicle import Vehicle

# -----------------------------
# Create system components
# -----------------------------
battery = Battery()
motor = Motor()
vehicle = Vehicle()

# -----------------------------
# Simulation settings
# -----------------------------
dt = 0.01           # time step (s)
t_end = 20.0        # total simulation time (s)
time = []

battery_voltage = []
motor_torque = []
motor_speed = []
vehicle_speed = []

# Power demand (constant for now)
power_demand = 30000   # 30 kW

# -----------------------------
# Simulation loop
# -----------------------------
t = 0.0
while t < t_end:
    # Battery supplies power
    V_batt, I_batt = battery.supply_power(power_demand)

    # Inverter assumed ideal for now
    ac_power = V_batt * I_batt

    # Vehicle load torque (from last step)
    load_torque = 0.0
    if motor.speed > 1.0:
        load_torque = vehicle.mass * 0.01

    # Motor dynamics
    T_motor, omega = motor.step(ac_power, load_torque, dt)

    # Vehicle dynamics
    v_speed, _ = vehicle.step(T_motor, dt)

    # Store data
    time.append(t)
    battery_voltage.append(V_batt)
    motor_torque.append(T_motor)
    motor_speed.append(omega)
    vehicle_speed.append(v_speed)

    t += dt

# -----------------------------
# Plot results
# -----------------------------
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(time, battery_voltage)
plt.ylabel("Battery Voltage (V)")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(time, motor_torque)
plt.ylabel("Motor Torque (Nm)")
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(time, vehicle_speed)
plt.ylabel("Vehicle Speed (m/s)")
plt.xlabel("Time (s)")
plt.grid()

plt.tight_layout()
plt.show()
