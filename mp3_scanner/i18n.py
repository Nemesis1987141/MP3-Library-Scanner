import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCALES_DIR = os.path.join(BASE_DIR, "locales")
SETTINGS_FILE = os.path.join(BASE_DIR, "settings.json")

_lang = "en"
_texts = {}


def init(default="en"):
    """Load the language from settings.json or default."""
    global _lang
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, encoding="utf-8") as f:
            _lang = json.load(f).get("language", default)
    else:
        _lang = default
    _load(_lang)


def _load(lang):
    """Read locales/<lang>.json into the global _texts."""
    global _texts
    path = os.path.join(LOCALES_DIR, f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        _texts = json.load(f)


def set_lang(lang):
    """Change the language and save the selection to settings.json."""
    global _lang
    _lang = lang
    _load(lang)
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump({"language": lang}, f)


def _(key, **kwargs):
    """Get a translated string."""
    text = _texts.get(key, key)
    return text.format(**kwargs) if kwargs else text