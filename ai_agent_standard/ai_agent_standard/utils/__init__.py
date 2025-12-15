"""
Utility functions for sending standardized messages in the AI agent standard protocol.

This module provides wrapper functions around the message format utilities
to simplify sending various types of responses.
"""

import json
from typing import List, Dict, Any, Optional, TYPE_CHECKING

# Import Session only for type checking to avoid circular imports
if TYPE_CHECKING:
    from ..session import Session

from .formats import (
    carousel_format, banner_format, image_format, video_format,
    file_format, list_format, table_format, chart_format,
    stream_token_format, complete_response_format, error_format,
    progress_format, typing_indicator_format, input_request_format,
    confirmation_request_format, notification_format
)


async def send_carousel(session: "Session", items: List[Dict[str, str]]):
    """
    Send a carousel of items to the client.
    
    Args:
        session: Client session
        items: List of carousel items, each with title, image_url, url, and description
    """
    await session.send_message(carousel_format(items))


async def send_banner(session: "Session", title: str, url: str, display_url: str, image_url: str):
    """
    Send a banner to the client.
    
    Args:
        session: Client session
        title: Banner title
        url: Target URL for banner click
        display_url: URL to display to user
        image_url: URL of banner image
    """
    await session.send_message(banner_format(title, url, display_url, image_url))


async def send_image(session: "Session", image_url: str, description: str = ""):
    """
    Send an image to the client.
    
    Args:
        session: Client session
        image_url: URL of the image
        description: Optional description of the image
    """
    await session.send_message(image_format(image_url, description))


async def send_video(session: "Session", video_url: str, thumbnail_url: str = ""):
    """
    Send a video to the client.
    
    Args:
        session: Client session
        video_url: URL of the video
        thumbnail_url: Optional URL of video thumbnail
    """
    await session.send_message(video_format(video_url, thumbnail_url))


async def send_file(session: "Session", file_url: str, filename: str, filetype: str):
    """
    Send a file to the client.
    
    Args:
        session: Client session
        file_url: URL of the file
        filename: Name of the file
        filetype: Type/extension of the file
    """
    await session.send_message(file_format(file_url, filename, filetype))


async def send_list(session: "Session", items: List[str]):
    """
    Send a list to the client.
    
    Args:
        session: Client session
        items: List of string items
    """
    await session.send_message(list_format(items))


async def send_table(session: "Session", headers: List[str], rows: List[List[str]]):
    """
    Send a table to the client.
    
    Args:
        session: Client session
        headers: List of column headers
        rows: List of rows, each containing a list of cell values
    """
    await session.send_message(table_format(headers, rows))


async def send_chart(session: "Session", chart_type: str, data: Dict[str, Any]):
    """
    Send a chart to the client.
    
    Args:
        session: Client session
        chart_type: Type of chart (e.g., "bar", "line", "pie")
        data: Chart data structure
    """
    await session.send_message(chart_format(chart_type, data))


async def stream_tokens(session: "Session", token: str):
    """
    Stream a token to the client.
    
    Args:
        session: Client session
        token: Partial text token to stream
    """
    await session.send_message(stream_token_format(token))


async def send_complete_response(session: "Session", response: str):
    """
    Send a complete response to the client.
    
    Args:
        session: Client session
        response: Full text response
    """
    await session.send_message(complete_response_format(response))


async def send_error(session: "Session", error_message: str, code: int = 400):
    """
    Send an error message to the client.
    
    Args:
        session: Client session
        error_message: Error message
        code: Error code (default: 400)
    """
    await session.send_message(error_format(error_message, code))


async def send_progress(session: "Session", progress_value: int, description: str = ""):
    """
    Send a progress update to the client.
    
    Args:
        session: Client session
        progress_value: Progress percentage (0-100)
        description: Optional description of the progress
    """
    await session.send_message(progress_format(progress_value, description))


async def send_typing_indicator(session: "Session", is_typing: bool):
    """
    Send a typing indicator to the client.
    
    Args:
        session: Client session
        is_typing: Whether the agent is typing
    """
    await session.send_message(typing_indicator_format(is_typing))


async def request_input(session: "Session", prompt: str, expected_format: str = "text"):
    """
    Request input from the client.
    
    Args:
        session: Client session
        prompt: Prompt to display to the user
        expected_format: Expected format of the input (default: "text")
    """
    await session.send_message(input_request_format(prompt, expected_format))


async def request_confirmation(session: "Session", message: str):
    """
    Request confirmation from the client.
    
    Args:
        session: Client session
        message: Confirmation message to display to the user
    """
    await session.send_message(confirmation_request_format(message))


async def show_notification(session: "Session", message: str, level: str = "info"):
    """
    Show a notification to the client.
    
    Args:
        session: Client session
        message: Notification message
        level: Notification level (default: "info")
    """
    await session.send_message(notification_format(message, level))
