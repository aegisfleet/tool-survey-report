---
title: "OpenAI Whisper 調査レポート"
tool_name: "OpenAI Whisper"
tool_reading: "オープンエーアイ ウィスパー / ウィスパー"
category: "機械学習フレームワーク"
developer: "OpenAI"
official_site: "https://github.com/openai/whisper"
date: "2026-11-29"
last_updated: "2026-11-29"
tags:
  - "AI"
  - "オープンソース"
  - "Python"
  - "ローカルAI"
  - "開発者ツール"
description: "大規模な弱教師あり学習データで訓練された、多言語音声認識・音声翻訳・言語識別を単一モデルでこなすOpenAI製の汎用オープンソース音声認識モデル。"

quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料"
  target_users:
    - "開発者"
    - "研究者"
    - "データサイエンティスト"
  latest_highlight: "2026年7月〜8月にJSONL出力形式対応やSDPAビームサーチ修正、英語数値ノーマライザー改善をmainブランチへ反映"
  update_frequency: "中"

evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 8
      reason: "99言語対応の高精度な音声認識・英語翻訳性能とlarge-v3-turboによる高速推論"
    - point: 5
      reason: "MITライセンスの完全オープンソースでローカル実行が可能（無料・高プライバシー）"
    - point: 4
      reason: "faster-whisperやwhisper.cpp等の派生実装を含む極めて巨大なエコシステム"
    - point: 3
      reason: "G2で4.4/5.0の高評価と幅広い産業での導入実績"
  minus_points:
    - point: -4
      reason: "無音区間でのハルシネーション発生およびネイティブの話者分離機能の欠如"
    - point: -3
      reason: "公式PyTorch実装のVRAM消費量・処理速度面の制約およびリアルタイムストリーミング非対応"
  summary: "高精度・多言語対応の汎用音声認識モデルとして業界標準の地位を確立しているが、本番運用ではハルシネーション対策や高速化派生実装の併用が推奨される。"

links:
  github: "https://github.com/openai/whisper"
  deepwiki: "https://deepwiki.com/openai/whisper"
  documentation: "https://github.com/openai/whisper/blob/main/README.md"

relationships:
  related_tools:
    - "PyTorch"
    - "VibeVoice"
    - "Notely Voice"
    - "Aqua Voice"
---

# **OpenAI Whisper 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenAI Whisper
* **ツールの読み方**: オープンエーアイ ウィスパー / ウィスパー
* **開発元**: OpenAI
* **公式サイト**: [https://github.com/openai/whisper](https://github.com/openai/whisper)
* **関連リンク**:
  * GitHub: [https://github.com/openai/whisper](https://github.com/openai/whisper)
  * DeepWiki: [https://deepwiki.com/openai/whisper](https://deepwiki.com/openai/whisper)
  * ドキュメント: [https://github.com/openai/whisper/blob/main/README.md](https://github.com/openai/whisper/blob/main/README.md)
  * 論文 (arXiv): [https://arxiv.org/abs/2212.04356](https://arxiv.org/abs/2212.04356)
  * レビューサイト: [G2](https://www.g2.com/products/openai-whisper/reviews)
* **カテゴリ**: 機械学習フレームワーク
* **概要**: OpenAI Whisperは、68万時間規模の多言語・マルチタスクな弱教師あり学習データを用いて訓練された汎用音声認識（ASR）モデルおよびPythonパッケージ/CLIツールです。単一のTransformerエンコーダ・デコーダモデルで、多言語の文字起こし、英語への音声翻訳、言語識別、音声区間検出を統合的に処理でき、MITライセンスのもとでローカル環境での無償実行が可能です。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の音声認識モデルが抱えていた「特定ドメインやアクセント・環境ノイズに対する脆弱性」や「音声検出・言語識別・認識・翻訳といったパイプラインの複雑化」、さらには「高価な商用APIへの依存と音声データの外部送信によるプライバシー懸念」を解決します。
* **想定利用者**: AI・機械学習エンジニア、バックエンド開発者、研究者、メディア制作・ローカライズ担当者、コールセンター・医療・法務領域のシステム開発チーム。
* **利用シーン**:
  * 会議録音・インタビュー・ポッドキャストの自動文字起こしおよび字幕ファイル（SRT / VTT / JSONL等）の生成
  * 外国語動画・音声コンテンツの文字起こしおよび英語への直接翻訳
  * 機密性の高い医療記録・法務録音・社内会議データの完全オンプレミス環境でのテキスト化

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["音声ファイル・コマンドを指定"]
    F["文字起こし・翻訳結果を確認"]
  end
  subgraph Whisper["OpenAI Whisper (CLI / Python)"]
    B["モデル重みをロード・タスク設定"]
    D["対数メルスペクトログラム生成・推論"]
    E["テキスト・字幕ファイル出力"]
  end
  subgraph LocalEnv["ローカル実行環境 (FFmpeg / GPU)"]
    C["FFmpegで音声を16kHzモノラルへ変換"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがCLIコマンドまたはPython APIで音声ファイルとモデルサイズ（例: `turbo` や `medium`）を指定すると、Whisperはローカル環境のFFmpegを呼び出して音声を16kHzモノラル波形へデコードします。その後、GPUまたはCPU上で対数メルスペクトログラム変換とTransformer推論を実行し、整形されたテキストや各種字幕フォーマットをローカルに出力してユーザーへ返します。

## **3. 主要機能**

* **多言語音声認識 (Multilingual ASR)**: 英語・日本語を含む99言語の音声を高精度にテキスト化でき、アクセントや背景ノイズ、専門用語に対しても高い頑健性を発揮します。
* **音声翻訳 (Speech Translation)**: 非英語の音声を認識し、中間のテキスト翻訳パイプラインを介さず直接英語テキストへと翻訳・出力します（`--task translate` オプション）。
* **自動言語識別 (Language Identification)**: 入力音声の先頭30秒の音響特徴から話されている言語を自動判定し、各言語の確率分布を出力できます（`detect_language()`）。
* **マルチモデルサイズと `large-v3-turbo`**: 超軽量の `tiny`（39Mパラメータ）から最高精度の `large-v3`（1,550Mパラメータ）、デコーダ層を32層から4層へ圧縮して約8倍の推論速度を実現した `turbo`（`large-v3-turbo`, 809Mパラメータ）まで用途別に選択可能です。
* **多彩な出力フォーマット**: プレーンテキスト（TXT）のほか、字幕用のSRT・VTT、詳細メタデータ付きのJSON、タイムスタンプ付きTSV、さらにセグメント単位のJSONL形式での出力に対応しています。
* **ワードレベル・タイムスタンプとDTWアライメント**: Cross-Attentionの重みとDynamic Time Warping（DTW）を組み合わせることで、単語単位のタイムスタンプ抽出や指定語数での字幕分割を実現します。
* **プロンプト・文脈引き継ぎ機能**: `initial_prompt` やスライディングウィンドウ間のテキスト引き継ぎオプションにより、固有名詞の表記ゆれ抑制や文脈の一貫性向上が可能です。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのスタンドアロン型PythonライブラリおよびCLIツール（PyTorchベースのEncoder-Decoder Transformerアーキテクチャ）。クラウド通信を行わず、Hugging Face / OpenAI CDNから初回のみモデル重み（`.pt` ファイル）をダウンロードしてキャッシュし、以降は完全にローカルのCPUまたはGPU上で推論を実行します。
* **主要コンポーネントとデータフロー**:
  1. **前処理 (`whisper/audio.py`)**: FFmpegを用いて多様な音声・動画フォーマットをサンプリングレート16,000Hzのモノラル波形へリサンプリングし、30秒単位のチャンクにパディング/トリミングして80チャネル（`large-v3` / `turbo` は128チャネル）の対数メルスペクトログラムへ変換します。
  2. **音響エンコーダ (`whisper/model.py`)**: 2層の1次元畳み込み層（GELU活性化関数）と正弦波位置埋め込みを経て、Transformerエンコーダブロックが音響特徴表現を抽出します。
  3. **テキストデコーダとマルチタスク制御 (`whisper/decoding.py`, `whisper/tokenizer.py`)**: `tiktoken` による高速BPEトークナイザと特殊トークン（`<|startoftranscript|>`, 言語トークン, タスク指定 `<|transcribe|>` / `<|translate|>`, `<|notimestamps|>` 等）を用い、30秒スライディングウィンドウごとに自己回帰デコーディングを実行します。
  4. **後処理・出力 (`whisper/transcribe.py`, `whisper/timing.py`, `whisper/utils.py`)**: 温度スケーリングによるフォールバック、無音区間のハルシネーション抑制、DTWによる単語タイムスタンプ付与を行い、指定形式で保存します。
* **特筆すべき要素技術**: PyTorch 2系のScaled Dot-Product Attention（SDPA）の自動活用、Linux環境向けのTritonカーネル最適化（`triton_ops.py`）、`torch.load(..., weights_only=True)` による安全なモデル重みロード。

```mermaid
flowchart TD
  subgraph InputLayer["入力・音声前処理 (audio.py)"]
    Audio["音声・動画ファイル"] -->|"FFmpegデコード"| Wave["16kHz モノラル波形"]
    Wave -->|"30秒ウィンドウ分割"| Mel["対数メルスペクトログラム (80/128ch)"]
  end

  subgraph ModelLayer["Encoder-Decoder Transformer (model.py)"]
    Mel --> Conv["1D畳み込み層 x2 + 位置埋め込み"]
    Conv --> Enc["Audio Encoder (音響特徴抽出)"]
    Enc -->|"Cross-Attention (SDPA)"| Dec["Text Decoder (自己回帰生成)"]
    Tokens["特殊トークン (言語 / タスク / 時刻)"] --> Dec
  end

  subgraph PostLayer["デコード・後処理 (decoding.py / utils.py)"]
    Dec -->|"tiktoken BPE"| Text["認識テキスト・タイムスタンプ"]
    Text -->|"DTWアライメント / ノーマライズ"| Out["出力 (TXT / SRT / VTT / JSON / JSONL)"]
  end
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.8〜3.13（公式テスト環境は3.8〜3.13、PyTorchおよび `tiktoken` が必要）
  * コマンドラインツール `ffmpeg` がシステムにインストールされていること
  * アカウント登録・クレジットカード登録は一切不要（OSS版ローカル実行の場合）
* **インストール/導入**:

  ```bash
  # システムへのFFmpegインストール例 (Ubuntu / Debian)
  sudo apt update && sudo apt install ffmpeg

  # macOS (Homebrew) の場合
  brew install ffmpeg

  # OpenAI Whisperのインストール (PyPI)
  pip install -U openai-whisper
  ```

  ※ プラットフォーム向けに `tiktoken` のビルド済みwheelが提供されない場合のみ、Rust開発環境（`rust` / `setuptools-rust`）が必要です。
* **初期設定**:
  * 特別な設定ファイルやAPIキーは不要です。初回実行時に指定したモデルの重みファイルがローカルキャッシュ（デフォルト `~/.cache/whisper`）へ自動ダウンロードされます。
* **クイックスタート**:
  * CLIでの実行例（デフォルトで `turbo` モデルを使用）:

    ```bash
    # 日本語音声の文字起こし
    whisper japanese.wav --language Japanese

    # 日本語音声を英語へ翻訳 (turboは翻訳非対応のためmediumまたはlargeを指定)
    whisper japanese.wav --model medium --language Japanese --task translate
    ```

  * Pythonスクリプトからの実行例:

    ```python
    import whisper

    model = whisper.load_model("turbo")
    result = model.transcribe("audio.mp3")
    print(result["text"])
    ```

## **6. 特徴・強み (Pros)**

* **圧倒的な認識精度とノイズ耐性**: 大規模で多様な弱教師ありデータで学習されているため、背景雑音や早口、多様な方言・アクセントを含む実環境音声でも高い認識精度を維持します。
* **完全オープンソースによるコスト削減とプライバシー保護**: MITライセンスでコードと重みが公開されており、GPU/CPU環境があれば利用料無料で無制限に実行でき、機密音声を外部サーバーへ送信せずに完結できます。
* **99言語対応と翻訳・言語識別の統合**: 1つのモデルで多言語認識と英語翻訳の両方を扱えるため、グローバルコンテンツの字幕生成や多言語対応のパイプラインを大幅に簡素化できます。
* **巨大な派生エコシステム**: `faster-whisper`（CTranslate2ベースで4倍高速化・INT8量子化対応）や `whisper.cpp`（C/C++実装・Apple Silicon Metal/Core ML対応）など、本番環境やエッジデバイス向けの強力な最適化ツールが充実しています。

## **7. 弱み・注意点 (Cons)**

* **無音・雑音区間でのハルシネーション**: 学習データの特性上、長い無音区間やBGMのみの区間に入ると「ご視聴ありがとうございました」等の定型句や同じフレーズのループを幻覚生成（ハルシネーション）する傾向があり、VAD（音声区間検出）の前処理が推奨されます。
* **リアルタイムストリーミングへの非対応**: 30秒の固定ウィンドウを前提としたバッチ処理設計であるため、会話AI向けの超低遅延リアルタイム文字起こしを実現するには独自チャンク分割や派生実装による工夫が必要です。
* **公式PyTorch実装の計算負荷とVRAM消費**: `large` モデルは約10GB、`turbo` でも約6GBのVRAMを要し、CPUのみでの実行は低速です。本番サーバーやApple Silicon環境では `faster-whisper` や `whisper.cpp` への置き換えが一般的です。
* **話者分離（Diarization）の非搭載**: 複数人が話す音声から「誰がいつ話したか」を識別する機能は組み込まれておらず、`pyannote.audio` 等の外部ライブラリとの組み合わせが必要です。
* **日本語対応の状況**: 日本語音声の文字起こし精度は非常に高い水準にありますが、同音異義語や専門用語の漢字変換ミス、英語への翻訳タスクにおける `turbo` モデルの非対応（`medium` / `large` の利用が必要）には注意が必要です。

## **8. 料金プラン**

OpenAI Whisper（オープンソース版）はMITライセンスで公開されており、ソフトウェアおよびモデル重みの利用自体は**完全無料**です。参考として、OpenAIが提供するマネージドAPI（クラウド版）と組み合わせた場合の違いを整理します。

| 利用形態 / プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版 (`openai/whisper`)** | **無料** | MITライセンス。自社PC・サーバー・クラウドGPU上で実行（インフラ費用のみ負担）。 |
| **OpenAI Audio API (`whisper-1`)** | $0.006 / 分 | OpenAIホスト型のクラウドAPI（約$0.36/時間）。※2026年8月に非推奨化が発表され、2027年2月26日終了予定。 |
| **OpenAI Audio API (`gpt-4o-transcribe`等)** | 約$0.006 / 分相当 | トークン課金ベースのクラウド文字起こしモデル（一部旧バリアントも2027年2月26日移行予定）。 |

* **課金体系**: OSS版は完全無料（ハードウェア・電力・クラウドGPUインスタンス費用のみ）。API版は音声時間（分）または入出力トークン数に応じた従量課金。
* **無料トライアル**: OSS版は制限なく無期限で無料利用可能。

## **9. 導入実績・事例**

* **導入企業**: Snap Inc.（メディア・メッセージング機能での音声処理基盤）、Quizlet（語学学習アプリにおける音声認識機能）、Truvideo（自動車業界向けコミュニケーション・動画文字起こしワークフロー）、その他多数のコールセンター分析ベンダーや医療機関向けSaaS。
* **導入事例**:
  * コールセンターの通話録音を一括文字起こしし、LLMと連携させて感情分析・コンプライアンスチェック・CRM自動入力を実現し、平均処理時間（AHT）を大幅に削減。
  * 医療・法務分野において、外部クラウドへのデータ送信を避けるため、自社VPCやオンプレミス環境でWhisper重みをセルフホストし、診察記録や議事録作成を自動化。
* **対象業界**: IT・SaaS、メディア・動画配信、教育（EdTech）、コールセンター/CX、医療・ヘルスケア、法務・コンプライアンス。

## **10. サポート体制**

* **ドキュメント**: GitHubの [README.md](https://github.com/openai/whisper/blob/main/README.md)、[model-card.md](https://github.com/openai/whisper/blob/main/model-card.md)、論文、および公式Google Colabノートブックが公開されており、基本的なセットアップから低レベルAPI（`detect_language` / `decode`）まで網羅されています。
* **コミュニティ**: GitHub Discussions（特に "Show and tell" カテゴリ）やGitHub Issues、Reddit（`r/LocalLLaMA`, `r/MachineLearning`）等で世界中の開発者による情報共有・派生プロジェクト開発が極めて活発に行われています。
* **公式サポート**: オープンソースプロジェクトのため専用の個別サポート窓口（メール・電話・SLA等）はありません。バグ報告や質問はGitHub Issues / Discussionsを通じてコミュニティベースで行われます（英語中心）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Pythonライブラリとして `whisper.load_model()`、`model.transcribe()`、および低レベル推論API（`whisper.decode()`）を提供。またCLIツール `whisper` を通じてシェルスクリプトやパイプラインから直接呼び出し可能です。
* **外部サービス・派生ツール連携**:
  * **高速推論エンジン**: `faster-whisper` (CTranslate2)、`whisper.cpp` (GGML/GGUF)、`WhisperX`（単語タイムスタンプ精密化＋話者分離統合）
  * **ML・AIフレームワーク**: Hugging Face `transformers`、PyTorch、OpenAI Python SDK（API版利用時）
  * **動画・メディア処理**: FFmpeg、`yt-dlp`（動画ダウンロード後の自動文字起こしパイプライン）
  * **ローカルLLM・音声エージェント**: Ollama、LangChain、LiveKit、各種MCPサーバーやローカル音声入力アプリ

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (PyTorch / CUDA)** | ◎ | 公式リファレンス実装であり、pip一発でシームレスに統合可能 | 大規模データの並列処理には `faster-whisper` の併用が推奨される |
| **Apple Silicon (Mac / Swift)** | △ | 公式Python版はCPUフォールバック中心で低速 | `whisper.cpp`（Metal / Core ML対応）や `mlx-whisper` の利用が推奨 |
| **C / C++ / Rust / モバイル** | ◯ | `whisper.cpp` 等のコミュニティ移植版によりiOS/Android/エッジで動作 | 公式リポジトリではなくサードパーティ製移植版に依存 |
| **Webブラウザ / Node.js** | △ | 公式実装はブラウザ非対応 | `transformers.js` や `whisper.cpp` のWebAssemblyビルドが必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: オープンソースのローカルライブラリ・CLIツールであるため、ユーザー認証やSSO機能は実装されていません。セルフホストAPIとして公開する場合は、リバースプロキシやWebフレームワーク側で認証を実装する必要があります。
* **データ管理**: すべての音声処理・推論がユーザーのローカル環境または自社管理サーバー内で完結するため、音声データが外部（OpenAI等）へ送信されることはありません。モデル読み込み時のセキュリティリスク対策として、`v20250625` 以降では `torch.load(..., weights_only=True)` による安全なデシリアライズが徹底されています。
* **準拠規格**: ツール単体としての第三者認証（SOC2、ISO27001等）は取得していません（ローカル実行ソフトウェアであるため、導入企業側のオンプレミス/VPC環境やHIPAA・GDPR等の運用ポリシーに組み込んで準拠させる形態が一般的です）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 公式リポジトリはCLIおよびPython APIのみを提供しており、GUI画面は付属しません。ただしコマンド体系は非常に直感的で、1行のコマンドで文字起こしから字幕生成まで完結します。GUIが必要な場合はBuzzやMacWhisper等のサードパーティ製クライアントが広く利用されています。
* **学習コスト**: Pythonとコマンドラインの基本操作、およびFFmpegの導入ができれば数分で使い始められるため、開発者にとっての学習コストは非常に低いです。一方、GPUのVRAM管理や量子化・ハルシネーション抑制のチューニングには一定の機械学習・インフラ知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **VAD（音声区間検出）の前処理**: `silero-vad` 等を用いて無音区間を事前にカットしてからWhisperへ渡すことで、無音時のハルシネーションループを劇的に減らし処理時間も短縮できます。
  * **用途に応じた実装とモデルの使い分け**: 英語翻訳が不要な高速文字起こしには `turbo` モデルを選択し、本番サーバーでの大量処理には `faster-whisper`（INT8量子化＋バッチ処理）、Macやエッジ環境には `whisper.cpp` を採用します。
  * **JSONL出力や `initial_prompt` の活用**: 固有名詞や専門用語が多い会議では `initial_prompt` に用語リストを与え、後続のRAGやLLMパイプライン連携にはセグメント単位で扱いやすい `--output_format jsonl` を活用します。
* **陥りやすい罠 (Antipatterns)**:
  * **`turbo` モデルでの英語翻訳指定**: `large-v3-turbo` は翻訳タスクで訓練されていないため、`--task translate` を指定しても元の言語のまま出力されます。翻訳時は必ず `medium` や `large` を使用してください。
  * **本番バックエンドへの公式PyTorch版そのままの組み込み**: リクエストごとに `load_model()` を呼んだり、無制限に長尺音声をそのまま渡すとVRAM不足やレイテンシ悪化を招きます。モデルはメモリ上に常駐させ、推論エンジンを最適化することが重要です。
  * **古いPyTorch環境での `weights_only` 警告・脆弱性放置**: 古いバージョンのまま運用せず、最新のリリースまたは `main` ブランチへアップデートして安全なモデルロードを維持してください。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Reddit（`r/LocalLLaMA`, `r/MachineLearning`）
* **総合評価**: 4.4 / 5.0 (G2 - Voice Recognition Software カテゴリ)
* **ポジティブな評価**:
  * 「背景ノイズや強いアクセント、専門用語が含まれる音声でも従来のSTTエンジンより圧倒的に正確に文字起こしできる」（G2・Redditより要約）
  * 「MITライセンスでローカルホストできるため、機密データを外部に出さずに無料で音声認識システムを構築できる点が最高」（Redditより要約）
  * 「単一モデルで多言語認識と英語翻訳、タイムスタンプ生成まで完結する汎用性が高い」（G2より要約）
* **ネガティブな評価 / 改善要望**:
  * 「GPUがない標準的なノートPCで `medium` や `large` を動かすと処理が非常に遅く、長尺ファイルのバッチ処理が重い」（G2より要約）
  * 「長い無音やBGMの後に『ご視聴ありがとうございました』などの定型文をハルシネーションとして生成してしまう問題がある」（Redditより要約）
  * 「リアルタイムの音声対話エージェントとして使うには遅延が大きく、ネイティブの話者分離機能もないため追加実装が必要」（Redditより要約）
* **特徴的なユースケース**:
  * 医療・法律事務所におけるオフライン議事録システム、個人開発者によるローカル音声入力ツール（MacWhisper / OpenWhispr等）、大量のポッドキャストやYouTube動画の自動字幕・翻訳パイプライン。

## **16. 直近半年のアップデート情報**

`openai/whisper` リポジトリは大きな機能追加時に不定期でGitHub Releaseを発行しつつ、日常的なバグ修正や改善を `main` ブランチへ直接取り込むローリング開発スタイルを採用しています。

* **2026-08-31**: 英語数値ノーマライザー（English number normalizer）において、独立した数字の「1」のみを単語表記へ変換するよう正規化ロジックを修正（PR #2836）。
* **2026-07-28**: ビームサーチ実行時にSDPA（Scaled Dot-Product Attention）のCross-Attentionが低速なmathカーネルへフォールバックしてしまう不具合を修正し、推論効率を改善（PR #2812）。
* **2026-07-28**: セグメントごとに1行のJSONオブジェクトを出力する `jsonl` 出力フォーマットを新規追加（PR #2815）。
* **2026-04-15（参考・直近半年以前）**: pre-commitフックのリビジョンを不変コミットハッシュに固定し、CI/CDおよび開発環境のセキュリティを強化（PR #2760）。
* **2025-06-26（最新正式リリース `v20250625`）**: `torch.load` における `weights_only=True` 対応（セキュリティ警告対策）、`setup.py` から `pyproject.toml`（PEP 621）への移行、Python 3.13テスト追加、最新Triton対応等を実施。

(出典: [GitHub Commits (main)](https://github.com/openai/whisper/commits/main) / [GitHub Releases](https://github.com/openai/whisper/releases) / [CHANGELOG.md](https://github.com/openai/whisper/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenAI Whisper | faster-whisper | whisper.cpp | VibeVoice |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 多言語音声認識 (ASR) | ◎<br><small>99言語対応・高精度</small> | ◎<br><small>Whisper同等の重みを使用</small> | ◎<br><small>Whisper同等の重みを使用</small> | ◯<br><small>多言語ASR・TTS両対応</small> |
| **基本機能** | リアルタイム・高速推論 | △<br><small>バッチ処理前提・turboで約8倍</small> | ◎<br><small>CTranslate2で公式比約4倍高速</small> | ◎<br><small>C/C++・Apple Metal対応</small> | ◎<br><small>Streaming対応・最大60〜90分</small> |
| **省リソース** | 量子化・低VRAM動作 | △<br><small>FP16/FP32中心</small> | ◎<br><small>INT8量子化対応</small> | ◎<br><small>GGUF Q4/Q5/Q8対応</small> | ◯<br><small>モデルサイズ別提供</small> |
| **拡張機能** | 話者分離 / 音声合成 | ×<br><small>非搭載（外部連携が必要）</small> | ×<br><small>非搭載（WhisperX等で補完）</small> | ×<br><small>非搭載（tinydiarize等一部拡張）</small> | ◎<br><small>複数話者・TTS統合</small> |
| **非機能要件** | 日本語対応 | ◎<br><small>高精度な日本語認識</small> | ◎<br><small>高精度な日本語認識</small> | ◎<br><small>高精度な日本語認識</small> | ◯<br><small>多言語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenAI Whisper** | OpenAI公式のPyTorchリファレンス実装 | 最新の公式仕様・重みとの完全互換性、Pythonでの手軽な検証 | メモリ消費が大きく速度面で派生実装に劣る | モデル構造の研究、公式コードベースでのプロトタイピング |
| **faster-whisper** | CTranslate2を用いたPython向け高速再実装 | INT8量子化とバッチ処理によりNVIDIA GPU上で極めて高速・省メモリ | Apple SiliconのGPU（Metal）アクセラレーションに非対応 | Linux/Windowsサーバー上のPythonバックエンドAPI構築 |
| **whisper.cpp** | 依存関係ゼロの純粋なC/C++移植版 | Apple Silicon（Metal/Core ML）やエッジデバイス・モバイルで超高速動作 | Pythonデータサイエンス基盤への組み込みにはラッパーが必要 | Macアプリ、iOS/Android、Raspberry Pi等のエッジ環境 |
| **VibeVoice** | Microsoft製の長時間・リアルタイム音声認識・合成モデル | ASRとTTSを統合し、最大60〜90分の長尺音声やストリーミング・複数話者に対応 | Whisperと比較してサードパーティの派生エコシステムが発展途上 | 長尺音声のストリーミング処理や音声合成を含む対話システム |

## **18. 総評**

* **総合的な評価**:
  * OpenAI Whisperは、99言語に及ぶ高い認識精度とMITライセンスによる完全なオープンソース公開により、音声認識分野の事実上の業界標準（デファクトスタンダード）を築いた画期的なツールです。`large-v3-turbo` の登場や2026年の継続的なメンテナンス（JSONL出力やSDPA最適化）により、現在でも高い実用性を維持しています。一方で、無音区間のハルシネーションや公式PyTorch実装の計算負荷といった課題も明確であるため、エコシステムの最適化実装を適切に組み合わせることが実用上の鍵となります。
* **推奨されるチームやプロジェクト**:
  * 音声データを外部クラウドに送信できない医療・法務・金融・エンタープライズのオンプレミス開発チーム。
  * 多言語の動画字幕生成、会議文字起こし、RAG向けの音声データパイプラインを構築したいAIエンジニアや研究者。
* **選択時のポイント**:
  * 検証・研究段階やシンプルなバッチスクリプトには公式の `openai/whisper` をそのまま導入するのが最も手軽です。本番サービスとして高スループットや省メモリを求める場合は、同じWhisperモデル重みを活用できる `faster-whisper`（NVIDIA GPUサーバー向け）または `whisper.cpp`（Mac・エッジ向け）への移行を検討してください。また、クラウドマネージド環境で運用負荷を下げたい場合は、OpenAI Audio API（次世代モデル含む）の利用も選択肢となります。
