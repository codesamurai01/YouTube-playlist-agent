import requests
from requests.sessions import Session
from concurrent.futures import ThreadPoolExecutor

BASE_URL = "http://127.0.0.1:8000/create_playlist"

prompts = [
    "Create a playlist of Grammy winners 2024",
    "Top 10 workout songs",
    "Peaceful piano tracks",
    "Latest K-pop hits",
    "Romantic Bollywood songs"
]

def run_test(session: Session, prompt: str):
    try:
        response = session.post(BASE_URL, json={"prompt": prompt})
        print(f"\n--- Response for: {prompt} ---")
        print("Status Code:", response.status_code)
        print("Total Tokens Used:", response.json().get("total_tokens"))
        print("Total Videos:", response.json().get("total_videos"))
    except Exception as e:
        print(f"Error for prompt '{prompt}':", str(e))

def main():
    session = requests.Session()
    with ThreadPoolExecutor(max_workers=5) as executor:
        for prompt in prompts:
            executor.submit(run_test, session, prompt)

if __name__ == "__main__":
    main()
