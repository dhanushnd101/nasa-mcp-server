"""NASA MCP Server.

This module provides an MCP (Model Context Protocol) server for accessing NASA APIs.
It exposes tools to fetch the Astronomy Picture of the Day (APOD) and search NASA's image library.
"""

import json
from mcp.server.fastmcp import FastMCP
from api.nasa import get_apod, search_image

mcp = FastMCP()

@mcp.tool("get_apod", description="Fetch the Astronomy Picture of the Day (APOD) from NASA API.")
def get_apod_handler(date: str = None):
    """Handle the get_apod tool request.

    Args:
        data (str, optional): Date string in YYYY-MM-DD format. Defaults to today.

    Returns:
        str: JSON string of APOD data or error message.
    """
    result = get_apod(date=date)
    if result:
        return json.dumps(result, indent=4)
    else:
        return json.dumps({"error": "Failed to fetch APOD data."})

@mcp.tool("search_image", description="Search for images using NASA's Image and Video Library API.")
def search_image_handler(data: str):
    """Handle the search_image tool request.

    Args:
        data (str): Search query string.

    Returns:
        str: JSON string of search results or error message.
    """
    result = search_image(data)
    if result:
        return json.dumps(result, indent=4)
    else:
        return json.dumps({"error": "Failed to fetch image search results."})

def main():
    """Run the MCP server."""
    mcp.run()

if __name__ == "__main__":
    main()
