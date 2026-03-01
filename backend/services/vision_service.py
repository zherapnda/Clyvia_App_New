"""
Computer Vision Service
Handles image segmentation, feature extraction, and color analysis.

Implements:
- YOLOv8-Nano for cup detection (stub for demo)
- CIELAB color space conversion
- Turbidity measurement via Laplacian variance
"""

import numpy as np
from typing import Dict, List
import cv2


class VisionService:
    """
    Service for computer vision operations:
    1. Intelligent Segmentation (cup detection)
    2. Feature Extraction (colorimetry + turbidity)
    """
    
    def __init__(self):
        """Initialize vision service"""
        pass
    
    async def segment_image(self, image_data: bytes) -> Dict:
        """
        Perform intelligent segmentation to find cup and extract ROI/Annulus.
        
        In production, this would use YOLOv8-Nano for object detection.
        For demo, returns mock segmentation results.
        
        Args:
            image_data: Raw image bytes
        
        Returns:
            Dictionary with:
            - cup_detected: Boolean
            - liquid_pixels: RGB array of inner circle (liquid)
            - napkin_pixels: RGB array of outer ring (napkin)
        """
        try:
            # Decode image
            nparr = np.frombuffer(image_data, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if image is None:
                return {
                    "cup_detected": False,
                    "liquid_pixels": None,
                    "napkin_pixels": None
                }
            
            # Convert BGR to RGB
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # For demo: Simple center-based segmentation
            # In production: YOLOv8-Nano would detect cup bounding box
            height, width = image_rgb.shape[:2]
            center_x, center_y = width // 2, height // 2
            
            # Assume cup is in center, estimate size
            # Inner circle (liquid ROI): 30% of image width
            # Outer ring (napkin annulus): 30-50% of image width
            inner_radius = int(min(width, height) * 0.15)
            outer_radius = int(min(width, height) * 0.25)
            
            # Create masks
            y, x = np.ogrid[:height, :width]
            center_dist = np.sqrt((x - center_x)**2 + (y - center_y)**2)
            
            inner_mask = center_dist <= inner_radius
            annulus_mask = (center_dist > inner_radius) & (center_dist <= outer_radius)
            
            # Extract pixels
            liquid_pixels = image_rgb[inner_mask]
            napkin_pixels = image_rgb[annulus_mask]
            
            # Reshape for processing (if needed)
            # For demo, we'll return a simplified version
            # In production, maintain spatial structure
            
            # Check if we have enough pixels
            cup_detected = len(liquid_pixels) > 100 and len(napkin_pixels) > 100
            
            return {
                "cup_detected": cup_detected,
                "liquid_pixels": image_rgb,  # Full image for demo (would be ROI in production)
                "napkin_pixels": napkin_pixels.reshape(-1, 3) if cup_detected else None,
                "image_shape": image_rgb.shape
            }
            
        except Exception as e:
            return {
                "cup_detected": False,
                "liquid_pixels": None,
                "napkin_pixels": None,
                "error": str(e)
            }
    
    async def extract_features(
        self,
        calibrated_pixels: np.ndarray,
        original_pixels: np.ndarray
    ) -> Dict:
        """
        Extract multi-modal features from calibrated image.
        
        Features:
        - Colorimetry: Mean color in CIELAB space
        - Turbidity: Laplacian variance (edge sharpness)
        - Precipitate count: Particle detection
        
        Args:
            calibrated_pixels: RGB pixels after napkin calibration
            original_pixels: Original RGB pixels (for reference)
        
        Returns:
            Dictionary matching VisualMeasurements model
        """
        try:
            # Convert to numpy array if needed
            if isinstance(calibrated_pixels, list):
                calibrated_pixels = np.array(calibrated_pixels)
            
            # Ensure 2D array (N, 3) for color calculations
            if len(calibrated_pixels.shape) == 3:
                pixels_flat = calibrated_pixels.reshape(-1, 3)
            else:
                pixels_flat = calibrated_pixels
            
            # Feature A: Colorimetry (CIELAB)
            mean_rgb = np.mean(pixels_flat, axis=0)
            mean_lab = self._rgb_to_lab(mean_rgb)
            
            # Feature B: Turbidity (Laplacian Variance)
            # Convert to grayscale for edge detection
            if len(calibrated_pixels.shape) == 3:
                gray = cv2.cvtColor(calibrated_pixels.astype(np.uint8), cv2.COLOR_RGB2GRAY)
            else:
                # If we only have flat pixels, estimate turbidity from color variance
                gray = np.mean(pixels_flat, axis=1).reshape(calibrated_pixels.shape[:2]) if len(calibrated_pixels.shape) == 3 else None
            
            if gray is not None and len(gray.shape) == 2:
                laplacian = cv2.Laplacian(gray, cv2.CV_64F)
                laplacian_variance = np.var(laplacian)
                # Normalize to 0-1 range (turbidity index)
                # Higher variance = sharper edges = clearer = lower turbidity
                turbidity_index = 1.0 - min(laplacian_variance / 1000.0, 1.0)
            else:
                # Fallback: estimate from color variance
                color_variance = np.var(pixels_flat, axis=0)
                turbidity_index = min(np.mean(color_variance) / 100.0, 1.0)
            
            # Feature C: Precipitate Count
            # Simplified: count of dark particles (for demo)
            precipitate_count = self._count_precipitates(calibrated_pixels)
            
            return {
                "mean_color_lab": mean_lab.tolist(),
                "turbidity_index": float(turbidity_index),
                "precipitate_count": int(precipitate_count)
            }
            
        except Exception as e:
            # Return default values on error
            return {
                "mean_color_lab": [50.0, 0.0, 0.0],
                "turbidity_index": 0.5,
                "precipitate_count": 0,
                "error": str(e)
            }
    
    def _rgb_to_lab(self, rgb: np.ndarray) -> np.ndarray:
        """
        Convert RGB to CIELAB color space.
        Simplified conversion for demo purposes.
        """
        # Normalize RGB to 0-1
        rgb_norm = rgb / 255.0
        
        # Apply gamma correction
        rgb_linear = np.where(rgb_norm > 0.04045,
                             ((rgb_norm + 0.055) / 1.055) ** 2.4,
                             rgb_norm / 12.92)
        
        # Convert to XYZ (simplified D65 illuminant)
        # This is a simplified conversion - production would use full colorimetry
        x = rgb_linear[0] * 0.4124564 + rgb_linear[1] * 0.3575761 + rgb_linear[2] * 0.1804375
        y = rgb_linear[0] * 0.2126729 + rgb_linear[1] * 0.7151522 + rgb_linear[2] * 0.0721750
        z = rgb_linear[0] * 0.0193339 + rgb_linear[1] * 0.1191920 + rgb_linear[2] * 0.9503041
        
        # Normalize by D65 white point
        x /= 0.95047
        z /= 1.08883
        
        # Convert to LAB
        fx = self._lab_f(x)
        fy = self._lab_f(y)
        fz = self._lab_f(z)
        
        L = 116.0 * fy - 16.0
        a = 500.0 * (fx - fy)
        b = 200.0 * (fy - fz)
        
        return np.array([L, a, b])
    
    def _lab_f(self, t: float) -> float:
        """Helper function for LAB conversion"""
        delta = 6.0 / 29.0
        if t > delta**3:
            return t**(1.0/3.0)
        else:
            return t / (3.0 * delta**2) + 4.0 / 29.0
    
    def _count_precipitates(self, pixels: np.ndarray) -> int:
        """
        Count visible precipitate particles.
        Simplified for demo: counts dark regions.
        """
        try:
            if len(pixels.shape) == 3:
                gray = cv2.cvtColor(pixels.astype(np.uint8), cv2.COLOR_RGB2GRAY)
            else:
                return 0
            
            # Threshold for dark particles
            _, binary = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY_INV)
            
            # Find contours
            contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            # Count significant particles (area > threshold)
            min_area = 10
            count = sum(1 for c in contours if cv2.contourArea(c) > min_area)
            
            return count
            
        except Exception:
            return 0


