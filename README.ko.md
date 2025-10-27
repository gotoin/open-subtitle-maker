# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [français](README.fr.md) | [日本語](README.ja.md) | **한국어** | [Português](README.pt.md) | [Русский](README.ru.md)

## 개요
`open-subtitle-maker`는 오디오나 비디오에서 음성을 추출하여 표준 SRT 자막 파일을 생성하는 오픈 소스 Python 라이브러리이자 CLI 도구입니다. OpenAI Whisper, faster-whisper, WhisperX 등 세 가지 오픈 소스 ASR 엔진을 지원하며 환경 변수를 통해 쉽게 전환할 수 있습니다. Python 3.8 이상 사용을 권장합니다.

## 주요 기능
- 🧠 교체 가능한 인식 백엔드: `whisper`, `faster-whisper`, `whisperx`
- 🎥 오디오/비디오 입력을 자동 처리하고 필요 시 `ffmpeg`로 오디오 트랙 추출
- 📝 기본적으로 표준 SRT 자막을 출력하며 다른 형식 확장을 위한 훅 제공
- ⚙️ 환경 변수로 엔진, 모델, 디바이스, 배치 크기 등을 구성
- 🧪 기본 단위 테스트를 포함하고 있어 확장이 용이

## 빠른 시작
1. **의존성 설치**

   ```bash
   pip install .  # 또는 pip install open-subtitle-maker
   ```

   백엔드별 선택 설치:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > 미디어에서 오디오를 추출하려면 `ffmpeg`가 설치되어 있어야 합니다.

2. **CLI 사용**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Python에서 호출**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("자막이 저장되었습니다:", subtitle_path)
   ```

## 환경 변수
| 변수 | 설명 | 기본값 |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | 사용 엔진 (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | 모델 이름 (예: `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | 대상 디바이스 (예: `cpu`, `cuda`) | 자동 감지 |
| `AUTOSUB_COMPUTE_TYPE` | `faster-whisper`/`whisperx`용 compute type | `default` |
| `AUTOSUB_BATCH_SIZE` | 배치 크기 (정수) | 8 |

## 개발 및 테스트
```bash
pip install .[dev]
pytest
```

## 라이선스
[MIT License](LICENSE)로 배포되며 기여를 환영합니다.
