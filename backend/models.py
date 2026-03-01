"""
Pydantic models for Clyvia API request/response schemas.
Matches the JSON structure from the architecture document.
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import datetime


class CalibrationMetadata(BaseModel):
    """Metadata about the napkin calibration process"""
    substrate_detected: str = Field(..., description="Type of substrate detected (e.g., 'paper_towel', 'napkin')")
    lighting_condition: str = Field(..., description="Detected lighting condition (e.g., 'warm_indoor_led', 'natural_daylight')")
    white_balance_gain: List[float] = Field(..., description="RGB gain factors [k_R, k_G, k_B] from Von Kries adaptation")


class VisualMeasurements(BaseModel):
    """Visual measurements extracted from the calibrated image"""
    mean_color_lab: List[float] = Field(..., description="Mean color in CIELAB space [L*, a*, b*]")
    turbidity_index: float = Field(..., ge=0.0, le=1.0, description="Turbidity score (0 = clear, 1 = opaque)")
    precipitate_count: int = Field(..., ge=0, description="Number of visible precipitate particles")


class Prediction(BaseModel):
    """Spoilage prediction results"""
    risk_score: float = Field(..., ge=0.0, le=1.0, description="Probability of spoilage (0.0 = fresh, 1.0 = spoiled)")
    label: Literal["LOW_RISK", "MEDIUM_RISK", "HIGH_RISK"] = Field(..., description="Risk category")
    confidence: float = Field(..., ge=0.0, le=100.0, description="Confidence percentage (0-100)")


class ScanResponse(BaseModel):
    """Complete scan analysis response"""
    scan_id: str = Field(..., description="Unique scan identifier (UUID)")
    timestamp: str = Field(..., description="ISO 8601 timestamp")
    food_category: str = Field(..., description="Food category identifier")
    calibration_metadata: CalibrationMetadata
    visual_measurements: VisualMeasurements
    prediction: Prediction


class ScanRequest(BaseModel):
    """Request model for scan endpoint (optional, currently using file upload)"""
    food_category: Optional[str] = None
    include_raw_data: bool = False


class DataUploadRequest(BaseModel):
    """Request for uploading anonymized data for model improvement"""
    scan_id: str
    food_category: str
    prediction: Prediction
    visual_measurements: VisualMeasurements
    user_consent: bool = Field(..., description="User consent for data donation")
    anonymized: bool = Field(default=True, description="Whether data is anonymized")


class DataUploadResponse(BaseModel):
    """Response for data upload"""
    upload_id: str
    timestamp: str
    status: Literal["received", "processed", "error"]
    message: str


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    error_code: str
    message: str
    timestamp: str


