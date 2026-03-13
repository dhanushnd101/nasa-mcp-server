import os 
from dotenv import load_dotenv
import requests
from typing import Dict, Any, Optional

load_dotenv()
NASA_API_KEY = os.getenv("NASA_API_KEY") or "DEMO_KEY"

def make_api_request(url: str, params: Dict, timeout: int = 10) -> Optional[Dict]:
    """Make an API request with timeout and error handling.

    Args:
        url (str): The API endpoint URL.
        params (Dict): Query parameters for the request.
        timeout (int, optional): Request timeout in seconds. Defaults to 10.

    Returns:
        Optional[Dict]: Parsed JSON response if successful, None if an error occurs.

    Raises:
        requests.exceptions.Timeout: If the request times out.
        requests.exceptions.RequestException: For other request-related errors. 
    """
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
    """Get the Astronomy Picture of the Day (APOD) from NASA API.

    Args:
        api_key (str, optional): NASA API key. Defaults to NASA_API_KEY from environment.
        date (Optional[str], optional): Specific date in YYYY-MM-DD format. Defaults to today.

    Returns:
        Optional[Dict]: APOD data including title, explanation, and image URL, or None if error.
    """
    url = "https://api.nasa.gov/planetary/apod"
    params = {"api_key": api_key}
    if date:
        params["date"] = date
    return make_api_request(url, params, timeout=10)
 
def search_image(query: str, size: int = 3) -> Optional[Dict]:
    """Search for images using NASA's Image and Video Library API.

    Args:
        query (str): Search query string.
        size (int, optional): Number of results to return. Defaults to 3.

    Returns:
        Optional[Dict]: Search results containing image metadata, or None if error.
    """
    url = "https://images-api.nasa.gov/search"
    params = {
        "q": query, 
        "media_type": "image", 
        "page": 1, 
        "page_size": size
    }
    return make_api_request(url, params, timeout=15)
    
