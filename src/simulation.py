# simulation.py
def apply_demand_surge(forecast, surge_percentage=0.20):
    """
    Simulates increased demand due to seasonal or promotional surge.
    """
    surge_factor = 1 + surge_percentage
    return forecast * surge_factor


def apply_lead_time_delay(original_lead_time, delay_days=3):
    """
    Simulates supplier lead time delay.
    """
    return original_lead_time + delay_days
