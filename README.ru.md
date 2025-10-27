# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [français](README.fr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português](README.pt.md) | **Русский**

## Обзор
`open-subtitle-maker` — это открытая библиотека и инструмент командной строки на Python, который извлекает речь из аудио- или видеозаписей и создает стандартные файлы субтитров SRT. Поддерживаются три открытых ASR-движка — OpenAI Whisper, faster-whisper и WhisperX — между которыми можно переключаться с помощью переменных окружения. Рекомендуется использовать Python версии 3.8 и выше.

## Возможности
- 🧠 Сменные движки распознавания: `whisper`, `faster-whisper`, `whisperx`
- 🎥 Автоматически обрабатывает аудио- и видеовход и при необходимости вызывает `ffmpeg` для извлечения звуковой дорожки
- 📝 По умолчанию создает субтитры в формате SRT и допускает расширение под другие форматы
- ⚙️ Позволяет настраивать движок, модель, устройство, размер батча и другие параметры через переменные окружения
- 🧪 Поставляется с базовыми модульными тестами и легко расширяется

## Быстрый старт
1. **Установка зависимостей**

   ```bash
   pip install .  # или pip install open-subtitle-maker
   ```

   Дополнительные пакеты для конкретных движков:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > Убедитесь, что установлен `ffmpeg`, чтобы извлекать аудиодорожку из медиафайлов.

2. **Использование CLI**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Использование в Python**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("Субтитры сохранены:", subtitle_path)
   ```

## Переменные окружения
| Переменная | Описание | Значение по умолчанию |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | Используемый движок (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | Имя модели (например, `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | Целевое устройство (например, `cpu`, `cuda`) | Автоопределение |
| `AUTOSUB_COMPUTE_TYPE` | Тип вычислений для `faster-whisper`/`whisperx` | `default` |
| `AUTOSUB_BATCH_SIZE` | Размер батча (целое число) | 8 |

## Разработка и тестирование
```bash
pip install .[dev]
pytest
```

## Лицензия
Проект распространяется по [лицензии MIT](LICENSE). Будем рады вашим вкладом.
