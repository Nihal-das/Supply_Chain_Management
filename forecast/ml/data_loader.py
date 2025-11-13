import pandas as pd
import os

# # Function to load dataset
# def load_data(file_path="forecast/ml/demand_data.csv"):
#     if not os.path.exists(file_path):
#         raise FileNotFoundError(f"Dataset not found at {file_path}")
    
#     df = pd.read_csv(file_path, parse_dates=["date"])
#     return df

# if __name__ == "__main__":
#     data = load_data()
#     print(data.head())

import pandas as pd

def load_demand_data(path: str = "forecast/ml/data/daily_demand.csv") -> pd.DataFrame:
    df = pd.read_csv(path, sep=";")  # use semicolon as separator
    return df

df = load_demand_data()
print(df.head())
print(df.info())
print(df.describe())