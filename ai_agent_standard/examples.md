# AI Agent Standard - Example Agents and Implementation Patterns

This document provides comprehensive guidance on building AI agents using the AI Agent Standard package. It covers common implementation patterns and includes detailed examples of different agent types.

## Table of Contents

1. [Building AI Agents](#building-ai-agents)
   - [Common Architecture](#common-architecture)
   - [Agent Types](#agent-types)
2. [Example Agents](#example-agents)
   - [Chat Assistant Agent](#chat-assistant-agent)
   - [Instagram Analysis Agent](#instagram-analysis-agent)
3. [Implementing Features](#implementing-features)
   - [Adding Message Handlers](#adding-message-handlers)
   - [Working with Progress Updates](#working-with-progress-updates)
   - [Token Streaming](#token-streaming)
   - [Managing User Interactions](#managing-user-interactions)
4. [Integration with AI Models](#integration-with-ai-models)
5. [Best Practices](#best-practices)
6. [Deployment Considerations](#deployment-considerations)

## Building AI Agents

### Common Architecture

All AI agents built with the AI Agent Standard package share a common architecture:

```
┌─────────────────────────────┐
│     AgentCommunicationServer │
│                             │
│  ┌───────────┐  ┌────────┐  │
│  │ WebSocket │  │Session │  │
│  │  Server   │──│Manager │  │
│  └───────────┘  └────────┘  │
│         │                   │
│  ┌──────┴──────┐            │
│  │   Message   │            │
│  │   Routing   │            │
│  └──────┬──────┘            │
└────────┬────────────────────┘
         │
┌────────┴────────────────────┐
│      Agent Implementation   │
│                             │
│  ┌──────────────────────┐   │
│  │   Message Handlers   │   │
│  └──────────────────────┘   │
│                             │
│  ┌──────────────────────┐   │
│  │    Agent Business    │   │
│  │       Logic          │   │
│  └──────────────────────┘   │
└─────────────────────────────┘
```

Every agent consists of:

1. **A WebSocket server** that handles client connections
2. **Session management** for tracking client state
3. **Message routing** to direct incoming messages to appropriate handlers
4. **Message handlers** that process specific types of messages
5. **Business logic** unique to the agent's purpose

### Agent Types

You can create various types of agents with the AI Agent Standard package:

- **Chat Assistants**: Interactive conversational agents
- **Data Analysis Tools**: Agents that process and visualize data
- **Media Processing Agents**: Process images, videos, or other media
- **Search Agents**: Find and retrieve relevant information
- **Interactive Tutors**: Educational agents with assessments and feedback
- **API Proxies**: Wrap external APIs with a standardized interface

## Example Agents

### Chat Assistant Agent

The Chat Assistant Agent demonstrates a simple conversational agent that can respond to user messages with streamed text responses.

#### Key Features:

- Message handling with validation
- Typing indicator feedback
- Token streaming for natural response delivery
- Basic response generation logic

#### Implementation:

```python
class ChatAssistantAgent:
    def __init__(self, host: str = "0.0.0.0", port: int = 8765):
        self.server = AgentCommunicationServer(host, port)
        
        # Register message handlers
        self.server.register_handler("chat_message", self.handle_chat_message)
    
    async def start(self):
        """Start the chat assistant agent server."""
        server = await self.server.start_server()
        await server.wait_closed()
    
    async def handle_chat_message(self, session: Session, data: Dict[str, Any]):
        # Input validation
        if "message" not in data:
            await session.send_error("Message is required for chat")
            return
        
        message = data["message"]
        
        # Show typing indicator
        await session.send_message(typing_indicator_format(True))
        
        # Simulate thinking time
        await asyncio.sleep(1)
        
        # Generate response
        response = self.generate_response(message)
        
        # Stream response tokens for a natural feel
        words = response.split()
        for word in words:
            await session.send_message(stream_token_format(word + " "))
            # Simulate typing speed
            await asyncio.sleep(0.1)
        
        # Send completion notification
        await session.send_message(notification_format("Response completed", "success"))
        
        # Hide typing indicator
        await session.send_message(typing_indicator_format(False))
        
        # Send final complete response
        await session.send_message(complete_response_format(response))
    
    def generate_response(self, message: str) -> str:
        # Simple response generation logic
        # In a real agent, this would connect to an LLM or other AI service
        if "hello" in message.lower() or "hi" in message.lower():
            return "Hello! How can I help you today?"
        elif "how are you" in message.lower():
            return "I'm doing well, thank you for asking! How about you?"
        # ... more response patterns ...
        else:
            return f"I received your message: '{message}'. This is a simple example agent."
```

#### Running the Chat Assistant:

```python
async def main():
    agent = ChatAssistantAgent()
    await agent.start()

if __name__ == "__main__":
    asyncio.run(main())
```

### Instagram Analysis Agent

The Instagram Analysis Agent demonstrates a more complex agent that simulates analyzing Instagram profiles and hashtags. It showcases rich interactive features, progress reporting, and multiple message formats.

#### Key Features:

- Multiple message handlers for different analysis types
- Input validation and additional information requests
- Progress updates during long-running operations
- Rich media responses (carousel, banner)
- Simulated data processing pipeline

#### Implementation Highlights:

```python
class InstagramAnalysisAgent:
    def __init__(self, host: str = "0.0.0.0", port: int = 8765):
        self.server = AgentCommunicationServer(host, port)
        
        # Register multiple message handlers
        self.server.register_handler("analyze_profile", self.handle_analyze_profile)
        self.server.register_handler("analyze_hashtag", self.handle_analyze_hashtag)
    
    async def handle_analyze_profile(self, session: Session, data: Dict[str, Any]):
        # Input validation
        if "username" not in data:
            await session.send_error("Username is required for profile analysis")
            return
        
        username = data["username"]
        
        # Request additional information if needed
        if "analysis_type" not in data:
            await session.send_message(
                input_request_format(
                    f"What type of analysis would you like for @{username}?",
                    "text"
                )
            )
            return
        
        # Show typing indicator
        await session.send_message(typing_indicator_format(True))
        
        # Simulate analysis process with progress updates
        await self.simulate_analysis_process(session, f"Analyzing Instagram profile @{username}")
        
        # Generate results and send using rich formats
        posts = self.generate_mock_posts(username, 5)
        
        # Send carousel of posts
        await session.send_message(
            carousel_format([
                {
                    "title": f"Post by @{username}",
                    "image_url": post["image_url"],
                    "url": post["url"],
                    "description": post["description"]
                }
                for post in posts
            ])
        )
        
        # Send banner with summary
        await session.send_message(
            banner_format(
                title=f"@{username} Instagram Analysis",
                url=f"https://instagram.com/{username}",
                display_url=f"instagram.com/{username}",
                image_url=f"https://example.com/profiles/{username}.jpg"
            )
        )
        
        # Success notification and final response
        # ... additional code ...
```

#### Simulating Process with Progress Updates:

```python
async def simulate_analysis_process(self, session: Session, description: str):
    """Simulate an analysis process with progress updates."""
    steps = [
        "Connecting to Instagram API...",
        "Fetching recent posts...",
        "Analyzing engagement metrics...",
        "Calculating statistics...",
        "Generating visualizations...",
        "Preparing final report..."
    ]
    
    for i, step in enumerate(steps):
        # Calculate progress percentage
        progress = int((i / len(steps)) * 100)
        
        # Send progress update
        await session.send_message(
            progress_format(progress, f"{description}: {step}")
        )
        
        # Stream some tokens to show activity
        for token in step.split():
            await session.send_message(stream_token_format(token + " "))
            await asyncio.sleep(0.2)
        
        # Simulate processing time
        await asyncio.sleep(0.5)
```

## Implementing Features

### Adding Message Handlers

Message handlers process incoming messages based on their type:

```python
# Register handlers during initialization
def __init__(self):
    self.server = AgentCommunicationServer()
    self.server.register_handler("greeting", self.handle_greeting)
    self.server.register_handler("question", self.handle_question)
    self.server.register_handler("search", self.handle_search)

# Create handler methods
async def handle_greeting(self, session, data):
    name = data.get("name", "User")
    await send_complete_response(session, f"Hello, {name}!")

async def handle_question(self, session, data):
    question = data.get("question")
    if not question:
        await session.send_error("Question is required")
        return
    
    # Process the question and send a response
    # ...
```

### Working with Progress Updates

For long-running operations, use progress updates to keep users informed:

```python
async def process_large_dataset(self, session, dataset):
    total_items = len(dataset)
    
    for i, item in enumerate(dataset):
        # Process the item
        result = self.analyze_item(item)
        
        # Update progress every 10 items
        if i % 10 == 0 or i == total_items - 1:
            progress_percentage = int((i + 1) / total_items * 100)
            await send_progress(
                session, 
                progress_percentage, 
                f"Processed {i + 1} of {total_items} items"
            )
        
        # Allow other tasks to run
        await asyncio.sleep(0)
```

### Token Streaming

Stream response tokens for a more natural conversation experience:

```python
async def generate_and_stream_response(self, session, prompt):
    # Show typing indicator
    await send_typing_indicator(session, True)
    
    # In a real agent, you would call an LLM API here
    response = await self.llm_service.generate(prompt)
    
    # Stream tokens with natural timing
    tokens = self.tokenize(response)
    for token in tokens:
        await stream_tokens(session, token)
        
        # Vary the delay based on token type
        if token in ".,!?":
            await asyncio.sleep(0.3)  # Longer pause for punctuation
        elif token == "\n":
            await asyncio.sleep(0.5)  # Paragraph break
        else:
            await asyncio.sleep(0.05)  # Regular tokens
    
    # Hide typing indicator
    await send_typing_indicator(session, False)
    
    # Send complete response
    await send_complete_response(session, response)
```

### Managing User Interactions

Handle interactive elements like input requests and confirmations:

```python
async def handle_data_analysis(self, session, data):
    # Ask for analysis type
    await request_input(
        session,
        "What type of analysis would you like to perform? (basic, detailed, custom)",
        "text"
    )
    
    # In a real agent, you would wait for the user's response
    # For this example, we'll simulate it
    
    # After receiving a choice for "custom"
    await request_confirmation(
        session,
        "Custom analysis may take longer to process. Do you want to continue?"
    )
    
    # Again, you would wait for confirmation
    
    # After confirmation
    await show_notification(
        session,
        "Custom analysis started. You'll be notified when it's complete.",
        "info"
    )
    
    # Start the analysis process
    # ...
```

## Integration with AI Models

Integrate with external AI services or models:

```python
class AIAssistedAgent:
    def __init__(self):
        self.server = AgentCommunicationServer()
        self.server.register_handler("query", self.handle_query)
        
        # Initialize AI model client
        self.model_client = AIModelClient(
            api_key="YOUR_API_KEY",
            model="text-generation-model"
        )
    
    async def handle_query(self, session, data):
        query = data.get("query")
        if not query:
            await session.send_error("Query is required")
            return
        
        # Show typing indicator
        await send_typing_indicator(session, True)
        
        try:
            # Call external AI model API
            response_stream = await self.model_client.generate_stream(
                prompt=query,
                max_tokens=500
            )
            
            # Stream tokens as they arrive
            async for token in response_stream:
                await stream_tokens(session, token)
                await asyncio.sleep(0.05)
            
            # Hide typing indicator
            await send_typing_indicator(session, False)
            
            # Send notification
            await show_notification(session, "Response complete", "success")
            
        except Exception as e:
            await session.send_error(f"Error generating response: {str(e)}")
```

## Best Practices

### 1. Structured Error Handling

Always handle errors gracefully and provide meaningful feedback:

```python
async def handle_data_processing(self, session, data):
    try:
        # Validate input
        if not self.validate_input(data):
            await session.send_error("Invalid input format", 400)
            return
            
        # Process data
        result = await self.process_data(data)
        await send_complete_response(session, result)
        
    except ConnectionError:
        await session.send_error(
            "Failed to connect to database. Please try again later.",
            503
        )
    except ValidationError as e:
        await session.send_error(f"Validation error: {str(e)}", 400)
    except Exception as e:
        # Log the unexpected error
        logger.error(f"Unexpected error: {e}")
        await session.send_error(
            "An unexpected error occurred. Our team has been notified.",
            500
        )
```

### 2. Use Session Context

Store user-specific data in the session context:

```python
async def handle_login(self, session, data):
    username = data.get("username")
    password = data.get("password")
    
    # Authenticate user (simplified)
    user_id = await self.authenticate(username, password)
    if user_id:
        # Store user info in session context
        session.set_context("user_id", user_id)
        session.set_context("username", username)
        session.set_context("preferences", await self.get_user_preferences(user_id))
        
        await send_notification(session, "Login successful", "success")
    else:
        await session.send_error("Invalid username or password", 401)

async def handle_personalized_request(self, session, data):
    # Get user info from session context
    user_id = session.get_context("user_id")
    if not user_id:
        await session.send_error("Please log in first", 401)
        return
        
    preferences = session.get_context("preferences", {})
    
    # Use the context data for personalized responses
    # ...
```

### 3. Implement Rate Limiting and Timeouts

The Session class already includes rate limiting and timeout mechanisms, but you can customize them:

```python
def __init__(self):
    # Increase timeout for complex operations
    self.server = AgentCommunicationServer(
        session_timeout=3600,  # 1 hour timeout
        max_rate=200  # 200 messages per minute
    )
```

### 4. Optimize Resource Usage

Release resources promptly and use asynchronous operations efficiently:

```python
async def handle_resource_intensive_task(self, session, data):
    # Show progress indicator
    await send_progress(session, 0, "Starting task...")
    
    try:
        # Create a background task
        task = asyncio.create_task(self.expensive_operation(data))
        
        # Set a timeout
        result = await asyncio.wait_for(task, timeout=30.0)
        
        # Send result
        await send_complete_response(session, result)
        
    except asyncio.TimeoutError:
        # Handle timeout
        await session.send_error("Operation timed out", 408)
    finally:
        # Ensure resources are cleaned up
        if not task.done():
            task.cancel()
            
        # Close any open resources
        await self.cleanup_resources()
```

## Deployment Considerations

### 1. Serving Behind a Reverse Proxy

When deploying in production, consider using a reverse proxy like Nginx:

```nginx
# Nginx configuration for WebSocket proxy
server {
    listen 80;
    server_name agent.example.com;
    
    location / {
        proxy_pass http://localhost:8765;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 2. Using TLS/SSL for Security

Always secure WebSocket connections in production using TLS/SSL:

```python
import ssl

async def main():
    # Create SSL context
    ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ssl_context.load_cert_chain('/path/to/cert.pem', '/path/to/key.pem')
    
    # Create and configure server with SSL
    server = AgentCommunicationServer()
    
    # Start server with SSL context
    ws_server = await websockets.serve(
        server.connection_handler,
        server.host,
        server.port,
        ssl=ssl_context
    )
    
    await ws_server.wait_closed()
```

### 3. Scaling with Multiple Instances

For high-traffic applications, use multiple agent instances with a load balancer:

```python
# Configure each instance with a unique port
instances = [
    AgentCommunicationServer(port=8765),
    AgentCommunicationServer(port=8766),
    AgentCommunicationServer(port=8767),
    AgentCommunicationServer(port=8768)
]

async def main():
    # Start all server instances
    servers = []
    for instance in instances:
        server = await instance.start_server()
        servers.append(server)
    
    # Wait for all servers
    await asyncio.gather(*[server.wait_closed() for server in servers])
```

Then use a load balancer like HAProxy to distribute traffic among these instances.

---

This guide covers the core aspects of building AI agents using the AI Agent Standard package. By following these implementation patterns and best practices, you can create robust, interactive AI agents for a wide range of applications.

