import streamlit as st
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import random

# ---- Spotify setup ----
CLIENT_ID = "7fcb685ee18240eb984c362109512fdc"
CLIENT_SECRET = "bd30e2b8212a42c4945cad75045bbe58"

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )
)

st.title("🎵 AI Music Mood Detector")

st.write("Type how you're feeling and get music recommendations 🎧")

# ---- User input ----
text = st.text_area("How are you feeling today?")

# ---- Simple mood detection (no AI API needed) ----
def detect_mood(text):
    text = text.lower()

    if any(word in text for word in ["happy", "great", "good", "awesome", "excited"]):
        return "Happy"
    elif any(word in text for word in ["sad", "down", "cry", "depressed"]):
        return "Sad"
    elif any(word in text for word in ["stress", "tired", "anxious", "overwhelm"]):
        return "Focused"
    elif any(word in text for word in ["angry", "mad", "frustrated"]):
        return "Energetic"
    else:
        return "Relaxed"

search_terms = {
    "Happy": "happy pop",
    "Relaxed": "chill music",
    "Energetic": "workout music",
    "Sad": "sad piano",
    "Focused": "lofi study"
}

if st.button("Get Music 🎧"):

    mood = detect_mood(text)

    st.success(f"Detected Mood: {mood}")

    results = sp.search(
        q=search_terms[mood],
        type="track",
        limit= 10
    )

    tracks = results["tracks"]["items"]
    track = random.choice(tracks)

    name = track["name"]
    artist = track["artists"][0]["name"]
    url = track["external_urls"]["spotify"]
    image = track["album"]["images"][0]["url"]

    st.subheader(f"🎶 {name}")
    st.write(f"Artist: {artist}")

    st.image(image, width=300)

    st.link_button("Open in Spotify 🎧", url)
    