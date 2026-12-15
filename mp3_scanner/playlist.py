from .i18n import _


def create_m3u(tracks, filename="my_playlist.m3u"):
    """Create an M3U playlist from the track list."""
    with open(filename, "w", encoding="utf-8") as file:
        for track in tracks:
            file.write(track["Path"] + "\n")
    print(_("playlist_created", filename=filename))