from fastapi import FastAPI
from pydantic import BaseModel
from utils import search_youtube
import os
from groq import Groq
from dotenv import load_dotenv
import tiktoken
from concurrent.futures import ThreadPoolExecutor, as_completed

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

class PromptInput(BaseModel):
    prompt: str

def estimate_tokens(messages, model="gpt-3.5-turbo"):
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    for m in messages:
        total_tokens += 4  # base per message
        total_tokens += len(encoding.encode(m["content"]))
    return total_tokens

def generate_search_queries(user_prompt):
    messages = [
        {
            "role": "system",
            "content": "You are a playlist assistant. Given a music playlist prompt, generate 5 YouTube search queries to find official music videos. Return ONLY a JSON list of strings."
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    tokens = estimate_tokens(messages)
    print("[LLM] Generating search queries...")
    print("Tokens used (query generation):", tokens)

    response = client.chat.completions.create(
        model="compound-beta",
        messages=messages,
        temperature=0.5,
        max_completion_tokens=1024,
        top_p=1,
        stop=None,
        stream=False,
    )

    try:
        queries = eval(response.choices[0].message.content)
        return queries if isinstance(queries, list) else [user_prompt], tokens
    except:
        return [user_prompt], tokens

def is_official_video(title, channel, description, artist_name):
    messages = [
        {
            "role": "system",
            "content": "You're a music expert. Determine if the YouTube video is an official upload from the original artist based on title, channel name, and description. Reply 'Yes' or 'No'."
        },
        {
            "role": "user",
            "content": f"Title: {title}\nChannel: {channel}\nDescription: {description}\nArtist: {artist_name}\nIs this the official video?"
        }
    ]

    tokens = estimate_tokens(messages)
    print("[LLM] Validating video:", title)
    print("Tokens used (validation):", tokens)

    response = client.chat.completions.create(
        model="compound-beta",
        messages=messages,
        temperature=0.2,
        max_completion_tokens=50,
        top_p=1,
        stream=False,
    )

    reply = response.choices[0].message.content.lower()
    return "yes" in reply, tokens

@app.post("/create_playlist")
def create_playlist(prompt: PromptInput):
    search_queries, query_tokens = generate_search_queries(prompt.prompt)

    playlist = []
    video_ids = []
    total_validation_tokens = 0

    def validate_video(video, query):
        is_official, val_tokens = is_official_video(
            title=video["title"],
            channel=video["channel"],
            description=video["description"],
            artist_name=query
        )
        return is_official, val_tokens, video

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = []
        for query in search_queries:
            videos = search_youtube(query, max_results=5)
            for video in videos:
                futures.append(executor.submit(validate_video, video, query))

        for future in as_completed(futures):
            is_official, val_tokens, video = future.result()
            total_validation_tokens += val_tokens

            if is_official:
                playlist.append({
                    "title": video["title"],
                    "videoId": video["videoId"],
                    "url": video["url"],
                    "thumbnail": video["thumbnail"]
                })
                video_ids.append(video["videoId"])

    total_tokens = query_tokens + total_validation_tokens
    print("[SESSION COMPLETE] Total tokens used this session:", total_tokens)

    playlist_url = "https://www.youtube.com/watch_videos?video_ids=" + ",".join(video_ids)

    return {
        "playlist_link": playlist_url,
        "total_videos": len(playlist),
        "query_tokens": query_tokens,
        "validation_tokens": total_validation_tokens,
        "total_tokens": total_tokens,
        "videos": playlist
    }
