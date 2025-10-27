from __future__ import annotations

from pathlib import Path
from typing import Optional

from ..subtitle import SubtitleSegment, TranscriptionResult
from .base import TranscriptionEngine


class FasterWhisperEngine(TranscriptionEngine):
    """
    Adapter around the CTranslate2 based faster-whisper implementation.
    """

    def __init__(
        self,
        model_name: str,
        device: Optional[str] = None,
        compute_type: Optional[str] = None,
        **_: object,
    ):
        super().__init__(model_name=model_name, device=device)

        try:
            from faster_whisper import WhisperModel  # type: ignore
        except ImportError as exc:  # pragma: no cover - import-time error path
            raise RuntimeError(
                "faster-whisper is not installed. Install via `pip install open-subtitle-maker[faster-whisper]`."
            ) from exc

        compute = compute_type or "default"
        resolved_device = device or "auto"
        self._WhisperModel = WhisperModel
        self._model = WhisperModel(
            model_name,
            device=resolved_device,
            compute_type=compute,
        )
        self._compute_type = compute

    def transcribe(
        self,
        audio_path: Path,
        language: Optional[str] = None,
        task: str = "transcribe",
    ) -> TranscriptionResult:
        segments_iter, info = self._model.transcribe(
            str(audio_path),
            language=language,
            task=task,
        )
        segments_data = list(segments_iter)
        segments = [
            SubtitleSegment(
                index=i + 1,
                start=segment.start,
                end=segment.end,
                text=segment.text.strip(),
            )
            for i, segment in enumerate(segments_data)
        ]
        joined_text = " ".join(segment.text for segment in segments).strip()
        language_detected = getattr(info, "language", None)
        return TranscriptionResult(
            segments=segments,
            text=joined_text,
            language=language_detected or language,
            info={
                "engine": "faster-whisper",
                "model": self.model_name,
                "device": self.device or "auto",
                "compute_type": self._compute_type,
            },
        )
