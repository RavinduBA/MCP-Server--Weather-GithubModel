# MCP Server Weather

A Model Context Protocol (MCP) server that provides weather information using the Open-Meteo API.

## Features

- Get current weather data for any location by latitude and longitude
- Provides comprehensive weather information including:
  - Temperature and apparent temperature
  - Humidity and precipitation
  - Wind speed, direction, and gusts
  - Cloud cover and pressure
  - Weather codes and day/night status

## Requirements

- Python 3.11 or higher
- `uv` - Fast Python package manager
- Dependencies:
  - `mcp` (FastMCP)
  - `httpx`

## Environment Setup

### 1. Install uv

If you don't have `uv` installed, get it from [astral.sh/uv](https://astral.sh/uv):

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux:**

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Create Virtual Environment

The project uses Python 3.11 (specified in `.python-version`). Create a virtual environment:

```sh
uv venv
```

This will create a `.venv` directory with Python 3.11.

### 3. Activate Virtual Environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux:**

```sh
source .venv/bin/activate
```

### 4. Install Dependencies

```sh
uv pip install mcp httpx
```

Or sync with pyproject.toml if dependencies are defined:

```sh
uv pip sync
```

## Usage

### Running the Server in Development Mode

Use the MCP CLI to run the server in development mode:

```sh
mcp dev server.py
```

This starts the server with hot-reloading for development.

### Running the Server Directly

Run the MCP server directly:

```sh
python server.py
```

The server will start in stdio transport mode, ready to receive MCP protocol messages.

### Available Tools

#### `get_current_weather`

Get current weather for a location.

**Parameters:**

- `latitude` (float): Latitude coordinate
- `longitude` (float): Longitude coordinate

**Example:**

```python
# Get weather for New York City (40.7128° N, 74.0060° W)
result = await get_current_weather(latitude=40.7128, longitude=-74.0060)
```

## Development

### Project Structure

```
.
├── .python-version      # Python version (3.11)
├── .venv/              # Virtual environment (created by uv)
├── main.py             # Entry point script
├── server.py           # MCP server implementation
├── pyproject.toml      # Project metadata and dependencies
└── README.md           # This file
```

### Managing Dependencies

To add dependencies to your `pyproject.toml`:

```toml
[project]
name = "mcp-server-weather"
version = "0.1.0"
description = "Weather MCP Server using Open-Meteo API"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "mcp>=0.1.0",
    "httpx>=0.24.0"
]
```

Then install with:

```sh
uv pip install -e .
```

## API Reference

This server uses the [Open-Meteo API](https://open-meteo.com/), which provides free weather data without requiring an API key.

## Troubleshooting

If you encounter issues with `mcp dev server.py`:

1. Ensure you're in the activated virtual environment
2. Verify MCP is installed: `uv pip list | grep mcp` (or `uv pip list | Select-String mcp` on Windows)
3. Check Python version: `python --version` (should be 3.11+)
4. Reinstall dependencies: `uv pip install mcp httpx`

## License

See project license for details.
