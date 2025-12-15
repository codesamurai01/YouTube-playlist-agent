# AI Agent Standard - Message Formats Documentation

This document provides a comprehensive reference for all message formats available in the AI Agent Standard package. Each format is designed to standardize communication between AI agent backends and frontends.

## Table of Contents

1. [Text Formats](#text-formats)
   - [Complete Response Format](#complete-response-format)
   - [Stream Token Format](#stream-token-format)
2. [Media Formats](#media-formats)
   - [Image Format](#image-format)
   - [Video Format](#video-format)
   - [File Format](#file-format)
3. [Structured Data Formats](#structured-data-formats)
   - [Carousel Format](#carousel-format)
   - [Banner Format](#banner-format)
   - [List Format](#list-format)
   - [Table Format](#table-format)
   - [Chart Format](#chart-format)
4. [Interactive Formats](#interactive-formats)
   - [Input Request Format](#input-request-format)
   - [Confirmation Request Format](#confirmation-request-format)
5. [UI Indicator Formats](#ui-indicator-formats)
   - [Typing Indicator Format](#typing-indicator-format)
   - [Progress Format](#progress-format)
   - [Notification Format](#notification-format)
6. [Error Format](#error-format)
7. [Usage with Send Functions](#usage-with-send-functions)

## Text Formats

### Complete Response Format

Used to send a final, complete text response to the client.

**Function Signature:**
```python
def complete_response_format(response: str) -> Dict[str, str]
```

**Input Parameters:**
- `response` (str): The complete text response to send

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "final",
  "data": "Your response text here"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import complete_response_format

# Create a complete response message
message = complete_response_format("The analysis is complete. We found 5 matching results.")

# Send via session
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_complete_response
await send_complete_response(session, "The analysis is complete. We found 5 matching results.")
```

### Stream Token Format

Used for streaming partial text responses token by token.

**Function Signature:**
```python
def stream_token_format(token: str) -> Dict[str, str]
```

**Input Parameters:**
- `token` (str): A partial text token to stream

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "stream",
  "token": "partial token"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import stream_token_format

# Stream tokens one by one
for token in response.split():
    message = stream_token_format(token + " ")
    await session.send_message(message)
    await asyncio.sleep(0.05)  # Simulate typing speed

# Or use the utility function
from ai_agent_standard.utils import stream_tokens
for token in response.split():
    await stream_tokens(session, token + " ")
    await asyncio.sleep(0.05)
```

## Media Formats

### Image Format

Used to display an image to the client.

**Function Signature:**
```python
def image_format(url: str, description: str = "") -> Dict[str, str]
```

**Input Parameters:**
- `url` (str): URL of the image
- `description` (str, optional): Description of the image

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "image",
  "url": "https://example.com/image.jpg",
  "description": "Optional description of the image"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import image_format

# Create an image message
message = image_format(
    "https://example.com/chart.png",
    "Chart showing monthly sales data"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_image
await send_image(session, "https://example.com/chart.png", "Chart showing monthly sales data")
```

### Video Format

Used to display a video to the client.

**Function Signature:**
```python
def video_format(url: str, thumbnail_url: str = "") -> Dict[str, str]
```

**Input Parameters:**
- `url` (str): URL of the video
- `thumbnail_url` (str, optional): URL of the video thumbnail

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "video",
  "url": "https://example.com/video.mp4",
  "thumbnail_url": "https://example.com/thumbnail.jpg"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import video_format

# Create a video message
message = video_format(
    "https://example.com/demo.mp4",
    "https://example.com/demo_thumbnail.jpg"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_video
await send_video(session, "https://example.com/demo.mp4", "https://example.com/demo_thumbnail.jpg")
```

### File Format

Used to provide a downloadable file to the client.

**Function Signature:**
```python
def file_format(url: str, filename: str, filetype: str) -> Dict[str, str]
```

**Input Parameters:**
- `url` (str): URL of the file
- `filename` (str): Name of the file
- `filetype` (str): Type or extension of the file

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "file",
  "url": "https://example.com/document.pdf",
  "filename": "document.pdf",
  "filetype": "pdf"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import file_format

# Create a file message
message = file_format(
    "https://example.com/report.pdf",
    "quarterly_report.pdf",
    "pdf"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_file
await send_file(session, "https://example.com/report.pdf", "quarterly_report.pdf", "pdf")
```

## Structured Data Formats

### Carousel Format

Used to display a carousel of items with images and descriptions.

**Function Signature:**
```python
def carousel_format(items: List[Dict[str, str]]) -> Dict[str, Any]
```

**Input Parameters:**
- `items` (List[Dict[str, str]]): List of carousel items, each containing:
  - `title`: Item title
  - `image_url`: URL of the item image
  - `url`: URL to navigate to when clicked
  - `description`: Item description

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "carousel",
  "data": [
    {
      "title": "Item 1",
      "image_url": "https://example.com/image1.jpg",
      "url": "https://example.com/item1",
      "description": "Description of item 1"
    },
    {
      "title": "Item 2",
      "image_url": "https://example.com/image2.jpg",
      "url": "https://example.com/item2",
      "description": "Description of item 2"
    }
  ]
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import carousel_format

# Create a carousel message
items = [
    {
        "title": "Product A",
        "image_url": "https://example.com/product_a.jpg",
        "url": "https://example.com/products/a",
        "description": "A fantastic product with amazing features"
    },
    {
        "title": "Product B",
        "image_url": "https://example.com/product_b.jpg",
        "url": "https://example.com/products/b",
        "description": "An even better product with more features"
    }
]
message = carousel_format(items)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_carousel
await send_carousel(session, items)
```

### Banner Format

Used to display a banner with title, image, and URL.

**Function Signature:**
```python
def banner_format(title: str, url: str, display_url: str, image_url: str) -> Dict[str, str]
```

**Input Parameters:**
- `title` (str): Banner title
- `url` (str): Target URL for banner click
- `display_url` (str): URL to display to user
- `image_url` (str): URL of banner image

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "banner",
  "title": "Banner Title",
  "url": "https://example.com",
  "display_url": "example.com",
  "image_url": "https://example.com/banner.jpg"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import banner_format

# Create a banner message
message = banner_format(
    "Visit Our Website",
    "https://example.com",
    "example.com",
    "https://example.com/banner.jpg"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_banner
await send_banner(session, "Visit Our Website", "https://example.com", "example.com", "https://example.com/banner.jpg")
```

### List Format

Used to display a list of items.

**Function Signature:**
```python
def list_format(items: List[str]) -> Dict[str, List[str]]
```

**Input Parameters:**
- `items` (List[str]): List of text items

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "list",
  "items": ["Item 1", "Item 2", "Item 3"]
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import list_format

# Create a list message
items = ["First point", "Second point", "Third point", "Fourth point"]
message = list_format(items)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_list
await send_list(session, items)
```

### Table Format

Used to display tabular data with headers and rows.

**Function Signature:**
```python
def table_format(headers: List[str], rows: List[List[str]]) -> Dict[str, Any]
```

**Input Parameters:**
- `headers` (List[str]): List of column headers
- `rows` (List[List[str]]): List of rows, each containing cell values

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "table",
  "headers": ["Name", "Age", "Location"],
  "rows": [
    ["Alice", "30", "New York"],
    ["Bob", "25", "San Francisco"],
    ["Charlie", "35", "London"]
  ]
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import table_format

# Create a table message
headers = ["Name", "Age", "Location"]
rows = [
    ["Alice", "30", "New York"],
    ["Bob", "25", "San Francisco"],
    ["Charlie", "35", "London"]
]
message = table_format(headers, rows)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_table
await send_table(session, headers, rows)
```

### Chart Format

Used to display data visualizations.

**Function Signature:**
```python
def chart_format(chart_type: str, data: Dict[str, Any]) -> Dict[str, Any]
```

**Input Parameters:**
- `chart_type` (str): Type of chart (e.g., "bar", "line", "pie")
- `data` (Dict[str, Any]): Chart data structure

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "chart",
  "chart_type": "bar",
  "data": {
    "labels": ["Jan", "Feb", "Mar"],
    "datasets": [{
      "label": "Sales",
      "data": [10, 20, 30]
    }]
  }
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import chart_format

# Create a chart message
chart_data = {
    "labels": ["Jan", "Feb", "Mar", "Apr", "May"],
    "datasets": [{
        "label": "Sales 2023",
        "data": [12, 19, 3, 5, 2]
    }, {
        "label": "Sales 2022",
        "data": [10, 15, 5, 2, 3]
    }]
}
message = chart_format("bar", chart_data)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_chart
await send_chart(session, "bar", chart_data)
```

## Interactive Formats

### Input Request Format

Used to request text input from the user.

**Function Signature:**
```python
def input_request_format(prompt: str, expected_format: str = "text") -> Dict[str, str]
```

**Input Parameters:**
- `prompt` (str): Prompt text to display to the user
- `expected_format` (str, optional): Expected format of the input (default: "text")

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "input_request",
  "prompt": "Please enter your name",
  "expected_format": "text"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import input_request_format

# Create an input request message
message = input_request_format(
    "Please enter your search query",
    "text"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import request_input
await request_input(session, "Please enter your search query")
```

### Confirmation Request Format

Used to request user confirmation for an action.

**Function Signature:**
```python
def confirmation_request_format(message: str) -> Dict[str, str]
```

**Input Parameters:**
- `message` (str): Confirmation message to display

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "confirmation_request",
  "message": "Are you sure you want to proceed?"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import confirmation_request_format

# Create a confirmation request message
message = confirmation_request_format(
    "Are you sure you want to delete this item?"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import request_confirmation
await request_confirmation(session, "Are you sure you want to delete this item?")
```

## UI Indicator Formats

### Typing Indicator Format

Used to indicate when the agent is "typing" a response.

**Function Signature:**
```python
def typing_indicator_format(is_typing: bool) -> Dict[str, bool]
```

**Input Parameters:**
- `is_typing` (bool): Whether the agent is currently typing

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "typing",
  "is_typing": true
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import typing_indicator_format

# Show typing indicator
message = typing_indicator_format(True)
await session.send_message(message)

# Processing...

# Hide typing indicator
message = typing_indicator_format(False)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import send_typing_indicator
await send_typing_indicator(session, True)  # Show typing
# Processing...
await send_typing_indicator(session, False)  # Hide typing
```

### Progress Format

Used to show progress of operations.

**Function Signature:**
```python
def progress_format(progress_value: int, description: str = "") -> Dict[str, Any]
```

**Input Parameters:**
- `progress_value` (int): Progress percentage (0-100)
- `description` (str, optional): Description of the progress stage

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "progress",
  "value": 65,
  "description": "Analyzing data: 65% complete"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import progress_format

# Send progress updates
for i in range(0, 101, 10):
    message = progress_format(
        i,
        f"Processing data: {i}% complete"
    )
    await session.send_message(message)
    await asyncio.sleep(0.5)  # Simulate processing time

# Or use the utility function
from ai_agent_standard.utils import send_progress
for i in range(0, 101, 10):
    await send_progress(session, i, f"Processing data: {i}% complete")
    await asyncio.sleep(0.5)
```

### Notification Format

Used to show a notification message to the user.

**Function Signature:**
```python
def notification_format(message: str, level: str = "info") -> Dict[str, str]
```

**Input Parameters:**
- `message` (str): Notification message
- `level` (str, optional): Notification level (default: "info", can be "success", "warning", "error", etc.)

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "notification",
  "message": "Your file has been uploaded successfully",
  "level": "success"
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import notification_format

# Create a notification message
message = notification_format(
    "Operation completed successfully",
    "success"
)
await session.send_message(message)

# Error notification
message = notification_format(
    "Failed to connect to the database",
    "error"
)
await session.send_message(message)

# Or use the utility function
from ai_agent_standard.utils import show_notification
await show_notification(session, "Operation completed successfully", "success")
```

## Error Format

Used to communicate error conditions.

**Function Signature:**
```python
def error_format(message: str, code: int = 400) -> Dict[str, Any]
```

**Input Parameters:**
- `message` (str): Error message
- `code` (int, optional): Error code (default: 400)

**Return Value:**
A dictionary with the following structure:
```json
{
  "type": "error",
  "message": "Invalid input parameters",
  "code": 400
}
```

**Example:**
```python
from ai_agent_standard.utils.formats import error_format

# Create an error message
message = error_format(
    "Unable to process the request due to invalid data",
    400
)
await session.send_message(message)

# Or use the Session method
await session.send_error("Unable to process the request due to invalid data", 400)

# Or use the utility function
from ai_agent_standard.utils import send_error
await send_error(session, "Unable to process the request due to invalid data", 400)
```

## Usage with Send Functions

For convenience, the package provides wrapper functions to send each format directly:

```python
from ai_agent_standard.utils import (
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

# Examples
await send_complete_response(session, "This is a complete response")
await send_image(session, "https://example.com/image.jpg", "An example image")
await send_typing_indicator(session, True)  # Show typing indicator
await show_notification(session, "Process completed", "success")
```

These functions handle the creation of the message format and sending it through the session in one step, making your code cleaner and more maintainable.

