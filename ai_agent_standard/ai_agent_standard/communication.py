"""
WebSocket-based communication module for AI agent standard protocol.

This module provides the core WebSocket server implementation for AI agents
to communicate with frontends using a standardized JSON message structure.
"""

import asyncio
import json
import logging
import websockets
from typing import Dict, Callable, Any, Optional, Set
from .session import Session

logger = logging.getLogger(__name__)

class AgentCommunicationServer:
    """
    WebSocket server that handles communication between AI agent backends and frontends.
    
    This server implements the core WebSocket functionality for the AI agent standard
    protocol, managing connections, message routing, and session handling.
    """
    
    def __init__(self, host: str = "0.0.0.0", port: int = 8765, 
                 session_timeout: int = 1800, max_rate: int = 100):
        """
        Initialize the WebSocket server for AI agent communication.
        
        Args:
            host: Host address to bind the server to
            port: Port number to listen on
            session_timeout: Session timeout in seconds (default: 30 minutes)
            max_rate: Maximum number of messages per minute (rate limiting)
        """
        self.host = host
        self.port = port
        self.session_timeout = session_timeout
        self.max_rate = max_rate
        self.active_connections: Set[websockets.WebSocketServerProtocol] = set()
        self.sessions: Dict[str, Session] = {}
        self.message_handlers: Dict[str, Callable] = {}
        
    async def start_server(self):
        """Start the WebSocket server."""
        server = await websockets.serve(
            self.connection_handler,
            self.host,
            self.port
        )
        logger.info(f"Server started on {self.host}:{self.port}")
        return server
        
    async def connection_handler(self, websocket: websockets.WebSocketServerProtocol, path: str):
        """
        Handle new WebSocket connections.
        
        Args:
            websocket: WebSocket connection object
            path: Connection path
        """
        # Add connection to active connections
        self.active_connections.add(websocket)
        
        # Create a new session for this connection
        session_id = str(id(websocket))
        session = Session(
            session_id=session_id,
            websocket=websocket,
            timeout=self.session_timeout,
            max_rate=self.max_rate
        )
        self.sessions[session_id] = session
        
        try:
            # Send initial connection confirmation
            await session.send_message({
                "type": "connection_established",
                "session_id": session_id
            })
            
            # Handle incoming messages
            async for message in websocket:
                try:
                    await self.process_message(session, message)
                except Exception as e:
                    logger.error(f"Error processing message: {e}")
                    await session.send_error(f"Error processing message: {str(e)}")
        except websockets.exceptions.ConnectionClosed:
            logger.info(f"Connection closed for session {session_id}")
        finally:
            # Clean up when connection is closed
            self.active_connections.remove(websocket)
            if session_id in self.sessions:
                await self.sessions[session_id].cleanup()
                del self.sessions[session_id]
    
    async def process_message(self, session: Session, message: str):
        """
        Process incoming messages from clients.
        
        Args:
            session: Session object for the connection
            message: Raw message string from client
        """
        try:
            # Parse JSON message
            data = json.loads(message)
            
            # Check if message has a type
            if "type" not in data:
                await session.send_error("Message missing 'type' field")
                return
                
            message_type = data["type"]
            
            # Route message to appropriate handler
            if message_type in self.message_handlers:
                await self.message_handlers[message_type](session, data)
            else:
                # Default message handling
                await self.default_message_handler(session, data)
                
        except json.JSONDecodeError:
            await session.send_error("Invalid JSON format")
    
    async def default_message_handler(self, session: Session, data: Dict[str, Any]):
        """
        Default handler for messages without a specific handler.
        
        Args:
            session: Session object for the connection
            data: Parsed message data
        """
        # Echo back the message by default
        await session.send_message({
            "type": "echo",
            "original_message": data
        })
    
    def register_handler(self, message_type: str, handler: Callable):
        """
        Register a handler function for a specific message type.
        
        Args:
            message_type: Type of message to handle
            handler: Async function that takes (session, data) parameters
        """
        self.message_handlers[message_type] = handler
    
    async def broadcast(self, message: Dict[str, Any]):
        """
        Broadcast a message to all connected clients.
        
        Args:
            message: Message to broadcast
        """
        if not self.active_connections:
            return
            
        message_str = json.dumps(message)
        await asyncio.gather(
            *[ws.send(message_str) for ws in self.active_connections]
        )
    
    async def close_all_connections(self):
        """Close all active connections."""
        if not self.active_connections:
            return
            
        await asyncio.gather(
            *[ws.close() for ws in self.active_connections]
        )
        self.active_connections.clear()
        self.sessions.clear()
