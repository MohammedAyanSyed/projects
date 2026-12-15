# Importing Libraries
import numpy as np
import pandas as pd

# CSV File
df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main'
                 '/End-to-End%20Apps/Delivery_Delay/data/raw/SupplyChain.csv',encoding='Latin')

# Null Check
df.isnull().sum()

# Duplicate Check
df.drop_duplicates(inplace=True)

# Dropping Columns
df.drop(['Days for shipping (real)','Delivery Status','shipping date (DateOrders)',
         'Order Id','Order Item Id','Customer Id','Category Id','Customer Street','Department Id',
         'Order Item Cardprod Id','Product Card Id','Order Customer Id','Customer Email','Customer Fname',
         'Customer Lname','Customer Password','Product Image','Product Description','Product Status','Benefit per order'
         ,'Sales per customer','Order Item Profit Ratio','Sales','Order Profit Per Order','Product Category Id',
         'Product Name','Order Status','Order Zipcode'],axis=1,inplace=True)

# Imputing Nan Values
df.fillna(df['Customer Zipcode'].max(),inplace=True)

# Columns Standardizing
df.columns = (df.columns.str.lower().str.strip().str.replace('[^a-z0-9]','_',regex=True).str.strip('_'))

# Values Standardizing
cols = df.select_dtypes(include=['category','object']).columns.to_list()
for col in cols:
    df[col].astype(str).str.title().str.strip().str.strip('_')

# Saving CSV File
df.to_csv('Cleaned.csv',index=False)