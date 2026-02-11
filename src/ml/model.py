"""ML model for DDoS detection"""

import joblib
import numpy as np
from pathlib import Path
from typing import Optional, Tuple
import logging

logger = logging.getLogger(__name__)


class DDoSDetectionModel:
    """DDoS detection model wrapper"""
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the DDoS detection model
        
        Args:
            model_path: Path to saved model file
        """
        self.model = None
        self.model_path = model_path or "models/ddos_model.joblib"
        self.load_model()
    
    def load_model(self) -> None:
        """Load the trained model from disk"""
        try:
            model_file = Path(self.model_path)
            if model_file.exists():
                self.model = joblib.load(model_file)
                logger.info(f"Model loaded from {self.model_path}")
            else:
                logger.warning(f"Model file not found at {self.model_path}")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise
    
    def predict(self, features: np.ndarray) -> Tuple[int, float]:
        """
        Predict if traffic is DDoS attack
        
        Args:
            features: Feature vector
            
        Returns:
            Tuple of (prediction, confidence)
            prediction: 0 (normal) or 1 (DDoS)
            confidence: Probability score
        """
        if self.model is None:
            raise ValueError("Model not loaded")
        
        prediction = self.model.predict(features)[0]
        probabilities = self.model.predict_proba(features)[0]
        confidence = float(max(probabilities))
        
        return int(prediction), confidence
    
    def is_ddos(self, features: np.ndarray) -> bool:
        """Check if traffic is DDoS attack"""
        prediction, _ = self.predict(features)
        return prediction == 1
