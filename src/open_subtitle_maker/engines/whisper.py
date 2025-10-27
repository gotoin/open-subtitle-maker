from __future__ import annotations

from pathlib import Path
from typing import Optional

from ..subtitle import SubtitleSegment, TranscriptionResult
from .base import TranscriptionEngine


class WhisperEngine(TranscriptionEngine):
    """
    Adapter around the official OpenAI Whisper implementation.
    """

    def __init__(self, model_name: str, device: Optional[str] = None, **_: object):
        super().__init__(model_name=model_name, device=device)

        try:
            import whisper  # type: ignore
        except ImportError as exc:  # pragma: no cover - import-time error path
            raise RuntimeError(
                "openai-whisper is not installed. Install via `pip install open-subtitle-maker[whisper]`."
            ) from exc

        self._whisper = whisper
        resolved_device = device or self._auto_device()
        self._model = whisper.load_model(model_name, device=resolved_device)

    def _auto_device(self) -> str:
        try:
            import torch
        except ImportError:  # pragma: no cover - optional dependency
            return "cpu"
        return "cuda" if torch.cuda.is_available() else "cpu"

    def transcribe(
        self,
        audio_path: Path,
        language: Optional[str] = None,
        task: str = "transcribe",
    ) -> TranscriptionResult:
        kwargs = {"task": task}
        if language:
            kwargs["language"] = language

        result = self._model.transcribe(str(audio_path), **kwargs)
        segments = [
            SubtitleSegment(
                index=i + 1,
                start=segment["start"],
                end=segment["end"],
                text=segment["text"].strip(),
            )
            for i, segment in enumerate(result.get("segments", []))
        ]
        language_detected = result.get("language")
        return TranscriptionResult(
            segments=segments,
            text=result.get("text", "").strip(),
            language=language_detected or language,
            info={"engine": "whisper", "model": self.model_name},
        )
