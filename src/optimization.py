# optimization.py
import numpy as np
from scipy.stats import norm


def calculate_safety_stock(daily_demand_std, lead_time_days, service_level=0.95):
    """
    Calculates safety stock using service level approach.
    """
    z_score = norm.ppf(service_level)
    safety_stock = z_score * daily_demand_std * np.sqrt(lead_time_days)
    return round(safety_stock, 2)


def calculate_reorder_point(avg_daily_demand, lead_time_days, safety_stock):
    """
    Calculates reorder point.
    """
    return round((avg_daily_demand * lead_time_days) + safety_stock, 2)


def calculate_eoq(annual_demand, ordering_cost, holding_cost):
    """
    Economic Order Quantity (EOQ).
    """
    eoq = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)
    return round(eoq, 2)