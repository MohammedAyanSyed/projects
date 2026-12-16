# Importing Libraries
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest,f_classif

# CSV File
df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps'
                 '/Delivery_Delay/data/processed/FE.csv')

# Sample
sample = df.sample(n=10000,random_state=24)

# X-Y Split
independent = sample.drop(['late_delivery_risk','latitude','longitude'],axis=1)
dependent = sample['late_delivery_risk']

def preprocessing(x,y):
    Xtrain,Xtest,ytrain,ytest = train_test_split(x,y,train_size=0.8,random_state=24,stratify=y)
    n_cols = Xtrain.select_dtypes(include=[int,float]).columns.to_list()
    o_cols = Xtrain.select_dtypes(exclude=[int,float]).columns.to_list()

    for col in o_cols:
        freq = Xtrain[col].value_counts()
        Xtrain[col] = Xtrain[col].map(freq)
        Xtest[col] = Xtest[col].map(freq).fillna(0)
    SS = StandardScaler()

    for cols in n_cols:
        Xtrain[[cols]] = SS.fit_transform(Xtrain[[cols]])
        Xtest[[cols]] = SS.transform(Xtest[[cols]])

    gr = GradientBoostingClassifier(n_estimators=100,subsample=0.6,min_samples_split=0.3,max_depth=20,max_features=0.7,
                                min_samples_leaf=0.2,random_state=24,learning_rate=0.05)
    gr.fit(Xtrain,ytrain)
    features = np.argsort(gr.feature_importances_)[::-1][:5]
    gb_features = Xtrain.columns[features].to_list()

    skb = SelectKBest(score_func=f_classif,k=5)
    skb.fit_transform(Xtrain,ytrain)

    skb_feature = Xtrain.columns[skb.get_support(indices=True)].to_list()

    return gb_features,skb_feature

a,b= preprocessing(independent,dependent)

# Saving CSV File
reduce = df[list(set(a) | set(b) | {'late_delivery_risk'})]
reduce.to_csv('feature_importance.csv',index=False)