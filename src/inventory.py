import numpy as np
from scipy.stats import norm

def inventory_optimization(forecast, actual, service_level=0.95, lead_time=7, on_hand=100):

    # Demand during lead time
    mu_L = np.mean(forecast[:lead_time]) * lead_time

    # Standard deviation of errors
    residuals = actual - forecast
    sigma = np.std(residuals)

    # Lead time demand variability
    sigma_L = sigma * np.sqrt(lead_time)

    # Z value for service level
    z = norm.ppf(service_level)

    # Safety Stock
    safety_stock = z * sigma_L

    # Reorder Point
    reorder_point = mu_L + safety_stock

    # EOQ calculation
    annual_demand = np.sum(forecast) * (365 / len(forecast))
    ordering_cost = 500
    holding_cost = 20

    EOQ = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)

    # Order quantity
    order_qty = max(0, reorder_point - on_hand, EOQ)

    return {
    "Safety Stock": float(round(safety_stock, 2)),
    "Reorder Point": float(round(reorder_point, 2)),
    "EOQ": float(round(EOQ, 2)),
    "Recommended Order Quantity": float(round(order_qty, 2))
}