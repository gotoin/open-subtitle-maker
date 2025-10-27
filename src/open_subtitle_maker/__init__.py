"""
open_subtitle_maker
~~~~~~~~~~~~~~~~~~~

Public API for the open-subtitle-maker package.
"""

from .config import EngineSettings, load_settings_from_env
from .pipeline import load_engine_from_settings, transcribe_to_subtitle
from .subtitle import SubtitleDocument, SubtitleSegment, TranscriptionResult

__all__ = [
    "EngineSettings",
    "load_settings_from_env",
    "load_engine_from_settings",
    "transcribe_to_subtitle",
    "SubtitleDocument",
    "SubtitleSegment",
    "TranscriptionResult",
]
