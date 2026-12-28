def calculate_energy(power, hours, days=30):
    """Calculate electricity consumption in kWh."""
    return power / 1000 * hours * days
