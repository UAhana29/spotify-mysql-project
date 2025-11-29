🎧 Spotify Track Analyzer — Python + MySQL

Fetch, store, and analyze Spotify track data using Python, Spotipy, and MySQL.

🌟 Overview

This project extracts track data from Spotify using the Spotify Web API, processes it with Python, and stores it inside a MySQL database.

It includes:

Spotify API integration (Spotipy)

Track ID extraction

MySQL database insertions

Duplicate-proof system

Secure credentials with .env

Support for processing many tracks

SQL analytics

✨ Features

✔ Extracts Spotify track metadata
✔ Stores track info in MySQL
✔ Prevents duplicate entries
✔ Supports batch URLs
✔ Credentials hidden using .env
✔ Clean and expandable Python code

🛠 Technologies Used

Python

Spotipy (Spotify API)

MySQL

mysql-connector

dotenv

Regex

Git + GitHub

📁 Project Structure
spotify/
│── spotify_mysql.py
│── spotify_mysql_urls.py
│── track_urls.txt
│── requirements.txt
│── .env
│── .gitignore
└── README.md

🔑 Environment Variables (in .env)

Create a file named .env and add:

SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
MYSQL_PASSWORD=your_mysql_password

🔌 Spotify API Setup

Go to https://developer.spotify.com/dashboard

Create an app

Copy the Client ID + Secret

Paste into .env

🗄 MySQL Database Setup
CREATE DATABASE spotify_db;

CREATE TABLE spotify_tracks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    track_name VARCHAR(255),
    artist VARCHAR(255),
    album VARCHAR(255),
    popularity INT,
    duration_minutes FLOAT,
    UNIQUE(track_name, artist)
);

🐍 Run Script (Single Track)
python spotify_mysql.py

🐍 Run Script (Multiple Tracks)
python spotify_mysql_urls.py

🧠 Sample Output
Track 'Love Story (Taylor’s Version)' by Taylor Swift inserted into database.
All tracks have been processed and inserted into the database.

💛 Why This Project Is Great to Showcase

API experience

Python scripting

SQL & database design

Data cleaning

Secure credential handling

GitHub portfolio building

🎀 Author

Ahanamol
Passionate about Python & data.