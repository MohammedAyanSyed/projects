# Importing Libraries
import pandas as pd
from Preprocessing import Xtrain,Xtest,ytrain,ytest
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.ensemble import StackingClassifier
from sklearn.metrics import accuracy_score,f1_score,recall_score,precision_score
import joblib
from pathlib import Path

# Path
base = Path(__file__).resolve().parent.parent.parent

# Best Params
params = joblib.load(base / "artifacts" / "best_params.pkl")

m1 = params['Ligtgbm']
m2 = params['LightSVC']
m3 = params['xgb']

# Models
estimators = [
    ('lgbm',LGBMClassifier(**m1)),
    ('LSVC',LinearSVC(**m2)),
    ('xgb',XGBClassifier(**m3))
]

# Meta Model
meta_model = StackingClassifier(estimators=estimators,final_estimator=LogisticRegression(max_iter=500),
                                cv=5,passthrough=True)
meta_model.fit(Xtrain,ytrain)

pred = meta_model.predict(Xtest)

# Metrics
ac_score = accuracy_score(ytest,pred)
f_score = f1_score(ytest,pred)
r_score = recall_score(ytest,pred)
p_score = precision_score(ytest,pred)

# Saving Metrics
scores = pd.DataFrame(
    {
        "Metrics":["Accuracy_score",'f1_score','recall_score','precison_score'],
        "score" : [ac_score,f_score,r_score,p_score]
    }
)

scores.to_csv('scores.csv',index=False)

# Saving Model
joblib.dump(meta_model,'../../artifacts/meta_model.pkl')