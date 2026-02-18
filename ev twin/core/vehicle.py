import math

class Vehicle:
    """
    Simple longitudinal vehicle dynamics model
    - Mass
    - Rolling resistance
    - Aerodynamic drag
    """

    def __init__(self,
                 mass=1500.0,        # kg
                 wheel_radius=0.3,   # m
                 rolling_coeff=0.015,
                 drag_coeff=0.29,
                 frontal_area=2.2,
                 air_density=1.225):

        self.mass = mass
        self.wheel_radius = wheel_radius
        self.rolling_coeff = rolling_coeff
        self.drag_coeff = drag_coeff
        self.frontal_area = frontal_area
        self.air_density = air_density

        self.speed = 0.0  # m/s

    def step(self, motor_torque, dt):
        """
        motor_torque : Torque at wheels (Nm)
        dt           : Time step (s)
        """

        # Drive force from motor torque
        drive_force = motor_torque / self.wheel_radius

        # Rolling resistance force
        rolling_force = self.rolling_coeff * self.mass * 9.81

        # Aerodynamic drag force
        drag_force = 0.5 * self.air_density * self.drag_coeff * \
                     self.frontal_area * self.speed**2

        # Net force
        net_force = drive_force - (rolling_force + drag_force)

        # Acceleration
        acceleration = net_force / self.mass

        # Speed update
        self.speed += acceleration * dt

        # Speed cannot be negative
        self.speed = max(0.0, self.speed)

        return self.speed, rolling_force + drag_force
