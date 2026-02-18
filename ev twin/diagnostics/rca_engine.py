class RCAEngine:
    """
    Rule-based Root Cause Analysis engine
    """

    def __init__(self,
                 voltage_drop_threshold=20.0,
                 resistance_jump_threshold=0.02):
        self.voltage_drop_threshold = voltage_drop_threshold
        self.resistance_jump_threshold = resistance_jump_threshold

        self.last_voltage = None
        self.last_resistance = None
        self.root_cause_reported = False

    def analyze(self, t, voltage, resistance):
        """
        Analyze system behavior and report root cause
        """

        if self.last_voltage is None:
            self.last_voltage = voltage
            self.last_resistance = resistance
            return

        voltage_drop = self.last_voltage - voltage
        resistance_jump = resistance - self.last_resistance

        # Detect battery-related fault
        if (voltage_drop > self.voltage_drop_threshold and
                resistance_jump > self.resistance_jump_threshold and
                not self.root_cause_reported):

            print("\n🧠 ROOT CAUSE ANALYSIS REPORT")
            print("------------------------------------------------")
            print(f"Time              : {t:.2f} s")
            print("Primary Cause     : Battery Internal Resistance Increase")
            print("Observed Effect   : Sudden Voltage Sag")
            print("Secondary Effect  : Reduced Motor Torque & Vehicle Speed")
            print("Conclusion        : Battery degradation/fault is dominant")
            print("------------------------------------------------\n")

            self.root_cause_reported = True

        self.last_voltage = voltage
        self.last_resistance = resistance
