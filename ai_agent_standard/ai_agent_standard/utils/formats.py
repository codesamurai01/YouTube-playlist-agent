"""
Message format utilities for AI agent standard protocol.

This module provides utility functions for creating standardized message formats
that conform to the AI agent communication protocol.
"""

from typing import List, Dict, Any, Optional, Union


def carousel_format(items: List[Dict[str, str]]) -> Dict[str, Any]:
    """
    Create a carousel message format.
    
    Args:
        items: List of carousel items, each with title, image_url, url, and description
        
    Returns:
        Formatted carousel message
    
    Example:
        >>> carousel_format([
        ...     {
        ...         "title": "Item 1",
        ...         "image_url": "https://example.com/image1.jpg",
        ...         "url": "https://example.com/item1",
        ...         "description": "Description of item 1"
        ...     }
        ... ])
    """
    return {
        "type": "carousel",
        "data": items
    }


def banner_format(title: str, url: str, display_url: str, image_url: str) -> Dict[str, str]:
    """
    Create a banner message format.
    
    Args:
        title: Banner title
        url: Target URL for banner click
        display_url: URL to display to user
        image_url: URL of banner image
        
    Returns:
        Formatted banner message
    """
    return {
        "type": "banner",
        "title": title,
        "url": url,
        "display_url": display_url,
        "image_url": image_url
    }


def image_format(url: str, description: str = "") -> Dict[str, str]:
    """
    Create an image message format.
    
    Args:
        url: URL of the image
        description: Optional description of the image
        
    Returns:
        Formatted image message
    """
    return {
        "type": "image",
        "url": url,
        "description": description
    }


def video_format(url: str, thumbnail_url: str = "") -> Dict[str, str]:
    """
    Create a video message format.
    
    Args:
        url: URL of the video
        thumbnail_url: Optional URL of video thumbnail
        
    Returns:
        Formatted video message
    """
    return {
        "type": "video",
        "url": url,
        "thumbnail_url": thumbnail_url
    }


def file_format(url: str, filename: str, filetype: str) -> Dict[str, str]:
    """
    Create a file message format.
    
    Args:
        url: URL of the file
        filename: Name of the file
        filetype: Type/extension of the file
        
    Returns:
        Formatted file message
    """
    return {
        "type": "file",
        "url": url,
        "filename": filename,
        "filetype": filetype
    }


def list_format(items: List[str]) -> Dict[str, List[str]]:
    """
    Create a list message format.
    
    Args:
        items: List of string items
        
    Returns:
        Formatted list message
    """
    return {
        "type": "list",
        "items": items
    }


def table_format(headers: List[str], rows: List[List[str]]) -> Dict[str, Any]:
    """
    Create a table message format.
    
    Args:
        headers: List of column headers
        rows: List of rows, each containing a list of cell values
        
    Returns:
        Formatted table message
    """
    return {
        "type": "table",
        "headers": headers,
        "rows": rows
    }


def chart_format(chart_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create a chart message format.
    
    Args:
        chart_type: Type of chart (e.g., "bar", "line", "pie")
        data: Chart data structure
        
    Returns:
        Formatted chart message
    """
    return {
        "type": "chart",
        "chart_type": chart_type,
        "data": data
    }


def stream_token_format(token: str) -> Dict[str, str]:
    """
    Create a stream token message format.
    
    Args:
        token: Partial text token to stream
        
    Returns:
        Formatted stream token message
    """
    return {
        "type": "stream",
        "token": token
    }


def complete_response_format(response: str) -> Dict[str, str]:
    """
    Create a complete response message format.
    
    Args:
        response: Full text response
        
    Returns:
        Formatted complete response message
    """
    return {
        "type": "final",
        "data": response
    }


def error_format(message: str, code: int = 400) -> Dict[str, Any]:
    """
    Create an error message format.
    
    Args:
        message: Error message
        code: Error code (default: 400)
        
    Returns:
        Formatted error message
    """
    return {
        "type": "error",
        "message": message,
        "code": code
    }


def progress_format(progress_value: int, description: str = "") -> Dict[str, Any]:
    """
    Create a progress message format.
    
    Args:
        progress_value: Progress percentage (0-100)
        description: Optional description of the progress
        
    Returns:
        Formatted progress message
    """
    return {
        "type": "progress",
        "value": progress_value,
        "description": description
    }


def typing_indicator_format(is_typing: bool) -> Dict[str, bool]:
    """
    Create a typing indicator message format.
    
    Args:
        is_typing: Whether the agent is typing
        
    Returns:
        Formatted typing indicator message
    """
    return {
        "type": "typing",
        "is_typing": is_typing
    }


def input_request_format(prompt: str, expected_format: str = "text") -> Dict[str, str]:
    """
    Create an input request message format.
    
    Args:
        prompt: Prompt to display to the user
        expected_format: Expected format of the input (default: "text")
        
    Returns:
        Formatted input request message
    """
    return {
        "type": "input_request",
        "prompt": prompt,
        "expected_format": expected_format
    }


def confirmation_request_format(message: str) -> Dict[str, str]:
    """
    Create a confirmation request message format.
    
    Args:
        message: Confirmation message to display to the user
        
    Returns:
        Formatted confirmation request message
    """
    return {
        "type": "confirmation_request",
        "message": message
    }


def notification_format(message: str, level: str = "info") -> Dict[str, str]:
    """
    Create a notification message format.
    
    Args:
        message: Notification message
        level: Notification level (default: "info")
        
    Returns:
        Formatted notification message
    """
    return {
        "type": "notification",
        "message": message,
        "level": level
    }
