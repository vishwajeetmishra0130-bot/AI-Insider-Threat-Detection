
from sklearn.ensemble import IsolationForest

FEATURES = [
    "total_events",
    "login_count",
    "file_access_count",
    "failed_login_count",
    "usb_event_count",
    "after_hours_count"
]


def train_and_score(feature_table, contamination=0.10):

    if feature_table.empty:
        raise ValueError("Feature table is empty")

    X = feature_table[FEATURES].fillna(0)

    model = IsolationForest(
        n_estimators=150,
        contamination=contamination,
        random_state=42
    )

    model.fit(X)

    scored = feature_table.copy()

    scored["anomaly_score"] = -model.decision_function(X)
    scored["prediction"] = model.predict(X)

    high = scored["anomaly_score"].quantile(0.90)
    medium = scored["anomaly_score"].quantile(0.70)

    scored["risk_level"] = "Low"

    scored.loc[
        scored["anomaly_score"] >= medium,
        "risk_level"
    ] = "Medium"

    scored.loc[
        scored["anomaly_score"] >= high,
        "risk_level"
    ] = "High"

    return model, scored
