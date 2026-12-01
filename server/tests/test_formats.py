"""Every configured format is registered in each user-facing surface."""

from pathlib import Path
from typing import get_args

import yaml

from app.streamlit_app import _FORMAT_KEYS
from server.models import Format
from server.results import _LABELS

ROOT = Path(__file__).resolve().parents[2]


def test_configured_formats_are_registered():
    formats = yaml.safe_load((ROOT / "config/draft_config.yaml").read_text())["formats"]
    client = (ROOT / "client/src/constants.js").read_text()
    for fmt in formats:
        assert fmt in get_args(Format)
        assert fmt in _LABELS
        assert fmt in _FORMAT_KEYS.values()
        assert f'key: "{fmt}"' in client
