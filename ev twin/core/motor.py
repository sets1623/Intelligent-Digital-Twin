class Motor:
    """
    System-level electric motor model
    - Torque limit (realistic)
    - Damping
    - Speed dynamics
    """

    def __init__(self,
                 efficiency=0.92,
                 max_torque=250.0,   # Nm
                 inertia=0.5):       # kg·m² (lumped)

        self.efficiency = efficiency
        self.max_torque = max_torque
        self.inertia = inertia

        self.speed = 0.0  # rad/s

    def step(self, electrical_power, load_torque, dt):
        """
        electrical_power : AC power from inverter (W)
        load_torque      : Load torque from vehicle (Nm)
        dt               : Time step (s)
        """

        # Mechanical power after losses
        mech_power = electrical_power * self.efficiency

        # Avoid divide-by-zero
        if self.speed < 1.0:
            self.speed = 1.0

        # Ideal torque
        motor_torque = mech_power / self.speed

        # Torque limit (REAL MOTOR BEHAVIOR)
        if motor_torque > self.max_torque:
            motor_torque = self.max_torque

        # Net torque
        net_torque = motor_torque - load_torque

        # Simple damping (losses)
        damping = 0.05 * self.speed

        # Speed dynamics
        acceleration = (net_torque - damping) / self.inertia
        self.speed += acceleration * dt

        # Speed cannot be negative
        self.speed = max(0.0, self.speed)

        return motor_torque, self.speed
