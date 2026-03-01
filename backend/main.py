"""
Clyvia Backend - Food Spoilage Detection API
Hybrid Edge Model: Mobile performs CV, Cloud provides intelligence

This backend implements the "Napkin Calibration" system for food safety detection.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Optional, List
import uuid
from datetime import datetime

from models import (
    ScanRequest,
    ScanResponse,
    CalibrationMetadata,
    VisualMeasurements,
    Prediction,
    DataUploadRequest,
    DataUploadResponse,
    ErrorResponse
)
from services.calibration_service import CalibrationService
from services.vision_service import VisionService
from services.prediction_service import PredictionService
from config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Hybrid Edge Model for Food Spoilage Detection using Napkin Calibration",
    version=settings.VERSION
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
calibration_service = CalibrationService()
vision_service = VisionService()
prediction_service = PredictionService()


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "architecture": "Hybrid Edge Model"
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "services": {
            "calibration": "operational",
            "vision": "operational",
            "prediction": "operational"
        }
    }


@app.post("/api/v1/scan", response_model=ScanResponse)
async def analyze_food_image(
    file: UploadFile = File(...),
    food_category: Optional[str] = None
):
    """
    Main endpoint for food spoilage detection.
    
    This endpoint performs:
    1. Intelligent Segmentation (YOLOv8-Nano for cup detection)
    2. Napkin Calibration (Von Kries Adaptation)
    3. Multi-Modal Feature Extraction (Colorimetry + Turbidity)
    4. Decision Engine (XGBoost Classification)
    
    Args:
        file: Image file (JPEG/PNG) containing food sample with napkin
        food_category: Optional food category (e.g., "raw_beef_ground", "milk", "chicken")
    
    Returns:
        ScanResponse with complete analysis including risk score
    """
    try:
        # Generate scan ID
        scan_id = str(uuid.uuid4())
        
        # Read image data
        image_data = await file.read()
        
        # Step 1: Intelligent Segmentation
        # Detect cup and extract ROI (Inner Circle) and Annulus (Napkin Ring)
        segmentation_result = await vision_service.segment_image(image_data)
        
        if not segmentation_result["cup_detected"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cup not detected in image. Please ensure the cup is visible."
            )
        
        # Step 2: Napkin Calibration
        # Calculate white balance gain factors from napkin area
        calibration_result = await calibration_service.calibrate_from_napkin(
            napkin_pixels=segmentation_result["napkin_pixels"],
            inner_circle_pixels=segmentation_result["liquid_pixels"]
        )
        
        # Check for calibration errors (uncertainty threshold)
        if calibration_result["error"]:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"CALIBRATION_ERROR: {calibration_result['error_message']}"
            )
        
        # Step 3: Multi-Modal Feature Extraction
        # Extract colorimetry (CIELAB) and turbidity measurements
        visual_measurements = await vision_service.extract_features(
            calibrated_pixels=calibration_result["calibrated_pixels"],
            original_pixels=segmentation_result["liquid_pixels"]
        )
        
        # Step 4: Decision Engine
        # XGBoost classifier for spoilage prediction
        prediction = await prediction_service.predict_spoilage(
            color_lab=visual_measurements["mean_color_lab"],
            turbidity_index=visual_measurements["turbidity_index"],
            food_category=food_category or "unknown"
        )
        
        # Build response
        response = ScanResponse(
            scan_id=scan_id,
            timestamp=datetime.utcnow().isoformat() + "Z",
            food_category=food_category or "unknown",
            calibration_metadata=calibration_result["metadata"],
            visual_measurements=visual_measurements,
            prediction=prediction
        )
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.post("/api/v1/calibrate", response_model=dict)
async def calibrate_only(
    file: UploadFile = File(...)
):
    """
    Standalone calibration endpoint for testing napkin calibration.
    Returns only calibration metadata without full analysis.
    """
    try:
        image_data = await file.read()
        segmentation_result = await vision_service.segment_image(image_data)
        
        if not segmentation_result["cup_detected"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cup not detected in image."
            )
        
        calibration_result = await calibration_service.calibrate_from_napkin(
            napkin_pixels=segmentation_result["napkin_pixels"],
            inner_circle_pixels=segmentation_result["liquid_pixels"]
        )
        
        return {
            "calibration_metadata": calibration_result["metadata"],
            "white_balance_gain": calibration_result["metadata"].white_balance_gain,
            "calibration_status": "success" if not calibration_result["error"] else "error"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Calibration error: {str(e)}"
        )


@app.post("/api/v1/upload-data", response_model=DataUploadResponse)
async def upload_anonymized_data(
    request: DataUploadRequest
):
    """
    Optional endpoint for users to upload anonymized results for model retraining.
    Privacy by Design: Only metadata is stored, not images.
    """
    try:
        # In production, this would store data in Firebase or another database
        # For demo purposes, we just acknowledge receipt
        
        upload_id = str(uuid.uuid4())
        
        return DataUploadResponse(
            upload_id=upload_id,
            timestamp=datetime.utcnow().isoformat() + "Z",
            status="received",
            message="Thank you for contributing to food safety research. Your data has been anonymized and will be used to improve the model."
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Upload error: {str(e)}"
        )


@app.get("/api/v1/food-categories")
async def get_food_categories():
    """
    Returns list of supported food categories for the detection system.
    """
    return {
        "categories": [
            {"id": "raw_beef_ground", "name": "Raw Ground Beef", "description": "Fresh ground beef"},
            {"id": "raw_beef_steak", "name": "Raw Beef Steak", "description": "Fresh beef steak"},
            {"id": "raw_chicken", "name": "Raw Chicken", "description": "Fresh chicken"},
            {"id": "raw_pork", "name": "Raw Pork", "description": "Fresh pork"},
            {"id": "milk", "name": "Milk", "description": "Dairy milk"},
            {"id": "yogurt", "name": "Yogurt", "description": "Dairy yogurt"},
            {"id": "fish", "name": "Fish", "description": "Fresh fish"},
            {"id": "unknown", "name": "Unknown", "description": "Unspecified food type"}
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)

