from fastapi import FastAPI
from pydantic import BaseModel
from utils import search_youtube
import os
import openai
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("GROQ_API_KEY")
openai.api_base = "https://api.groq.com/openai/v1"

app = FastAPI()

class PromptInput(BaseModel):
    prompt: str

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

    response = openai.ChatCompletion.create(
        model="mixtral-8x7b-32768",
        messages=messages,
        temperature=0.5
    )

    try:
        queries = eval(response.choices[0].message.content)
        return queries if isinstance(queries, list) else [user_prompt]
    except:
        return [user_prompt]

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

    response = openai.ChatCompletion.create(
        model="mixtral-8x7b-32768",
        messages=messages,
        temperature=0.2
    )

    reply = response.choices[0].message.content.lower()
    return "yes" in reply

@app.post("/create_playlist")
def create_playlist(prompt: PromptInput):
    search_queries = generate_search_queries(prompt.prompt)

    playlist = []
    video_ids = []

    for query in search_queries:
        videos = search_youtube(query, max_results=2)
        for video in videos:
            if is_official_video(
                title=video["title"],
                channel=video["channel"],
                description=video["description"],
                artist_name=query
            ):
                playlist.append({
                    "title": video["title"],
                    "videoId": video["videoId"],
                    "url": video["url"],
                    "thumbnail": video["thumbnail"]
                })
                video_ids.append(video["videoId"])

    # Generate YouTube playlist link
    playlist_url = "https://www.youtube.com/watch_videos?video_ids=" + ",".join(video_ids)

    return {
        "playlist_link": playlist_url,
        "total_videos": len(playlist),
        "videos": playlist
    }
