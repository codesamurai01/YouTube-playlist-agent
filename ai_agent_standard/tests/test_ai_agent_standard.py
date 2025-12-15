"""
Test suite for the AI Agent Standard package.

This module contains tests for the core functionality of the AI Agent Standard package,
including WebSocket communication, message formats, and session management.
"""

import pytest
import asyncio
import json
import websockets
from unittest.mock import MagicMock, patch

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_agent_standard.communication import AgentCommunicationServer
from ai_agent_standard.session import Session
from ai_agent_standard.utils.formats import (
    carousel_format, banner_format, image_format, video_format,
    file_format, list_format, table_format, chart_format,
    stream_token_format, complete_response_format, error_format,
    progress_format, typing_indicator_format, input_request_format,
    confirmation_request_format, notification_format
)


class TestMessageFormats:
    """Test the message format utilities."""
    
    def test_carousel_format(self):
        """Test carousel format."""
        items = [
            {
                "title": "Item 1",
                "image_url": "https://example.com/image1.jpg",
                "url": "https://example.com/item1",
                "description": "Description of item 1"
            }
        ]
        result = carousel_format(items)
        assert result["type"] == "carousel"
        assert result["data"] == items
    
    def test_banner_format(self):
        """Test banner format."""
        result = banner_format(
            "Test Banner",
            "https://example.com",
            "example.com",
            "https://example.com/banner.jpg"
        )
        assert result["type"] == "banner"
        assert result["title"] == "Test Banner"
        assert result["url"] == "https://example.com"
        assert result["display_url"] == "example.com"
        assert result["image_url"] == "https://example.com/banner.jpg"
    
    def test_image_format(self):
        """Test image format."""
        result = image_format("https://example.com/image.jpg", "Test image")
        assert result["type"] == "image"
        assert result["url"] == "https://example.com/image.jpg"
        assert result["description"] == "Test image"
    
    def test_video_format(self):
        """Test video format."""
        result = video_format(
            "https://example.com/video.mp4",
            "https://example.com/thumbnail.jpg"
        )
        assert result["type"] == "video"
        assert result["url"] == "https://example.com/video.mp4"
        assert result["thumbnail_url"] == "https://example.com/thumbnail.jpg"
    
    def test_file_format(self):
        """Test file format."""
        result = file_format(
            "https://example.com/document.pdf",
            "document.pdf",
            "pdf"
        )
        assert result["type"] == "file"
        assert result["url"] == "https://example.com/document.pdf"
        assert result["filename"] == "document.pdf"
        assert result["filetype"] == "pdf"
    
    def test_list_format(self):
        """Test list format."""
        items = ["Item 1", "Item 2", "Item 3"]
        result = list_format(items)
        assert result["type"] == "list"
        assert result["items"] == items
    
    def test_table_format(self):
        """Test table format."""
        headers = ["Column 1", "Column 2"]
        rows = [["Row 1, Cell 1", "Row 1, Cell 2"], ["Row 2, Cell 1", "Row 2, Cell 2"]]
        result = table_format(headers, rows)
        assert result["type"] == "table"
        assert result["headers"] == headers
        assert result["rows"] == rows
    
    def test_chart_format(self):
        """Test chart format."""
        data = {"labels": ["A", "B", "C"], "values": [1, 2, 3]}
        result = chart_format("bar", data)
        assert result["type"] == "chart"
        assert result["chart_type"] == "bar"
        assert result["data"] == data
    
    def test_stream_token_format(self):
        """Test stream token format."""
        result = stream_token_format("test token")
        assert result["type"] == "stream"
        assert result["token"] == "test token"
    
    def test_complete_response_format(self):
        """Test complete response format."""
        result = complete_response_format("Test response")
        assert result["type"] == "final"
        assert result["data"] == "Test response"
    
    def test_error_format(self):
        """Test error format."""
        result = error_format("Test error", 500)
        assert result["type"] == "error"
        assert result["message"] == "Test error"
        assert result["code"] == 500
    
    def test_progress_format(self):
        """Test progress format."""
        result = progress_format(50, "Halfway done")
        assert result["type"] == "progress"
        assert result["value"] == 50
        assert result["description"] == "Halfway done"
    
    def test_typing_indicator_format(self):
        """Test typing indicator format."""
        result = typing_indicator_format(True)
        assert result["type"] == "typing"
        assert result["is_typing"] is True
    
    def test_input_request_format(self):
        """Test input request format."""
        result = input_request_format("Enter your name", "text")
        assert result["type"] == "input_request"
        assert result["prompt"] == "Enter your name"
        assert result["expected_format"] == "text"
    
    def test_confirmation_request_format(self):
        """Test confirmation request format."""
        result = confirmation_request_format("Are you sure?")
        assert result["type"] == "confirmation_request"
        assert result["message"] == "Are you sure?"
    
    def test_notification_format(self):
        """Test notification format."""
        result = notification_format("Operation successful", "success")
        assert result["type"] == "notification"
        assert result["message"] == "Operation successful"
        assert result["level"] == "success"


def test_context_management():
    """Test session context management."""
    # Create a mock websocket
    mock_ws = MagicMock()
    
    # Create a session with a mocked timeout task
    with patch('asyncio.create_task') as mock_create_task:
        mock_future = MagicMock()
        mock_create_task.return_value = mock_future
        session = Session("test_session", mock_ws)
        session.timeout_task = mock_future
        
        session.set_context("test_key", "test_value")
        assert session.get_context("test_key") == "test_value"
        assert session.get_context("non_existent_key", "default") == "default"
        
        session.clear_context()
        assert session.get_context("test_key") is None


@pytest.mark.asyncio
async def test_send_message():
    """Test sending a message."""
    # Create a mock websocket with a future for send
    mock_ws = MagicMock()
    future = asyncio.Future()
    future.set_result(None)
    mock_ws.send.return_value = future
    
    # Create a session with a mocked timeout task
    with patch('asyncio.create_task') as mock_create_task:
        mock_future = MagicMock()
        mock_create_task.return_value = mock_future
        session = Session("test_session", mock_ws)
        session.timeout_task = mock_future
        
        message = {"type": "test", "data": "test_data"}
        await session.send_message(message)
        mock_ws.send.assert_called_once_with(json.dumps(message))


@pytest.mark.asyncio
async def test_send_error():
    """Test sending an error message."""
    # Create a mock websocket with a future for send
    mock_ws = MagicMock()
    future = asyncio.Future()
    future.set_result(None)
    mock_ws.send.return_value = future
    
    # Create a session with a mocked timeout task
    with patch('asyncio.create_task') as mock_create_task:
        mock_future = MagicMock()
        mock_create_task.return_value = mock_future
        session = Session("test_session", mock_ws)
        session.timeout_task = mock_future
        
        await session.send_error("Test error", 500)
        mock_ws.send.assert_called_once()
        sent_message = json.loads(mock_ws.send.call_args[0][0])
        assert sent_message["type"] == "error"
        assert sent_message["message"] == "Test error"
        assert sent_message["code"] == 500


@pytest.mark.asyncio
async def test_agent_communication_server():
    """Test the AgentCommunicationServer class."""
    server = AgentCommunicationServer("localhost", 8765)
    
    # Create a mock server that can be awaited
    mock_server = MagicMock()
    
    # Create a patch that returns a coroutine that returns the mock server
    async def mock_serve(*args, **kwargs):
        return mock_server
    
    # Apply the patch
    with patch('websockets.serve', mock_serve):
        result = await server.start_server()
        assert result == mock_server


if __name__ == "__main__":
    pytest.main(["-xvs", __file__])
