# Clyvia Backend API

FastAPI backend implementing the **Hybrid Edge Model** for food spoilage detection using the novel **Napkin Calibration** technique.

## Architecture Overview

### The "Hybrid Edge" Model

- **Layer A: Mobile "Brain" (Edge)**: Performs computer vision, napkin calibration, and safety scoring instantly on-device
- **Layer B: Cloud "Gym" (Server)**: Optional opt-in service for users to upload anonymized results to retrain and improve model accuracy

### The Core Pipeline: "Napkin Science" Logic

1. **Intelligent Segmentation**: YOLOv8-Nano detects cup and extracts ROI (liquid) and annulus (napkin)
2. **Napkin Calibration**: Von Kries adaptation uses napkin area as white reference for color correction
3. **Multi-Modal Feature Extraction**: 
   - Colorimetry in CIELAB space
   - Turbidity via Laplacian variance
4. **Decision Engine**: XGBoost classifier predicts spoilage risk

## Technology Stack

- **Framework**: FastAPI (Python)
- **Computer Vision**: OpenCV
- **ML Model**: XGBoost (converted to ONNX for mobile deployment)
- **Deployment**: Google Cloud Run (serverless)
- **Database**: Firebase (for optional analytics)

## Installation

### Prerequisites

- Python 3.9 or higher
- pip or poetry

### Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

### Development Mode

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

Once the server is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Health Check
- `GET /` - Basic health check
- `GET /health` - Detailed health status

### Main Endpoints

#### `POST /api/v1/scan`
Main endpoint for food spoilage detection.

**Request:**
- `file`: Image file (JPEG/PNG) - multipart/form-data
- `food_category`: Optional string (e.g., "raw_beef_ground", "milk")

**Response:**
```json
{
  "scan_id": "uuid-5542-a1b2",
  "timestamp": "2024-05-20T14:30:00Z",
  "food_category": "raw_beef_ground",
  "calibration_metadata": {
    "substrate_detected": "paper_towel",
    "lighting_condition": "warm_indoor_led",
    "white_balance_gain": [1.2, 1.2, 1.6]
  },
  "visual_measurements": {
    "mean_color_lab": [54.2, 40.1, 20.5],
    "turbidity_index": 0.85,
    "precipitate_count": 12
  },
  "prediction": {
    "risk_score": 0.88,
    "label": "HIGH_RISK",
    "confidence": 94.5
  }
}
```

#### `POST /api/v1/calibrate`
Standalone calibration endpoint for testing napkin calibration.

#### `POST /api/v1/upload-data`
Optional endpoint for users to upload anonymized data for model improvement.

#### `GET /api/v1/food-categories`
Returns list of supported food categories.

## Security & Ethics Guardrails

### Uncertainty Threshold
The system implements validation checks:
- **Dark Napkin**: If napkin area is too dark (< 180 brightness), returns `CALIBRATION_ERROR`
- **Patterned Napkin**: If color variance is too high, rejects calibration
- **Colored Napkin**: If saturation exceeds threshold, forces retake

### Privacy by Design
- Images are processed in RAM and discarded
- No images are uploaded to cloud unless user explicitly opts in
- Only anonymized metadata is stored for model improvement

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── models.py              # Pydantic models for request/response
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── services/
    ├── __init__.py
    ├── calibration_service.py  # Napkin calibration logic
    ├── vision_service.py       # Computer vision operations
    └── prediction_service.py   # XGBoost prediction engine
```

## Development Notes

### Current Implementation Status

This is a **demo/placeholder** implementation:
- ✅ API structure and endpoints are complete
- ✅ Data models match the architecture specification
- ✅ Napkin calibration logic is implemented (Von Kries adaptation)
- ⚠️ Computer vision uses simplified segmentation (not YOLOv8-Nano)
- ⚠️ Prediction uses rule-based heuristics (not actual XGBoost model)
- ⚠️ No actual ML model inference (ONNX runtime not integrated)

### For Production Deployment

1. **Integrate YOLOv8-Nano**: Replace simplified segmentation with actual object detection
2. **Load XGBoost Model**: Convert trained model to ONNX and integrate inference
3. **Add Database**: Connect to Firebase for analytics storage
4. **Add Authentication**: Implement user authentication for data uploads
5. **Add Rate Limiting**: Protect API from abuse
6. **Add Logging**: Implement proper logging and monitoring
7. **Environment Variables**: Move configuration to environment variables
8. **Docker**: Create Dockerfile for containerized deployment

## Testing

Run tests with pytest:
```bash
pytest
```

## Deployment to Google Cloud Run

1. Build container:
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/clyvia-backend
```

2. Deploy:
```bash
gcloud run deploy clyvia-backend \
  --image gcr.io/PROJECT_ID/clyvia-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

## License

This project is private and proprietary.

## Support

For questions or issues, contact the development team.

---

**Clyvia Backend** - Making food safety accessible through technology and science.


