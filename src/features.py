
import pandas as pd


def build_features(events):
    df = events.copy()

    df["date"] = df["timestamp"].dt.date.astype(str)
    df["hour"] = df["timestamp"].dt.hour

    df["after_hours"] = (
        (df["hour"] < 8) | (df["hour"] >= 18)
    ).astype(int)

    df["is_login"] = (
        df["event_type"].str.contains("login", na=False)
    ).astype(int)

    df["is_file"] = (
        df["event_type"].str.contains("file", na=False)
    ).astype(int)

    return df.groupby(["user_id", "date"]).agg(
        total_events=("event_type", "size"),
        login_count=("is_login", "sum"),
        file_access_count=("is_file", "sum"),
        failed_login_count=("failed_logins", "sum"),
        usb_event_count=("usb_connected", "sum"),
        after_hours_count=("after_hours", "sum"),
    ).reset_index()
