"""Configuration management."""

import os
from pathlib import Path
from typing import Dict, Any
import yaml
from dotenv import load_dotenv


class Config:
    """Configuration management class."""

    def __init__(self, config_path: str = ".env"):
        """Initialize configuration.
        
        Args:
            config_path: Path to configuration file
        """
        load_dotenv(config_path)
        self._config: Dict[str, Any] = {}
        self._load_config()
    
    def _load_config(self) -> None:
        """Load configuration from environment."""
        self._config = {
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "openai_model": os.getenv("OPENAI_MODEL", "gpt-4"),
            "database_url": os.getenv("DATABASE_URL"),
            "mongo_uri": os.getenv("MONGO_URI"),
            "agent_name": os.getenv("AGENT_NAME", "Scientific AI Agent"),
            "log_level": os.getenv("LOG_LEVEL", "INFO"),
            "host": os.getenv("HOST", "0.0.0.0"),
            "port": int(os.getenv("PORT", "8000")),
            "debug": os.getenv("DEBUG", "False").lower() == "true",
        }
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value.
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        return self._config.get(key, default)
    
    def __getitem__(self, key: str) -> Any:
        """Get configuration value using dictionary syntax."""
        return self._config[key]


# Global configuration instance
config = Config()
