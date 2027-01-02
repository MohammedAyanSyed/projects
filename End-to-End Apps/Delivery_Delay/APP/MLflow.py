# Libraries
from pathlib import Path
import pandas as pd
import joblib
import mlflow

# Models and Dataset
base = Path(__file__).resolve().parent.parent

lgbm = joblib.load(base / "artifacts" / "LGBM.pkl")
svc = joblib.load(base / "artifacts" / "SVC.pkl")
xgb = joblib.load(base / "artifacts" / "XGBoost.pkl")
stack = joblib.load(base / "artifacts" / "meta_model.pkl")
best_param = joblib.load(base / "artifacts" / "best_params.pkl")

df = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps/'
                 'Delivery_Delay/data/processed/feature_importance.csv')
score = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps/'
                    'Delivery_Delay/data/processed/scores.csv')

# Model Info
models = {
        'LightGBM' : {
            'model' :lgbm,
            'params':best_param['Ligtgbm'],
            'metrics':{'Accuracy_score':score.iloc[0,1],'f1_score':score.iloc[0,2],'recall_score':score.iloc[0,3],
                       'precision_score':score.iloc[0,4]}},
        'LinearSVC':{
            'model' : svc,
            'params':best_param['LightSVC'],
             'metrics':{'Accuracy_score':score.iloc[1,1],'f1_score':score.iloc[1,2],'recall_score':score.iloc[1,3],
                       'precision_score':score.iloc[1,4]}},
        'XGBoost' :{
            'model' : xgb,
            'params' : best_param['xgb'],
            'metrics':{'Accuracy_score':score.iloc[2,1],'f1_score':score.iloc[2,2],'recall_score':score.iloc[2,3],
                       'precision_score':score.iloc[2,4]}},
        'Stacked Model':{
            'model' : stack,
            'metrics':{'Accuracy_score':score.iloc[3,1],'f1_score':score.iloc[3,2],'recall_score':score.iloc[3,3],
                       'precision_score':score.iloc[3,4]}}
        }

# Setting Experiment
mlflow.set_tracking_uri("http://127.0.0.1:5000/")
mlflow.set_experiment("Delivery-Delay")

# Logging Info of Model
for name,model_info in models.items():
    with mlflow.start_run(run_name=name) as run:
        types = [
            "collections.OrderedDict",
            "lightgbm.basic.Booster",
            "lightgbm.sklearn.LGBMClassifier",
            "sklearn.utils._bunch.Bunch",
            "xgboost.core.Booster",
            "xgboost.sklearn.XGBClassifier"
        ]
        if name == 'LightGBM':
            mlflow.lightgbm.log_model(model_info['model'],name=name)
            mlflow.log_params(model_info['params'])

        elif name == 'LinearSVC':
            mlflow.sklearn.log_model(model_info['model'], name=name)
            mlflow.log_params(model_info['params'])

        elif name == 'XGBoost':
            mlflow.xgboost.log_model(model_info['model'], name=name)
            mlflow.log_params(model_info['params'])
        else:
            mlflow.sklearn.log_model(model_info['model'],skops_trusted_types=types,name=name)

        mlflow.log_metrics(model_info['metrics'])
        mlflow.set_tag('Models',name)
        df = df.sample(n=200,random_state=20)
        df.to_csv('data.csv',index=False)
        mlflow.log_artifact('data.csv')

# Model Registry
model_uri = "m-abfb10e0e0704d129c980b5cde1a33f4"
mlflow.register_model(f'Models:/{model_uri}',name='champion')

# Register Model Alias
client = mlflow.MlflowClient()
client.set_registered_model_alias(name='champion',alias='Best_Model',version='1')