
from pathlib import Path

from src.preprocess import load_and_clean
from src.features import build_features
from src.model import train_and_score

INPUT = Path("data/activity_logs.csv")
OUT = Path("results")


def main():
    if not INPUT.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT}"
        )

    OUT.mkdir(exist_ok=True)

    events = load_and_clean(INPUT)
    features = build_features(events)

    model, scored = train_and_score(features)

    scored.to_csv(
        OUT / "scored_activity.csv",
        index=False
    )

    alerts = scored[scored.risk_level != "Low"]

    alerts.to_csv(
        OUT / "alerts.csv",
        index=False
    )

    print(f"Events processed: {len(events)}")
    print(f"User-day records: {len(features)}")
    print(f"Alerts for review: {len(alerts)}")
    print(f"Results saved in: {OUT.resolve()}")


if __name__ == "__main__":
    main()
