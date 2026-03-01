"""
Example script showing how to use the Clyvia Backend API
This is for demonstration and testing purposes.
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_food_categories():
    """Test the food categories endpoint"""
    print("Testing food categories...")
    response = requests.get(f"{BASE_URL}/api/v1/food-categories")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_scan(image_path: str, food_category: str = "raw_beef_ground"):
    """
    Test the main scan endpoint
    
    Args:
        image_path: Path to image file
        food_category: Food category identifier
    """
    print(f"Testing scan endpoint with image: {image_path}")
    print(f"Food category: {food_category}")
    
    with open(image_path, "rb") as f:
        files = {"file": (image_path, f, "image/jpeg")}
        data = {"food_category": food_category}
        response = requests.post(
            f"{BASE_URL}/api/v1/scan",
            files=files,
            data=data
        )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"Error: {response.text}")
    print()

def test_calibrate(image_path: str):
    """Test the calibration endpoint"""
    print(f"Testing calibration endpoint with image: {image_path}")
    
    with open(image_path, "rb") as f:
        files = {"file": (image_path, f, "image/jpeg")}
        response = requests.post(
            f"{BASE_URL}/api/v1/calibrate",
            files=files
        )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"Error: {response.text}")
    print()

if __name__ == "__main__":
    print("=" * 60)
    print("Clyvia Backend API - Example Usage")
    print("=" * 60)
    print()
    
    # Test health check
    try:
        test_health_check()
        test_food_categories()
        
        # Uncomment to test with an actual image:
        # test_scan("path/to/your/image.jpg", "raw_beef_ground")
        # test_calibrate("path/to/your/image.jpg")
        
        print("Basic tests completed!")
        
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API.")
        print("Make sure the server is running: uvicorn main:app --reload")
    except Exception as e:
        print(f"Error: {e}")


