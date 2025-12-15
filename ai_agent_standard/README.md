"""
AI Agent Standard Package
========================

A standardized communication protocol for AI agent backends and dynamic frontends over WebSocket.

This package ensures that all AI agents use a consistent structure to send and receive data,
making it easier to develop interoperable AI agent systems with standardized message formats.

Features
--------
* WebSocket-based communication with JSON message structures
* Session management with auto-closing inactive sessions, rate limiting, and more
* Standardized utility functions for sending different types of responses
* Example agents demonstrating implementation patterns

Installation
-----------
```bash
pip install ai-agent-standard
```

Quick Start
-----------
```python
import asyncio
from ai_agent_standard.communication import AgentCommunicationServer
from ai_agent_standard.session import Session
from ai_agent_standard.utils.formats import complete_response_format

# Create a server
server = AgentCommunicationServer(host="0.0.0.0", port=8765)

# Define a message handler
async def handle_message(session, data):
    # Process the message
    await session.send_message(
        complete_response_format("Hello from AI Agent!")
    )

# Register the handler
server.register_handler("greeting", handle_message)

# Start the server
async def main():
    ws_server = await server.start_server()
    await ws_server.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())
```

Message Formats
--------------
The package provides standardized formats for various types of messages:

* Carousel: Display a carousel of items with images and descriptions
* Banner: Show a banner with title, image, and URL
* Image: Display an image with optional description
* Video: Show a video with optional thumbnail
* File: Provide a downloadable file
* List: Display a list of items
* Table: Show tabular data with headers and rows
* Chart: Display data visualizations
* Stream: Stream partial text tokens
* Complete Response: Send a final complete text response
* Error: Communicate error conditions
* Progress: Show progress of operations
* Typing Indicator: Indicate when the agent is "typing"
* Input Request: Request input from the user
* Confirmation Request: Ask for user confirmation
* Notification: Show a notification message

Each format follows a specific JSON structure that frontends can interpret consistently.

Session Management
----------------
The package includes robust session management features:

* Automatic timeout for inactive sessions
* Rate limiting to prevent abuse
* Session abort support
* Automatic context cleanup

Example Agents
-------------
The package includes example agents that demonstrate how to use the protocol:

* Instagram Analysis Agent: Simulates analyzing Instagram profiles and hashtags

For more examples and detailed documentation, see the examples directory.

License
-------
MIT
"""
