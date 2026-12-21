import pandas as pd
from src.preprocess import load_and_clean


def test_load_and_clean():
    data = {
        "user_id": [101, 102],
        "timestamp": ["2026-12-20 09:00:00", "2026-12-20 10:00:00"],
        "event_type": ["LOGIN", "FILE_ACCESS"]
    }

    df = pd.DataFrame(data)
    df.to_csv("test_data.csv", index=False)

    result = load_and_clean("test_data.csv")

    assert len(result) == 2
    assert result["user_id"].iloc[0] == "101"
    assert result["event_type"].iloc[0] == "login"