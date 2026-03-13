import os 
from dotenv import load_dotenv
import requests
from typing import Dict, Any, Optional

load_dotenv()
NASA_API_KEY = os.getenv("NASA_API_KEY") or "DEMO_KEY"

def make_api_request(url: str, params: Dict, timeout: int = 10) -> Optional[Dict]:
    """Make the API request with timeout handling."""
    try:
        response = requests.get(url, params=params, timeout=timeout)
        response.raise_for_status()  # Raise an error for bad status codes
        return response.json()
    except requests.exceptions.Timeout:
        print("The request timed out. Please try again later.")
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
    return None

def get_apod(api_key=NASA_API_KEY, date: Optional[str] = None):
    """Get the Astronomy Picture of the Day (APOD) from NASA API."""
    url = "https://api.nasa.gov/planetary/apod"
    params = {"api_key": api_key}
    if date:
        params["date"] = date
    return make_api_request(url, params, timeout=10)

def search_image(query: str, size: int = 3) -> Optional[Dict]:
    """Search for images using NASA's Image and Video Library API."""
    url = "https://images-api.nasa.gov/search"
    params = {
        "q": query, 
        "media_type": "image", 
        "page": 1, 
        "page_size": size
    }
    return make_api_request(url, params, timeout=15)
    
