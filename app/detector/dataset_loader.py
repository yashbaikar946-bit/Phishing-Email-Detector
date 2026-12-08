
import pandas as pd
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dataset"
    / "phishing_emails.csv"
)


def load_dataset():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    required_columns = {"text", "label"}

    if not required_columns.issubset(df.columns):
        raise ValueError(
            "Dataset must contain 'text' and 'label' columns."
        )

    df = df[["text", "label"]].dropna()

    df["text"] = df["text"].astype(str).str.strip()
    df = df[df["text"] != ""]

    df["label"] = df["label"].replace({
        "legitimate": 0,
        "ham": 0,
        "phishing": 1,
        "spam": 1
    })

    df["label"] = pd.to_numeric(
        df["label"], errors="coerce"
    )

    df = df.dropna(subset=["label"])
    df["label"] = df["label"].astype(int)

    if not set(df["label"].unique()).issubset({0, 1}):
        raise ValueError("Labels must be 0 or 1.")

    if len(df["label"].unique()) < 2:
        raise ValueError(
            "Dataset must contain both legitimate and phishing emails."
        )

    return df["text"].tolist(), df["label"].tolist()
