"""NASA MCP Server.

This module provides an MCP (Model Context Protocol) server for accessing NASA APIs.
It exposes tools to fetch the Astronomy Picture of the Day (APOD) and search NASA's image library.
"""

import json
from mcp.server.fastmcp import FastMCP
from api.nasa import get_apod, search_image

mcp = FastMCP()

@mcp.tool("get_apod")
def get_apod_handler(date: str = None):
    """Fetch NASA's Astronomy Picture of the Day (APOD).

    This MCP tool retrieves the daily astronomical image or video from NASA,
    including a title, detailed explanation, and media URL. You can optionally
    specify a date in YYYY-MM-DD format to get the APOD for a specific past date.
    If no date is provided, it returns today's APOD.

    The response is a JSON object containing fields like:
    - 'title': The title of the image/video
    - 'explanation': Detailed description of the astronomical content
    - 'url': Standard resolution image/video URL
    - 'hdurl': High-definition URL (if available)
    - 'media_type': 'image' or 'video'
    - 'date': The date of the APOD

    Requires a valid NASA API key (set via NASA_API_KEY environment variable
    or defaults to DEMO_KEY for limited access).

    Args:
        date (str, optional): Date in YYYY-MM-DD format. Defaults to today.

    Returns:
        str: JSON string of APOD data or error message.

    Example:
        get_apod_handler("2023-10-01")
        '{"title": "Orion Nebula", "explanation": "...", ...}'
    """
    result = get_apod(date=date)
    if result:
        return json.dumps(result, indent=4)
    else:
        return json.dumps({"error": "Failed to fetch APOD data."})

@mcp.tool("search_image")
def search_image_handler(data: str):
    """Search NASA's image and video library for astronomical content.

    This MCP tool allows searching NASA's extensive collection of images, videos,
    and audio files related to space exploration and astronomy. Provide a search
    query string to find relevant media. The tool returns up to 3 results by default,
    but can be configured for more.

    The response is a JSON object containing a 'collection' with 'items', where each
    item includes:
    - 'data': Metadata like title, description, keywords, date_created
    - 'links': Array of download URLs for different formats (e.g., image thumbnails,
      full-size images, videos)

    Supports various media types including images, videos, and audio. Uses NASA's
    public API which may have rate limits and requires proper attribution for
    commercial use.

    Args:
        data (str): Search query string (e.g., "Mars rover", "galaxy cluster").

    Returns:
        str: JSON string of search results or error message.

    Example:
        search_image_handler("Mars")
        '{"collection": {"items": [{"data": [...], "links": [...]}]}}'
    """
    result = search_image(data)
    if result:
        return json.dumps(result, indent=4)
    else:
        return json.dumps({"error": "Failed to fetch image search results."})

def main():
    """Run the MCP server."""
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
