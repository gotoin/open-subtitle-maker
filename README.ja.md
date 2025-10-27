# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [français](README.fr.md) | **日本語** | [한국어](README.ko.md) | [Português](README.pt.md) | [Русский](README.ru.md)

## 概要
`open-subtitle-maker` は、音声や映像ファイルから音声を抽出して標準的な SRT 字幕ファイルを生成するオープンソースの Python ライブラリ兼 CLI ツールです。OpenAI Whisper、faster-whisper、WhisperX の 3 つのオープンソース音声認識エンジンをサポートし、環境変数によって切り替えられます。Python 3.8 以降の利用を推奨します。

## 主な機能
- 🧠 交換可能な認識バックエンド：`whisper`、`faster-whisper`、`whisperx`
- 🎥 音声・動画入力を自動処理し、必要に応じて `ffmpeg` で音声トラックを抽出
- 📝 既定で標準 SRT 字幕を出力し、他形式への拡張ポイントを用意
- ⚙️ 環境変数でエンジン、モデル、デバイス、バッチサイズなどを柔軟に設定
- 🧪 基本的な単体テストを同梱し、拡張も容易

## クイックスタート
1. **依存関係をインストール**

   ```bash
   pip install .  # または pip install open-subtitle-maker
   ```

   バックエンド別のオプション:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > メディアから音声を抽出できるよう、`ffmpeg` をインストールしてください。

2. **CLI を利用**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Python から呼び出し**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("字幕を保存しました:", subtitle_path)
   ```

## 環境変数
| 変数名 | 説明 | 既定値 |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | 使用するエンジン（`whisper` / `faster-whisper` / `whisperx`） | `whisper` |
| `AUTOSUB_MODEL` | モデル名（例：`small`、`medium`、`large-v2`） | `small` |
| `AUTOSUB_DEVICE` | 実行デバイス（例：`cpu`、`cuda`） | 自動検出 |
| `AUTOSUB_COMPUTE_TYPE` | `faster-whisper`/`whisperx` の compute type | `default` |
| `AUTOSUB_BATCH_SIZE` | バッチサイズ（整数） | 8 |

## 開発とテスト
```bash
pip install .[dev]
pytest
```

## ライセンス
[MIT License](LICENSE) の下で公開しており、貢献を歓迎します。
