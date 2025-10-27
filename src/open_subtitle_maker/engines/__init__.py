from __future__ import annotations

from typing import Dict, Optional

from .base import EngineFactory, TranscriptionEngine
from .faster_whisper import FasterWhisperEngine
from .whisper import WhisperEngine
from .whisperx import WhisperXEngine


ENGINE_REGISTRY: Dict[str, EngineFactory] = {
    "whisper": lambda model_name, device=None, compute_type=None, batch_size=None: WhisperEngine(
        model_name=model_name,
        device=device,
    ),
    "faster-whisper": lambda model_name, device=None, compute_type=None, batch_size=None: FasterWhisperEngine(
        model_name=model_name,
        device=device,
        compute_type=compute_type,
    ),
    "faster_whisper": lambda model_name, device=None, compute_type=None, batch_size=None: FasterWhisperEngine(
        model_name=model_name,
        device=device,
        compute_type=compute_type,
    ),
    "whisperx": lambda model_name, device=None, compute_type=None, batch_size=None: WhisperXEngine(
        model_name=model_name,
        device=device,
        compute_type=compute_type,
        batch_size=batch_size,
    ),
}


def get_engine_factory(name: str) -> EngineFactory:
    lowered = name.lower()
    if lowered not in ENGINE_REGISTRY:
        supported = ", ".join(sorted(set(ENGINE_REGISTRY.keys())))
        raise ValueError(f"Unsupported engine '{name}'. Available: {supported}")
    return ENGINE_REGISTRY[lowered]


def create_engine(
    name: str,
    model_name: str,
    device: Optional[str] = None,
    compute_type: Optional[str] = None,
    batch_size: Optional[int] = None,
) -> TranscriptionEngine:
    factory = get_engine_factory(name)
    return factory(
        model_name=model_name,
        device=device,
        compute_type=compute_type,
        batch_size=batch_size,
    )


__all__ = ["TranscriptionEngine", "create_engine", "get_engine_factory"]
