import re
from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import mysql.connector
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
db_password = os.getenv("MYSQL_PASSWORD")

# Spotify auth
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
))

# MySQL config
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': db_password,   # FIXED
    'database': 'spotify_db'
}

connection = mysql.connector.connect(**db_config)
cursor = connection.cursor()

# Load track URLs
file_path = 'track_urls.txt'
with open(file_path, 'r') as file:
    track_urls = file.readlines()

for track_url in track_urls:
    track_url = track_url.strip()

    try:
        # Extract track ID
        track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

        # Fetch track data
        track = sp.track(track_id)

        track_data = {
            'Track Name': track['name'],
            'Artist': track['artists'][0]['name'],
            'Album': track['album']['name'],
            'Popularity': track['popularity'],
            'Duration(minutes)': track['duration_ms'] / 60000
        }

        # Insert into DB
        insert_query = """
        INSERT IGNORE INTO spotify_tracks 
        (track_name, artist, album, popularity, duration_minutes)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(insert_query, (
            track_data['Track Name'],
            track_data['Artist'],
            track_data['Album'],
            track_data['Popularity'],
            track_data['Duration(minutes)']
        ))
        
        connection.commit()

        print(f"Track '{track_data['Track Name']}' by {track_data['Artist']} inserted into database.")

    except Exception as e:
        print(f"Error processing track URL {track_url}: {e}")

cursor.close()
connection.close()

print("All tracks have been processed and inserted into the database.")
