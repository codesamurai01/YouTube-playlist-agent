"""
Example Instagram-like AI agent implementation using the ai_agent_standard package.

This example demonstrates how to create an AI agent that simulates an Instagram
analysis tool using the standardized communication protocol.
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
    carousel_format, banner_format, progress_format, 
    typing_indicator_format, input_request_format,
    notification_format, complete_response_format,
    stream_token_format
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class InstagramAnalysisAgent:
    """
    Example Instagram analysis AI agent that demonstrates the use of
    the ai_agent_standard communication protocol.
    """
    
    def __init__(self, host: str = "0.0.0.0", port: int = 8765):
        """
        Initialize the Instagram analysis agent.
        
        Args:
            host: Host address to bind the server to
            port: Port number to listen on
        """
        self.server = AgentCommunicationServer(host, port)
        
        # Register message handlers
        self.server.register_handler("analyze_profile", self.handle_analyze_profile)
        self.server.register_handler("analyze_hashtag", self.handle_analyze_hashtag)
    
    async def start(self):
        """Start the Instagram analysis agent server."""
        server = await self.server.start_server()
        await server.wait_closed()
    
    async def handle_analyze_profile(self, session: Session, data: Dict[str, Any]):
        """
        Handle profile analysis requests.
        
        Args:
            session: Client session
            data: Request data containing profile information
        """
        # Check if profile username is provided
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
        
        # Generate mock analysis results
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
        
        # Send completion notification
        await session.send_message(
            notification_format(
                f"Analysis of @{username} completed successfully",
                "success"
            )
        )
        
        # Stop typing indicator
        await session.send_message(typing_indicator_format(False))
        
        # Send final response
        await session.send_message(
            complete_response_format(
                f"Analysis of Instagram profile @{username} is complete. "
                f"The profile has {len(posts)} recent posts with an average of "
                f"1,234 likes per post."
            )
        )
    
    async def handle_analyze_hashtag(self, session: Session, data: Dict[str, Any]):
        """
        Handle hashtag analysis requests.
        
        Args:
            session: Client session
            data: Request data containing hashtag information
        """
        # Check if hashtag is provided
        if "hashtag" not in data:
            await session.send_error("Hashtag is required for analysis")
            return
        
        hashtag = data["hashtag"].lstrip("#")
        
        # Show typing indicator
        await session.send_message(typing_indicator_format(True))
        
        # Simulate analysis process with progress updates
        await self.simulate_analysis_process(
            session, 
            f"Analyzing Instagram hashtag #{hashtag}"
        )
        
        # Generate mock analysis results
        posts = self.generate_mock_posts(hashtag, 8, is_hashtag=True)
        
        # Send carousel of posts
        await session.send_message(
            carousel_format([
                {
                    "title": f"#{hashtag} Post",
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
                title=f"#{hashtag} Instagram Analysis",
                url=f"https://instagram.com/explore/tags/{hashtag}",
                display_url=f"instagram.com/explore/tags/{hashtag}",
                image_url=f"https://example.com/hashtags/{hashtag}.jpg"
            )
        )
        
        # Send completion notification
        await session.send_message(
            notification_format(
                f"Analysis of #{hashtag} completed successfully",
                "success"
            )
        )
        
        # Stop typing indicator
        await session.send_message(typing_indicator_format(False))
        
        # Send final response
        await session.send_message(
            complete_response_format(
                f"Analysis of Instagram hashtag #{hashtag} is complete. "
                f"The hashtag has been used in approximately 45,678 posts "
                f"with an average engagement rate of 3.2%."
            )
        )
    
    async def simulate_analysis_process(self, session: Session, description: str):
        """
        Simulate an analysis process with progress updates.
        
        Args:
            session: Client session
            description: Description of the analysis process
        """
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
    
    def generate_mock_posts(self, identifier: str, count: int, is_hashtag: bool = False) -> List[Dict[str, str]]:
        """
        Generate mock Instagram posts for demonstration.
        
        Args:
            identifier: Username or hashtag
            count: Number of posts to generate
            is_hashtag: Whether the identifier is a hashtag
            
        Returns:
            List of mock posts
        """
        posts = []
        
        for i in range(1, count + 1):
            if is_hashtag:
                username = f"user{i}"
                description = f"Check out this amazing post with #{identifier}! #instagram #social"
            else:
                username = identifier
                description = f"Post {i} by @{username}. #instagram #content #social"
            
            posts.append({
                "image_url": f"https://example.com/instagram/{identifier}_{i}.jpg",
                "url": f"https://instagram.com/p/{username}_{i}",
                "description": description
            })
        
        return posts


async def main():
    """Run the Instagram analysis agent."""
    agent = InstagramAnalysisAgent()
    await agent.start()


if __name__ == "__main__":
    asyncio.run(main())
