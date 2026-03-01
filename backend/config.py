"""
Configuration settings for Clyvia Backend
"""

import os
from typing import Optional

class Settings:
    """Application settings"""
    
    # API Settings
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Clyvia Food Safety API"
    VERSION: str = "1.0.0"
    
    # Server Settings
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # CORS Settings
    CORS_ORIGINS: list = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://localhost:3000"
    ).split(",")
    
    # Calibration Settings
    MIN_NAPkin_BRIGHTNESS: int = int(os.getenv("MIN_NAPkin_BRIGHTNESS", "180"))
    MAX_NAPkin_VARIANCE: int = int(os.getenv("MAX_NAPkin_VARIANCE", "30"))
    MIN_NAPkin_SATURATION: float = float(os.getenv("MIN_NAPkin_SATURATION", "0.1"))
    
    # Model Settings (for future ML integration)
    MODEL_PATH: Optional[str] = os.getenv("MODEL_PATH", None)
    USE_ONNX: bool = os.getenv("USE_ONNX", "false").lower() == "true"
    
    # Firebase Settings (for optional analytics)
    FIREBASE_CREDENTIALS_PATH: Optional[str] = os.getenv("FIREBASE_CREDENTIALS_PATH", None)
    FIREBASE_PROJECT_ID: Optional[str] = os.getenv("FIREBASE_PROJECT_ID", None)
    
    # Security
    API_KEY: Optional[str] = os.getenv("API_KEY", None)
    ENABLE_AUTH: bool = os.getenv("ENABLE_AUTH", "false").lower() == "true"
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()


