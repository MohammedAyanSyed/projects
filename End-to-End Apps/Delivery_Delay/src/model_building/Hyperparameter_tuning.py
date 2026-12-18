# Importing Libraries
import numpy as np
from Preprocessing import Xtrain,ytrain
from sklearn.svm import LinearSVC
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import f1_score
import optuna
import joblib

# LGBClassifier Optuna
def lgb(trail):
    params = {
        'n_estimators': trail.suggest_int('n_estimators',100,150),
        'boosting_type': trail.suggest_categorical('boosting_type',['gbdt','dart']),
        'num_leaves': trail.suggest_int('num_leaves',20,40),
        'class_weight': trail.suggest_categorical('class_weight',['balanced']),
        'min_split_gain': trail.suggest_float('min_split_gain',0.0,1.0),
        'subsample' : trail.suggest_float('subsample',0.6,0.8),
        'colsample_bytree' : trail.suggest_float('colsample_bytree',0.6,0.8),
        'reg_alpha' : trail.suggest_int('reg_alpha',0,5),
        'reg_lambda' : trail.suggest_int('reg_lambda',0,5),
        'random_state' : 40
    }

    scores = []
    sf = StratifiedKFold(n_splits=5,shuffle=True,random_state=30)

    for train,valid in sf.split(Xtrain,ytrain):
        model = LGBMClassifier(**params)
        model.fit(Xtrain.iloc[train],ytrain.iloc[train])
        pred = model.predict(Xtrain.iloc[valid])
        score = f1_score(ytrain.iloc[valid],pred)
        scores.append(score)

    return np.mean(scores)
study = optuna.create_study(direction='maximize',sampler=optuna.samplers.TPESampler())
study.optimize(lgb,n_trials=15)

# Saving best params
params = {}
params['Ligtgbm'] = study.best_params


# LinearSVC Optuna
def svc(trail):
    params = {
        'C': trail.suggest_float('C',0.0,1.0),
        'class_weight' : trail.suggest_categorical('class_weight',['balanced']),
        'max_iter' : trail.suggest_int('max_iter',100,400),
        'random_state' : 40
    }

    scores = []
    sf = StratifiedKFold(n_splits=5,shuffle=True,random_state=20)
    for train,valid in sf.split(Xtrain,ytrain):
        model = LinearSVC(**params)
        model.fit(Xtrain.iloc[train],ytrain.iloc[train])
        pred = model.predict(Xtrain.iloc[valid])
        score = f1_score(ytrain.iloc[valid],pred)
        scores.append(score)
    return np.mean(scores)

study2 = optuna.create_study(direction='maximize',sampler=optuna.samplers.TPESampler())
study2.optimize(svc,n_trials=15)

# Saving best params
params['LightSVC'] = study2.best_params

# XGBoost Optuna
def xgb(trail):
    counts = ytrain.value_counts()
    scale = counts[0] / counts[1]

    params = {
        'n_estimators' : trail.suggest_int('n_estimators',100,200),
        'max_depth' : trail.suggest_int('max_depth',3,30),
        'reg_lambda' : trail.suggest_int('reg_lambda',1,5),
        'subsample' : trail.suggest_float('subsample',0.6,0.8),
        'colsample_bytree' : trail.suggest_float('colsample_bytree',0.6,0.8),
        'booster' : trail.suggest_categorical('booster',['gbtree','dart']),
        'scale_pos_weight' : trail.suggest_float('scale_pos_weight',scale*0.5,scale*1.5),
        'gamma' : trail.suggest_float('gamma',0.1,1.0),
        'random_state' : 40

    }

    sf = StratifiedKFold(n_splits=5)
    scores = []
    for train,valid in sf.split(Xtrain,ytrain):
        xgb = XGBClassifier(**params)
        xgb.fit(Xtrain.iloc[train],ytrain.iloc[train])
        pred = xgb.predict(Xtrain.iloc[valid])
        score = f1_score(ytrain.iloc[valid],pred)
        scores.append(score)
    return np.mean(scores)

study3 = optuna.create_study(direction='maximize',sampler=optuna.samplers.TPESampler())
study3.optimize(xgb,n_trials=15)

# Saving best params
params['xgb'] = study3.best_params

# Saving Model
joblib.dump(params,'../../artifacts/best_params.pkl')