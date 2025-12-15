# AI Agent Standard - Comprehensive Usage Guide

This guide provides detailed instructions on how to use the `ai_agent_standard` package to create AI agents with standardized communication protocols.

## Table of Contents

1. [Installation](#installation)
2. [Basic Concepts](#basic-concepts)
3. [Creating Your First AI Agent](#creating-your-first-ai-agent)
4. [Message Formats](#message-formats)
5. [Session Management](#session-management)
6. [Advanced Usage](#advanced-usage)
7. [Troubleshooting](#troubleshooting)

## Installation

You can install the `ai_agent_standard` package using pip:

```bash
# Install from PyPI (once published)
pip install ai-agent-standard

# Or install from a local directory
pip install -e /path/to/ai_agent_standard

# Or install directly from GitHub
pip install git+https://github.com/yourusername/ai-agent-standard.git
```

## Basic Concepts

The `ai_agent_standard` package provides a standardized way for AI agents to communicate with frontends over WebSocket. The key components are:

- **AgentCommunicationServer**: Handles WebSocket connections and message routing
- **Session**: Manages client sessions, including timeouts and rate limiting
- **Message Formats**: Standardized JSON structures for different types of responses

## Creating Your First AI Agent

Here's a simple example of creating an AI agent that responds to messages:

```python
import asyncio
from ai_agent_standard.communication import AgentCommunicationServer
from ai_agent_standard.session import Session
from ai_agent_standard.utils import send_complete_response

class SimpleAgent:
    def __init__(self, host="0.0.0.0", port=8765):
        self.server = AgentCommunicationServer(host, port)
        
        # Register message handlers
        self.server.register_handler("greeting", self.handle_greeting)
    
    async def start(self):
        """Start the agent server."""
        server = await self.server.start_server()
        await server.wait_closed()
    
    async def handle_greeting(self, session: Session, data: dict):
        """Handle greeting messages."""
        name = data.get("name", "User")
        await send_complete_response(session, f"Hello, {name}! Nice to meet you.")

# Run the agent
async def main():
    agent = SimpleAgent()
    await agent.start()

if __name__ == "__main__":
    asyncio.run(main())
```

## Message Formats

The package provides utility functions for sending different types of responses:

### Text Responses

```python
# Send a complete text response
await send_complete_response(session, "This is a complete response.")

# Stream tokens for real-time text generation
await stream_tokens(session, "This ")
await stream_tokens(session, "is ")
await stream_tokens(session, "streamed ")
await stream_tokens(session, "text.")
```

### Rich Media

```python
# Send an image
await send_image(session, 
                "https://example.com/image.jpg", 
                "Description of the image")

# Send a video
await send_video(session, 
                "https://example.com/video.mp4", 
                "https://example.com/thumbnail.jpg")

# Send a file
await send_file(session, 
               "https://example.com/document.pdf", 
               "document.pdf", 
               "pdf")
```

### Structured Data

```python
# Send a list
await send_list(session, ["Item 1", "Item 2", "Item 3"])

# Send a table
headers = ["Name", "Age", "Location"]
rows = [
    ["Alice", "30", "New York"],
    ["Bob", "25", "San Francisco"],
    ["Charlie", "35", "London"]
]
await send_table(session, headers, rows)

# Send a chart
chart_data = {
    "labels": ["January", "February", "March"],
    "datasets": [{
        "label": "Sales",
        "data": [5, 10, 15]
    }]
}
await send_chart(session, "bar", chart_data)
```

### Interactive Elements

```python
# Request input from the user
await request_input(session, "What's your name?", "text")

# Request confirmation
await request_confirmation(session, "Are you sure you want to proceed?")
```

### UI Indicators

```python
# Show a notification
await show_notification(session, "Operation completed successfully", "success")

# Show/hide typing indicator
await send_typing_indicator(session, True)  # Show typing indicator
# ... processing ...
await send_typing_indicator(session, False)  # Hide typing indicator

# Show progress
await send_progress(session, 50, "Processing... 50% complete")
```

## Session Management

The `Session` class handles client connections and provides features like:

### Timeouts

Sessions automatically time out after a period of inactivity (default: 30 minutes). You can customize this:

```python
server = AgentCommunicationServer(session_timeout=3600)  # 1 hour timeout
```

### Rate Limiting

Sessions have rate limiting to prevent abuse:

```python
server = AgentCommunicationServer(max_rate=200)  # 200 messages per minute
```

### Session Context

You can store and retrieve session-specific data:

```python
# In a message handler:
session.set_context("user_name", "Alice")

# Later, in another handler:
name = session.get_context("user_name", "User")  # "Alice" (or "User" if not found)
```

### Manual Session Control

```python
# Close a session
await session.close("Session completed")

# Abort a session
await session.abort("Error occurred")
```

## Advanced Usage

### Custom Message Handlers

Register handlers for different message types:

```python
def __init__(self):
    self.server = AgentCommunicationServer()
    self.server.register_handler("analyze_data", self.handle_data_analysis)
    self.server.register_handler("generate_report", self.handle_report_generation)
```

### Broadcasting Messages

Send messages to all connected clients:

```python
await self.server.broadcast({
    "type": "announcement",
    "message": "Server maintenance in 5 minutes"
})
```

### Integration with AI Models

You can integrate with AI models to generate responses:

```python
async def handle_message(self, session, data):
    user_message = data.get("message", "")
    
    # Show typing indicator
    await send_typing_indicator(session, True)
    
    # Generate response using an AI model (example with a hypothetical API)
    response = await generate_ai_response(user_message)
    
    # Stream the response token by token
    for token in response.split():
        await stream_tokens(session, token + " ")
        await asyncio.sleep(0.05)  # Simulate typing speed
    
    # Hide typing indicator
    await send_typing_indicator(session, False)
    
    # Send the complete response
    await send_complete_response(session, response)
```

## Troubleshooting

### Common Issues

1. **WebSocket Connection Errors**
   - Ensure the server is running and accessible
   - Check for firewall or network issues
   - Verify the correct host and port are being used

2. **Message Format Errors**
   - Ensure all required fields are included in message formats
   - Check for JSON syntax errors

3. **Session Timeouts**
   - Increase the session timeout if needed
   - Implement periodic "ping" messages to keep sessions alive

### Debugging

Enable logging to see detailed information:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Getting Help

If you encounter issues:
- Check the documentation
- Look for similar issues in the GitHub repository
- Open a new issue with detailed information about your problem

---

This guide covers the basics of using the `ai_agent_standard` package. For more detailed examples, see the example agents included in the package.
