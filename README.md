# YouTube Playlist AI Agent

## Overview
The **YouTube Playlist AI Agent** is an intelligent system that automatically creates curated YouTube playlists from **natural language user input**. It uses a **Large Language Model (LLM)** to infer user intent, generate refined YouTube search queries, verify results, and return a high-quality playlist via a **FastAPI endpoint**.

The project focuses on **agentic reasoning**, multi-step query refinement, and tool orchestration to ensure accurate and relevant playlist creation.

---

## Objective
Build an AI agent that:
- Accepts conversational user input
- Understands intent and context (e.g., year, category, theme)
- Generates and refines YouTube search queries
- Retrieves official and relevant videos via the YouTube Data API
- Curates and returns a structured playlist

---

## How It Works

### End-to-End Workflow
1. **User Input**  
   Example:  
   > “Create a playlist of 2024 Grammy Award winner songs”

2. **Intent Parsing (LLM)**  
   - Extracts year, category, and constraints  
   - Identifies entities such as artists, awards, or genres  

3. **Query Generation**  
   - LLM constructs refined search queries  
   - Example:  
     - “2024 Grammy Song of the Year winner official video”

4. **YouTube API Calls**  
   - Fetches video metadata (IDs, titles, thumbnails, URLs)

5. **Refinement (Optional)**  
   - LLM verifies official sources  
   - Filters out live versions, unofficial uploads, or duplicates

6. **Playlist Assembly**  
   - Aggregates selected videos into a structured playlist

7. **API Response**  
   - FastAPI returns curated playlist as JSON

---

## Agent Architecture

### LLM-Powered Reasoning
- Multi-round reasoning to handle ambiguous or complex user requests
- Iterative refinement for higher accuracy
- Context-aware query generation

### Tool-Oriented Design
- YouTube Data API for video retrieval
- Optional web search for verification
- Modular design to add future tools (metadata, transcripts, filters)

---

## Enhancing with Groq compound-beta

This project leverages **Groq’s compound-beta agent** for orchestration:

- **Tool-Oriented Architecture**  
  Enables coordinated use of LLM reasoning, search, and API calls in a single pipeline.

- **Multi-Round Reasoning**  
  Ideal for:
  - Parsing ambiguous user intent  
  - Refining search queries  
  - Verifying official artists or channels  

- **High Performance**  
  - ~350 tokens/sec throughput  
  - Low-latency tool execution  
  - compound-beta-mini for lightweight tasks  

The agent autonomously decides when to reason, search, or refine before returning results.

---

## Why This Approach Works

| Feature | Benefit |
|------|--------|
| Natural language input | Users interact conversationally |
| Dynamic query generation | Context-aware, precise YouTube searches |
| Tool orchestration | Efficient API and verification workflows |
| Iterative refinement | Higher accuracy and quality control |
| Extensible design | Easy to add new tools and filters |

---

## Tech Stack
- **Groq compound-beta** – Agent orchestration & reasoning
- **YouTube Data API** – Video search and metadata retrieval
- **FastAPI** – Backend API (`/create_playlist`)
- **Python**
- **Optional:** Caching layer for repeated queries or metadata

---

## API Design

### Create Playlist
POST /create_playlist

**Input:**
```json
{
  "prompt": "Create a playlist of 2024 Grammy winners"
}
```
Output:
```json
{
  "playlist_title": "2024 Grammy Award Winners",
  "videos": [
    {
      "title": "Song Name",
      "video_id": "abc123",
      "url": "https://youtube.com/watch?v=abc123",
      "thumbnail": "https://img.youtube.com/..."
    }
  ]
}
```
Author
Gautam Kalra
