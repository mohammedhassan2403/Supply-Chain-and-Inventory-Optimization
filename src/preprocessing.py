# preprocessing.py
import pandas as pd


def reshape_sales_data(sales_df):
    id_columns = ['id', 'item_id', 'dept_id', 'cat_id', 'store_id', 'state_id']
    value_columns = [c for c in sales_df.columns if c.startswith("d_")]

    long_df = sales_df.melt(
        id_vars=id_columns,
        value_vars=value_columns,
        var_name="d",
        value_name="demand"
    )

    return long_df


def merge_with_calendar(long_df, calendar_df):
    merged = long_df.merge(calendar_df[['d', 'date']], on="d", how="left")
    merged['date'] = pd.to_datetime(merged['date'])
    return merged
