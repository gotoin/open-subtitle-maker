from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Callable, Optional


class TranscriptionEngine(ABC):
    """
    Minimal interface every engine adapter must follow.
    """

    def __init__(self, model_name: str, device: Optional[str] = None):
        self.model_name = model_name
        self.device = device

    @abstractmethod
    def transcribe(
        self,
        audio_path: Path,
        language: Optional[str] = None,
        task: str = "transcribe",
    ) -> "TranscriptionResult":
        """
        Execute transcription on the provided audio file and return a normalised
        :class:`TranscriptionResult`.
        """


EngineFactory = Callable[
    [str, Optional[str], Optional[str], Optional[int]],
    "TranscriptionEngine",
]
