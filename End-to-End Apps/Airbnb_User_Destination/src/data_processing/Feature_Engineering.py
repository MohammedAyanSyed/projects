# Import Libraries
import numpy as np
import pandas as pd

# CSV File
df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/'
                 'End-to-End%20Apps/Airbnb_User_Destination/data/processed/Cleaned.csv')

# Removing ID column
df.drop(['id','date_first_booking'],axis=1,inplace=True)

# Account Year
account_year = pd.to_datetime(df['date_account_created']).dt.year
df.insert(loc=2,column='account_year',value=account_year)

# Account Month
account_month = pd.to_datetime(df['date_account_created']).dt.month
df.insert(loc=3,column='account_month',value=account_year)

# Account Day
account_day = pd.to_datetime(df['date_account_created']).dt.day
df.insert(loc=4,column='account_day',value=account_day)

# Account Weekday
account_weekday = pd.to_datetime(df['date_account_created']).dt.weekday
df.insert(loc=5,column='account_weekday',value=account_weekday)

# Active Hour
active_hour = pd.to_datetime(df['timestamp_first_active']).dt.hour
df.insert(loc=7,column='active_hour',value=active_hour)

# Active Month
active_month = pd.to_datetime(df['timestamp_first_active']).dt.month
df.insert(loc=8,column='active_month',value=active_month)

# Active Weekday
active_weekday = pd.to_datetime(df['timestamp_first_active']).dt.weekday
df.insert(loc=9,column='active_weekday',value=active_weekday)

# Active Day
df['date_account_created'] = pd.to_datetime(df['date_account_created'])
df['timestamp_first_active'] = pd.to_datetime(df['timestamp_first_active'])
account_age_day = (df['date_account_created'] - df['timestamp_first_active'].dt.normalize()).dt.days
df.insert(loc=9,column='account_age_days',value=account_age_day)

# Age Group
cl = [df['age']<=18,df['age']<=30,df['age']<=58,df['age']<=100]
sl = ['children','young age','middle age', 'old age']
age_group = np.select(condlist=cl,choicelist=sl,default='unknown')
df.insert(loc=15,column='age_group',value=age_group)

# Age Missing
age_missing = np.where(df['age'].isna,1,0)
df.insert(loc=16,column='age_missing',value=age_missing)

# Saving CSV File
df.to_csv('Airbnb_FE.csv',index=False)