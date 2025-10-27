from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional, Tuple

from ..subtitle import SubtitleSegment, TranscriptionResult
from .base import TranscriptionEngine


class WhisperXEngine(TranscriptionEngine):
    """
    Adapter for whisperx which provides optional alignment functionality.
    """

    def __init__(
        self,
        model_name: str,
        device: Optional[str] = None,
        compute_type: Optional[str] = None,
        batch_size: Optional[int] = None,
        **_: object,
    ):
        super().__init__(model_name=model_name, device=device)

        try:
            import whisperx  # type: ignore
        except ImportError as exc:  # pragma: no cover - import-time error path
            raise RuntimeError(
                "whisperx is not installed. Install via `pip install open-subtitle-maker[whisperx]`."
            ) from exc

        self._whisperx = whisperx
        self._batch_size = batch_size or 8
        self._compute_type = compute_type or "default"
        self._align_models: Dict[str, Tuple[object, object]] = {}

        resolved_device = device or self._auto_device()
        self._device = resolved_device
        self._model = whisperx.load_model(
            model_name,
            device=resolved_device,
            compute_type=self._compute_type,
        )

    def _auto_device(self) -> str:
        try:
            import torch  # type: ignore
        except ImportError:  # pragma: no cover - optional dependency
            return "cpu"
        return "cuda" if torch.cuda.is_available() else "cpu"

    def _get_alignment_components(self, language_code: Optional[str]) -> Optional[Tuple[object, object]]:
        if not language_code:
            return None
        if language_code not in self._align_models:
            align_model, metadata = self._whisperx.load_align_model(
                language_code=language_code,
                device=self._device,
            )
            self._align_models[language_code] = (align_model, metadata)
        return self._align_models[language_code]

    def transcribe(
        self,
        audio_path: Path,
        language: Optional[str] = None,
        task: str = "transcribe",
    ) -> TranscriptionResult:
        kwargs = {"batch_size": self._batch_size}
        if language:
            kwargs["language"] = language
        if task:
            kwargs["task"] = task

        result = self._model.transcribe(str(audio_path), **kwargs)
        language_used: Optional[str] = result.get("language") or language

        segments_data = result.get("segments", [])
        alignment_components = self._get_alignment_components(language_used)
        if alignment_components:
            align_model, metadata = alignment_components
            aligned = self._whisperx.align(
                segments_data,
                align_model,
                metadata,
                str(audio_path),
            )
            segments_data = aligned.get("segments", segments_data)

        segments = [
            SubtitleSegment(
                index=i + 1,
                start=seg["start"],
                end=seg["end"],
                text=seg["text"].strip(),
            )
            for i, seg in enumerate(segments_data)
        ]

        combined_text = " ".join(segment.text for segment in segments).strip()
        return TranscriptionResult(
            segments=segments,
            text=combined_text,
            language=language_used,
            info={
                "engine": "whisperx",
                "model": self.model_name,
                "device": self._device,
                "compute_type": self._compute_type,
            },
        )
