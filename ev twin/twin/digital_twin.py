class DigitalTwin:
    """
    Digital Twin compares healthy vs actual system
    and performs anomaly detection
    """

    def __init__(self,
                 speed_threshold=1.0,
                 voltage_threshold=5.0):

        self.speed_residual = []
        self.voltage_residual = []

        self.speed_threshold = speed_threshold
        self.voltage_threshold = voltage_threshold

        self.anomaly_reported = False

    def compare(self, t,
                healthy_speed, actual_speed,
                healthy_voltage, actual_voltage):

        speed_diff = healthy_speed - actual_speed
        voltage_diff = healthy_voltage - actual_voltage

        self.speed_residual.append(speed_diff)
        self.voltage_residual.append(voltage_diff)

        # Automatic anomaly detection
        if (abs(speed_diff) > self.speed_threshold or
                abs(voltage_diff) > self.voltage_threshold) and not self.anomaly_reported:

            print("\n🚨 DIGITAL TWIN ALERT")
            print("----------------------------------------")
            print(f"Time                : {t:.2f} s")
            print("Detected            : Abnormal deviation")
            print("Speed Residual      :", round(speed_diff, 2))
            print("Voltage Residual    :", round(voltage_diff, 2))
            print("System Status       : Performance Degraded")
            print("----------------------------------------\n")

            self.anomaly_reported = True
