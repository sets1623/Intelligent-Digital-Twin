class FaultInjector:
    """
    Simple fault injection system
    """

    def __init__(self,
                 fault_time=10.0):
        self.fault_time = fault_time
        self.fault_active = False

    def check_and_inject(self, t, battery, motor):
        """
        Inject fault at specified time
        """

        if t >= self.fault_time and not self.fault_active:
            print("⚠️ Fault Injected: Battery resistance increased suddenly!")

            # Sudden battery degradation
            battery.internal_resistance *= 3

            # Optional motor efficiency drop
            motor.efficiency *= 0.8

            self.fault_active = True
