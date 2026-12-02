import ccxt , pandas as pd, numpy as np
from datetime import datetime, timedelta

ex=ccxt.binance({"enableRateLimit":True})
#print(ex.fetch_ticker('BTC/USDT'))

since = ex.parse8601('2024-06-01T00:00:00Z') #fetch data from 1st June 2024 and converts to milliseconds since which binance uses to fetch data
step=ex.parse_timeframe('1h')*1000 #converts the time to seconds and multiply with 1000 to make it milliseconds
batch=[]
while True:
    raw=ex.fetch_ohlcv('BTC/USDT', timeframe='1h',since=since, limit=1000) 
    #We are trying to fetch 1000 candel each time sinnce thats the limit of binance , getting data in batches
    
    if not len(raw):
        break
    since=raw[-1][0] + step #[last candel][timestamp] + step
    batch.extend(raw) #extend the list with new data


df=pd.DataFrame(batch, columns=['timestamp','open','high','low','close','volume'])
df['timestamp']=pd.to_datetime(df['timestamp'], unit='ms')
df.set_index('timestamp', inplace=True) #inplace modifies the original dataframe instead of creating a new one
print(df.head())
print(df.shape)

import os

folder = r'C:\Codes\QuantLAB\csv_data'                    
os.makedirs(folder, exist_ok=True)       
df.to_csv(f'{folder}/BTCUSDT_1h.csv')    