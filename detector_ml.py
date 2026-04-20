
import numpy as np
from sklearn.ensemble import IsolationForest

def detect_attack_ml(logs):
    X = np.array([[log["fail"]] for log in logs])

    model = IsolationForest(contamination=0.3, random_state=42)
    preds = model.fit_predict(X)

    alerts = []
    scores = []

    for log, p in zip(logs, preds):
        score = 1 if p == -1 else 0
        scores.append({"ip": log["ip"], "fail": log["fail"], "risk": score})
        if p == -1:
            alerts.append(log["ip"])

    return {"alerts": alerts, "scores": scores}
