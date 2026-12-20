---
title: Free Claude Code 調査レポート
tool_name: Free Claude Code
tool_reading: フリー クロード コード
category: AIゲートウェイ
developer: Ali Khokhar (Alishahryar1)
official_site: https://github.com/Alishahryar1/free-claude-code
date: '2026-12-20'
last_updated: '2026-12-20'
tags:
  - AI
  - オープンソース
  - 開発者ツール
  - 大規模言語モデル
  - コーディング支援
  - Python
description: Claude Codeなど12種のAIコーディングハーネスを61の無料・有料・ローカルLLMプロバイダーへ接続するAGPL-3.0のローカルプロキシ型AIゲートウェイ
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 個人開発者
    - AIコーディングエージェント利用者
    - コスト最適化を重視するエンジニア
  latest_highlight: 2026年12月19日のv6.19.85でPyreflyのallプリセットを有効化し型安全性チェックを強化
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 8
      reason: 12種のコーディングハーネス、61プロバイダー、4種の主要LLM APIプロトコルを統合サポート
    - point: 5
      reason: 無料枠・ローカルモデル活用と自動フォールバック・複数APIキー切替により高可用性とコスト削減を実現
    - point: 4
      reason: GitHubスター8.1万超・ほぼ連日リリース（v6.19系）という極めて活発なOSS開発体制
    - point: 4
      reason: RTK/Headroomによる最大90%のトークン削減やDiscord/Telegram・音声入力・ブラウザセッション対応が充実
    - point: 3
      reason: Web管理UI・デスクトップトレイアプリ・VS Code/JetBrains連携により導入と設定変更が容易
  minus_points:
    - point: -4
      reason: Anthropic公式モデルが無料になるわけではなく、回答品質やツール実行精度は接続先プロバイダーに依存
    - point: -3
      reason: AGPL-3.0-onlyライセンスのため、改変版をネットワークサービスとして公開する際の法的制約が大きい
    - point: -3
      reason: UI・ドキュメントは英語中心で日本語サポートがなく、SOC2/ISO27001等の企業向け認証は未取得
    - point: -2
      reason: 各プロバイダーの無料枠制限・規約変更の影響を受けやすく、最適なモデルルーティング調整に手間がかかる
  summary: 圧倒的な対応範囲と信頼性機能を備えた無料OSSゲートウェイだが、モデル品質は接続先に依存するため用途に応じた選定が必要
links:
  github: https://github.com/Alishahryar1/free-claude-code
videos:
  youtube: https://youtu.be/18ez0BzVsps
  youtube_shorts: https://youtu.be/IUpo1NaFb10
relationships:
  related_tools:
    - Claude Code
    - 9router
    - FreeLLMAPI
    - LiteLLM
    - Portkey
---

# **Free Claude Code 調査レポート**

## **1. 基本情報**

* **ツール名**: Free Claude Code（略称: FCC）
* **ツールの読み方**: フリー クロード コード
* **開発元**: Ali Khokhar (`Alishahryar1`) / オープンソースコミュニティ（AGPL-3.0-only）
* **公式サイト**: [https://github.com/Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)
* **関連リンク**:
  * GitHub: [https://github.com/Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)
* **カテゴリ**: AIゲートウェイ
* **概要**: Free Claude Code（FCC）は、Claude Code、Codex、OpenCode、Clineなど12種類のAIコーディングハーネスからのAPIリクエストをローカルで受け取り、61種類のクラウド／ローカルLLMプロバイダーへ変換・ルーティングするオープンソースのローカルプロキシサーバーです。Anthropic Messages、OpenAI Chat Completions、OpenAI Responses、Geminiの4つのAPI形式に双方向対応し、ストリーミング・ツール呼び出し・拡張思考（interleaved thinking）を維持したまま無料枠やローカルモデルを活用できます。なお、Anthropicとは無関係の独立したOSSプロジェクトであり、Claude公式モデル自体を無料で提供するものではありません。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIコーディングエージェント（特にClaude Code等）の普及により、エージェントループ内で大量のトークンが消費され、個人開発者や小規模チームにとってAPI従量課金コストやサブスクリプション枠の枯渇が大きな障壁となっています。また、特定プロバイダーのレート制限や障害によって開発セッションが中断される問題や、ツールごとに異なるAPI形式・設定を個別管理する煩雑さも課題です。
* **想定利用者**: 個人開発者、OSSコントローラー、プロトタイピングを行うAIエンジニア、複数プロバイダーやローカルLLMを柔軟に使い分けたい開発チーム。
* **利用シーン**:
  * Claude Codeの操作体験やワークフローを維持したまま、NVIDIA NIMやOpenRouterの無料枠・Ollamaのローカルモデルへ切り替えて開発コストを抑える。
  * メインモデルのレート制限・障害発生時に、設定済みのフォールバックモデルや複数APIキーへ自動で切り替えて作業を継続する。
  * 外出先からDiscordやTelegramのメッセージ・音声メモ（Whisper／NVIDIA NIM文字起こし）経由でコーディングタスクを実行する。
  * VS Code、JetBrains、Claude Desktop、Codex Appなどのデスクトップ／IDEクライアントから統一されたローカルゲートウェイ経由で多様なモデルを呼び出す。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["CLI・IDE・チャットで指示"]
    F["コード変更と結果を確認"]
  end
  subgraph Harness["コーディングハーネス"]
    B["ツール定義付きAPI要求を送信"]
    E["SSEストリームで応答とツール実行"]
  end
  subgraph FCC["Free Claude Code (FCC)"]
    C["API形式を変換・モデル選択"]
    D["フォールバック制御と応答変換"]
  end
  subgraph Provider["LLMプロバイダー"]
    P["推論とツール呼び出しを生成"]
  end
  A --> B
  B --> C
  C --> P
  P --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがClaude Codeなどのハーネスから作業を指示すると、ハーネスはローカルのFCCサーバーへリクエストを送信します。FCCがプロトコル変換とルーティング（必要に応じてフォールバックやトークン最適化）を行って接続先LLMプロバイダーへ転送し、ストリーミング応答をハーネス互換形式へ戻してユーザーへ返却します。

## **3. 主要機能**

* **12種類のコーディングハーネス統合**: Claude Code、Codex、Pi、OpenCode、Cline、Hermes、DeepSeek Harness、Grok Build、Muse Code、Aider、Antigravity CLI、VS Code Chatを専用ランチャー（`fcc-claude` 等）や管理UIから接続できます。
* **4大LLM APIプロトコル相互変換**: Anthropic Messages（`/v1/messages`）、OpenAI Chat Completions（`/v1/chat/completions`）、OpenAI Responses（`/v1/responses`）、Gemini（`generateContent` / `streamGenerateContent`）の4形式すべてで、任意のモデルを呼び出せます。
* **61プロバイダー＋カスタムプロバイダー対応**: NVIDIA NIM、OpenRouter、Groq、Gemini、DeepSeek、Mistral、Bedrock、Vertex AI、Azure OpenAI、Ollama、LM Studio、llama.cppなどの主要・ローカルプロバイダーを標準搭載し、独自のOpenAI/Anthropic互換エンドポイントも追加できます。公式READMEでは無料枠の合算で月間13億トークン超（1.3B+ free tokens）の利用可能性が案内されています。
* **モデルティア・推論レベル（Reasoning）ルーティング**: Claude CodeのFable、Opus、Sonnet、Haiku各ティアを個別のバックエンドモデルへ割り当て可能で、推論強度（From client、Off、Low〜Max、Inherit）をグローバルまたはモデル単位で制御できます。
* **高可用性・自動フォールバック制御**: 自動リトライ、レート制限、同時実行数制御に加え、障害時のモデル／プロバイダー自動フォールバックおよびプロバイダーごとの複数APIキー（番号順・ドラッグ並べ替え対応）によるキー切替を備えています。
* **RTK・Headroomによるトークン消費削減**: インストーラーのオプションとしてRTKおよびHeadroomを統合でき、ツール出力等の圧縮・フィルタリングによって最大90%のトークン使用量削減を図れます。
* **Web管理UI・デスクトップトレイ常駐**: ブラウザ上のAdmin UIからプロバイダー設定、APIキー管理、モデル選択、接続テスト、IDE統合（VS Code／JetBrains／Claude Desktop／Codex App／DeepSeek Desktop）を一元管理でき、Windows/macOSではトレイ／メニューバーから起動・再起動できます。
* **ネイティブブラウザセッション**: OpenClawライクなブラウザUI上で、マルチハーネス・マルチモデルのコーディングセッションを直接操作できます。
* **モバイル連携（Discord / Telegram）と音声入力**: Discord／Telegram Bot経由でリモートからコーディングタスクを実行でき、`/stats`・`/stop`・`/clear`コマンドや、ローカルWhisper（CPU/CUDA）またはNVIDIA NIM ASRによる音声メモ入力に対応しています。
* **プロキシ認証と自己診断ツール**: ローカルプロキシをBearerトークンで保護するProxy Authentication機能や、環境・設定トラブルシューティング用の診断コマンド `fcc-doctor` を提供しています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Python 3.14とFastAPI／Uvicornをベースにした**ローカルファーストのクライアント・リバースプロキシ型アーキテクチャ**です。デフォルトでは `http://127.0.0.1:8082` で待受し、同一マシン上のCLI／IDE／デスクトップアプリからのリクエストを仲介します。
* **主要コンポーネントとデータフロー**:
  * `src/free_claude_code/api`: 4種のAPIプロトコル（Messages / Chat Completions / Responses / Gemini）およびAdmin UI向けエンドポイントを受け付ける入力層。
  * `src/free_claude_code/application`: モデル選択、フォールバック実行サービス、リクエストオーケストレーションを担当。
  * `src/free_claude_code/harnesses` & `cli/launchers`: 各コーディングハーネス（Claude Code等）の環境変数・設定注入および起動ラッパー。
  * `src/free_claude_code/providers`: 61種のクラウド／ローカルLLMプロバイダーおよびOAuthプロバイダー（OpenAI/ChatGPT、GitHub Copilot）のアダプター層。
  * `src/free_claude_code/messaging`: Discord（`discord.py`）、Telegram（`python-telegram-bot`）、音声文字起こし（ローカルWhisper／NVIDIA Riva）連携。
  * `src/free_claude_code/config` / `core` / `runtime`: 設定永続化（SQLAlchemy、`~/.fcc/`）、ログ（Loguru）、プロキシ認証、ランタイム制御。

```mermaid
flowchart TB
  subgraph Clients["クライアント層"]
    CLI["CLIハーネス (Claude Code・Codex等)"]
    IDE["IDE・デスクトップ (VS Code・JetBrains等)"]
    Mobile["モバイル (Discord・Telegram・音声)"]
    Browser["ネイティブブラウザセッション"]
  end

  subgraph Core["Free Claude Code ローカルプロキシ (FastAPI)"]
    API["API入口層 (Messages・Chat・Responses・Gemini)"]
    Opt["トークン最適化 (RTK・Headroom)"]
    Router["ルーティング・フォールバック制御"]
    Trans["プロトコル・思考履歴・ストリーム変換"]
    Admin["Admin UI・設定管理 (SQLAlchemy)"]
  end

  subgraph Backends["上流LLMプロバイダー層"]
    FreeCloud["無料枠API (NVIDIA NIM・OpenRouter等)"]
    PaidOAuth["有料API・OAuth (Anthropic・OpenAI等)"]
    Local["ローカルLLM (Ollama・LM Studio・llama.cpp)"]
  end

  CLI --> Opt
  Opt --> API
  IDE --> API
  Mobile --> API
  Browser --> API
  API --> Router
  Admin --> Router
  Router --> Trans
  Trans --> FreeCloud
  Trans --> PaidOAuth
  Trans --> Local
```

* **特筆すべき要素技術**:
  * **双方向SSEストリーミング・ツール呼び出し変換**: Anthropic、OpenAI、Gemini間で異なるツール呼び出しスキーマ、推論（thinking）ブロック、署名付きリプレイ情報を保持しつつServer-Sent Events（SSE）ストリームをリアルタイム変換します。
  * **厳格なPython品質基盤**: `requires-python = "==3.14.10"` を採用し、パッケージ管理に `uv`、型検査に `pyrefly`（`all` プリセット）、リンター／フォーマッタに `ruff`、テストに `pytest` / `pytest-playwright` を導入しています。
  * **利用規約準拠（ToS friendly）方針**: 各プロバイダーの利用規約を尊重する設計を掲げ、規約上許可されなくなった連携は削除する方針をとっています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: macOS、Linux、Windows（PowerShell）。
  * ランタイム: インストーラーが `uv` および Python 3.14 環境を自動セットアップ（Windows PowerShellでは実行ポリシーバイパス対応済み）。
  * アカウント: FCC自体はアカウント不要。利用したいLLMプロバイダー（例: NVIDIA NIM、OpenRouter等）のAPIキー、またはOllama等のローカルLLMサーバーが必要。
* **インストール/導入**:

  ```bash
  # macOS / Linux
  curl -fsSL "https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.sh" | sh
  ```

  ```powershell
  # Windows PowerShell
  & ([scriptblock]::Create((irm "https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.ps1")))
  ```

  インストール時のプロンプトで、利用するコーディングエージェント（1つ以上）と、オプションのRTK／Headroomトークン最適化を選択します。ローカルWhisper音声認識を利用する場合は `--voice-local`（Windowsは `-VoiceLocal`）を付けて実行します。

* **初期設定**:
  1. Windows／macOSはデスクトップまたはスタートメニュー／アプリケーションから **Free Claude Code** を起動。Linuxはターミナルで `fcc-server` を実行。
  2. 起動時に開くAdmin UIの **Providers** から利用するプロバイダー（例: NVIDIA NIM）を開き、取得したAPIキー（環境変数・プレースホルダー例: `<YOUR_NVIDIA_NIM_API_KEY>`）を保存。
  3. **Model Config** で `MODEL`（デフォルト例: `nvidia_nim/nvidia/nemotron-3-ultra-550b-a55b`）を選択し、必要に応じて **Fallback Models** を追加して **Apply** をクリック。
  4. ローカルプロキシを保護する場合はAdmin UIで **Proxy Authentication** を有効化。
* **クイックスタート**:

  ```bash
  # Claude CodeをFCC経由で起動
  fcc-claude

  # その他の主要ハーネス
  fcc-codex
  fcc-opencode
  fcc-cline
  fcc-aider
  ```

  直接APIを呼び出す場合は、OpenAI互換クライアントのベースURLに `http://127.0.0.1:8082/v1`、Anthropic／Geminiクライアントに `http://127.0.0.1:8082` を指定します。

  ```bash
  # 動作確認（Anthropic Messages互換エンドポイント）
  curl http://127.0.0.1:8082/v1/messages \
    -H "Content-Type: application/json" \
    -d '{
      "model": "nvidia_nim/nvidia/nemotron-3-ultra-550b-a55b",
      "max_tokens": 1024,
      "messages": [{"role": "user", "content": "Hello!"}]
    }'
  ```

  アップデートは `fcc-update`、問題診断は `fcc-doctor` で実行できます。

## **6. 特徴・強み (Pros)**

* **圧倒的な対応ハーネス・プロバイダー・API数**: 12のコーディングエージェント、61のLLMプロバイダー、4つのAPIプロトコルを単一のローカルプロキシで網羅しており、エージェントとモデルのロックインを完全に解消できます。
* **停止しないための信頼性設計**: 自動リトライ、同時実行制御、レート制限、モデル／プロバイダー単位の自動フォールバック、複数APIキーのローテーションが組み込まれており、無料枠特有のレート制限や障害に強い運用が可能です。
* **高いトークン効率**: RTKとHeadroomのオプション統合により最大90%のトークン削減が見込めるため、無料枠の寿命を延ばすだけでなく有料API利用時のコスト圧縮にも有効です。
* **ローカルファーストかつ豊富な操作チャネル**: ターミナルだけでなく、ブラウザセッション、VS Code／JetBrains／Claude Desktop、Discord／Telegram（音声対応）まで一貫して扱え、プライバシー重視の完全ローカル構成（Ollama／LM Studio／llama.cpp）にも対応します。
* **極めて活発なメンテナンス**: 2026年1月のリポジトリ公開から1年未満でGitHubスター8.1万超・フォーク1.2万超を獲得し、`v6.19.x` 系で週次〜日次レベルの修正・改善が続いています。

## **7. 弱み・注意点 (Cons)**

* **名称への誤解とモデル品質のトレードオフ**: ツール名は「Free Claude Code」ですが、AnthropicのClaude Opus／Sonnet自体が無料で使えるわけではありません。実際のコーディング精度・ツール呼び出し安定性は、選択した代替モデルや無料枠プロバイダーの性能に依存します。
* **プロバイダー規約・無料枠の変動リスク**: 無料トークン枠やレート制限は各プロバイダーの裁量で変更・終了されます。またOAuth連携や無料プランの利用条件（個人・対話利用限定など）をユーザーが把握して遵守する必要があります。
* **AGPL-3.0-onlyライセンスの制約**: 個人・社内利用の範囲では柔軟ですが、FCCを改変して外部ユーザー向けネットワークサービスとして提供する場合、改変ソースコードの公開義務が発生するため商用再配布・SaaS化には注意が必要です。
* **日本語対応・エンタープライズ機能**: Admin UI、README、エラーメッセージ、Issueコミュニティは英語中心で日本語ローカライズはありません。またSSO/SAML、監査ログエクスポート、SOC2等の法人向けコンプライアンス機能も備えていません。
* **ローカル実行環境と最新Python要件**: ソースから運用・カスタマイズする場合、`Python 3.14.10` と `uv` が要求されます。またローカルWhisperを使う場合はPyTorch等の大容量依存関係が必要になります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版（唯一の提供形態）** | 無料 | AGPL-3.0-onlyライセンス。全機能（12ハーネス、61プロバイダー、Admin UI、フォールバック、Discord/Telegram連携）を無料で利用可能。 |
| **外部LLMプロバイダー利用料** | 各社規定（無料枠〜従量課金） | NVIDIA NIMやOpenRouterの無料枠・ローカルLLMなら$0。有料API（Anthropic、OpenAI、DeepSeek等）やOAuthサブスクを利用する場合は各社へ直接支払い。 |

* **課金体系**: FCC本体に課金プランや有料上位版はありません。コストは接続先LLMプロバイダーの無料枠／従量課金／既存サブスクリプションのみです。
* **無料トライアル**: OSSとして無期限・無料で利用可能です。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト／リポジトリでは特定の法人導入事例は公開されていません。
* **導入事例**: 法人事例の公開はないものの、GitHubスター81,100超・フォーク12,500超という規模から、個人開発者、スタートアップ、OSSメンテナーを中心にAIコーディングエージェントのコスト削減・マルチモデル切替基盤として広く利用されています。
* **対象業界**: ソフトウェア開発、AIエンジニアリング、研究・プロトタイピング分野。特に個人開発・スタートアップ・教育用途での採用が目立ちます。

## **10. サポート体制**

* **ドキュメント**: GitHubの [README.md](https://github.com/Alishahryar1/free-claude-code#readme) に、クイックスタート、61プロバイダーの設定一覧、API直接利用例、Discord／Telegram／音声メモ設定、アップデート・アンインストール手順が網羅的に記載されています。
* **コミュニティ**: [GitHub Issues](https://github.com/Alishahryar1/free-claude-code/issues) でバグ報告や機能要望が活発に行われており（オープンIssue約520件）、診断コマンド `fcc-doctor` の出力を添付して報告する運用が整っています。`MAINTAINERS.md` によりメンテナーの担当領域も公開されています。
* **公式サポート**: 商用ツールではないためSLA付きのメール・チャット・電話サポートはありません。対応言語は原則英語です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: ローカルの `http://127.0.0.1:8082` で以下4つのAPI仕様を同時公開しており、SDKや既存クライアントからそのまま利用できます。
  * Anthropic Messages: `POST /v1/messages`
  * OpenAI Chat Completions: `POST /v1/chat/completions`
  * OpenAI Responses: `POST /v1/responses`
  * Gemini Generate Content: `POST /v1/models/{model}:generateContent` / `:streamGenerateContent?alt=sse`
  * モデル一覧: `GET /v1/models?view=messages`
* **外部サービス連携**:
  * **コーディングハーネス（12種）**: Claude Code、Codex、Pi、OpenCode、Cline、Hermes、DeepSeek Harness、Grok Build、Muse Code、Aider、Antigravity CLI、VS Code Chat
  * **IDE・デスクトップ**: VS Code、JetBrains（ACP経由）、Claude Desktop、Codex App、DeepSeek Harness Desktop
  * **チャット／音声**: Discord、Telegram、Whisper（ローカルCPU/CUDA）、NVIDIA NIM ASR
  * **トークン最適化**: RTK、Headroom
  * **LLMプロバイダー（61種）**: NVIDIA NIM、OpenRouter、Groq、OpenAI/ChatGPT（OAuth）、GitHub Copilot（OAuth）、Anthropic、Azure OpenAI、Google AI Studio / Vertex AI、Amazon Bedrock、DeepSeek、Mistral、xAI、Cloudflare Workers AI、Hugging Face、Cerebras、Ollama、LM Studio、llama.cpp ほか

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (`uv` / FastAPI環境)** | ◎ | 本ツール自体がPython 3.14 + `uv` 製で、拡張・コントリビューション・ローカル検証の親和性が極めて高い | Python 3.14.10を厳格に要求するため、古い環境とは分離が必要 |
| **Claude Code / Codex / OpenCode等のCLI** | ◎ | `fcc-claude` や `fcc-codex` 等の専用ランチャーが付属し、自動サーバー起動・モデルピッカー統合まで完備 | ハーネス本体のメジャー更新時に追従待ちが発生する場合がある |
| **VS Code / JetBrains IDE** | ◯ | Admin UIのIntegrationsカードからワンクリックで接続・切断でき、ネイティブのモデルピッカーで切替可能 | JetBrains連携は標準インストールパス・ローカルIDEが前提 |
| **OpenAI / Anthropic / Gemini SDK（各言語）** | ◯ | ベースURLをローカルの `8082` 番ポートに向けるだけで言語を問わず利用可能 | 一部プロバイダー固有の拡張パラメータは吸収・変換されない場合がある |
| **法人向けマルチテナント／Kubernetes運用** | △ | Proxy AuthenticationによりBearerトークン保護は可能 | 基本はローカル単一ユーザー向け設計であり、AGPL-3.0やSSO非対応が制約となる |

## **12. セキュリティとコンプライアンス**

* **認証**: デフォルトはローカルループバック（`127.0.0.1:8082`）での待受ですが、Admin UIから **Proxy Authentication（Bearerトークン認証）** を有効化してローカルプロキシへのアクセスを制限できます。Telegram Botでは、許可ユーザーID（Allowed Telegram User ID）が設定されるまで全ユーザーを無視するフェイルクローズ設計が採用されています（v6.19.80）。Discord／Telegram連携では許可チャンネル・許可ユーザー・操作可能な絶対パス（Allowed Directory）の指定が必須です。
* **データ管理**: 設定・プロバイダーAPIキー・セッション情報はローカルの `~/.fcc/`（SQLAlchemy）に保存されます。FCC自体のクラウドサーバーやテレメトリ中継は介さず、プロンプト・コードは直接ユーザーが設定したLLMプロバイダー（またはローカルLLM）へ送信されます。したがって、データの保存場所・学習利用の有無・暗号化基準は接続先プロバイダーのプライバシーポリシーに従います。
* **準拠規格**: OSSプロジェクトのため、ISO 27001、SOC 2、GDPR DPA、ISMAP等の第三者認証は取得していません。機密コードベースを扱う場合は、社内規定で許可されたプロバイダーまたは完全ローカルモデル（Ollama／LM Studio／llama.cpp）のみを接続先に限定する必要があります。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 初期のCLIプロキシ型OSSと異なり、現在は洗練された **Web Admin UI**、**Windows/macOSデスクトップトレイアプリ**、**ネイティブブラウザセッション**、Claude Codeの `/model` ピッカー統合まで備えており、設定ファイルを直接編集しなくてもAPIキー追加・ドラッグ並べ替え・接続テスト・IDE連携が完結します。
* **学習コスト**: 単一プロバイダー（例: NVIDIA NIMやOllama）で起動するだけならインストーラーとAdmin UIだけで数分で完了します。一方、61プロバイダー間のモデル特性・ツール呼び出し適性・推論強度（effort）・フォールバック順序・RTK/Headroomの最適化を突き詰めるには一定の試行錯誤が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **ツール呼び出し対応モデルを優先選定**: コーディングエージェント用途では、長いシステムプロンプトとツール定義を正確に処理できるモデルを選び、ローカルモデルでは十分なコンテキスト長を確保する。
  * **複数プロバイダー＋複数APIキーのフォールバック構成**: 無料枠のレート制限や一時障害に備え、Admin UIの **Fallback Models** に別プロバイダーのモデルを順序付けして登録しておく。
  * **RTK・Headroomの併用**: 大規模リポジトリ探索や長いコマンド出力が頻発する場合、トークン最適化オプションを有効化してコンテキスト消費を抑える。
  * **不要な外部公開の回避と認証有効化**: 同一LAN等からアクセスさせる場合や複数ユーザーが触る端末では、必ず **Proxy Authentication** を有効化し、Telegram/Discord BotのAllowed Directoryを最小範囲に絞る。
* **陥りやすい罠 (Antipatterns)**:
  * **Claude本体と同等の精度を無料モデルに期待すること**: ツール実行が破綻しやすい小型モデルをメインにするとリトライが増えてかえって遅くなるため、モデル比較とティア別ルーティングを行う。
  * **サブスクリプション専用キーの誤用**: Kimi CodeやQwenCloud Coding Planなど、個人・対話利用限定で通常の従量APIとエンドポイントが異なるキーを混同しない。
  * **機密コードを無料枠クラウドへ無警戒に送信すること**: 無料枠プロバイダーは入力データをモデル改善に利用する規約の場合があるため、業務・機密コードでは学習オプトアウト済みAPIまたはローカルLLMを選択する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/OpenSourceeAI` 等）、技術ブログ／メディア解説（Medium、daily.dev、YouTubeレビュー）、GitHubコミュニティ動向。なお、G2、Capterra、ITreviewには本ツールの製品レビュー登録は確認されていません。
* **総合評価**: 正式なレビュースコアサイトの評価はないが、GitHubスター **81,122** / フォーク **12,503**（2026年12月時点）とコミュニティの支持は非常に高い。
* **ポジティブな評価**:
  * Claude Codeのトークン消費による高額課金を回避しつつ、お気に入りのCLI・IDE体験をそのまま使い続けられる点が高く評価されている（Reddit・Medium・YouTube解説より要約）。
  * NVIDIA NIM、OpenRouter無料枠、DeepSeek、Ollamaなど多様なプロバイダーへ簡単に切り替えられ、自動フォールバックやトークン圧縮フィルター（RTK／Headroom）によって無料枠の制限下でも開発が止まりにくい点が好評（Redditより要約）。
  * 当初の単純なClaude Code向けプロキシから、複数ハーネス・ブラウザセッション・音声入力まで急速に進化している開発スピードが注目されている（GitHub・Redditより要約）。
* **ネガティブな評価 / 改善要望**:
  * 「Free Claude Code」という名前からAnthropicのClaude Opus／Sonnetが無料で使えると誤解するユーザーが多く、実際には代替モデルの性能に依存する点への注意喚起が目立つ（YouTubeレビュー・技術ブログより要約）。
  * 代替・無料モデルのツール呼び出し精度や複雑な指示追従性は、Anthropic公式モデルと比較すると差が出るケースがある点が弱点として挙げられている（技術メディア・解説記事より要約）。
  * 無料枠プロバイダー側のレート制限や仕様変更が頻繁に起こるため、定期的なモデル選定の見直しや `fcc-update` による追従が必要になる（コミュニティ解説より要約）。
* **特徴的なユースケース**:
  * 高難度な設計タスクだけAnthropicやOpenAI等の有料モデルを使い、定型的なコード調査・リファクタリング・テスト作成はNVIDIA NIMやローカルOllamaへ逃がすハイブリッド運用。
  * Telegram／Discordの音声メモを使い、移動中に自宅マシンのコーディングエージェントへタスクを投げるリモート開発ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-19**（v6.19.85）: 型チェッカー **Pyrefly** の `all` プリセットを有効化し、新規の型エラーをCIでブロックする厳格な品質ゲートを導入。
* **2026-12-18**（v6.19.84）: `disable_parallel_tool_use` パラメータをOpenAI ChatおよびResponsesの上流プロバイダーへ転送するよう改善。
* **2026-12-18**（v6.19.83）: `web_fetch` でSVG内のtitle要素をページタイトルとして誤取得しないよう修正。
* **2026-12-18**（v6.19.82）: Hermesインストール後にbinディレクトリをPATHへ自動追加するよう修正。
* **2026-12-16**（v6.19.81）: プロバイダー試行ログに選択されたAPIキー番号を記録するよう改善し、複数キー運用のデバッグ性を向上。
* **2026-12-14**（v6.19.80）: セキュリティ強化として、許可ユーザーIDが設定されるまでTelegramの全ユーザーからのアクセスを無視する動作に修正。
* **2026-12-13**（v6.19.77 / v6.19.74）: Claude CodeからのサーバーサイドAutoモードチェック要求に対応し、OpenAI Chat SDKでのストリーミングツール呼び出しと推論リプレイを修正。
* **2026-11-30**（v6.19.63 / v6.19.59）: AntigravityのGemini `sessionId` と `XHIGH` 思考レベル、およびGoogleのskip-validator署名を受理するよう改善。
* **2026-11-21**（v6.19.42〜v6.19.45）: 型検査ツールをPyreflyへ移行し、厳格モードおよび明示的 `Any` の拒否ルールを導入。
* **2026-11-06**（v6.19.0）: Chat Completions入力（ingress）およびネイティブGemini出力（egress）を追加し、4大APIの相互運用性を強化。
* **2026-10-25**（v6.18.0 / v6.18.1 / v6.17.0）: ネイティブのAntigravity CLI統合とAdmin UI管理機能、および既存トランスポートを横断するGemini生成API入力を追加。

(出典: [GitHub Releases](https://github.com/Alishahryar1/free-claude-code/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Free Claude Code | 9router | FreeLLMAPI | LiteLLM | Portkey |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 複数LLMプロバイダー統合 | ◎<br><small>61種＋カスタム対応</small> | ◯<br><small>無料・有料・サブスク対応</small> | ◯<br><small>無料枠中心に統合</small> | ◎<br><small>100種以上対応</small> | ◎<br><small>250種以上のLLM対応</small> |
| **基本機能** | コーディングハーネス直接統合 | ◎<br><small>12種＋専用ランチャー／IDE接続</small> | ◯<br><small>CLI・IDE向けローカル連携</small> | △<br><small>OpenAI互換API経由中心</small> | △<br><small>汎用プロキシとして利用</small> | △<br><small>汎用ゲートウェイとして利用</small> |
| **基本機能** | 無料枠・ローカルモデル活用 | ◎<br><small>NVIDIA NIM・Ollama等標準対応</small> | ◎<br><small>無料枠・ローカル運用に特化</small> | ◎<br><small>無料API集約に特化</small> | ◯<br><small>設定次第で利用可能</small> | ◯<br><small>設定次第で利用可能</small> |
| **信頼性・最適化** | フォールバック・キー切替 | ◎<br><small>モデル＋番号付きキー自動切替</small> | ◯<br><small>自動切替に対応</small> | ◯<br><small>レート制限回避に対応</small> | ◎<br><small>リトライ・ルーティング充実</small> | ◎<br><small>エンタープライズ級の冗長制御</small> |
| **独自機能** | トークン削減・チャット／音声 | ◎<br><small>RTK/Headroom・Discord/Telegram・音声</small> | △<br><small>ゲートウェイ機能中心</small> | ×<br><small>API集約に特化</small> | ×<br><small>プロキシ・管理機能中心</small> | ×<br><small>観測性・ガードレール中心</small> |
| **エンタープライズ** | SSO・監査・ガバナンス | ×<br><small>ローカル単一ユーザー向け</small> | ×<br><small>個人・開発者向け</small> | ×<br><small>個人・実験用途向け</small> | ◎<br><small>SSO・RBAC・コスト管理</small> | ◎<br><small>SOC2・ガードレール・監査対応</small> |
| **ライセンス・料金** | OSS／無料利用 | ◎<br><small>完全無料 (AGPL-3.0-only)</small> | ◎<br><small>無料OSS</small> | ◯<br><small>OSS無料／年額$19版あり</small> | ◯<br><small>OSS無料／Enterprise有料</small> | ◯<br><small>OSS無料／クラウド有料</small> |
| **非機能要件** | 日本語対応 | ×<br><small>UI・ドキュメントとも英語</small> | ×<br><small>英語中心</small> | ×<br><small>英語中心</small> | △<br><small>一部記事はあるが公式は英語</small> | ×<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Free Claude Code** | AIコーディングハーネス特化の多機能ローカルAIゲートウェイ | 12ハーネス・61プロバイダー・4種API、Admin UI、RTK/Headroom、Discord/Telegram・音声連携まで網羅 | AGPL-3.0制約、法人向けガバナンス・SSO非対応、英語のみ | 個人・小規模チームでClaude Code等のコーディングエージェントを柔軟・低コストに運用したい場合 |
| **9router** | 開発者向けの軽量ローカルAIルーター／ゲートウェイ | シンプルな構成で無料枠・サブスク・ローカルLLMを切り替えやすい | 周辺機能（トークン圧縮・モバイル音声・ブラウザセッション等）はFCCより限定的 | 最小限のローカルルーター構成を手軽に導入したい場合 |
| **FreeLLMAPI** | 各種無料LLM API枠を1つの窓口へ集約するAIゲートウェイ | 無料枠のプロトタイピングや実験用途にすぐ使える | コーディングハーネス固有の統合機能や高度な運用機能は少ない | APIレベルで複数プロバイダーの無料枠を手早く試したい場合 |
| **LiteLLM** | 100種以上のLLMを統一インターフェース化する定番OSSプロキシ | 本番運用を見据えたSDK／プロキシ、予算管理、RBAC、SSO対応 | コーディングハーネス専用ランチャーやRTK/音声連携は持たない | 企業・プラットフォームチームが社内共通のAIゲートウェイを構築・管理したい場合 |
| **Portkey** | 観測性・ガードレールに強いエンタープライズAIゲートウェイ | 250種以上のLLM対応、ログ分析、キャッシュ、コンプライアンス機能が充実 | 個人で無料枠をやりくりしてClaude Codeを動かす用途にはオーバースペック | 本番AIアプリケーションの品質監視・ガバナンス・信頼性管理を最優先する場合 |

## **18. 総評**

* **総合的な評価**:
  * Free Claude Code（FCC）は、AIコーディングエージェント時代の「コストとロックイン」という切実な課題に対し、ローカルプロキシという明快なアーキテクチャで極めて完成度の高い解を提示しているOSSです。単なるAnthropic→OpenAI変換にとどまらず、12ハーネス・61プロバイダー・4種API・自動フォールバック・トークン最適化・モバイル音声連携まで統合し、8.1万スター超と日次レベルの更新速度に裏打ちされた実用性を備えています。一方で、Claude公式モデルが無料になるわけではなく、AGPL-3.0の制約や企業向け認証の欠如もあるため、用途を見極めた導入が重要です。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・OpenCode・Clineなどを日常的に使い、API課金コストやレート制限を抑えたい個人開発者・OSS開発者・スタートアップ。
  * 複数のLLMプロバイダーやローカルモデル（Ollama／LM Studio／llama.cpp）を同一ワークフローで比較・併用したいAIエンジニア。
  * 外出先からDiscord／Telegramやブラウザ経由で開発エージェントを操作したい開発者。
* **選択時のポイント**:
  * **個人・開発環境でコーディングエージェントを快適かつ低コストに回す**ならFCCが最有力候補となります。
  * 一方、**全社共通のAPIゲートウェイやSSO・監査・予算管理・SOC2準拠が必須なエンタープライズ本番環境**では、[LiteLLM](/reports/litellm/) や [Portkey](/reports/portkey/) などの法人向け機能を備えたゲートウェイを選択するのが適切です。
