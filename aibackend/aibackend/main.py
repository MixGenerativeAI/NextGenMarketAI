"""This module initializes the NextGenAI application."""
import uvicorn

from aibackend.settings import AppInitializer

app = AppInitializer().get_app()

if __name__ == "__main__":
    uvicorn.run("aibackend.main:app", host="127.0.0.1", port=8000, reload=True)
