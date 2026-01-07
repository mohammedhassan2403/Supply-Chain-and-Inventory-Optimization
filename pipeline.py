from src.data_loader import DataLoader
from src.preprocessing import reshape_sales_data, merge_with_calendar
from src.forecasting import extract_time_series, train_forecast_model
from src.optimization import calculate_safety_stock, calculate_reorder_point, calculate_eoq
from src.simulation import apply_demand_surge, apply_lead_time_delay


def run_pipeline(
    scenario="normal",
    service_level=0.95,
    lead_time_days=7,
    demand_surge_pct=0.25
):
    loader = DataLoader()
    sales_df = loader.load_sales_data()
    calendar_df = loader.load_calendar_data()

    long_df = reshape_sales_data(sales_df)
    final_df = merge_with_calendar(long_df, calendar_df)

    store_id = "CA_1"
    item_id = "HOBBIES_1_001"

    time_series = extract_time_series(final_df, store_id, item_id)
    forecast = train_forecast_model(time_series, forecast_horizon=28)

    if scenario == "surge":
        forecast = apply_demand_surge(forecast, demand_surge_pct)

    if scenario == "delay":
        lead_time_days = apply_lead_time_delay(lead_time_days, delay_days=4)

    avg_demand = forecast.mean()
    historical_std = time_series["demand"].std()
    annual_demand = avg_demand * 365

    safety_stock = calculate_safety_stock(
        daily_demand_std=historical_std,
        lead_time_days=lead_time_days,
        service_level=service_level
    )

    reorder_point = calculate_reorder_point(
        avg_daily_demand=avg_demand,
        lead_time_days=lead_time_days,
        safety_stock=safety_stock
    )

    eoq = calculate_eoq(
        annual_demand=annual_demand,
        ordering_cost=50,
        holding_cost=2
    )

    return {
        "forecast": [round(x, 2) for x in forecast.tolist()],
        "avg_demand": round(avg_demand, 2),
        "safety_stock": round(safety_stock, 2),
        "reorder_point": round(reorder_point, 2),
        "eoq": round(eoq, 2),
        "lead_time": lead_time_days,
        "service_level": int(service_level * 100)
    }
