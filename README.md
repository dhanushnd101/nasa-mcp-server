# NASA MCP Server

A Model Context Protocol (MCP) server that provides seamless access to NASA's public APIs and data sources. This server enables AI assistants to retrieve real-time and historical space data directly within conversations.

## Features

- **Astronomy Picture of the Day (APOD)**: Fetch NASA's daily astronomical image with detailed explanations
- **Image Search**: Search NASA's extensive image and video library for space-related content
- **Real-time Data**: Access current and historical NASA data through standardized MCP tools

## Installation

### Prerequisites
- Python 3.10+ (managed via uv)
- Node.js and npm (for MCP inspector)

### Setup Steps

1. **Install uv** (fast Python package manager):
   ```bash
   brew install uv
   uv --version
   ```

2. **Set up Python environment**:
   ```bash
   uv python list
   uv python pin 3.11.15  # or your preferred Python version >=3.10
   ```

3. **Install dependencies**:
   ```bash
   uv add python-dotenv requests mcp
   ```

4. **Set up NASA API key**:
   - Get a free API key from [NASA API](https://api.nasa.gov/)
   - Create a `.env` file:
     ```
     NASA_API_KEY=your_api_key_here
     ```
   - Or use `DEMO_KEY` for limited testing

5. **Install MCP Inspector** (for testing):
   ```bash
   which node  # verify Node.js is installed
   npm --version
   npm install -g @modelcontextprotocol/inspector
   ```

## Usage

### Testing the API Functions

Test individual functions directly:
```bash
uv run python -c "from api.nasa import get_apod; print(get_apod())"
uv run python -c "from api.nasa import search_image; print(search_image('Mars', 1))"
```

### Running the MCP Server

Start the server with MCP Inspector for testing:
```bash
mcp-inspector uv run python nasa_mcp_server.py
```

This opens a web interface at `http://localhost:6274/` where you can interact with the tools.

### Integrating with Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "nasa-mcp-server": {
      "command": "uv",
      "args": ["run", "python", "nasa_mcp_server.py"],
      "cwd": "/Users/dhanushdinesh/VSCProjects/nasa-mcp-server"
    }
  }
}
```

Restart Claude Desktop to load the server.

## Screenshots

### MCP Inspector Interface
![MCP Inspector Tools](screenshots/mcp-inspector-tools.png)
*Available tools displayed in the MCP Inspector web interface*

### APOD Tool Example
![APOD Tool Response](screenshots/apod-tool-response.png)
*Example response from the get_apod tool showing astronomical image data*

### Image Search Tool Example
![Image Search Tool Response](screenshots/image-search-tool-response.png)
*Example response from the search_image tool with NASA image results*

### Claude Desktop Integration
![Claude Desktop with NASA Tools](screenshots/claude-desktop-integration.png)
*NASA MCP tools available in Claude Desktop conversations*

## API Reference

### Tools

#### `get_apod`
Fetch NASA's Astronomy Picture of the Day.

**Parameters:**
- `date` (optional): Date in YYYY-MM-DD format (defaults to today)

**Returns:** JSON with image/video details including title, explanation, and URLs

#### `search_image`
Search NASA's image and video library.

**Parameters:**
- `query`: Search string (e.g., "Mars rover")
- `size` (optional): Number of results (default: 3)

**Returns:** JSON with search results including metadata and download links

## Development

### Running Tests
```bash
uv add pytest
uv run pytest
```

### Project Structure
```
nasa-mcp-server/
├── api/
│   ├── __init__.py
│   └── nasa.py          # NASA API wrapper functions
├── nasa_mcp_server.py  # MCP server implementation
├── tests/
│   └── test_nasa.py     # Unit tests
├── pyproject.toml       # Project configuration
├── .env                 # Environment variables (API keys)
└── README.md
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project uses NASA's public APIs. Please review NASA's [API Terms of Service](https://api.nasa.gov/) for usage guidelines.

## Troubleshooting

### Server Won't Start
- Ensure Python 3.10+ is pinned: `uv python pin 3.11.15`
- Check `.env` file has `NASA_API_KEY`
- Verify dependencies: `uv sync`

### MCP Inspector Issues
- Ensure Node.js and npm are installed
- Check port 6274/6277 are not in use
- Try restarting the inspector

### Claude Desktop Integration
- Verify the config file path and JSON syntax
- Restart Claude Desktop after config changes
- Check Claude logs for connection errors
