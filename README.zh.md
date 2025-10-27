# open-subtitle-maker

[English](README.en.md) | **中文** | [Deutsch](README.de.md) | [Español](README.es.md) | [français](README.fr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português](README.pt.md) | [Русский](README.ru.md)

## 简介
`open-subtitle-maker` 是一个开源的 Python 库与命令行工具，用于从音频或视频中提取语音并生成标准 SRT 字幕文件。可选三种开源语音识别引擎（OpenAI Whisper、faster-whisper、WhisperX），并可通过环境变量灵活切换。推荐使用 Python 3.8 及以上版本。

## 功能特性
- 🧠 可插拔的识别后端：`whisper`、`faster-whisper`、`whisperx`
- 🎥 自动处理音视频输入，需要时调用 `ffmpeg` 提取音轨
- 📝 默认输出标准 SRT 字幕，并预留其它格式扩展
- ⚙️ 通过环境变量配置引擎、模型、设备、批大小等参数
- 🧪 自带基础单元测试，方便扩展

## 快速开始
1. **安装依赖**

   ```bash
   pip install .  # 或 pip install open-subtitle-maker
   ```

   按需安装可选后端：

   ```bash
   pip install .[whisper]     # 使用 OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > 请确保系统已安装 `ffmpeg`，用于处理音视频文件。

2. **命令行使用**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **库调用**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("字幕已生成:", subtitle_path)
   ```

## 环境变量
| 变量名 | 描述 | 默认值 |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | 使用的引擎（`whisper` / `faster-whisper` / `whisperx`） | `whisper` |
| `AUTOSUB_MODEL` | 模型名称（如 `small`、`medium`、`large-v2`） | `small` |
| `AUTOSUB_DEVICE` | 运行设备（如 `cpu`、`cuda`） | 自动检测 |
| `AUTOSUB_COMPUTE_TYPE` | `faster-whisper`/`whisperx` 的 compute type | `default` |
| `AUTOSUB_BATCH_SIZE` | 批大小（整数） | 8 |

## 开发与测试
```bash
pip install .[dev]
pytest
```

## 许可证
项目基于 [MIT License](LICENSE) 发布，欢迎贡献与改进。
