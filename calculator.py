def calculate_energy(power, hours, days=30):
    """Calculate electricity consumption in kWh."""
    return power / 1000 * hours * days
def calculate_cost(energy, tariff):
    """Calculate total electricity cost."""
    return round(energy * tariff, 2)
