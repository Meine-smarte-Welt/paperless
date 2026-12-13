# SHA256 (Inhalt ab Zeile 2, d.h. dieser Datei ohne diese erste Zeile): 02c643a1be4ccf56b8482d1dd40b31ff645ef8d84cf063b756e236134add05a0
"""Konstanten für Paperless Manager."""
from __future__ import annotations

import logging

DOMAIN = "paperless_manager"
VERSION = "1.0.0b2"
GITHUB_REPO = "meine-smarte-welt/paperless_manager"

LOGGER = logging.getLogger(__package__)

CARD_FILE = "paperless-manager-card.js"
STATIC_URL = f"/{DOMAIN}_files"

OPT_SCAN_INTERVAL = "scan_interval"
OPT_MAX_DOCUMENTS = "max_documents"
# Seit 1.0.0b2 gibt es keine Schalter für Experimentelles mehr (Regelwerk 12, Teil 0.5): aktiv, nur gekennzeichnet.
LEGACY_EXPERIMENTAL_KEYS = ("experimental_enabled", "exp_edit")
YOUTUBE_URL = "https://www.youtube.com/@meinesmartewelt?sub_confirmation=1"
LINKTREE_URL = "https://meinesmartewelt.de/linktree"

DEFAULT_SCAN_INTERVAL = 120
MIN_SCAN_INTERVAL = 30
MAX_SCAN_INTERVAL = 3600
DEFAULT_MAX_DOCUMENTS = 200
MIN_MAX_DOCUMENTS = 25
MAX_MAX_DOCUMENTS = 1000

# Experimentelle Funktionen (Regelwerk 12, Teil 0): immer aktiv, nur gekennzeichnet.
# Schlüsselgleich zur Karte (EXPERIMENTAL im JS).
EXPERIMENTAL_FEATURES: tuple[dict[str, str], ...] = (
    {"key": "edit", "since": "1.0.0b1", "icon": "mdi:pencil"},
)

ACTIONS = ("refresh", "check_update", "update_document", "rename_classifier")

# Art -> API-Pfad
CLASSIFIER_PATHS = {
    "correspondent": "correspondents",
    "document_type": "document_types",
    "tag": "tags",
}

MAX_NAME_LEN = 128
MAX_TITLE_LEN = 128
CONTENT_PREVIEW_CHARS = 1500
