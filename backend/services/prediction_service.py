"""
Prediction Service
Implements the Decision Engine using XGBoost classifier.

In production, this would use an ONNX-converted XGBoost model.
For demo, uses rule-based heuristics.
"""

from typing import Dict, List
from models import Prediction
import numpy as np


class PredictionService:
    """
    Service for spoilage prediction using XGBoost classifier.
    
    Input features:
    - Calibrated color (CIELAB)
    - Turbidity index
    - Food category
    
    Output:
    - Risk score (0.0 to 1.0)
    - Risk label (LOW_RISK, MEDIUM_RISK, HIGH_RISK)
    - Confidence percentage
    """
    
    # Baseline colors for different food types (in LAB space)
    # These represent "fresh" reference points
    FRESH_BASELINES = {
        "raw_beef_ground": {"L": 45.0, "a": 20.0, "b": 10.0},
        "raw_beef_steak": {"L": 50.0, "a": 25.0, "b": 12.0},
        "raw_chicken": {"L": 70.0, "a": 5.0, "b": 15.0},
        "raw_pork": {"L": 65.0, "a": 15.0, "b": 8.0},
        "milk": {"L": 95.0, "a": 0.0, "b": 5.0},
        "yogurt": {"L": 90.0, "a": 2.0, "b": 8.0},
        "fish": {"L": 60.0, "a": 10.0, "b": 20.0},
        "unknown": {"L": 50.0, "a": 0.0, "b": 0.0}
    }
    
    def __init__(self):
        """Initialize prediction service"""
        # In production, load ONNX model here
        # self.model = onnxruntime.InferenceSession("model.onnx")
        pass
    
    async def predict_spoilage(
        self,
        color_lab: List[float],
        turbidity_index: float,
        food_category: str
    ) -> Prediction:
        """
        Predict spoilage risk using XGBoost classifier.
        
        Args:
            color_lab: Mean color in CIELAB space [L*, a*, b*]
            turbidity_index: Turbidity score (0-1)
            food_category: Food category identifier
        
        Returns:
            Prediction object with risk score, label, and confidence
        """
        try:
            # In production, this would call the ONNX model:
            # input_features = np.array([color_lab[0], color_lab[1], color_lab[2], turbidity_index, category_id])
            # output = self.model.run(None, {"input": input_features.reshape(1, -1)})
            # risk_score = output[0][0]
            
            # For demo: Rule-based prediction
            risk_score = self._calculate_risk_score_heuristic(
                color_lab, turbidity_index, food_category
            )
            
            # Determine risk label
            if risk_score < 0.3:
                label = "LOW_RISK"
                confidence = min(95.0, 70.0 + (0.3 - risk_score) * 100)
            elif risk_score < 0.7:
                label = "MEDIUM_RISK"
                confidence = 75.0
            else:
                label = "HIGH_RISK"
                confidence = min(95.0, 70.0 + (risk_score - 0.7) * 100)
            
            return Prediction(
                risk_score=float(risk_score),
                label=label,
                confidence=float(confidence)
            )
            
        except Exception as e:
            # Return default prediction on error
            return Prediction(
                risk_score=0.5,
                label="MEDIUM_RISK",
                confidence=50.0
            )
    
    def _calculate_risk_score_heuristic(
        self,
        color_lab: List[float],
        turbidity_index: float,
        food_category: str
    ) -> float:
        """
        Heuristic-based risk calculation for demo purposes.
        In production, this would be replaced by XGBoost model inference.
        """
        # Get baseline for food category
        baseline = self.FRESH_BASELINES.get(
            food_category,
            self.FRESH_BASELINES["unknown"]
        )
        
        # Calculate Delta-E (color distance from fresh baseline)
        delta_L = color_lab[0] - baseline["L"]
        delta_a = color_lab[1] - baseline["a"]
        delta_b = color_lab[2] - baseline["b"]
        delta_e = np.sqrt(delta_L**2 + delta_a**2 + delta_b**2)
        
        # Normalize Delta-E to 0-1 range (assuming max deviation of 50)
        color_deviation = min(delta_e / 50.0, 1.0)
        
        # Combine color deviation and turbidity
        # Higher turbidity = higher risk
        # Higher color deviation = higher risk
        risk_score = (color_deviation * 0.6 + turbidity_index * 0.4)
        
        # Clamp to 0-1
        risk_score = max(0.0, min(1.0, risk_score))
        
        return risk_score


