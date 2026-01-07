# data_loader.py
import os
import pandas as pd


class DataLoader:
    def __init__(self, raw_data_path="data/raw/"):
        self.raw_data_path = raw_data_path

    def load_sales_data(self):
        path = os.path.join(self.raw_data_path, "sales_train_validation.csv")
        print(f"Loading sales data from: {path}")
        return pd.read_csv(path)

    def load_calendar_data(self):
        path = os.path.join(self.raw_data_path, "calendar.csv")
        print(f"Loading calendar data from: {path}")
        return pd.read_csv(path)

    def load_price_data(self):
        path = os.path.join(self.raw_data_path, "sell_prices.csv")
        if os.path.exists(path):
            print(f"Loading price data from: {path}")
            return pd.read_csv(path)
        else:
            print("Price data not found. Skipping...")
            return None
