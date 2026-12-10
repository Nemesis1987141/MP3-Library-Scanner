# MP3 Library Scanner

A multi-module Python application for managing a local music library. It scans folders for MP3 files, extracts metadata (tags), saves the library to JSON, and generates playlists.

## Features
- **Scanner:** Recursively searches folders for `.mp3` files.
- **Metadata:** Extracts Artist and Title using `mutagen`.
- **Storage:** Saves the scanned library to `tracks.json` for future use.
- **Playlist Generator:** Creates `.m3u` playlists that can be opened in any music player (VLC, AIMP, etc.).

## Modules
- `main.py`: Entry point, handles user input and coordinates the modules.
- `scanner.py`: Finds MP3 files and reads their tags.
- `storage.py`: Handles saving and loading JSON data.
- `playlist.py`: Generates M3U playlist files.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Nemesis1987141/MP3-Library-Scanner.git