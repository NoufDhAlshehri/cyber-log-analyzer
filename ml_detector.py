import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df):

    features = df.groupby("ip_address").agg({
        "status": lambda x: (x == "failed").sum(),
        "action": "count"
    })

    features.columns = ["failed_attempts", "total_actions"]

    model = IsolationForest(contamination=0.05)

    features["anomaly"] = model.fit_predict(features)

    anomalies = features[features["anomaly"] == -1]

    return anomalies