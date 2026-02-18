class Battery:
    """
    Simple but realistic EV battery model
    - Open-circuit voltage
    - Internal resistance
    - Voltage sag under load
    """

    def __init__(self,
                 oc_voltage=360.0,     # Open-circuit voltage (V)
                 internal_resistance=0.05,  # Ohms
                 capacity_ah=100.0):   # Amp-hour (for future use)

        self.oc_voltage = oc_voltage
        self.internal_resistance = internal_resistance
        self.capacity_ah = capacity_ah

        self.current = 0.0
        self.voltage = oc_voltage

    def supply_power(self, power_demand):
        """
        Calculate battery voltage and current
        based on power demand from inverter

        power_demand : Watts (W)
        """

        # Avoid division by zero
        if self.oc_voltage <= 0:
            self.voltage = 0.0
            self.current = 0.0
            return self.voltage, self.current

        # Battery current (simple approximation)
        self.current = power_demand / self.oc_voltage

        # Voltage sag due to internal resistance
        self.voltage = self.oc_voltage - (self.current * self.internal_resistance)

        # Voltage cannot be negative
        self.voltage = max(0.0, self.voltage)

        return self.voltage, self.current
