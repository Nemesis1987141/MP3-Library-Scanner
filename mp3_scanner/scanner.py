import os
from mutagen.easyid3 import EasyID3

from .i18n import _


def scan_folder(folder):
    """Recursively scan folder for MP3 files and read their ID3 tags."""
    tracks = []
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(".mp3"):
                full_path = os.path.join(root, file)
                try:
                    audio = EasyID3(full_path)
                    title = audio.get("title", [_("unknown_title")])[0]
                    artist = audio.get("artist", [_("unknown_artist")])[0]

                    track_info = {
                        "Title": title,
                        "Artist": artist,
                        "Path": full_path,
                    }
                    tracks.append(track_info)
                except Exception as e:
                    print(_("cannot_read_file", file=file, error=e))

    return tracks