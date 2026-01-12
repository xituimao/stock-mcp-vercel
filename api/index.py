# api/index.py
"""
Vercel Serverless entry point for Stock MCP Server.
This file adapts the FastAPI app for Vercel's serverless environment.
"""

import os
import sys

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.server.app_vercel import app

# Export the app for Vercel
handler = app
