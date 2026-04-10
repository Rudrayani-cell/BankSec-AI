"""
Anomaly Detection Engine using Isolation Forest.

TO BE IMPLEMENTED BY MEMBER D:
- train() method: Fit the model on historical 'normal' employee activity data.
- predict() method: Return anomaly flag + confidence + reasons for transparency (XAI).

Strategy:
Use sklearn.ensemble.IsolationForest. This unsupervised approach is perfect for 
insider threats because it 'isolates' unusual paths in the feature space without 
needing millions of labeled fraud examples.
"""

import numpy as np


class AnomalyDetector:
    """
    Isolation Forest based anomaly detector for employee behavior.

    Features used (The Behavioral Fingerprint):
        - login_hour (0-23): Contextual time of activity.
        - session_duration_min (float): Is the user staying longer than usual?
        - download_count (int): Frequency of file access.
        - data_volume_mb (float): Size of data leaving the system.
        - failed_logins (int): Possible credential stuffing or brute force signs.
        - accessed_restricted (0 or 1): Privilege escalation indicators.
    """

    def __init__(self):
        self.model = None
        self.is_trained = False

    def train(self, training_data: np.ndarray):
        """
        Fit the Isolation Forest model on historical 'normal' activity data.

        Args:
            training_data: numpy array of shape (n_samples, 6) with columns:
                [login_hour, session_duration, download_count,
                 data_volume_mb, failed_logins, accessed_restricted]
        """
        # TODO: Member D implements this
        # Use sklearn.ensemble.IsolationForest
        # Set contamination from config.ANOMALY_CONTAMINATION
        pass

    def predict(self, activity: dict) -> dict:
        """
        Predict if an activity is anomalous.

        Args:
            activity: dict with keys matching the feature columns

        Returns:
            dict with keys: is_anomaly (bool), confidence (float), reasons (list[str])
        """
        # TODO: Member D implements this
        return {
            "is_anomaly": False,
            "confidence": 0.0,
            "reasons": []
        }


# Singleton instance — initialized in main.py on startup
detector = AnomalyDetector()
