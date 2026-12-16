# Importing Libraries
import numpy as np
import pandas as pd

# CSV File
df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps/'
                 'Delivery_Delay/data/processed/Cleaned.csv')

# Converting Types
df['order_date__dateorders'] = pd.to_datetime(df['order_date__dateorders'],format='mixed')

# Order Month
month = df['order_date__dateorders'].dt.month
df.insert(loc=17,column='Order_month',value=month)

# Day Of Week
dow = df['order_date__dateorders'].dt.dayofweek
df.insert(loc=18,column='order_week_day',value=dow)

# Weekend
weekend = (df['order_date__dateorders'].dt.dayofweek >=5).astype(int)
df.insert(loc=19,column='order_weekend',value=weekend)

# Hour
hour = df['order_date__dateorders'].dt.hour
df.insert(loc=20,column='order_hour',value=hour)

# Discount / Quantity
dis_per_quantity = (df['order_item_discount'] / df['order_item_quantity']).fillna(0)

# FE CSV
df.to_csv('FE.csv',index=False)