"""
Session management module for AI agent standard protocol.

This module provides session management functionality including timeout handling,
rate limiting, session abort support, and automatic context cleanup.
"""

import asyncio
import json
import logging
import time
from typing import Dict, Any, Optional, List
import websockets

from .utils.formats import error_format

logger = logging.getLogger(__name__)

class Session:
    """
    Session class for managing WebSocket connections with clients.
    
    This class handles session lifecycle, rate limiting, and message sending
    for a single client connection.
    """
    
    def __init__(self, session_id: str, websocket: websockets.WebSocketServerProtocol, 
                 timeout: int = 1800, max_rate: int = 100):
        """
        Initialize a new session.
        
        Args:
            session_id: Unique identifier for the session
            websocket: WebSocket connection for this session
            timeout: Session timeout in seconds (default: 30 minutes)
            max_rate: Maximum number of messages per minute (rate limiting)
        """
        self.session_id = session_id
        self.websocket = websocket
        self.timeout = timeout
        self.max_rate = max_rate
        self.last_activity_time = time.time()
        self.message_count = 0
        self.message_count_reset_time = time.time() + 60  # Reset count every minute
        self.context: Dict[str, Any] = {}  # Store session context
        self.is_active = True
        self.timeout_task = asyncio.create_task(self._check_timeout())
        
    async def _check_timeout(self):
        """Check for session timeout and close inactive sessions."""
        while self.is_active:
            await asyncio.sleep(60)  # Check every minute
            
            current_time = time.time()
            
            # Reset message count for rate limiting if a minute has passed
            if current_time >= self.message_count_reset_time:
                self.message_count = 0
                self.message_count_reset_time = current_time + 60
            
            # Check for timeout
            if current_time - self.last_activity_time > self.timeout:
                logger.info(f"Session {self.session_id} timed out after {self.timeout} seconds of inactivity")
                await self.send_message({
                    "type": "session_timeout",
                    "message": f"Session timed out after {self.timeout} seconds of inactivity"
                })
                await self.close("timeout")
                break
    
    async def update_activity(self):
        """Update the last activity time for this session."""
        self.last_activity_time = time.time()
    
    async def check_rate_limit(self) -> bool:
        """
        Check if the session has exceeded its rate limit.
        
        Returns:
            True if rate limit is not exceeded, False otherwise
        """
        self.message_count += 1
        
        if self.message_count > self.max_rate:
            await self.send_error(
                f"Rate limit exceeded: maximum {self.max_rate} messages per minute",
                code=429
            )
            return False
        
        return True
    
    async def send_message(self, message: Dict[str, Any]):
        """
        Send a message to the client.
        
        Args:
            message: Message to send
        """
        if not self.is_active:
            logger.warning(f"Attempted to send message to inactive session {self.session_id}")
            return
            
        try:
            await self.update_activity()
            await self.websocket.send(json.dumps(message))
        except websockets.exceptions.ConnectionClosed:
            logger.warning(f"Connection closed while sending message to session {self.session_id}")
            self.is_active = False
        except Exception as e:
            logger.error(f"Error sending message to session {self.session_id}: {e}")
    
    async def send_error(self, message: str, code: int = 400):
        """
        Send an error message to the client.
        
        Args:
            message: Error message
            code: Error code (default: 400)
        """
        await self.send_message(error_format(message, code))
    
    async def close(self, reason: str = "normal"):
        """
        Close the session.
        
        Args:
            reason: Reason for closing the session
        """
        if not self.is_active:
            return
            
        self.is_active = False
        
        # Cancel timeout task
        if not self.timeout_task.done():
            self.timeout_task.cancel()
            
        try:
            # Send close message
            await self.send_message({
                "type": "session_closed",
                "reason": reason
            })
            
            # Close WebSocket connection
            await self.websocket.close(1000, reason)
        except Exception as e:
            logger.error(f"Error closing session {self.session_id}: {e}")
        
        # Clean up session resources
        await self.cleanup()
    
    async def cleanup(self):
        """Clean up session resources."""
        # Clear context
        self.context.clear()
        logger.info(f"Session {self.session_id} cleaned up")
    
    async def abort(self, reason: str = "aborted"):
        """
        Abort the session.
        
        Args:
            reason: Reason for aborting the session
        """
        logger.info(f"Session {self.session_id} aborted: {reason}")
        await self.close(f"aborted: {reason}")
    
    def set_context(self, key: str, value: Any):
        """
        Set a value in the session context.
        
        Args:
            key: Context key
            value: Context value
        """
        self.context[key] = value
    
    def get_context(self, key: str, default: Any = None) -> Any:
        """
        Get a value from the session context.
        
        Args:
            key: Context key
            default: Default value if key not found
            
        Returns:
            Context value or default
        """
        return self.context.get(key, default)
    
    def clear_context(self):
        """Clear the session context."""
        self.context.clear()
