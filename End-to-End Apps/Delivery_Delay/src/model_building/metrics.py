# Libraries
import pandas as pd
from Preprocessing import Xtrain,ytrain,Xtest,ytest
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score,f1_score,recall_score,precision_score
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier
import joblib
from pathlib import Path

# Location
base = Path(__file__).resolve().parent.parent.parent

# Best Param
param = joblib.load(base / "artifacts" / "best_params.pkl")

# Models
light = LGBMClassifier(**param['Ligtgbm'])
svc = LinearSVC(**param['LightSVC'])
xgb = XGBClassifier(**param['xgb'])

# Model Metrics
models = {'LightGBM':light,'LinearSVC':svc,'XGBoost':xgb}
m = ['LGBM','SVC','XGBoost']
metrics = {}
for name,model in models.items():
    model.fit(Xtrain,ytrain)
    pred = model.predict(Xtest)
    a_score = accuracy_score(ytest,pred)
    f_score = f1_score(ytest,pred)
    r_score = recall_score(ytest,pred)
    p_score = precision_score(ytest,pred)
    metrics[name] = {'Accuracy_score':a_score,'f1_score':f_score,'recall_score':r_score,'precision_score':p_score}

# DataFrame
df = pd.DataFrame.from_dict(metrics,orient='index')

# CSV File
df.to_csv('../../data/processed/model_metrics.csv')

# Saving Models
joblib.dump(light,'../../artifacts/LGBM.pkl')
joblib.dump(svc,'../../artifacts/SVC.pkl')
joblib.dump(xgb,'../../artifacts/XGBoost.pkl')