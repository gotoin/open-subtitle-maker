from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Optional


DEFAULT_ENV_PREFIX = "AUTOSUB"


@dataclass
class EngineSettings:
    """
    Configuration describing which engine to use and how it should behave.
    Values are intentionally simple to keep the public surface minimal.
    """

    engine_name: str = "whisper"
    model_name: str = "small"
    device: Optional[str] = None
    compute_type: Optional[str] = None
    batch_size: int = 8

    @classmethod
    def from_env(cls, prefix: str = DEFAULT_ENV_PREFIX) -> "EngineSettings":
        """
        Read settings from environment variables using the provided prefix.

        For prefix ``AUTOSUB`` this will look for:
        ``AUTOSUB_ENGINE``, ``AUTOSUB_MODEL``, ``AUTOSUB_DEVICE``,
        ``AUTOSUB_COMPUTE_TYPE`` and ``AUTOSUB_BATCH_SIZE``.
        """
        env = os.environ
        engine = env.get(f"{prefix}_ENGINE") or cls.engine_name
        model = env.get(f"{prefix}_MODEL") or cls.model_name
        device = env.get(f"{prefix}_DEVICE") or None
        compute_type = env.get(f"{prefix}_COMPUTE_TYPE") or None

        batch_value = env.get(f"{prefix}_BATCH_SIZE")
        batch_size = cls.batch_size
        if batch_value:
            try:
                batch_size = int(batch_value)
            except ValueError as exc:
                raise ValueError(
                    f"Invalid {prefix}_BATCH_SIZE value: {batch_value!r}"
                ) from exc

        return cls(
            engine_name=engine.lower(),
            model_name=model,
            device=device,
            compute_type=compute_type,
            batch_size=batch_size,
        )

    def override(
        self,
        engine_name: Optional[str] = None,
        model_name: Optional[str] = None,
        device: Optional[str] = None,
        compute_type: Optional[str] = None,
        batch_size: Optional[int] = None,
    ) -> "EngineSettings":
        """
        Return a new instance with provided values overriding the current ones.
        """
        return EngineSettings(
            engine_name=engine_name or self.engine_name,
            model_name=model_name or self.model_name,
            device=self._normalize_optional(device, self.device),
            compute_type=self._normalize_optional(compute_type, self.compute_type),
            batch_size=batch_size if batch_size is not None else self.batch_size,
        )

    @staticmethod
    def _normalize_optional(value: Optional[str], fallback: Optional[str]) -> Optional[str]:
        return value if value not in (None, "") else fallback


def load_settings_from_env(prefix: str = DEFAULT_ENV_PREFIX) -> EngineSettings:
    """
    Convenience helper mirroring :meth:`EngineSettings.from_env`.
    """
    return EngineSettings.from_env(prefix=prefix)
