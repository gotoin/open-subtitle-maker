import os

import pytest

from open_subtitle_maker.config import EngineSettings


def test_settings_from_env(monkeypatch):
    monkeypatch.setenv("AUTOSUB_ENGINE", "faster-whisper")
    monkeypatch.setenv("AUTOSUB_MODEL", "large-v2")
    monkeypatch.setenv("AUTOSUB_DEVICE", "cuda")
    monkeypatch.setenv("AUTOSUB_COMPUTE_TYPE", "float16")
    monkeypatch.setenv("AUTOSUB_BATCH_SIZE", "4")

    settings = EngineSettings.from_env()
    assert settings.engine_name == "faster-whisper"
    assert settings.model_name == "large-v2"
    assert settings.device == "cuda"
    assert settings.compute_type == "float16"
    assert settings.batch_size == 4


def test_settings_from_env_invalid_batch(monkeypatch):
    monkeypatch.setenv("AUTOSUB_BATCH_SIZE", "invalid")
    with pytest.raises(ValueError):
        EngineSettings.from_env()
