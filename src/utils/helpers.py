"""Helper functions."""

import json
from typing import Any, Dict, List
from datetime import datetime


def pretty_print(data: Any, indent: int = 2) -> str:
    """Pretty print data as JSON.
    
    Args:
        data: Data to print
        indent: Indentation level
        
    Returns:
        Pretty printed string
    """
    return json.dumps(data, indent=indent, default=str)


def dict_to_list(data: Dict[Any, Any]) -> List[Dict[str, Any]]:
    """Convert dictionary to list of key-value pairs.
    
    Args:
        data: Dictionary to convert
        
    Returns:
        List of dictionaries with 'key' and 'value' keys
    """
    return [{"key": k, "value": v} for k, v in data.items()]


def get_timestamp() -> str:
    """Get current timestamp as ISO format string.
    
    Returns:
        Timestamp string
    """
    return datetime.now().isoformat()


def safe_json_loads(json_str: str, default: Any = None) -> Any:
    """Safely load JSON string.
    
    Args:
        json_str: JSON string
        default: Default value if parsing fails
        
    Returns:
        Parsed JSON or default value
    """
    try:
        return json.loads(json_str)
    except (json.JSONDecodeError, TypeError):
        return default
