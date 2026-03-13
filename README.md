# nasa-mcp-server
A Model Context Protocol (MCP) server that provides seamless access to NASA's public APIs and data sources. This server enables AI assistants to retrieve real-time and historical space data directly within conversations.


Steps to set up the project 

brew install uv 
uv --version
uv python list
uv python pin 3.11.15
uv add python-dotenv requests mcp

uv run python -c "from api.nasa import get_apod; print(get_apod())"

which node
npm --version
npm install -g @modelcontextprotocol/inspector

start the server:
mcp-inspector uv run python nasa_mcp_server.py

Stop the server:
lsof -i :6277
kill -9 <PID>
