"""
Example chat agent implementation using the ai_agent_standard package.

This example demonstrates how to create an AI agent that simulates a chat assistant
using the standardized communication protocol.
"""

import asyncio
import json
import logging
import sys
import os
import time
from typing import Dict, Any, List

# Add parent directory to path to import from ai_agent_standard
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_agent_standard.communication import AgentCommunicationServer
from ai_agent_standard.session import Session
from ai_agent_standard.utils.formats import (
    typing_indicator_format, stream_token_format,
    complete_response_format, notification_format
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ChatAssistantAgent:
    """
    Example chat assistant AI agent that demonstrates the use of
    the ai_agent_standard communication protocol.
    """
    
    def __init__(self, host: str = "0.0.0.0", port: int = 8765):
        """
        Initialize the chat assistant agent.
        
        Args:
            host: Host address to bind the server to
            port: Port number to listen on
        """
        self.server = AgentCommunicationServer(host, port)
        
        # Register message handlers
        self.server.register_handler("chat_message", self.handle_chat_message)
    
    async def start(self):
        """Start the chat assistant agent server."""
        server = await self.server.start_server()
        await server.wait_closed()
    
    async def handle_chat_message(self, session: Session, data: Dict[str, Any]):
        """
        Handle chat message requests.
        
        Args:
            session: Client session
            data: Request data containing message information
        """
        # Check if message is provided
        if "message" not in data:
            await session.send_error("Message is required for chat")
            return
        
        message = data["message"]
        
        # Show typing indicator
        await session.send_message(typing_indicator_format(True))
        
        # Simulate thinking time
        await asyncio.sleep(1)
        
        # Stream response tokens
        response = self.generate_response(message)
        words = response.split()
        
        for word in words:
            await session.send_message(stream_token_format(word + " "))
            # Simulate typing speed
            await asyncio.sleep(0.1)
        
        # Send completion notification
        await session.send_message(
            notification_format(
                "Response completed",
                "success"
            )
        )
        
        # Stop typing indicator
        await session.send_message(typing_indicator_format(False))
        
        # Send final response
        await session.send_message(
            complete_response_format(response)
        )
    
    def generate_response(self, message: str) -> str:
        """
        Generate a response to the user's message.
        
        Args:
            message: User's message
            
        Returns:
            Generated response
        """
        # Simple response generation logic
        if "hello" in message.lower() or "hi" in message.lower():
            return "Hello! How can I help you today?"
        elif "how are you" in message.lower():
            return "I'm doing well, thank you for asking! How about you?"
        elif "help" in message.lower():
            return "I'm here to help! You can ask me questions, and I'll do my best to assist you."
        elif "bye" in message.lower() or "goodbye" in message.lower():
            return "Goodbye! Have a great day!"
        else:
            return f"I received your message: '{message}'. This is a simple example agent, so my responses are pre-defined. In a real implementation, this would connect to an AI model for generating responses."


async def main():
    """Run the chat assistant agent."""
    agent = ChatAssistantAgent()
    await agent.start()


if __name__ == "__main__":
    asyncio.run(main())
