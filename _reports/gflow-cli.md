---
title: gflow-cli 調査レポート
tool_name: gflow-cli
tool_reading: ジー・フロー・シー・エル・アイ
category: AI画像生成
developer: Flavio Oliva (ffroliva)
official_site: https://ffroliva.github.io/gflow-cli/
date: '2026-09-26'
last_updated: '2026-12-28'
tags:
  - オープンソース
  - 生成AI
  - 画像生成
  - 動画生成
  - CLI
  - MCP
description: コマンドライン・41のMCPツール・OpenAI互換画像APIからGoogle Flow（Veo 3.1, Omni, Nano Banana）を操作するPython製CLIツールおよびMCPサーバー。
quick_summary:
  has_free_plan: false
  is_oss: true
  starting_price: 無料 (ツール自体はMITライセンスで無料だが、動画生成時はGoogle Flowのクレジットを消費)
  target_users:
    - 開発者
    - AIエージェント利用者
    - クリエイター
  latest_highlight: v0.124.0でElevenLabs TTSプロバイダー対応およびMCPバックグラウンドジョブのSEP-2663タスク化を実装（2026年12月）
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 5
      reason: Google Flow（Veo 3.1, Omni, Nano Banana）をCLI・MCP・OpenAI互換画像APIから自動化できる稀有なツール
    - point: 5
      reason: 41のMCPツール・公式MCP Registry登録・Claude Codeプラグイン・`--no-spend`課金ロックを備え、AIエージェント連携が非常に強力
    - point: 5
      reason: 直接HTTP通信＋ヘッドレスreCAPTCHA発行、クレジット保護（`charged`フィールド・`--max-credits`・`reconcile`）、高頻度リリース（v0.124.0）
  minus_points:
    - point: -5
      reason: 非公開APIとUI自動操作に依存しており、Googleの仕様変更やモデル廃止の影響を受けやすい
    - point: -5
      reason: 非公式ツールのため、Googleの利用規約（ToS）上のリスクをユーザーが負う必要がある
  summary: 41のMCPツールと直接HTTP通信・厳格なクレジット保護機構を備えた強力なGoogle Flow自動化基盤だが、非公式ツール特有のToS・仕様変更リスクには留意が必要。
links:
  github: https://github.com/ffroliva/gflow-cli
  deepwiki: https://deepwiki.com/ffroliva/gflow-cli
  documentation: https://ffroliva.github.io/gflow-cli/docs/
relationships:
  related_tools:
    - Open Generative AI
    - Suno MCP
    - ElevenLabs
    - GFlow4AI
---

# **gflow-cli 調査レポート**

## **1. 基本情報**

* **ツール名**: gflow-cli（別称: `gflow`）
* **ツールの読み方**: ジー・フロー・シー・エル・アイ
* **開発元**: Flavio Oliva (ffroliva)（Googleとは無関係の独立プロジェクト）
* **公式サイト**: [https://ffroliva.github.io/gflow-cli/](https://ffroliva.github.io/gflow-cli/)
* **関連リンク**:
  * GitHub: [https://github.com/ffroliva/gflow-cli](https://github.com/ffroliva/gflow-cli)
  * DeepWiki: [https://deepwiki.com/ffroliva/gflow-cli](https://deepwiki.com/ffroliva/gflow-cli)
  * ドキュメント: [https://ffroliva.github.io/gflow-cli/docs/](https://ffroliva.github.io/gflow-cli/docs/)
  * MCP Registry: `io.github.ffroliva/gflow-cli`
* **カテゴリ**: AI画像生成
* **概要**: Google Flow（動画生成モデル Veo 3.1・Omni 1.2 Flash、画像生成モデル Nano Banana 2.1・2 Lite・3）をコマンドラインやAIエージェントから操作するためのPython製CLIツール兼MCPサーバーです。最新版のv0.124.0（2026年12月27日リリース）時点では、70以上のCLIコマンドと41のMCPツール、さらにOpenAI互換の画像生成エンドポイント（`gflow serve`）を備え、Claude Code、Claude Desktop、Cursor、VS Code、Codex等から直接利用できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: Google FlowのWeb UIにおける手作業の負担を排除し、複数プロンプトのバッチ処理、長尺動画・複数シーンのパイプライン化、およびAIエージェントによる自律生成を「クレジットを安全に管理した状態」で実現する。
* **想定利用者**: AIによる動画・画像生成を自動化・パイプライン化したい開発者、AIエージェント利用者（Claude Code / Cursor / Codex等）、クリエイター。
* **利用シーン**:
  * テキスト・JSONマニフェスト（`gflow run`）や映画構成ファイル（`gflow movie run`）を用いた、画像・動画・音声・字幕の一括生成パイプライン。
  * Claude Code、Claude Desktop、Cursor、VS Code、Antigravity、CodexからMCPサーバー経由で動画・画像を生成する自律ワークフロー（`--no-spend` で課金防止も可能）。
  * 一貫したキャラクター（顔・体・声）を `gflow character create` で定義し、`@Name` メンションで複数ショットに登場させる動画制作。
  * `gflow serve` を起動してOpenAI互換API（`POST /v1/images/generations`・`/v1/images/edits`）として既存アプリから呼び出す運用。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["プロンプト・マニフェストを作成"]
    F["生成メディア・消費クレジットを確認"]
  end
  subgraph Agent["AIエージェント / CLI"]
    B["gflow CLI / MCPツールを呼び出し"]
  end
  subgraph GFlow["gflow-cli 実行エンジン"]
    C["ルート判定・課金上限チェック"]
    E["結果を保存・ローカルカタログ記録"]
  end
  subgraph Flow["Google Flow / 外部API"]
    D["reCAPTCHA発行・生成リクエスト実行"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーまたはAIエージェントが `gflow` のCLIコマンドやMCPツールを呼び出すと、gflow-cliが実行ルート（直接HTTP＋ヘッドレスブラウザ／ヘッド付きUI）とクレジット上限を検証し、Google Flowや外部プロバイダー（Gemini API / ElevenLabs）で生成を実行してローカルカタログ（SQLite）および指定ストレージに保存します。

## **3. 主要機能**

* **動画生成（Veo 3.1 / Omni 1.2 Flash）**: `gflow video t2v | i2v | r2v | edit | extend`（または自動判別する `gflow video generate`）に対応。Omni 1.2 Flash（最大15秒・参照画像7枚）および Veo 3.1 Lite（最大8秒・参照画像3枚）をサポートし、開始・終了フレーム指定や動画編集（`video edit`）、8秒超への延長（`--segments N`）が可能。
* **画像生成・レイヤー分解（Nano Banana系）**: `gflow image t2i | i2i` で Nano Banana 2.1（`nano2`、参照10枚）、2 Lite（`nano2-lite`、参照3枚）、3（`nano3`、参照14枚）を利用可能。14種類のアスペクト比（クラシック5種＋ドロップダウン9種）、レイヤー分解（`gflow image layers`）、レイヤーSVG生成（`gflow image svg`）、編集可能なPowerPoint変換（`gflow image pptx`）に対応。オプションで `--provider gemini` によるGemini API経由の画像生成も選択可能。
* **アップスケール・エクスポート**: 動画の4K（対応アイテム）・1080p・GIF変換、画像の2K（Ultraプランでは4K・8K）アップスケールに対応。
* **一貫したキャラクターと参照管理**: `gflow character create` で顔・体・声の参照キャラクターを作成（自身の画像からの作成も無料対応）し、プロンプトから `@Name` で参照可能。
* **音声ナレーション・字幕・動画結合**: `gflow voice tts`（Edge TTS、Gemini、およびv0.124.0で追加されたElevenLabsプロバイダー）でナレーションを生成し、`gflow audio narrate`、`gflow video captions`（`.srt` 出力）、サーバーサイド結合（`gflow scene create`）、ローカルでのBGM・音声付き結合（`gflow video assemble`）まで完結。
* **バッチ処理・マルチシーン制作**: `gflow run`（`--resume` 再開対応のJSONバッチ）、`gflow movie run`（複数シーンのマニフェスト実行）、永続的なAgent-Mode指示カード（`gflow instructions`）、`gflow request-key`（正規化リクエストのSHA-256キー算出）を備える。
* **プロンプト書き換えツール**: `--tool creative-director`、`reverse-engineer`、`storyboard` の組み込みプロンプトツールおよびカスタムツールに対応。
* **エージェント駆動（41のMCPツール・OpenAI互換API）**: `gflow mcp run`（stdio）および `gflow serve`（Streamable HTTP + OpenAI互換画像API）を提供。公式MCP Registry登録済みで、SEP-2663バックグラウンドタスク（プロトコル `2026-07-28`）に対応。`gflow mcp setup` でClaude Desktop / Cursor / VS Code / Codex / Claude Code等を一括設定できる。
* **クレジット保護と診断・復旧**: `gflow mcp run --no-spend`（課金ツールを非登録化）、`--max-credits`（Flowの見積もりを用いた上限設定）、`--dry-run`、全エラーへの `charged: yes | no | maybe` / `next_action` / `remediation` 付与、保留ジョブを照合する `gflow reconcile`、診断コマンド `gflow doctor`・`gflow capabilities`・`gflow feedback` を搭載。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Client["利用元・クライアント"]
    CLI["CLI (70+ コマンド)"]
    MCP["AIエージェント (41 MCPツール / stdio・HTTP)"]
    OAI["OpenAI互換API利用アプリ"]
  end
  subgraph Core["gflow-cli コアエンジン"]
    Router["リクエスト正規化・ルート判定・課金保護"]
    Headless["直接HTTP + ヘッドレスChrome (reCAPTCHA発行)"]
    Headed["ヘッド付きUI操作 (Playwright / Patchright)"]
    Catalog["ローカルSQLiteカタログ・履歴管理"]
  end
  subgraph External["外部サービス・ストレージ"]
    FlowNew["flow.google.com (batchexecute)"]
    FlowOld["labs.google (aisandbox-pa)"]
    Providers["Gemini API / ElevenLabs / Edge TTS"]
    Storage["ローカル / S3 / MinIO / GCS"]
  end
  CLI --> Router
  MCP --> Router
  OAI --> Router
  Router -->|"計測済みシェイプ"| Headless
  Router -->|"未計測・UI限定操作"| Headed
  Headless --> FlowNew
  Headless --> FlowOld
  Headed --> FlowNew
  Headed --> FlowOld
  Router -->|"--provider 指定時"| Providers
  Router --> Catalog
  Router --> Storage
```

* **アーキテクチャ**: Python製のローカルファーストCLI/サーバー構成。従来の「すべてをヘッド付きブラウザでUI操作する方式」から進化し、**計測済みの画像・動画リクエストはヘッドレスChromeでreCAPTCHAトークンのみを取得して直接HTTPで送信**するハイブリッド構成（`GFLOW_CLI_BROWSER_VISIBILITY=auto` がデフォルト）を採用しています。
* **2つのFlowフロントエンド対応**: Googleの `labs.google`（`aisandbox-pa.googleapis.com`）から `flow.google.com`（`batchexecute` プロトコル）へのアカウント移行に対応し、アカウントに配信されるホストを自動判定してドライバーを切り替えます。
* **主要コンポーネントとデータフロー**:
  * **認証・ブラウザ層**: 初回のみ `gflow auth login --browser chrome` で実Chromeウィンドウからログイン。以降の生成時はヘッドレスまたはヘッド付き（`video edit`、`character create`、複数参照の `r2v` 等）でPlaywright（またはPatchright）が動作。
  * **ローカルデータ・ストレージ層**: 生成履歴・プロンプト・メタデータ・モデルカタログキャッシュをSQLiteデータベースに保存。出力ファイルはローカル（デフォルト `~/Downloads/gflow-cli`）または `GFLOW_CLI_STORAGE_URI` によりS3 / MinIO / GCSへ直接転送可能。
  * **MCP / HTTPサーバー層**: `gflow serve` はStreamable HTTPのMCPエンドポイントとOpenAI互換画像APIを提供し、セキュリティのため `GFLOW_CLI_MCP_INPUT_DIRS` および出力ディレクトリ以外のローカルファイル読み込みを拒否する。
* **特筆すべき要素技術**:
  * UI変更（セレクタドリフト）検知時は終了コード `23` で即時停止し、課金リクエストの自動再送を行わないことで二重課金を防止する。
  * Python 3.12〜3.14をサポート（`requires-python = ">=3.11,<3.15"`。3.11は2027年10月のEOL後に廃止予定）。ヘッドレスブラウザは `HeadlessChrome` をそのまま名乗り、デフォルトではIPローテーションやフィンガープリント偽装を行わない設計。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Google FlowへアクセスできるGoogleアカウント（動画生成にはクレジット消費を伴うため Google AI Pro / Ultra 等のプランを推奨）。
  * Python 3.12〜3.14（3.11は非推奨、3.15は `lz4` のwheel未提供のため未対応）および `uv`（推奨）。
  * 初回ログイン（`gflow auth login`）および一部UI限定コマンドのためのディスプレイ環境（LinuxサーバーではXvfb等）。
* **インストール/導入**:

  ```bash
  # 基本インストール（uv推奨。pip install gflow-cli も可）
  uv tool install gflow-cli

  # 機能別オプション依存の追加例
  # gflow-cli[tts]   : Edge TTSによる `voice tts`
  # gflow-cli[chain] : `video chain` / `assemble` / `captions`
  # gflow-cli[pptx]  : `image pptx`
  # 以降、アップグレードは `gflow update` で実行可能
  ```

* **初期設定とヘルスチェック**:

  ```bash
  # Googleアカウントで初回ログイン（実Chromeウィンドウが開く）
  gflow auth login --browser chrome

  # 状態確認（クレジット消費なし）
  gflow auth status
  gflow credits user
  gflow capabilities
  gflow models list
  gflow doctor

  # 検出されたAIエージェント（Claude Desktop / Cursor / VS Code / Codex等）へMCPを一括登録
  gflow mcp setup
  ```

* **クイックスタート**:

  ```bash
  # 画像生成（Nano Banana系・クレジット消費なし）
  gflow image t2i "a hot air balloon over Tokyo at sunrise" --out-file hero.png

  # 動画生成（Veo 3.1 / Omni）
  gflow video t2v "Slow cinematic push-in on a sunlit forest clearing" --aspect 16:9

  # キャラクター作成（自身の画像から作成する場合は無料）
  gflow character create --project <PROJECT_ID> --name "Aria" --image face.png --body-image body.png
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なMCP・エージェント対応**: 41のMCPツールがCLIとCIでパリティ検証されており、公式MCP Registry・Claude Codeプラグイン・Streamable HTTP・SEP-2663タスク・`gflow mcp setup` 一括登録・OpenAI互換画像APIまで網羅している。
* **直接HTTP通信による高速・省リソース化**: 計測済みの主要生成シェイプではブラウザをreCAPTCHAトークン発行のみに使い、ヘッドレスで直接HTTP送信するため、従来より高速かつ安定している。
* **厳格なクレジット・課金保護設計**: `--no-spend` による課金ツール無効化、`--max-credits` の上限チェック、`--dry-run`、二重課金防止、全エラーの `charged` / `next_action` 明示、`gflow reconcile` による照合が徹底されている。
* **制作パイプラインの一気通貫対応**: 単発の画像・動画生成にとどまらず、キャラクター一貫性、延長・結合、レイヤー分解・SVG/PowerPoint化、TTSナレーション（Edge / Gemini / ElevenLabs）、字幕（`.srt`）生成まで1ツールで完結する。
* **極めて活発な保守・実機検証**: v0.54.0以降の全リリースが実際のGoogle Flowに対してライブ検証されており、160件以上のリリースが継続的に公開されている。

## **7. 弱み・注意点 (Cons)**

* **利用規約（ToS）およびアカウントリスク**: 公式のGoogle Flow APIではなく非公開プロトコルとログイン済みセッションを自動操作する独立ツールであるため、Google側のポリシー変更やアカウント制限のリスクはユーザー責任となる。
* **Google側の仕様変更・モデル廃止への依存**: フロントエンド刷新やreCAPTCHA拒否（`PUBLIC_ERROR_UNUSUAL_ACTIVITY` 等）、モデルの廃止が発生するたびに追随アップデートが必要になる。
* **一部コマンドでのヘッド付き環境要件**: `video edit`、`character create`、複数参照の `r2v`、ドロップダウン比の画像生成など一部のUI限定操作は引き続きヘッド付きブラウザ（LinuxサーバーではXvfb等）を要する。また、ヘッドレスreCAPTCHA発行はWindowsの `flow.google.com` で実測されており、macOS・Linuxおよび `labs.google` 環境は未実測と公式ドキュメントに明記されている。
* **日本語情報・UIの限定的対応**: READMEには日本語版（`README.ja.md`）が用意されているものの、CLIのエラーメッセージや詳細ドキュメントの大半は英語中心である。
* **画像生成の日次クオータ・モデル差異**: 画像生成はクレジットを消費しない代わりに日次クオータ制限があり、レイヤー分解や一部高解像度アップスケールには有料Google AI / Ultraプランが必要となる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース (MIT)** | 無料 | CLI・MCPサーバー・OpenAI互換API自体の利用は無料（PyPI公開）。 |
| **Google Flow クレジット消費** | ユーザーアカウント依存 | 動画生成は自身のGoogleアカウントのFlowクレジットを消費。画像生成はクレジット不要（日次画像クオータを消費）、シーン結合は無料。 |
| **外部APIプロバイダー（任意）** | 従量課金（各社規約） | `--provider gemini`（画像）や `--provider elevenlabs` / Gemini（TTS）を指定した場合のみ、ユーザー自身のAPIキー（例: `process.env.ELEVENLABS_API_KEY`）経由で各社に課金。 |

* **課金体系**: ツール本体は無料。実行時のコストはGoogle Flowクレジット、または任意で指定した外部APIプロバイダー（Gemini / ElevenLabs）の従量課金に依存。
* **無料トライアル**: OSSのため不要（Google Flow側の利用枠に準拠）。

## **9. 導入実績・事例**

* **導入企業**: 個人・コミュニティ開発のオープンソースプロジェクトであり、特定の企業による公式導入事例は公開されていない。
* **導入事例**: 公式のクックブック（`docs/FIRST_VIDEO_RECIPE.md` 等）で「アバター＋デスク環境の生成→着席→音声ナレーション付きトーキングプレゼンター動画」といった制作レシピが公開されているほか、AIエージェント（Claude Code・Cursor等）と組み合わせたバッチ制作・プロトタイピングでの活用が報告されている。
* **対象業界**: 個人クリエイター、AIエンジニア、動画・コンテンツ制作パイプラインの検証チーム。

## **10. サポート体制**

* **ドキュメント**: 公式サイトおよびGitHubの `docs/` 配下に `USAGE.md`、`USER_GUIDE.md`、`BROWSER_MODES.md`、`ERRORS.md`、`ACCOUNT_SAFETY.md`、`COMPARISON.md`、`CONFIGURATION.md` 等の網羅的なドキュメントと日本語README（`README.ja.md`）を整備。ドキュメントサイトはWCAG 2.2 A〜AAAの自動チェックを通過している。
* **コミュニティ**: GitHub Issues / Discussions が主窓口。ローカルのインシデントバンドルからバグレポートを下書きする `gflow feedback` コマンドも用意されている。
* **公式サポート**: 個人開発のOSSのため企業向けSLA付きサポートはない（GitHub Sponsorsによる支援枠あり）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: CLI（70+コマンド）、MCPサーバー（41ツール、stdio / Streamable HTTP）、および `gflow serve` によるOpenAI互換画像API（`POST /v1/images/generations`、`POST /v1/images/edits`、`GET /v1/models`）。内部ではGoogle Flow（`flow.google.com` / `labs.google`）と通信。
* **外部サービス連携**: Claude Code（専用プラグイン・スキル）、Claude Desktop、Cursor、VS Code、Antigravity、Codex、S3 / MinIO / Google Cloud Storage（`GFLOW_CLI_STORAGE_URI`）、Gemini API（画像・TTS）、ElevenLabs（TTS）、Edge TTS（TTS）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **MCP対応エージェント (Claude Code, Cursor, VS Code, Codex等)** | ◎ | `gflow mcp setup` による一括設定、公式MCP Registry登録、Claude Codeプラグイン・スキル完備 | 課金事故を防ぐため、確認不要な環境では `--no-spend` の併用が推奨 |
| **OpenAI互換APIクライアント** | ◯ | `gflow serve` で画像生成・編集のOpenAI互換エンドポイントを直接利用可能 | 動画エンドポイントは計画中（#1365） |
| **Python / シェルスクリプト / CI** | ◎ | Python 3.12〜3.14対応、typed exit codes（`GFLOW_CLI_EXIT_CODES=2`）、`--json` 出力、`gflow request-key` 完備 | 非公開API依存のため仕様変更リスクあり。Python 3.15は未対応 |
| **クラウドストレージ (S3 / MinIO / GCS)** | ◯ | `GFLOW_CLI_STORAGE_URI` で生成物を直接オブジェクトストレージへ保存可能 | 事前認証情報（環境変数）の設定が必要 |
| **サーバーレス環境 (AWS Lambda等)** | × | Chromeブラウザと初回対話ログインが前提のため不向き | Linuxサーバー運用時は永続プロファイルとXvfb等が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: GoogleアカウントのローカルChromeセッション（`gflow auth login --browser chrome`）を使用。外部API利用時は環境変数（例: `process.env.ELEVENLABS_API_KEY`）で渡し、APIキーやナレーション本文はログ・エラーメッセージに含まれない設計。
* **データ管理**: 認証情報・生成履歴・プロンプトはローカルのSQLiteデータベースに保存。`GFLOW_CLI_HISTORY_PROMPTS=redacted` によるプロンプト非保存にも対応。v0.122.0以降、`gflow serve` は許可ディレクトリ（出力ディレクトリおよび `GFLOW_CLI_MCP_INPUT_DIRS`）外のローカルファイル読み取りを制限。v0.124.0ではエラー・デバッグファイル・ログからの署名付きURL・Bearerトークン・Cookie・reCAPTCHAトークンの除去が強化された。
* **準拠規格**: 独立したMITライセンスのOSSであり、SOC2・ISO27001等の企業向け認証は取得していない（なおリポジトリはOpenSSF Scorecardバッジ・SonarCloudカバレッジを公開、WebサイトはWCAG 2.2自動チェックに対応）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: `gflow <リソース> <操作>` の一貫したCLI体系に加え、全コマンドで `-o json|table|id` を統一サポート。`gflow --help --json` でコマンドツリーを機械可読形式で取得可能。
* **学習コスト**: CUIやMCPの基本に慣れた開発者であれば `uv tool install` → `auth login` → `mcp setup` の数分で導入可能。ただしモデル別制限（アスペクト比やヘッドレス／ヘッド付き条件）や終了コード体系の把握は必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * AIエージェントに連携する際、読み取り・確認専用環境では `gflow mcp run --no-spend` を使い、動画生成時は `--max-credits` で1回あたりの上限を設定する。
  * 複数クリップの連続実行前に `--dry-run` で計画を確認し、中断時は `gflow run --resume` や `gflow reconcile <id>` で二重課金を防ぎつつ復旧する。
  * キャラクターや参照画像は既存のローカルファイルまたは同一プロジェクト内のUUIDを再利用し、不要なクレジット消費を抑える。
* **陥りやすい罠 (Antipatterns)**:
  * GoogleのToSやレート制限を無視した大量連続リクエスト（`PUBLIC_ERROR_UNUSUAL_ACTIVITY` 等の一時制限やアカウントリスクの原因）。
  * エラー時の自動リトライをスクリプト側で無条件に行う（`charged: maybe` / `next_action: reconcile` のエラーは必ず状態確認を優先する）。
  * Python 3.15環境でインストールしようとする（`pyproject.toml` で `<3.15` が指定されているため、`uv` または3.12〜3.14を利用する）。
  * `uv tool install <ローカルパス>` をロックされたPlaywrightバージョン指定なしで実行する（未検証のPlaywrightが入り動作不全になることがある）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub（Star数・Fork数・Issues）、MCPディレクトリ（mcpservers.org・TensorBlock MCP Index等）、Reddit
* **総合評価**: GitHub Stars 2,626 / Forks 332 / Open Issues 80（2026年12月27日時点。2026年9月の228 Starsから約11.5倍へ急成長）
* **ポジティブな評価**:
  * Google Flow（Veo 3.1 / Omni / Nano Banana）をCLIおよびMCPからスクリプト化・自動化できる代表的ツールとして急速に支持が拡大している。
  * `charged` フィールドや `--no-spend`、`--max-credits` など、AIエージェントにクレジットを安全に扱わせる配慮が高く評価されている。
  * Claude CodeプラグインやCursor / VS Codeへのワンクリック・一括登録など、開発者体験（DX）が優れている。
* **ネガティブな評価 / 改善要望**:
  * Google Flow側のUI変更やreCAPTCHA拒否（`PUBLIC_ERROR_UNUSUAL_ACTIVITY`）によって失敗・停止するケースがIssueで継続的に報告されている。
  * 一部のUI操作（動画編集・キャラクター作成等）がヘッド付きブラウザ必須のままとなっており、サーバー環境での完全ヘッドレス化を求める声がある。
  * Webコントロールパネルやエージェントモードのバルク画像バッチ、動画のOpenAI互換エンドポイント等は計画中（Issue #1361 / #1364 / #1365）である。
* **特徴的なユースケース**:
  * MCP経由でコーディングエージェント（Claude Code等）からストーリーボード→キャラクター→動画生成→音声ナレーション→字幕・結合までを一貫自動化するワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-27 (v0.124.0)**: `gflow voice tts`（`gflow_voice_tts`）にElevenLabsプロバイダー（`--provider elevenlabs` / `--max-credits`）を追加。MCPプロトコル `2026-07-28` で `io.modelcontextprotocol/tasks` を宣言したクライアント向けにバックグラウンドジョブをSEP-2663タスク化。エラー・デバッグログからの署名付きURL/トークン除去を強化し、agent-onlyコンポーザーのreCAPTCHA拒否を `WafRejectionError`（終了コード10）として識別。
* **2026-12-25 (v0.123.0)**: 予期しないエラー時に例外クラス・フィンガープリントと `gflow feedback` 案内を表示するよう変更。`nano3` の `image i2i` で2〜5枚のキャプション付き参照画像を直接HTTPで送信可能に。
* **2026-12-23 (v0.122.0)**: `gflow serve` のローカル入力ファイル読み取りを許可ディレクトリ内に制限。保留ジョブの状態を照合する `gflow reconcile <id>` と、正規化リクエストのSHA-256キーを返す `gflow request-key` を追加。プロンプト履歴の取得（`gflow_show_media`）および `--env-file` 指定、Python 3.14サポートに対応。
* **2026-12-20 (v0.121.0)**: 新規DB作成時の同時実行による `database is locked` を解消、`gflow data download` で旧版ファイルを保持するよう改善。
* **2026-12-18 (v0.120.0)**: `gflow mcp setup` が引数なしで検出した全クライアント（Claude Desktop / Cursor / VS Code / Codex / Claude Code等）を一括設定し、`gflow` のフルパスを書き込むよう改善。
* **2026-12-13〜12-15 (v0.118.0〜v0.119.0)**: Gemini API画像プロバイダーを追加。`CHROME_BINARY` 環境変数に対応し、Playwrightピンを `>=1.66.0,<1.67.0` へ更新。クックブック（レシピページ）を公開。
* **2026-12-09〜12-10 (v0.116.0〜v0.117.0)**: Nano Banana 3（`nano3` / `nano-3`）画像モデル対応および単一リクエストでの画像レイヤー分解（`gflow image layers` / `gflow_decompose_image_layers`）を追加。
* **2026-11-25 (v0.107.0)**: `gflow serve` にOpenAI互換画像エンドポイント（`POST /v1/images/generations`）を実装。`flow.google.com` 上での動画編集（`gflow video edit` / `gflow_edit_video`）とローカル動画ファイルの延長（`gflow video extend`）に対応。
* **2026-11-19〜11-22 (v0.103.0〜v0.105.0)**: プロジェクトステータスをalphaからbetaへ昇格。`gflow media trash` / `restore`、`gflow audio narrate`、`gflow video assemble`、自身の画像からのキャラクター作成（`gflow character create --image`）を追加。
* **2026-11-15〜11-16 (v0.100.0〜v0.101.0)**: 入力から自動判別する `gflow image generate` / `gflow video generate`、`gflow --help --json`、全コマンド共通の `-o json|table|id` を導入。
* **2026-09-08ごろ**: Google Flowのアカウント移行（`flow.google.com`への移行）に伴い、新しいフロントエンド（batchexecute通信）へ対応するための改修が進行中・導入済み。
* **2026-09ごろ**: データのローカルカタログ機能（SQLiteデータベース）の導入・強化（`gflow data list`等）。
* **2026-09ごろ**: MCPサーバー機能の強化、特定の動作を無効化する `--no-spend` オプションの追加。

（出典: [GitHub Releases](https://github.com/ffroliva/gflow-cli/releases) / [CHANGELOG.md](https://github.com/ffroliva/gflow-cli/blob/develop/CHANGELOG.md) / [README](https://github.com/ffroliva/gflow-cli)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (gflow-cli) | Google Flow (公式Web UI) | GTAI-1/flow-mcp | ByteLandTechnology/flow-mcp | kodelyx/flow-agent |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 動画・画像・参照生成 | ◎<br><small>Veo 3.1/Omni/Nano Banana対応</small> | ◎<br><small>公式UIで直感操作</small> | ◯<br><small>対応</small> | ◯<br><small>対応</small> | △<br><small>t2v/i2v/t2i中心</small> |
| **拡張性** | CLI・MCP・HTTP API | ◎<br><small>CLI+41 MCP+OpenAI画像API</small> | ×<br><small>手動UIのみ</small> | ◯<br><small>MCP+ローカルWebパネル</small> | △<br><small>MCPのみ</small> | ◎<br><small>CLI+5 MCP+OpenAI互換API</small> |
| **安全性** | 課金ロック (`--no-spend`)・`charged`明示 | ◎<br><small>両対応＋`--max-credits`</small> | -<br><small>手動確認</small> | △<br><small>`max_credits`のみ</small> | ×<br><small>記載なし</small> | ×<br><small>記載なし</small> |
| **制作工程** | 動画延長・編集・TTS・結合 | ◎<br><small>extend/edit/TTS/字幕/結合</small> | ◯<br><small>Web UI範囲内</small> | ◎<br><small>extend/edit/TTS/結合</small> | △<br><small>extend/editのみ</small> | ×<br><small>記載なし</small> |
| **運用性** | Webコントロールパネル | ×<br><small>計画中 (#1364)</small> | ◎<br><small>公式Web UI</small> | ◎<br><small>同梱</small> | ×<br><small>なし</small> | ×<br><small>なし</small> |
| **安定性** | 動作安定性・実機検証 | ◯<br><small>v0.54以降毎リリース実機検証</small> | ◎<br><small>公式提供</small> | -<br><small>記載なし</small> | -<br><small>記載なし</small> | -<br><small>記載なし</small> |

※比較表の他OSSツール情報は公式READMEの比較表（2026-11-25調査）に基づく。

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール (gflow-cli)** | PyPI配布のCLI＋41 MCPツール＋OpenAI互換画像API | 導入が容易（`uv tool install`）、課金保護・実機検証・TTS/字幕/レイヤー分解が充実 | Webパネルなし、非公式ツールゆえのToS・仕様変更リスク | AIエージェントやスクリプトからGoogle Flowを安全かつ網羅的に自動化したい場合 |
| **Google Flow (公式Web UI)** | Google公式のWeb操作画面 | 最も安定しておりToSリスクがない | バッチ処理・MCP連携・API化不可 | 単発で手動生成したい場合 |
| **GTAI-1/flow-mcp** | MCPサーバー＋ローカルWebパネル | Webコントロールパネルやバルク画像バッチを搭載 | git clone＋npmビルドが必要、MCP Registry・課金ロック記載なし | ローカルWebパネル付きでMCP運用したい場合 |
| **ByteLandTechnology/flow-mcp** | npm/バイナリ配布のMCPサーバー | キャラクター編集や動画編集に対応 | CLI・HTTP API・TTS・字幕・課金ロックなし | 軽量なMCPサーバーのみを求める場合 |
| **kodelyx/flow-agent** | CLI・MCP（5ツール）・OpenAI互換API | 複数Googleアカウント間のクレジットプールに対応 | Chrome拡張＋ブリッジ常駐が必要、延長・編集・TTSなし | 複数アカウントのクレジットをプールしてREST API運用したい場合 |

## **18. 総評**

* **総合的な評価**:
  2026年9月時点の実験的CLIから大きく進化し、41のMCPツール・公式MCP Registry登録・直接HTTP＋ヘッドレスreCAPTCHA発行・OpenAI互換画像API・厳格なクレジット保護（`--no-spend` / `charged` / `reconcile`）を備えた本格的なGoogle Flow自動化基盤へと成長している。GitHub Starsも2,600超に達し、開発頻度・実機検証の徹底度は同領域のOSSツールの中で群を抜いている。
* **推奨されるチームやプロジェクト**:
  Claude Code・Cursor・Codex等のAIエージェントからVeo 3.1 / Omni / Nano Bananaを組み込んだ動画・画像制作パイプラインを実験・運用したい開発者や個人クリエイター。
* **選択時のポイント**:
  導入容易性・エージェント連携・課金安全性を重視するなら第一候補となる。一方、非公式ツール特有のGoogle ToSリスクやUI変更・reCAPTCHA拒否リスクは依然として残るため、商用クリティカルな本番基盤ではなく、公式API（Gemini / Vertex AI等）や公式Web UIとの使い分けを前提に導入すべきである。
