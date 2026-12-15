import json

from .i18n import _


def save_to_json(tracks, filename="tracks.json"):
    """Save the track list to a JSON file."""
    with open(filename, "w", encoding="utf-8") as json_file:
        json.dump(tracks, json_file, ensure_ascii=False, indent=4)
    print(_("json_saved", filename=filename))


def load_from_json(filename="tracks.json"):
    """Load the track list from a JSON file, or return an empty list."""
    try:
        with open(filename, "r", encoding="utf-8") as json_file:
            return json.load(json_file)
    except FileNotFoundError:
        print(_("file_not_found"))
        return []