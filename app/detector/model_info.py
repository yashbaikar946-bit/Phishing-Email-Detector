
from datetime import datetime


def get_model_information():
    return {
        "model_name": "Logistic Regression",
        "model_version": "1.0.0",
        "feature_extraction": "TF-IDF",
        "training_algorithm": "Supervised Learning",
        "trained_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }
