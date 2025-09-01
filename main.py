import random

# === COMPONENT CLASSES ===

class UtilityGrid:
    def __init__(self, name, capacity_mw, carbon_intensity):
        self.name = name
        self.capacity_mw = capacity_mw
        self.carbon_intensity = carbon_intensity
        self.status = "Online"

    def fail(self):
        if random.random() < 0.05:
            self.status = "Offline"
        else:
            self.status = "Online"

class Transformer:
    def __init__(self, name, efficiency=0.98):
        self.name = name
        self.efficiency = efficiency
        self.status = "Online"

    def degrade(self):
        if random.random() < 0.03:
            self.status = "Faulty"

class Switchgear:
    def __init__(self, name):
        self.name = name
        self.breakers = {"A": "Closed", "B": "Closed"}

    def random_trip(self):
        for k in self.breakers:
            if random.random() < 0.05:
                self.breakers[k] = "Open"

class UPSRack:
    def __init__(self, name):
        self.name = name
        self.battery_health = 100
        self.status = "Online"
        self.efficiency = 0.95

    def degrade(self):
        self.battery_health -= random.randint(0, 2)
        if self.battery_health < 20:
            self.status = "Faulty"
            self.efficiency -= 0.1

class PowerDistributionRack:
    def __init__(self, name):
        self.name = name
        self.status = "Online"

    def degrade(self):
        if random.random() < 0.05:
            self.status = "Faulty"

class ITRack:
    def __init__(self, name, server_count=10):
        self.name = name
        self.servers = [{"status": "Online", "power_kw": 5} for _ in range(server_count)]

    def random_failure(self):
        for server in self.servers:
            if random.random() < 0.03:
                server["status"] = "Offline"

    def power_consumption(self):
        return sum(s["power_kw"] for s in self.servers if s["status"] == "Online")

class CoolingEquipment:
    def __init__(self, name, efficiency=1.0):
        self.name = name
        self.efficiency = efficiency
        self.status = "Online"
        self.base_power_kw = 20

    def degrade(self):
        if random.random() < 0.05:
            self.status = "Faulty"
            self.efficiency -= 0.1

    def power_consumption(self):
        return self.base_power_kw / max(self.efficiency, 0.1)

# === DATA CENTER SIMULATION ===

class DataCenter:
    def __init__(self):
        self.utilityA = UtilityGrid("Grid A", 50, 400)
        self.utilityB = UtilityGrid("Grid B", 50, 100)
        self.transformer = Transformer("Transformer")
        self.switchgear = Switchgear("AC Switchgear")
        self.ups = UPSRack("UPS Rack")
        self.pdu = PowerDistributionRack("PDU")
        self.it_rack = ITRack("IT Equipment Rack")
        self.cooling = CoolingEquipment("Cooling")
        self.ticks = 0
        self.carbon_footprint = 0
        self.last_power_source = None

    def choose_power_source(self, total_power_kw):
        available_grids = [g for g in [self.utilityA, self.utilityB] if g.status == "Online"]
        if available_grids:
            best_grid = min(available_grids, key=lambda g: g.carbon_intensity)
            self.last_power_source = best_grid.name
            net_power_mw = total_power_kw / 1000
            net_power_mw /= self.transformer.efficiency * self.ups.efficiency
            carbon = net_power_mw * best_grid.carbon_intensity
            self.carbon_footprint += carbon
        elif self.ups.status == "Online":
            self.last_power_source = "UPS Backup"
            carbon = (total_power_kw / self.ups.efficiency / 1000) * 300
            self.carbon_footprint += carbon
        else:
            self.last_power_source = "No Power Available"

    def simulate_tick(self):
        for comp in [self.utilityA, self.utilityB, self.transformer, self.switchgear, self.ups, self.pdu, self.it_rack, self.cooling]:
            if hasattr(comp, 'degrade'):
                comp.degrade()
        self.utilityA.fail()
        self.utilityB.fail()
        self.switchgear.random_trip()
        self.it_rack.random_failure()
        self.ticks += 1

        total_power_kw = self.it_rack.power_consumption() + self.cooling.power_consumption()
        self.choose_power_source(total_power_kw)

    def efficiency_score(self):
        score = 100
        for comp in [self.utilityA, self.utilityB, self.transformer, self.ups, self.pdu, self.cooling]:
            if comp.status != "Online":
                score -= 15
        offline_servers = sum(1 for s in self.it_rack.servers if s["status"] != "Online")
        score -= offline_servers * 2
        return max(score, 0)

    def display_status(self):
        print(f"\n=== TICK {self.ticks} ===")
        for comp in [self.utilityA, self.utilityB, self.transformer, self.ups, self.pdu, self.cooling]:
            print(f"{comp.name}: {comp.status}")
        print(f"Switchgear: {self.switchgear.breakers}")
        offline_servers = sum(1 for s in self.it_rack.servers if s["status"] != "Online")
        print(f"IT Rack Offline: {offline_servers}/{len(self.it_rack.servers)}")
        print(f"Efficiency Score: {self.efficiency_score()}%")
        print(f"Current Power Source: {self.last_power_source}")
        print(f"Total Carbon Footprint: {self.carbon_footprint:.2f} kg CO2")

# === RUN 5 TICKS WITH PREDICTIVE AI ===

if __name__ == "__main__":
    dc = DataCenter()
    num_ticks = 5
    for _ in range(num_ticks):
        dc.simulate_tick()
        dc.display_status()

    # Predictive AI summary after 5 ticks
    print("\n--- Predictive AI Diagnostic Report ---")
    issues = []
    for comp in [dc.utilityA, dc.utilityB, dc.transformer, dc.ups, dc.pdu, dc.cooling]:
        if comp.status != "Online":
            issues.append(comp.name)
    offline_servers = [i for i, s in enumerate(dc.it_rack.servers) if s["status"] != "Online"]
    if offline_servers:
        issues.append(f"IT Servers Offline: {offline_servers}")

    if issues:
        print("AI Prediction: Possible problems ->")
        for i in issues:
            print(f" - {i}")
    else:
        print("AI Prediction: No major issues detected. Predictive optimization active.")
    print(f"AI: Current power source chosen for lowest carbon: {dc.last_power_source}")
    print("--- End of Report ---")
