"""
Napkin Calibration Service
Implements the "Napkin Science" logic - Von Kries Adaptation for color correction.

This is the novel innovation: using the napkin area as a white reference
to normalize lighting conditions in real-time.
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
from models import CalibrationMetadata


class CalibrationService:
    """
    Service for performing napkin calibration using Von Kries adaptation.
    
    The calibration process:
    1. Measures the napkin area (should be white: 255, 255, 255)
    2. Calculates gain factors for each RGB channel
    3. Applies correction to the liquid area
    """
    
    # Uncertainty thresholds for calibration validation
    MIN_NAPkin_BRIGHTNESS = 180  # Minimum average brightness for valid napkin
    MAX_NAPkin_VARIANCE = 30     # Maximum color variance (patterned napkins are invalid)
    MIN_NAPkin_SATURATION = 0.1  # Maximum saturation (colored napkins are invalid)
    
    def __init__(self):
        """Initialize calibration service"""
        pass
    
    async def calibrate_from_napkin(
        self,
        napkin_pixels: np.ndarray,
        inner_circle_pixels: np.ndarray
    ) -> Dict:
        """
        Perform napkin calibration using Von Kries adaptation.
        
        Args:
            napkin_pixels: RGB pixel array from napkin annulus area
            inner_circle_pixels: RGB pixel array from liquid ROI
        
        Returns:
            Dictionary with:
            - calibrated_pixels: Corrected RGB pixels
            - metadata: CalibrationMetadata object
            - error: Boolean indicating if calibration failed
            - error_message: Error description if failed
        """
        try:
            # Validate napkin area (Uncertainty Threshold)
            validation_result = self._validate_napkin_area(napkin_pixels)
            if not validation_result["valid"]:
                return {
                    "calibrated_pixels": inner_circle_pixels,
                    "metadata": None,
                    "error": True,
                    "error_message": validation_result["error_message"]
                }
            
            # Calculate mean RGB values from napkin area
            mean_napkin_rgb = np.mean(napkin_pixels.reshape(-1, 3), axis=0)
            
            # Calculate gain factors (Von Kries Adaptation)
            # Target white: [255, 255, 255]
            target_white = np.array([255.0, 255.0, 255.0])
            gain_factors = target_white / (mean_napkin_rgb + 1e-6)  # Add epsilon to avoid division by zero
            
            # Clamp gain factors to reasonable range (0.5 to 2.0)
            gain_factors = np.clip(gain_factors, 0.5, 2.0)
            
            # Apply correction to liquid pixels
            calibrated_pixels = inner_circle_pixels.copy().astype(np.float32)
            calibrated_pixels[:, :, 0] *= gain_factors[0]  # Red channel
            calibrated_pixels[:, :, 1] *= gain_factors[1]  # Green channel
            calibrated_pixels[:, :, 2] *= gain_factors[2]  # Blue channel
            
            # Clamp to valid RGB range
            calibrated_pixels = np.clip(calibrated_pixels, 0, 255).astype(np.uint8)
            
            # Detect substrate type (simplified for demo)
            substrate = self._detect_substrate(napkin_pixels)
            
            # Detect lighting condition (simplified for demo)
            lighting = self._detect_lighting_condition(mean_napkin_rgb)
            
            # Create metadata
            metadata = CalibrationMetadata(
                substrate_detected=substrate,
                lighting_condition=lighting,
                white_balance_gain=gain_factors.tolist()
            )
            
            return {
                "calibrated_pixels": calibrated_pixels,
                "metadata": metadata,
                "error": False,
                "error_message": None
            }
            
        except Exception as e:
            return {
                "calibrated_pixels": inner_circle_pixels,
                "metadata": None,
                "error": True,
                "error_message": f"Calibration error: {str(e)}"
            }
    
    def _validate_napkin_area(self, napkin_pixels: np.ndarray) -> Dict:
        """
        Validate that napkin area is suitable for calibration.
        Implements the "Uncertainty Threshold" guardrail.
        
        Returns:
            Dictionary with 'valid' boolean and optional 'error_message'
        """
        if napkin_pixels.size == 0:
            return {
                "valid": False,
                "error_message": "CALIBRATION_ERROR: Napkin area is empty"
            }
        
        # Reshape to (N, 3) for easier processing
        pixels = napkin_pixels.reshape(-1, 3)
        
        # Check brightness
        mean_brightness = np.mean(pixels)
        if mean_brightness < self.MIN_NAPkin_BRIGHTNESS:
            return {
                "valid": False,
                "error_message": "CALIBRATION_ERROR: Napkin area too dark. Please retake photo with better lighting."
            }
        
        # Check color variance (patterned napkins)
        rgb_variance = np.var(pixels, axis=0)
        max_variance = np.max(rgb_variance)
        if max_variance > self.MAX_NAPkin_VARIANCE:
            return {
                "valid": False,
                "error_message": "CALIBRATION_ERROR: Patterned or colored napkin detected. Please use a plain white napkin."
            }
        
        # Check saturation (colored napkins)
        # Convert to HSV and check saturation
        max_saturation = self._calculate_max_saturation(pixels)
        if max_saturation > self.MIN_NAPkin_SATURATION:
            return {
                "valid": False,
                "error_message": "CALIBRATION_ERROR: Colored napkin detected. Please use a plain white napkin."
            }
        
        return {"valid": True}
    
    def _calculate_max_saturation(self, rgb_pixels: np.ndarray) -> float:
        """Calculate maximum saturation in HSV space"""
        # Simplified saturation calculation
        rgb_normalized = rgb_pixels.astype(np.float32) / 255.0
        max_vals = np.max(rgb_normalized, axis=1)
        min_vals = np.min(rgb_normalized, axis=1)
        delta = max_vals - min_vals
        saturation = np.where(max_vals > 0, delta / max_vals, 0)
        return np.max(saturation)
    
    def _detect_substrate(self, napkin_pixels: np.ndarray) -> str:
        """Detect substrate type (simplified for demo)"""
        # In production, this would use texture analysis
        # For demo, return a default
        return "paper_towel"
    
    def _detect_lighting_condition(self, mean_rgb: np.ndarray) -> str:
        """Detect lighting condition from color temperature"""
        # Simplified detection based on RGB ratios
        # Warm light: higher red/blue ratio
        # Cool light: higher blue/red ratio
        
        red_blue_ratio = mean_rgb[0] / (mean_rgb[2] + 1e-6)
        
        if red_blue_ratio > 1.2:
            return "warm_indoor_led"
        elif red_blue_ratio < 0.9:
            return "cool_daylight"
        else:
            return "natural_daylight"


