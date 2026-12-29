# MP3 Library Scanner

A multi-module Python application for managing a local music library. It scans folders for MP3 files, extracts metadata (tags), saves the library to JSON, generates playlists, and supports user authentication with roles and two languages (English and Ukrainian).

## Features
- **Scanner:** Recursively searches folders for `.mp3` files.
- **Metadata:** Extracts Artist and Title using `mutagen`.
- **Storage:** Saves the scanned library to `tracks.json` for future use.
- **Playlist Generator:** Creates `.m3u` playlists that can be opened in any music player (VLC, AIMP, etc.).
- **Authentication:** Users sign in with a name and password. Passwords are stored as salted SHA-256 hashes, never as plain text.
- **Roles:** Each user has a role (`admin` or `user`).
- **Localization:** The interface supports English and Ukrainian.

## Modules
- `main.py`: Entry point, sign-in form, language selection, and main menu.
- `login.py`: Verifies user credentials against `data/users.json`.
- `make_user.py`: Creates a new user record with a salted password hash.
- `mp3_scanner/scanner.py`: Finds MP3 files and reads their tags.
- `mp3_scanner/storage.py`: Handles saving and loading JSON data.
- `mp3_scanner/playlist.py`: Generates M3U playlist files.
- `mp3_scanner/i18n.py` and `locales/`: Translations for English and Ukrainian.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Nemesis1987141/MP3-Library-Scanner.git
   cd MP3-Library-Scanner
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Create a user account (edit `make_user.py` to set the desired name and password):
   ```bash
   python make_user.py
   ```
   This writes a record to `data/users.json`.
2. Run the application:
   ```bash
   python main.py
   ```
3. Choose a language, sign in, and use the main menu.

## Notes
- `data/users.json` is ignored by Git because it contains password hashes.
- Passwords are never stored as plain text.