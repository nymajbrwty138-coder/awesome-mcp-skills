#!/usr/bin/env python3
"""
Simple Memory MCP Server
A minimal, ready-to-use key-value memory skill for AI agents.
"""

import json
import os
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("simple-memory")

# Storage file (created next to this script)
MEMORY_FILE = Path(__file__).parent / "memory.json"


def load_memory() -> dict[str, Any]:
    if MEMORY_FILE.exists():
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def save_memory(data: dict[str, Any]) -> None:
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


@mcp.tool()
def memory_set(key: str, value: str) -> str:
    """
    Store a value under a specific key in memory.
    
    Args:
        key: The key to store the value under
        value: The value to store
    """
    data = load_memory()
    data[key] = value
    save_memory(data)
    return f"Successfully stored value under key: {key}"


@mcp.tool()
def memory_get(key: str) -> str:
    """
    Retrieve a value by its key from memory.
    
    Args:
        key: The key to look up
    """
    data = load_memory()
    if key in data:
        return str(data[key])
    return f"Key '{key}' not found in memory."


@mcp.tool()
def memory_list() -> str:
    """
    List all keys currently stored in memory.
    """
    data = load_memory()
    if not data:
        return "Memory is empty."
    keys = list(data.keys())
    return "Stored keys:\n- " + "\n- ".join(keys)


@mcp.tool()
def memory_delete(key: str) -> str:
    """
    Delete a key and its value from memory.
    
    Args:
        key: The key to delete
    """
    data = load_memory()
    if key in data:
        del data[key]
        save_memory(data)
        return f"Successfully deleted key: {key}"
    return f"Key '{key}' not found in memory."


if __name__ == "__main__":
    mcp.run()
