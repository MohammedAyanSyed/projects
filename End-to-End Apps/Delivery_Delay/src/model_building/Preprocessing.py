import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps/'
                 'Delivery_Delay/data/processed/feature_importance.csv')

X = df.drop('late_delivery_risk',axis=1)
y = df['late_delivery_risk']

def preprocessing(a,b):
    Xtrain,Xtest,ytrain,ytest = train_test_split(a,b,train_size=0.8,random_state=24,stratify=b)
    o_cols = Xtrain.select_dtypes(exclude=[int,float]).columns.to_list()
    n_cols = Xtrain.select_dtypes(include=[int, float]).columns.to_list()
    SS = StandardScaler()
    freq = {}
    for col in o_cols:
        freq[col] = Xtrain[col].value_counts().to_dict()
        Xtrain[col] = Xtrain[col].map(freq[col])
        Xtest[col] = Xtest[col].map(freq[col]).fillna(0)
    if n_cols:
        Xtrain[n_cols] = SS.fit_transform(Xtrain[n_cols])
        Xtest[n_cols] = SS.transform(Xtest[n_cols])
    return Xtrain,Xtest,ytrain,ytest,SS,freq

Xtrain,Xtest,ytrain,ytest,scale,freq = preprocessing(X,y)

joblib.dump(freq, '../../artifacts/frequency_encoder.pkl')
joblib.dump(scale, '../../artifacts/Scaler.pkl')