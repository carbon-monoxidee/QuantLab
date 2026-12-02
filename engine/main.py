#Quantative Strategy Backtesting & Evaluation Engine 

#Loading the csv data

import pandas as pd

df=pd.read_csv(
    r'C:\Codes\QuantLAB\csv_data\BTCUSDT_1h.csv',
    index_col='timestamp',
    parse_dates=True, #convers the date timme string data to datetime object
    )

print(df.head())