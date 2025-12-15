"""
AI Agent Standard Package
========================

A standardized communication protocol for AI agent backends and dynamic frontends over WebSocket.

This package ensures that all AI agents use a consistent structure to send and receive data,
making it easier to develop interoperable AI agent systems with standardized message formats.
"""

__version__ = "0.1.0"

from .communication import AgentCommunicationServer
from .session import Session

# Import utility functions for easy access
from .utils import (
    send_carousel,
    send_banner,
    send_image,
    send_video,
    send_file,
    send_list,
    send_table,
    send_chart,
    stream_tokens,
    send_complete_response,
    send_error,
    send_progress,
    send_typing_indicator,
    request_input,
    request_confirmation,
    show_notification
)
