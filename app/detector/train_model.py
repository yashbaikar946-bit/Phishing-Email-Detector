
from app.detector.dataset_loader import load_dataset
from app.detector.ml_engine import PhishingMLDetector
from app.detector.model_info import get_model_information
from app.database import get_db_connection


def train_phishing_model():

    print("Loading phishing email dataset...")

    texts, labels = load_dataset()

    print(f"Total emails loaded: {len(texts)}")
    print("Training machine learning model...")

    detector = PhishingMLDetector()

    results = detector.train(texts, labels)

    detector.save_model()

    model_info = get_model_information()

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO model_information
        (model_name, model_version, accuracy)
        VALUES (?, ?, ?)
        """,
        (
            model_info["model_name"],
            model_info["model_version"],
            results["accuracy"]
        )
    )

    connection.commit()
    connection.close()

    print("\nModel Training Completed!")
    print(f"Model Accuracy: {results['accuracy']}%")

    print("\nClassification Report:")
    print(results["classification_report"])

    print("\nModel information saved to database.")


if __name__ == "__main__":
    train_phishing_model()
