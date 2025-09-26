class TeslaCar:
    def __init__(self, model, battery_kwh, range_miles):
        self.model = model
        self.battery_kwh = battery_kwh
        self.range_miles = range_miles
        self.current_charge = battery_kwh  # Assume full charge at start

    def display_info(self):
        print(f"Tesla Model: {self.model}")
        print(f"Battery Capacity: {self.battery_kwh} kWh")
        print(f"Estimated Range: {self.range_miles} miles")

#2
class ElectricCar:
    def __init__(self, brand, model, battery_kwh, range_miles):
        self._brand = brand
        self._model = model
        self._battery_kwh = battery_kwh
        self._range_miles = range_miles
        self._current_charge = battery_kwh  # Full charge by default

    def display_info(self):
        print(f"{self._brand} {self._model}")
        print(f"Battery: {self._battery_kwh} kWh")
        print(f"Range: {self._range_miles} miles")
        print(f"Current Charge: {self._current_charge:.2f} kWh")

    def drive(self, miles):
        energy_needed = (miles / self._range_miles) * self._battery_kwh
        if energy_needed <= self._current_charge:
            self._current_charge -= energy_needed
            print(f"Drove {miles} miles. Remaining charge: {self._current_charge:.2f} kWh")
        else:
            print("⚠️ Not enough charge to drive that far.")

    def charge(self, kwh):
        self._current_charge = min(self._battery_kwh, self._current_charge + kwh)
        print(f"🔌 Charged to {self._current_charge:.2f} kWh")

        class TeslaCar(ElectricCar):
            def __init__(self, model, battery_kwh, range_miles, autopilot_enabled, software_version):
                super().__init__("Tesla", model, battery_kwh, range_miles)
                self._autopilot_enabled = autopilot_enabled
                self._software_version = software_version

            def update_software(self, new_version):
                print(f"🛠️ Updating software from {self._software_version} to {new_version}...")
                self._software_version = new_version
                print("✅ Update complete.")

            def toggle_autopilot(self):
                self._autopilot_enabled = not self._autopilot_enabled
                status = "enabled" if self._autopilot_enabled else "disabled"
                print(f"🧠 Autopilot is now {status}.")

            # Polymorphic method override

