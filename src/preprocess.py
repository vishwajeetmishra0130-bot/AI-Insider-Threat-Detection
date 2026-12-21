
import pandas as pd

REQUIRED = {"user_id", "timestamp", "event_type"}
NUMERIC = ["failed_logins", "file_count", "usb_connected"]


def load_and_clean(path):
    df = pd.read_csv(path)

    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    df = df.dropna(subset=["user_id", "timestamp"])

    df["user_id"] = df["user_id"].astype(str).str.strip()
    df["event_type"] = (
        df["event_type"].astype(str).str.lower().str.strip()
    )

    for col in NUMERIC:
        if col not in df.columns:
            df[col] = 0

        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        ).fillna(0)

    return df.drop_duplicates().reset_index(drop=True)
