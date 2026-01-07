import pandas as pd


class DemandForecaster:
    """
    Demand forecasting using rolling average baseline.
    """

    def __init__(self, window_size=14):
        self.window_size = window_size

    def prepare_time_series(self, df, store_id, item_id):
        filtered_df = df[
            (df["store_id"] == store_id) &
            (df["item_id"] == item_id)
        ][["date", "demand"]]

        return filtered_df.sort_values("date")

    def generate_forecast(self, ts_df, forecast_horizon=28):
        ts_df = ts_df.copy()

        ts_df["rolling_mean"] = (
            ts_df["demand"]
            .rolling(window=self.window_size)
            .mean()
        )

        last_value = ts_df["rolling_mean"].iloc[-1]

        future_dates = pd.date_range(
            start=ts_df["date"].iloc[-1] + pd.Timedelta(days=1),
            periods=forecast_horizon
        )

        return pd.Series(
            [last_value] * forecast_horizon,
            index=future_dates
        )


# ---------------- BACKWARD-COMPATIBLE FUNCTIONS ---------------- #

def extract_time_series(df, store_id, item_id):
    """
    Wrapper function for backward compatibility.
    """
    forecaster = DemandForecaster()
    return forecaster.prepare_time_series(df, store_id, item_id)


def train_forecast_model(time_series_df, forecast_horizon=28):
    """
    Wrapper function for backward compatibility.
    """
    forecaster = DemandForecaster()
    forecast_series = forecaster.generate_forecast(
        time_series_df, forecast_horizon
    )

    return forecast_series
