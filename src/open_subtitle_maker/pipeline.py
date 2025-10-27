from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Union

from .config import EngineSettings, load_settings_from_env
from .engines import TranscriptionEngine, create_engine
from .media import AudioSource
from .subtitle import SubtitleDocument, TranscriptionResult

PathLike = Union[str, Path]


@dataclass
class PipelineOutput:
    subtitle_path: Path
    transcription: TranscriptionResult


def load_engine_from_settings(settings: Optional[EngineSettings] = None) -> TranscriptionEngine:
    settings = settings or load_settings_from_env()
    return create_engine(
        settings.engine_name,
        model_name=settings.model_name,
        device=settings.device,
        compute_type=settings.compute_type,
        batch_size=settings.batch_size,
    )


def _ensure_output_path(input_path: Path, output_path: Optional[PathLike]) -> Path:
    if output_path:
        candidate = Path(output_path)
        if candidate.is_dir():
            return candidate / f"{input_path.stem}.srt"
        return candidate
    return input_path.with_suffix(".srt")


def transcribe_to_subtitle(
    input_path: PathLike,
    output_path: Optional[PathLike] = None,
    *,
    engine: Optional[TranscriptionEngine] = None,
    settings: Optional[EngineSettings] = None,
    engine_name: Optional[str] = None,
    model_name: Optional[str] = None,
    language: Optional[str] = None,
    task: str = "transcribe",
    overwrite: bool = False,
) -> PipelineOutput:
    """
    High-level helper that orchestrates audio extraction, transcription and subtitle generation.
    """

    input_path = Path(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file does not exist: {input_path}")

    engine_instance = engine
    if engine_instance is None:
        settings = settings or load_settings_from_env()
        if engine_name or model_name:
            settings = settings.override(
                engine_name=engine_name,
                model_name=model_name,
            )
        engine_instance = load_engine_from_settings(settings)

    assert engine_instance is not None  # for type-checkers

    resolved_output = _ensure_output_path(input_path, output_path)
    if resolved_output.exists() and not overwrite:
        raise FileExistsError(f"Output file already exists: {resolved_output}")

    with AudioSource(input_path) as audio_file:
        result = engine_instance.transcribe(audio_file, language=language, task=task)

    if not isinstance(result, TranscriptionResult):
        raise TypeError("Engine returned an unexpected result object.")

    document: SubtitleDocument = result.to_document()
    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    document.write(resolved_output)

    return PipelineOutput(subtitle_path=resolved_output, transcription=result)
