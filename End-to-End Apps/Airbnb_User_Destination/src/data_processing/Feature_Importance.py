# Importing Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.inspection import permutation_importance
from xgboost import XGBClassifier

# CSV File
df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps/'
                 'Airbnb_User_Destination/data/processed/Airbnb_FE.csv')

# Datetime Columns
date_cols = ['date_account_created','timestamp_first_active','date_first_booking']

# Sample DF
sample_df = df.sample(n=10000,random_state=24)
sample_df = sample_df.drop(date_cols,axis=1)

# Train-Test Slit
X,y = sample_df.drop('country_destination',axis=1),sample_df['country_destination']
Xtrain,Xtest,ytrain,ytest = train_test_split(X,y,train_size=0.9,random_state=20,stratify=y)

# Target Encoding
LE = LabelEncoder()
ytrain = LE.fit_transform(ytrain)
ytest = LE.transform(ytest)

# Encoding
for col in Xtrain.select_dtypes(include=['category','object']).columns:
    freq = Xtrain[col].value_counts()
    Xtrain[col] = Xtrain[col].map(freq)
    Xtest[col] = Xtest[col].map(freq).fillna(0)

# XGBoost
xbc = XGBClassifier(n_estimators=100,max_depth=20,subsample=0.2,colsample_bytree=0.7,learning_rate=0.05,
                    random_state=24)
xbc.fit(Xtrain,ytrain)

# Important Features
best_features = xbc.feature_importances_
cols = X.columns
sorty = sorted(zip(cols,best_features),key=lambda x : x[1],reverse=True)[:10]
xgb_importance = pd.DataFrame(sorty,columns=['Features','Importance'])
xgb_importance.to_csv('xgb_important.csv',index=False)
sl,sv = zip(*sorty)

# Permutation Important Features
result = permutation_importance(
    xbc,Xtest,ytest,scoring='roc_auc_ovr',n_repeats=5,n_jobs=-1,random_state=24
)

# Permutation Important DataFrame
perm = pd.DataFrame({
    'Feature': Xtest.columns,
    'Importance': result.importances_mean
}).sort_values(by='Importance',ascending=False)[:10]
perm.to_csv('perm_important.csv',index=False)

# Feature Importance Plot
fig,axes = plt.subplots(2,1,figsize=(10,8))
sns.barplot(x=sv,y=sl,ax=axes[0])
axes[0].set_title('XGboost Feature Importance',fontweight='bold',fontsize=15)
for i in axes[0].patches:
    width = i.get_width()
    axes[0].text((width-(width*0.04)),i.get_y()+i.get_height()/2,round(width,3),
                 ha='center',va='center',fontweight='bold')
sns.barplot(x='Importance',y='Feature',data=perm,ax=axes[1])
plt.title('Permutation Importance',fontweight='bold',fontsize=15)
for i in axes[1].patches:
    width = i.get_width()
    axes[1].text((width-(width*0.04)),i.get_y()+i.get_height()/2,round(width,3),
                 ha='center',va='center',fontweight='bold')

# Page Layout
plt.tight_layout()
plt.show()