---
title: Yogurt 調査レポート
tool_name: Yogurt
tool_reading: ヨーグルト
category: コラボレーション/生産性
developer: Frigade Inc.
official_site: https://yogurt.so
date: '2027-01-01'
last_updated: '2027-01-01'
tags:
  - AI
  - オープンソース
  - ローカルAI
  - 自動化
  - 議事録
description: 会議にボットを参加させずマイクと通話音声をローカル録音し、オンデバイスで文字起こし・要約・横断質問を実現するMITライセンスの無料AI議事録アプリ。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - プライバシー重視のチーム・個人
    - 開発者・エンジニア
    - 創業者・プロダクトマネージャー
  latest_highlight: 2026年12月にv0.3.128をリリースし、簡体字/繁体字の中国語一貫処理や日本語・中国語の句読点・文分割を改善
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 5
      reason: ボット不参加のローカル音声キャプチャと完全オンデバイス処理により高いプライバシーを確保
    - point: 5
      reason: MITライセンス・完全無料・アカウント不要でmacOS・Windows・Linux（＋iOS連携）に対応
    - point: 4
      reason: 内蔵ローカルMCPサーバーとObsidian・Raycast・Hermes公式連携による高い拡張性
    - point: 4
      reason: 99言語対応・話者分離・音声入力（Dictation）・外部LLM選択など豊富な機能
    - point: 3
      reason: 2026年11月公開直後から5,600超スターと高頻度リリース（v0.3.128）を誇る活発な開発
  minus_points:
    - point: -3
      reason: ローカルAIモデル実行に伴うメモリ要件（最低8GB、推奨16GB以上・大容量モデル）とハードウェア負荷
    - point: -2
      reason: Linuxでは音声入力（Dictation）非対応、Windows/Linuxのカレンダー連携はURL方式に限定
    - point: -2
      reason: クラウド同期によるチーム共有ワークスペースやSOC 2/ISO 27001等の認証は未対応
    - point: -2
      reason: 公開から日が浅く、G2・Capterra・ITreview等のB2Bレビューサイトでの実績が未蓄積
  summary: 完全ローカル・ボットレス・無料OSSでありながらMCP連携や外部LLM選択まで備える、Granola/Otter/Firefliesの有力なプライバシー重視代替ツール。
links:
  github: https://github.com/FrigadeHQ/yogurt
  documentation: https://github.com/FrigadeHQ/yogurt/blob/main/docs/README.md
videos:
  youtube: https://youtu.be/Muz2dizcO54
  youtube_shorts: https://youtu.be/mQG4fplMmSk
relationships:
  related_tools:
    - Granola
    - Anarlog
    - Circleback
    - Ollama
    - LM Studio
    - OpenAI Whisper
---

# **Yogurt 調査レポート**

## **1. 基本情報**

* **ツール名**: Yogurt
* **ツールの読み方**: ヨーグルト
* **開発元**: Frigade Inc. (Frigade / Y Combinator W23)
* **公式サイト**: [https://yogurt.so](https://yogurt.so)
* **関連リンク**:
  * GitHub: [https://github.com/FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)
  * ドキュメント: [https://github.com/FrigadeHQ/yogurt/blob/main/docs/README.md](https://github.com/FrigadeHQ/yogurt/blob/main/docs/README.md)
* **カテゴリ**: コラボレーション/生産性
* **概要**: Yogurt は、Frigade Inc. が開発する無料・オープンソース（MITライセンス）のローカルファースト AI 議事録デスクトップアプリ。Zoom、Microsoft Teams、Google Meet などの通話にボットを参加させず、マイクとシステム音声をローカルで録音し、オンデバイスで文字起こし・要約・複数会議をまたぐ質問応答（Ask）を実行する。Granola、Otter.ai、Fireflies といったクラウド型 AI 議事録ツールのプライバシー重視代替として設計されており、アカウント登録なしで利用できる。

## **2. 目的と主な利用シーン**

* **解決する課題**: クラウド型 AI 議事録ツールに伴う「機密会話や録音データの外部サーバー送信リスク」「通話参加者に不快感や警戒感を与える録画ボットの参加」「月額課金やアカウント管理の煩雑さ」を解消すること。
* **想定利用者**: 機密情報を扱うビジネスパーソン（顧客商談、法務、取締役会、医療・カウンセリング等）、プライバシーを重視するエンジニア・開発者、創業者・プロダクトマネージャー、個人ユーザー。
* **利用シーン**:
  * **オンライン会議のボットレス議事録化**: Zoom・Teams・Google Meet の通話を自動検出し、ボットを入れずに話者名付きの文字起こしと要約を作成。
  * **対面会議・既存録音ファイルのテキスト化**: 単一マイクで録音した対面会議での話者分離（Speaker 1, Speaker 2...）や、MP3/M4A/WAV ファイルのインポートによる議事録生成。
  * **過去の会議を横断したナレッジ検索**: Ask 機能で複数会議やフォルダをまたいで質問し、出典リンク付きの回答を取得。
  * **AI エージェント・ナレッジツールとの連携**: 内蔵のローカル MCP サーバー経由で Claude、Cursor、Hermes、Obsidian、Raycast などから会議メモや文字起こしを参照。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["通話開始または録音開始・メモ記入"]
    F["要約・出典付き回答の確認・共有判断"]
  end
  subgraph CallApp["通話アプリ (Zoom/Teams/Meet)"]
    B["マイク・通話音声を出力"]
  end
  subgraph YogurtApp["Yogurt デスクトップ"]
    C["音声キャプチャ・話者名取得"]
    D["ローカルSTTで文字起こし"]
    E["ローカルLLMで要約・Ask応答"]
  end
  subgraph ExternalAI["任意連携 (MCP/外部LLM)"]
    G["MCP経由で会議データ参照"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  E -->|"有効化時のみ"| G
```

* **代表的な流れ**: ユーザーが通話（Zoom/Teams/Meet 等）を開始または手動録音すると、Yogurt がマイク・システム音声と話者名をローカルで取得し、オンデバイスの文字起こし（STT）と LLM による要約・Ask 応答を実行する。デフォルトでは全データが端末内に留まり、ユーザーが有効化した場合のみローカル MCP サーバーや選択した外部 LLM、または暗号化共有リンクを介して外部へ受け渡される。

## **3. 主要機能**

* **ボットレス録音とライブ文字起こし**: マイクとシステム音声（通話音声）を直接キャプチャし、通話にボットを参加させずにリアルタイム文字起こしを実行。処理性能が不足する端末では会議終了後に自動で文字起こしを行う。
* **話者認識・話者分離（Speaker Diarization）**: オンライン通話では Zoom・Teams・Google Meet の通話画面から発言者名を取得（macOS・Windows・Linux 対応）。対面会議など単一マイクの録音では、会議終了後に TitaNet Large（`sherpa-onnx` + ONNX Runtime）で声質により話者を分離する。
* **99言語対応・自動言語検出（Auto）**: 単一言語の明示指定（99言語）に加え、Auto モードでは自分側・相手側の言語を個別に認識し、会議途中の言語切り替えにも追従する。アプリのUI言語は32言語に対応。
* **AI 会議要約と手動メモの統合**: 会話内容とユーザー自身が書き加えたメモを組み合わせて構造化された要約・アクションアイテムを生成。箇条書きのフィラー（`um`、`uh` など）を取り除いたクリーン表示と逐語（Verbatim）表示の切り替えも可能。
* **複数会議をまたぐ質問応答（Ask）**: 1つの会議、フォルダ単位、または全会議を対象に自然言語で質問でき、出典となる会議へのリンク付きで回答。質問に応じた会議名の変更やフォルダ移動（Undo 対応）も行える。
* **システム横断の音声入力（Dictation）**: macOS と Windows ではショートカットキー（Mac: `⌘⇧Space`、Windows: `Ctrl+Shift+Space`）を押して話すだけで、任意のアプリに文字を入力できる（Linux 非対応）。カスタム語彙の登録にも対応。
* **内蔵ローカル MCP サーバーと外部アプリ連携**: デフォルトオフの内蔵 MCP サーバーを有効化すると、`yogurt-mcp` ヘルパー経由で Claude・Cursor・Hermes などの AI アプリから会議メモ・文字起こし・カレンダー情報を読み取れる（変更許可は別スイッチで制御）。
* **外部 LLM バックエンドの選択**: 既定のローカルモデル（`llama.cpp`）だけでなく、Claude Code、Codex、Ollama、LM Studio、または任意の OpenAI 互換サーバーを要約・Ask 用モデルとして選択可能（文字起こし・検索・音声処理は引き続きローカル実行）。
* **暗号化リンク共有・エクスポート・インポート**: 要約（および任意の文字起こし）を端末内で暗号化（`libsodium-wrappers-sumo`）してから有効期限付きの共有リンクを発行可能。Markdown コピー・エクスポート、ZIP バックアップ/復元、Obsidian 向けフォルダ自動出力、Granola からのインポートにも対応。
* **自動通話検出・自動停止・iOS コンパニオン連携**: マイク利用アプリやブラウザタブタイトル等から通話開始を検出し、録音リマインドまたは自動録音・自動停止を実行。さらに macOS・Windows・Linux すべてで iPhone アプリとのペアリングおよびフォルダ双方向同期に対応する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファーストのデスクトップアプリ構成（Electron 44.9.1 + React 19 + TypeScript + Vite 8 + Tailwind CSS 4）**。音声キャプチャ・文字起こし・話者分離・要約・検索のすべてをユーザーの端末上で完結させる。インターネット接続は、モデルダウンロード（Hugging Face 等）、アプリ更新確認（GitHub Releases）、カレンダー URL 取得（Windows/Linux）、暗号化共有リンク作成、およびユーザーが明示的に選択した外部 LLM / Granola 連携時のみ発生する。

```mermaid
flowchart TB
  subgraph Input_Layer["入力・キャプチャ層"]
    Mic["マイク音声"]
    SysAudio["システム音声 (通話)"]
    AudioFile["音声ファイル (MP3/M4A/WAV)"]
    Calendar["ローカルカレンダー / ICS"]
  end

  subgraph Native_Core["Yogurt ローカルコア (Electron + Native Helpers)"]
    AEC["エコーキャンセル (webrtcaec3.js)"]
    STTEngine["STTエンジン (Cohere / Parakeet / Whisper / SpeechAnalyzer)"]
    Diarize["話者分離 (TitaNet Large / sherpa-onnx)"]
    LLMRunner["推論エンジン (node-llama-cpp / Gemma 4・gpt-oss・Qwen3)"]
    LocalStore["ローカル保存領域 (音声・文字起こし・メモ・モデル)"]
  end

  subgraph Integration_Layer["出力・拡張層"]
    UI["デスクトップUI (React / Tiptap)"]
    MCPSrv["ローカルMCPサーバー (0600ソケット / 名前付きパイプ)"]
    ExtAI["外部LLM (Claude Code / Codex / Ollama / LM Studio)"]
    Share["暗号化共有 (libsodium E2EE)"]
    Mobile["iOSアプリ連携 (bonjour-service)"]
  end

  Mic --> AEC
  SysAudio --> AEC
  AudioFile --> STTEngine
  AEC --> STTEngine
  STTEngine --> Diarize
  Diarize --> LocalStore
  Calendar --> LocalStore
  LocalStore --> LLMRunner
  LLMRunner --> UI
  LLMRunner --> LocalStore
  LocalStore --> MCPSrv
  LocalStore -->|"設定変更時のみ"| ExtAI
  LocalStore -->|"共有実行時のみ"| Share
  LocalStore <--> Mobile
```

* **主要コンポーネントとデータフロー**:
  * **データ保存先**: macOS は `~/Library/Application Support/Yogurt`、Windows は `%APPDATA%\Yogurt`、Linux は `~/.config/Yogurt`（または `$XDG_CONFIG_HOME/Yogurt`）。
  * **文字起こしパイプライン**: 言語と端末性能に応じて、**Cohere Transcribe 2 Nano**（Apache-2.0、`transcribe.cpp` 経由、日・英・中・韓など主要14言語の第一選択）、**Parakeet TDT 0.6B v3**（NVIDIA, CC BY 4.0、`whisper.cpp` 経由、欧州16言語等）、**Whisper**（`large-v3-turbo` 等、`whisper.cpp` 経由、その他言語・フォールバック）を使い分ける。対応 Mac ではライブ表示に Apple のオンデバイス `SpeechAnalyzer` を併用する。
  * **要約・Ask 推論パイプライン**: `node-llama-cpp`（`llama.cpp`）を通じて **Gemma 4**・**gpt-oss**・**Qwen3** ファミリーなどのオープンウェイトモデルをハードウェア容量に応じて自動選択・実行する。64GB RAM 環境で約14GB、96GB 以上で約63GB のモデルがバックグラウンドで取得される場合がある。
  * **IPC・ローカルセキュリティ**: 内蔵 MCP サーバーは、macOS/Linux ではプロファイルフォルダ内の権限 `0600` の Unix ドメインソケット、Windows では起動ごとにランダム生成される名前付きパイプを使用する。
* **特筆すべき要素技術**:
  * `electron` 44.9.1、`react` 19.3.1、`@tiptap/react` 3.32.0（リッチテキスト・テーブル対応エディタ）
  * `node-llama-cpp` 3.22.1、`transcribe-cpp` 0.6.0、`sherpa-onnx-node` 2.0.1（ONNX Runtime）
  * `@ennuicastr/webrtcaec3.js` 0.3.0（エコーキャンセル）、`libsodium-wrappers-sumo` 0.8.4（E2EE 暗号化）、`bonjour-service` 1.4.4（ローカル探索・iPhone ペアリング）
  * `opencc-js` 1.4.2（簡体字・繁体字変換）、`ical.js` 2.2.1（カレンダー解析）、`chrono-node` 2.10.3（自然言語の日付解析）

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**:
    * macOS: Apple Silicon（M1以降）、macOS 14.4 以上
    * Windows: 64-bit Windows 10（バージョン 2004）以上
    * Linux: 64-bit Ubuntu 22.04 以降または互換環境（PulseAudio / PipeWire。AppImage 起動には Ubuntu 22.04 では `libfuse2`、24.04 以降では `libfuse2t64` が必要）
  * **メモリ**: 最低 **8 GB RAM**（より高品質な要約モデルには 16 GB 以上を推奨）
  * **アカウント**: 不要（クレジットカード登録も不要）
* **インストール/導入**:
  * [GitHub Releases](https://github.com/FrigadeHQ/yogurt/releases/latest) から各 OS 向けインストーラー（`.dmg` / `.exe` / `.AppImage`）をダウンロードして起動する。
  * macOS では Homebrew でも導入可能:

  ```sh
  brew install yogurt
  ```

  * ソースからビルド・起動する場合（Node.js 24, pnpm 10.7.0, CMake 等が必要）:

  ```sh
  git clone https://github.com/FrigadeHQ/yogurt.git
  cd yogurt
  pnpm install --frozen-lockfile
  pnpm -C app native
  pnpm dev
  ```

* **初期設定**:
  * 初回起動時に必要な AI モデルが自動ダウンロードされる（Windows/Linux ではライブ文字起こし速度の自動ベンチマークも実施）。
  * macOS では「マイク」「画面収録とシステムオーディオ録音」、任意で「カレンダー」「通知」「アクセシビリティ（話者名取得・音声入力貼り付け用）」の権限を許可する。
  * Windows/Linux ではプライベートカレンダーリンク（ICS）を接続して予定を取り込む。
  * 日本語会議を扱う場合は **Settings → Recording & notes → Language**（またはノート下の言語メニュー）で `Other language` → `Auto` または `日本語` を選択する。
* **クイックスタート**:
  * 通話を開始すると通知または自動録音が始まるか、アプリの **New note** から手動録音を開始する。
  * 終了後に自動で文字起こし・要約が生成され、**Ask** から会議内容への質問や Markdown エクスポート、MCP 連携（**Settings → AI apps**）がすぐに試せる。

## **6. 特徴・強み (Pros)**

* **完全ローカル・ボットレスによる高いプライバシー保護**: 音声・文字起こし・要約が端末内から出ず、通話に不自然な録画ボットが参加しないため、機密商談や法務・取締役会・医療などクラウド送信不可の会議にも適合する。
* **MIT ライセンス・完全無料・アカウント不要**: Granola・Otter・Fireflies のような月額課金や利用時間制限、アカウント登録が一切なく、個人・商用を問わずオープンソースのまま利用できる。
* **ローカル MCP サーバーと豊かな拡張エコシステム**: 内蔵 MCP サーバーにより Claude Code・Cursor・Hermes 等と安全に連携でき、Obsidian プラグインや Raycast 拡張、iPhone コンパニオンアプリも公式リポジトリで提供されている。
* **高精度なマルチ言語・マルチモデル構成**: Cohere Transcribe 2 Nano・Parakeet TDT 0.6B v3・Whisper・Apple SpeechAnalyzer を言語と環境で使い分け、99言語および会議途中の言語切り替え（Auto）に対応する。
* **外部 LLM への柔軟な切り替え（ハイブリッド運用）**: ローカル LLM だけでなく、Claude Code・Codex・Ollama・LM Studio・OpenAI 互換サーバーを要約エンジンとして選べるため、手元の PC スペックや用途に応じた最適化ができる。

## **7. 弱み・注意点 (Cons)**

* **ローカルモデルによるリソース・ストレージ消費**: 最低 8 GB RAM が必要で、高品質モデルを使う場合は 16 GB〜96 GB 級のメモリと大容量のディスク空き容量（例: 64 GB Mac で約 14 GB、96 GB 以上で約 63 GB）を消費し得る。低スペック端末ではライブ処理ではなく会議終了後のバッチ文字起こしとなる。
* **OS 間の機能差**: システム横断の音声入力（Dictation）は Linux 非対応。またカレンダー連携は macOS がシステムカレンダー権限で直接読めるのに対し、Windows/Linux ではプライベートカレンダーリンクの設定が必要。
* **チーム向けクラウド共有・エンタープライズ認証の欠如**: ローカル保存中心の設計であるため、リアルタイムのチーム共同編集ワークスペースや SOC 2・ISO 27001・HIPAA 等の認証は提供されない（暗号化共有リンクも規制対象データ向けではないと公式が注意喚起している）。
* **日本語対応とサポートの制約**: アプリ UI は 32 言語に対応し、日本語の文字起こし（Cohere Transcribe 2 Nano 等）・句読点処理・文分割・`README.ja.md` が整備されている。一方で、公式ヘルプドキュメント（`docs/README.md`）や Discord コミュニティ・GitHub Issues は英語中心である。
* **公開直後の新興ツールならではの注意点**: 2026年11月公開と日が浅く、Windows インストーラー（Frigade Inc. 署名済み）が新バージョンのたびに SmartScreen の警告を表示する場合がある。また通話録音は相手の同意確認が必須である。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（全機能）** | 無料 | MIT ライセンス。アカウント不要、録音・文字起こし・要約・Ask・MCP・外部 LLM 接続まで全機能を時間制限なしで利用可能 |

* **課金体系**: 完全無料（オープンソース、個人・商用利用可）。ただし、要約モデルとして外部の商用 AI（Claude Code や Codex、商用 OpenAI 互換 API 等）を任意で接続する場合は、各サービス側の利用料金が別途発生する。
* **無料トライアル**: 該当なし（全機能が恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト上での具体的な法人導入事例（企業名リスト）は公開されていない。
* **導入事例**: 2026年11月公開の比較的新しいオープンソースプロジェクトでありながら、GitHub 上で公開から約2ヶ月で **5,677スター・558フォーク**（2026年12月末時点）を獲得している。Hacker News や Reddit（`r/macapps`, `r/foss`, `r/alternativeto` 等）では、個人開発者やプライバシー重視のエンジニア・コンサルタントによる「Granola の完全ローカル代替」としての活用が報告されている。
* **対象業界**: 機密性の高い顧客商談、法務、取締役会、カウンセリング・セラピー、ソフトウェア開発チームなど、音声データのクラウド送信を制限される分野での利用が公式に想定されている。

## **10. サポート体制**

* **ドキュメント**: 公式リポジトリ内の [Help (`docs/README.md`)](https://github.com/FrigadeHQ/yogurt/blob/main/docs/README.md)、[ローカルビルドガイド (`docs/building.md`)](https://github.com/FrigadeHQ/yogurt/blob/main/docs/building.md)、および [README.ja.md](https://github.com/FrigadeHQ/yogurt/blob/main/README.ja.md)（13言語の README 翻訳）が整備されている。
* **コミュニティ**: 公式 [Discord](https://yogurt.so/discord) および [GitHub Issues](https://github.com/FrigadeHQ/yogurt/issues) が活発に運用されている（2026年12月末時点でオープン Issue 約130件）。
* **公式サポート**: 商用サポート窓口（SLA 付きメール・電話・専任チャット等）は提供されていない。不具合報告時はデータフォルダ内 `logs/main.log` と `logs/main.old.log` を添付して GitHub Issues へ投稿する形式。対応言語は主に英語。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: クラウド REST API は提供しないが、ローカル向けの **MCP（Model Context Protocol）サーバー**（`yogurt-mcp` パッケージ経由）およびディープリンク `yogurt://meeting/<id>` を内蔵。権限は「読み取り（デフォルトオフ）」と「変更（別スイッチ、デフォルトオフ）」の2段階で分離されている。
* **外部サービス連携**:
  * **Zoom / Microsoft Teams / Google Meet**: 通話検出、自動録音・停止、話者名の自動取得（macOS・Windows・Linux）。
  * **Claude / Cursor / Codex / Hermes**: ローカル MCP サーバー経由での会議検索・参照・操作（`integrations/hermes` プラグイン公式提供）。
  * **Obsidian**: 公式プラグイン（`integrations/obsidian`）およびフォルダ自動出力により YAML フロントマター付き Markdown を同期。
  * **Raycast**: macOS 向け公式拡張（`integrations/raycast`）で検索・録音操作・`@yogurt` チャット連携に対応。
  * **Ollama / LM Studio / OpenAI 互換サーバー**: 要約・Ask 推論エンジンの差し替えに対応。
  * **Apple カレンダー / プライベート ICS リンク**: 会議タイトル・参加者・メールアドレスの取り込み。
  * **Granola**: 既存エクスポートフォルダからのノートインポートに対応。
  * **iPhone コンパニオンアプリ**: ローカルネットワークペアリングおよびフォルダ双方向同期。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **macOS (Apple Silicon)** | ◎ | SpeechAnalyzer・システムカレンダー・Homebrew・Dictation・Raycast までフル機能対応 | macOS 14.4 以上と複数の OS 権限設定が必要 |
| **Windows (x64, Win10 2004+)** | ◯ | 署名済みインストーラー、Dictation、通話話者名取得、iPhone ペアリングに対応 | 新版起動時に SmartScreen 警告が出る場合あり。カレンダーは ICS URL 方式 |
| **Linux (Ubuntu 22.04+)** | ◯ | AppImage 提供、PipeWire/PulseAudio 対応、話者名取得・MCP・iPhone 連携に対応 | Dictation 非対応。Ubuntu 24.04 では `libfuse2t64` やサンドボックス設定に注意 |
| **MCP 対応 AI クライアント (Claude/Cursor/Hermes)** | ◎ | `npx -y yogurt-mcp` の1コマンドでローカル接続可能、読み書き権限を分離 | 接続先の AI クライアントがクラウド LLM を使う場合、参照テキストは送信される |
| **Obsidian / Markdown ワークフロー** | ◎ | 公式プラグインおよびフォルダ同期で YAML フロントマターを自動維持 | 自動同期とプラグインの二重有効化は避ける必要がある |

## **12. セキュリティとコンプライアンス**

* **認証**: アプリ自体のアカウント・ログイン・SSO 機能は存在しない（認証不要のローカル完結型）。内蔵 MCP サーバーにはアプリ単位のトークンはないが、macOS/Linux は `0600` 権限の Unix ソケット、Windows は起動ごとランダム名の名前付きパイプで同一ユーザーアカウントのみにアクセスを制限している。
* **データ管理**: 録音音声・文字起こし・メモ・AI 推論はすべてローカル端末に保存・処理される。テレメトリは送信されず、AI 学習にも一切使用されない。音声ファイルの保存自体も設定でオフ可能。共有リンク発行時のみ端末内で `libsodium` によるエンドツーエンド暗号化を行い、復号鍵はサーバーに送信されない。
* **準拠規格**: SOC 2、ISO 27001、HIPAA、ISMAP などの第三者認証は取得していない（クラウドに会議データを預からないローカルアプリのため）。なお公式 FAQ では「共有リンク機能は患者記録など規制対象データの共有には適さない」と明記されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Electron + React 19 + Tailwind CSS 4 + Tiptap で構築されたモダンでミニマルな UI を備える。録音中や音声入力中に画面の邪魔にならないピル（Pill）UI、macOS のノッチ表示、テーブル対応エディタ、画面共有時に Yogurt を隠せる保護機能、クリーン/逐語のワンクリック切り替えなど実用的な配慮が随所にある。
* **学習コスト**: インストーラーを起動して権限を許可し、モデルの自動ダウンロードを待つだけで使えるため、基本操作の学習コストは非常に低い。一方、MCP サーバー接続や外部 LLM 切り替え、Linux での Bluetooth ヘッドセット自動切り替え無効化などの高度な設定には一定の技術知識が役立つ。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **端末スペックと用途に応じたモデル選択**: メモリに余裕がある端末ではローカル高品質モデルを活用し、軽量ノート PC では Ollama/LM Studio や外部 LLM へのオフロード、あるいは不要なローカル要約モデルの削除（ディスク節約）を使い分ける。
  * **カスタム語彙と明示的な言語指定**: 社内用語や人名の誤変換を防ぐためにカスタム語彙を登録し、日本語のみの会議が続く場合は `Auto` ではなく `日本語` を明示指定して誤判定を防ぐ。
  * **MCP 連携の最小権限運用**: まずは読み取り専用（**Let AI apps read your meetings**）のみで運用し、AI からの録音操作・リネームが必要な場合のみ変更許可スイッチを有効化する。
* **陥りやすい罠 (Antipatterns)**:
  * **Obsidian 同期の二重設定**: 「Save a copy of each meeting to a folder」と Obsidian プラグインを同じ Vault に対して同時に有効にすると、同じノートが二重に書き換えられるためどちらか一方のみ使用する。
  * **MCP 接続時のデータ送信見落とし**: Yogurt 本体はローカル完結でも、MCP 経由でクラウド型 AI アシスタント（Claude 等）に会議内容を読ませると、そのテキストは外部 LLM へ送信される点に注意する。
  * **通話相手への事前告知漏れ**: ボットが参加しないため、相手は録音に気づきにくい。法的要件・コンプライアンスに沿って必ず録音前の告知と同意取得を行う。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit（`r/macapps`, `r/foss`, `r/alternativeto`, `r/SideProject` 等）、GitHub（Issues / スター・コミュニティ動向）。※G2、Capterra、ITreview には 2027年1月時点でレビュー登録なし。
* **総合評価**: B2B レビューサイトのスコアはまだ存在しないが、GitHub では公開約2ヶ月で 5,677 スターを獲得しており、OSS・開発者コミュニティからの評価は非常に高い。
* **ポジティブな評価**:
  * 「会議にボットを入れず、機密会話や顧客通話を外部サーバーへ送らずに高品質な要約が得られる」というプライバシー設計が高く支持されている（Hacker News / Reddit）。
  * 内蔵 MCP サーバーにより、Claude Code や Cursor などの開発ツールから会議履歴を直接参照できる点が「先進的で実用的」と評価されている（Hacker News）。
  * 完全無料・MIT ライセンス・アカウント不要で、Windows・macOS・Linux のすべてに対応する手軽さが Granola 代替として好評（Reddit）。
* **ネガティブな評価 / 改善要望**:
  * ローカルモデル推論のためメモリ要件（8GB〜16GB以上）が重く、端末によっては CPU 負荷やファン回転・バッテリー消費が気になるという指摘がある（Reddit / YouTube レビュー）。
  * 端末ごとのローカル保存が前提のため、商用ツールのようなシームレスなクラウドチーム共有ワークスペースが欠けている点（コミュニティ比較記事）。
  * 公開直後でリリース頻度が非常に高く、通話アプリ側アップデート（Zoom 7.2.5 等）に追随するための話者名取得や OS 固有オーディオ問題の修正が続いている（GitHub Releases）。
* **特徴的なユースケース**:
  * クラウド送信が禁止されたクライアント商談・法務・カウンセリングでの議事録作成。
  * Claude Code・Cursor・Hermes などの AI コーディング/自律エージェントに MCP 経由で設計会議の文脈を渡すワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-29**: **v0.3.128** — 中国語の会議が簡体字/繁体字の混在なく一貫して文字起こし・要約されるよう改善。日本語・中国語での句読点保持と文分割を修正。「Transcribe again」実行時に話者名が失われないよう改善し、Windows で Claude Code / Codex 要約停止時のクラッシュ・ハングを解消。
* **2026-12-28**: **v0.3.127** — macOS で Yogurt ウィンドウを開いたまま録音すると15秒ごとにマイクが途切れる不具合を修正。Safari の Google Meet および Windows の Zoom で話者名取得を改善。
* **2026-12-26**: **v0.3.126** — iPhone アプリと Windows PC（または社内ネットワーク名の Mac）のペアリング接続性を改善。
* **2026-12-25**: **v0.3.125** — 英語・日本語・スペイン語・ドイツ語など主要言語の既定モデルとして **Cohere Transcribe 2 Nano** を導入。設定からの要約モデル削除に対応し、Ask の日付理解を6言語追加。Mac の Chrome 版 Teams / Google Meet アプリでの話者名取得にも対応。
* **2026-12-22**: **v0.3.124** — 通話後バッチ文字起こし完了後に要約が自動生成されるよう修正。Windows/Linux 多言語ライブ文字起こしの安定化と、音声非保存時の自動削除処理を改善。
* **2026-12-20**: **v0.3.123** — Claude、ChatGPT、Ollama、LM Studio、または独自サーバーを要約・Ask 用モデルとして選択可能に。Ask からの会議名変更・フォルダ移動（Undo 対応）を追加。
* **2026-12-17**: **v0.3.122** — iPhone アプリが Windows および Linux ともペアリング可能になり、フォルダの双方向同期に対応。
* **2026-12-11**: **v0.3.117** — 端末内暗号化（E2EE）による共有リンク発行、グローバルショートカット、画面共有時の非表示オプションを追加。話者分離が正式版（非 Beta）へ移行し、MCP 経由のライブ会議フォローに対応。
* **2026-12-08**: **v0.3.114** — macOS・Windows 向けのシステム横断ローカル音声入力（Dictation）を導入。

(出典: [FrigadeHQ/yogurt GitHub Releases](https://github.com/FrigadeHQ/yogurt/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Yogurt | Granola | Anarlog | Circleback |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | ボットレス録音 | ◎<br><small>Win/Mac/Linux対応</small> | ◎<br><small>ローカル音声キャプチャ</small> | ◎<br><small>ローカル音声キャプチャ</small> | ◯<br><small>ボットレス/対面対応</small> |
| **プライバシー** | 完全ローカル処理 (STT+要約) | ◎<br><small>標準でオフライン完結</small> | ×<br><small>クラウド処理中心</small> | ◎<br><small>ローカル/BYOK選択可</small> | ×<br><small>クラウド処理</small> |
| **拡張性** | MCP 連携 | ◎<br><small>内蔵MCPサーバー標準搭載</small> | ◯<br><small>MCP・REST API対応</small> | ◯<br><small>MCP・CLI・Webhook対応</small> | ◎<br><small>MCP・外部アプリ操作</small> |
| **ライセンス・料金** | 無料利用・OSS | ◎<br><small>MITライセンス・完全無料</small> | △<br><small>無料枠あり(履歴制限)</small> | ◎<br><small>MITライセンス・無料枠無制限</small> | ×<br><small>無料プランなし</small> |
| **パフォーマンス** | 軽量性・低リソース | △<br><small>Electron製・モデル容量大</small> | ◯<br><small>クラウド推論で軽量</small> | ◎<br><small>Rust/GPUIで超軽量</small> | ◯<br><small>クラウド推論で軽量</small> |
| **音声入力** | OS横断 Dictation | ◯<br><small>Mac/Win対応(Linux非対応)</small> | ◯<br><small>OS横断AI音声入力提供</small> | △<br><small>議事録特化</small> | ×<br><small>会議録音中心</small> |
| **マルチOS** | Windows/Linux 対応 | ◎<br><small>3大OS＋iOS連携対応</small> | △<br><small>Mac/Windows中心</small> | △<br><small>Win/LinuxはBeta</small> | ◯<br><small>クロスプラットフォーム</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>UI32言語・99言語STT対応</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | ◯<br><small>多言語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Yogurt** | MIT ライセンスの完全ローカル・ボットレス AI 議事録（Electron 製） | 無料・アカウント不要・3大OS＋iOS対応・内蔵MCP・Cohere/Parakeet/Whisper切替 | モデル容量とメモリ要件が大きい、クラウドチーム共有なし | プライバシーを最優先しつつ、無料で Mac/Win/Linux すべてに統一導入したい場合 |
| **Granola** | 手書き箇条書きメモと AI 文字起こしを融合する商用 SaaS | 洗練された UI/UX、クラウド推論による高品質な要約と軽量動作 | クローズド・クラウド依存、無料プランは過去30日分の閲覧制限あり | 端末負荷を気にせず、洗練された商用 SaaS 体験とメモ融合を重視する場合 |
| **Anarlog** | Rust/GPUI 刷新（2.0）で超軽量を実現した OSS ローカル議事録 | 起動・メモリ消費が圧倒的に軽量、ローカル SQLite 保存と BYOK 対応 | Win/Linux 版は Beta、ライブ・オンデバイス STT は Apple Silicon 限定 | macOS 環境で極限の軽量性・ネイティブ動作を重視する開発者 |
| **Circleback** | 外部アプリ連携と自動化に強みを持つ商用 AI ミーティングアシスタント | Notion/Linear/HubSpot 連携、強力な MCP と外部アプリ操作自動化 | 無料プランなし（$20.83/月〜）、クラウド前提 | チーム全体のワークフロー自動化・CRM 連携を最優先する営業・PM チーム |

## **18. 総評**

* **総合的な評価**:
  * Yogurt は「無料・MIT ライセンス・アカウント不要・ボット不参加・完全ローカル処理」という厳しいプライバシー要件を満たしながら、話者名取得、99言語自動検出、ローカル音声入力（Dictation）、内蔵 MCP サーバー、外部 LLM 選択、Obsidian/Raycast/iPhone 連携まで備えた極めて完成度の高い AI 議事録アプリである。2026年11月の公開以降も驚異的なスピードで改善が続けられており、Granola などの商用ツールに対する有力な OSS 代替となっている。
* **推奨されるチームやプロジェクト**:
  * 顧客との機密商談・法務・取締役会・研究開発など、音声や議事録を外部クラウドへ送信できない個人・チーム。
  * macOS・Windows・Linux が混在する開発組織や、Claude Code・Cursor・Obsidian とローカル MCP 経由で会議ナレッジを連携させたいエンジニア。
* **選択時のポイント**:
  * **Yogurt** が向くケース: プライバシー・コストゼロ・クロスプラットフォーム・MCP 拡張性を重視し、8〜16 GB 以上の RAM とモデル用ストレージを確保できる場合。
  * 他ツールが向くケース: macOS 上での圧倒的な軽量さを求めるなら **Anarlog**、端末負荷ゼロと洗練された商用体験・メモ融合を求めるなら **Granola**、チーム向けのクラウド共同編集や CRM 自動連携を重視するなら **Circleback** が有力な選択肢となる。
