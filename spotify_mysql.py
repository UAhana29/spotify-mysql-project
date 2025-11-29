import mysql.connector
from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import re
from dotenv import load_dotenv
import os

load_dotenv()

client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
db_password = os.getenv("MYSQL_PASSWORD")

# --- create Spotify client (you were missing this) ---
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
))

# --- use the variable db_password (not the string) ---
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': db_password,
    'database': 'spotify_db'
}

connection = mysql.connector.connect(**db_config)
cursor = connection.cursor()

track_url = 'https://open.spotify.com/track/3CeCwYWvdfXbZLXFhBrbnf'
track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

track = sp.track(track_id)
# optional: remove or comment out the next line once you verified it's working
# print(track)

track_data = {
    'Track Name': track['name'],
    'Artist': track['artists'][0]['name'],
    'Album': track['album']['name'],
    'Popularity': track['popularity'],
    'Duration(minutes)': track['duration_ms'] / 60000
}

# Use INSERT IGNORE if you added a UNIQUE constraint to avoid duplicates
insert_query = """INSERT IGNORE INTO spotify_tracks
(track_name, artist, album, popularity, duration_minutes)
VALUES (%s, %s, %s, %s, %s)"""

cursor.execute(insert_query, (
    track_data['Track Name'],
    track_data['Artist'],
    track_data['Album'],
    track_data['Popularity'],
    track_data['Duration(minutes)']
))
connection.commit()

print(f"Track '{track_data['Track Name']}' by {track_data['Artist']} inserted into database.")

cursor.close()
connection.close()
