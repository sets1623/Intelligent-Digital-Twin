# -----------------------------
# FIX: allow imports from parent folder
# -----------------------------
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# -----------------------------
# Normal imports
# -----------------------------
import matplotlib.pyplot as plt

from core.battery import Battery
from core.motor import Motor
from core.vehicle import Vehicle
from degradation.battery_aging import BatteryAging
from faults.fault_injector import FaultInjector
from diagnostics.rca_engine import RCAEngine   # ✅ ADD THIS

# -----------------------------
# Create system components
# -----------------------------
battery = Battery()
motor = Motor()
vehicle = Vehicle()

# Degradation model
aging = BatteryAging()

# Fault injection system
fault_system = FaultInjector(fault_time=10.0)

# RCA engine
rca = RCAEngine()   # ✅ ADD THIS

# -----------------------------
# Simulation settings
# -----------------------------
dt = 0.01
t_end = 20.0

time = []
battery_voltage = []
motor_torque = []
vehicle_speed = []
battery_resistance = []

power_demand = 30000  # 30 kW constant load

# -----------------------------
# Simulation loop
# -----------------------------
t = 0.0
while t < t_end:

    # 🔋 Battery aging update
    aging.update(battery, dt)

    # ⚠️ Fault injection check
    fault_system.check_and_inject(t, battery, motor)

    # Battery supplies power
    V_batt, I_batt = battery.supply_power(power_demand)

    # Electrical power to motor
    ac_power = V_batt * I_batt

    # Motor dynamics
    T_motor, omega = motor.step(ac_power, load_torque=0.0, dt=dt)

    # Vehicle dynamics
    v_speed, _ = vehicle.step(T_motor, dt)

    # 🧠 RCA analysis (STEP-4C)
    rca.analyze(t, V_batt, battery.internal_resistance)   # ✅ ADD THIS

    # Store results
    time.append(t)
    battery_voltage.append(V_batt)
    motor_torque.append(T_motor)
    vehicle_speed.append(v_speed)
    battery_resistance.append(battery.internal_resistance)

    t += dt

# -----------------------------
# Plot results
# -----------------------------
plt.figure(figsize=(10, 10))

plt.subplot(4, 1, 1)
plt.plot(time, battery_voltage)
plt.ylabel("Battery Voltage (V)")
plt.grid()

plt.subplot(4, 1, 2)
plt.plot(time, motor_torque)
plt.ylabel("Motor Torque (Nm)")
plt.grid()

plt.subplot(4, 1, 3)
plt.plot(time, vehicle_speed)
plt.ylabel("Vehicle Speed (m/s)")
plt.grid()

plt.subplot(4, 1, 4)
plt.plot(time, battery_resistance)
plt.ylabel("Battery Resistance (Ohm)")
plt.xlabel("Time (s)")
plt.grid()

plt.tight_layout()
plt.show()
