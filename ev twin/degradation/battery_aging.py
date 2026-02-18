class BatteryAging:
    """
    Simple battery aging model
    - Internal resistance increases with time
    """

    def __init__(self,
                 aging_rate=0.00001):  # resistance increase per second
        self.aging_rate = aging_rate
        self.time = 0.0

    def update(self, battery, dt):
        """
        Update battery parameters due to aging

        battery : Battery object
        dt      : time step (s)
        """

        # Increase internal resistance slowly
        battery.internal_resistance += self.aging_rate * dt

        # Track aging time
        self.time += dt
