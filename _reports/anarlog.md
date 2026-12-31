---
title: Anarlog 調査レポート
tool_name: Anarlog
tool_reading: アナーログ
category: コラボレーション/生産性
developer: Fastrepl
official_site: https://anarlog.so
date: '2026-12-22'
last_updated: '2026-12-22'
tags:
  - AI
  - オープンソース
  - ローカルAI
  - 自動化
  - 議事録
description: 会議にボットを参加させずデバイス音声をローカルキャプチャし、SQLite保存とオンデバイス/BYOK対応AI要約を実現するRust/GPUI製のオープンソースAIミーティングノート。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - エンジニア・開発者
    - プライバシー重視のチーム
    - 創業者・プロダクトマネージャー
  latest_highlight: 2026年12月にDesktop v2.0.20をリリースし、通話中の未録音ノート自動開始やScaleway・Zoom Scribe連携を追加
  update_frequency: 高
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 5
      reason: ボット不参加のローカル音声キャプチャとローカルSQLite保存による高いプライバシー保護とデータ主権
    - point: 5
      reason: Rust/GPUI刷新（Anarlog 2.0）による圧倒的な軽量・高速性（macOSで起動時間-94.4%、アイドルメモリ-94.7%）
    - point: 4
      reason: MITライセンスのオープンソースで、オンデバイスSTT・BYOK・ローカルLLM（Ollama/LM Studio）を自由に選択可能
    - point: 4
      reason: 無料プランでローカル/BYOK利用の時間制限なし、MCP・CLI・ローカルAPI・Webhookまで完備
  minus_points:
    - point: -3
      reason: UIおよび公式ドキュメントは英語中心で、日本語ローカライズが未整備
    - point: -2
      reason: Windows/Linux版はBeta提供であり、ライブ・オンデバイス文字起こしはApple Silicon Macに限定
    - point: -2
      reason: SOC 2・ISO 27001・HIPAA認証は未取得（エンタープライズ導入には追加検討が必要）
  summary: ボットレス録音とローカルファースト設計、Rust/GPUIの超軽量パフォーマンスを兼ね備えたGranolaの有力なOSS代替ツール。
links:
  github: https://github.com/fastrepl/anarlog
  deepwiki: https://deepwiki.com/fastrepl/anarlog
  documentation: https://docs.anarlog.so
videos:
  youtube: https://youtu.be/6oxxMFrshFw
  youtube_shorts: https://youtu.be/GuIELdlsBMg
relationships:
  related_tools:
    - Granola
    - Circleback
    - Ollama
    - LM Studio
    - OpenAI Whisper
    - Yogurt
    - Notely Voice
---

# **Anarlog 調査レポート**

## **1. 基本情報**

* **ツール名**: Anarlog（旧称: Hyprnote / 一時的に char として開発）
* **ツールの読み方**: アナーログ
* **開発元**: Fastrepl（Y Combinator S25 採択チーム）
* **公式サイト**: [https://anarlog.so](https://anarlog.so)
* **関連リンク**:
  * GitHub: [https://github.com/fastrepl/anarlog](https://github.com/fastrepl/anarlog)
  * DeepWiki: [https://deepwiki.com/fastrepl/anarlog](https://deepwiki.com/fastrepl/anarlog)
  * ドキュメント: [https://docs.anarlog.so](https://docs.anarlog.so)
  * セキュリティ情報: [https://anarlog.so/security](https://anarlog.so/security)
  * 変更履歴（Changelog）: [https://anarlog.so/changelog](https://anarlog.so/changelog)
* **カテゴリ**: コラボレーション/生産性
* **概要**: Anarlogは、Fastreplが開発するMITライセンスのオープンソース・ローカルファースト型AIミーティングノート（GranolaのOSS代替）です。ZoomやGoogle Meet、Microsoft Teams等の会議に仮想ボットを参加させることなく、端末のシステム音声とマイク入力を直接キャプチャし、ノートや文字起こしをローカルのSQLiteデータベースに保存します。2026年11〜12月リリースのAnarlog 2.0では、従来のTauri＋WebView構成からRustネイティブUIフレームワーク「GPUI」へ全面刷新され、圧倒的な起動速度と省メモリ性能を実現しています。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * **会議ボット参加への抵抗感**: 取引先との商談や機密会議で「録画ボットが参加しました」と表示される心理的抵抗や、企業のボット禁止ポリシーによる制約を解消します。
  * **クラウドへの機密データ流出リスク**: 議事録・録音・文字起こしをすべてローカルSQLiteとローカルファイルに保持し、AI処理もオンデバイスまたはBYOK（自前APIキー）／ローカルLLMから選択できるため、データ主権を完全に維持できます。
  * **Electron / WebViewアプリの重さ**: Anarlog 2.0ではGPUIへの移行により、5,000件のノート一覧でも数百msでの起動と数MB〜数十MB台の省メモリ常駐を実現しています。
* **想定利用者**:
  * **エンジニア・開発者**: MCPサーバーやCLI、Webhookを活用し、会議の文脈をClaude・CursorなどのAIコーディングワークフローへ接続したい層。
  * **セキュリティ・プライバシー重視の組織**: EU/GDPR準拠や社外秘データの保護が求められ、米国クラウドへの自動送信を避けたい法務・開発・コンサルティングチーム。
  * **創業者・プロダクトマネージャー**: 連続する1on1や顧客ヒアリングをボットなしで素早く記録し、自身のメモとAI要約を統合したい意思決定層。
* **利用シーン**:
  * **完全ローカル（ゼロクラウド）での機密会議記録**: Apple Silicon Mac上でSoniqoやApple Speechによるリアルタイム音声認識と、Ollama / LM Studio上のローカルLLMを組み合わせてオフライン完結で議事録を作成。
  * **BYOKによるコスト最適化・社内ゲートウェイ経由処理**: OpenAI・Anthropic・Soniox・Scaleway・Zoom Scribeなど自前契約のAPIキーやEUリージョン・社内LLMゲートウェイ経由で処理。
  * **AIエージェントとの会議ナレッジ連携**: 内蔵CLIおよびMCPサーバー経由で過去の会議メモ・文字起こしを検索・抽出し、実装タスクやフォローアップ資料の作成に活用。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["会議開始・ラフなメモ記入"]
    E["要約確認・Markdown出力"]
  end
  subgraph Desktop["Anarlogデスクトップ (GPUI)"]
    B["ボットレスで音声キャプチャ"]
    D["SQLite保存・メモと要約統合"]
  end
  subgraph Engine["文字起こし・AIエンジン"]
    C["音声認識 (ローカル/BYOK)"]
    C2["LLM要約生成 (Ollama/API)"]
  end
  A --> B
  B --> C
  C --> C2
  C2 --> D
  D --> E
```

* **代表的な流れ**: ユーザーが会議中にノートを開いてメモを取ると、Anarlogデスクトップアプリがボットを使わずシステム音声とマイク入力をキャプチャし、選択した音声認識エンジンおよびLLM（オンデバイス、ローカルサーバー、BYOK、またはオプションのAnarlog Cloud）で文字起こし・要約を生成します。結果はローカルSQLiteに保存され、MarkdownエクスポートやMCP経由での参照が可能です。

## **3. 主要機能**

* **ボットレス・デバイス音声キャプチャ**: Zoom、Google Meet、Microsoft Teams等の通話アプリにボットを参加させることなく、マイク入力とシステム音声をOSレベルで直接録音します。通話検出による5秒カウントダウン自動録音開始にも対応しています。
* **メモファーストのAI要約**: 会議中にユーザーが書き残した箇条書きメモと文字起こしを統合し、文脈を踏まえた構造化サマリーやアクションアイテムを生成します。
* **デカップル型STT（音声認識）**: Apple Silicon Macでのライブ・オンデバイス文字起こし（Soniqo、Apple Speech）、クロスプラットフォームのバッチWhisperモデル、さらにSoniox・Scaleway・Zoom Scribe・Deepgram・OpenAI等の外部プロバイダーやローカルSTTサーバーを自由に選択可能です。
* **柔軟なLLM連携（BYOK / ローカルLLM）**: OllamaやLM Studio等のOpenAI互換ローカルサーバー、ユーザー自身のAPIキー（BYOK）、Google Antigravity連携、およびオプションのAnarlog Cloud LLMをサポートします。
* **ローカルSQLiteストレージとMarkdownエクスポート**: ノート・文字起こし・メタデータをすべて可読なローカルSQLiteデータベース（`app.db`）とローカルファイルに保存し、いつでもMarkdown形式でエクスポートできます。
* **Tantivyベースの高速全文検索とコマンドパレット**: `Cmd-K`（Windows/Linuxは`Ctrl-K`）でノート・フォルダ・組織・連絡先・テンプレートを高速に横断検索できます。
* **システムワイド音声入力（Dictation）**: デスクトップ上の任意のテキスト入力欄やAnarlog自身へのディクテーション機能を搭載しています（Pro機能・対応環境）。
* **MCPサーバー・CLI・ローカルAPI・Webhook**: AIエージェント（Claude Desktop、Cursor等）から会議データにアクセスできる内蔵MCPサーバーや、`apps/cli` によるローカル操作、Webhookによる自動化連携を提供します。
* **オプションのE2EEクラウド同期とチーム共有**: Anarlog Pro契約時は、OSキーチェーンに保持するリカバリーキーで端末側暗号化するEnd-to-End Encrypted（E2EE）CloudSyncと、ノート・フォルダ共有、チームワークスペースを利用できます。
* **カレンダー連携・テンプレート・自動要約制御**: カレンダー予定のHome表示、コミュニティ／カスタムテンプレート、会議前のブリーフィング表示、自動要約のオン・オフ切り替えに対応しています。

## **4. 動作原理・システム構成**

Anarlogは、**ローカルファーストのネイティブデスクトップ構成**を採用しています。クラウド機能はすべてオプトイン（Pro向けオプション）であり、ローカルSQLiteが信頼できる単一のデータソース（Canonical Store）となります。

```mermaid
flowchart TD
  subgraph Client["ローカル端末 (Rust / GPUI 単一プロセス)"]
    UI["GPUIネイティブUI"]
    Audio["音声キャプチャ層 (crates/audio, aec, vad)"]
    Search["高速検索 (Tantivy / search-core)"]
    DB[("ローカルSQLite (app.db)")]
    MCP["CLI / MCPサーバー (apps/cli)"]
    Keychain["OSキーチェーン (E2EE鍵・APIキー)"]
  end

  subgraph LocalAI["ローカルAI環境 (任意)"]
    STT_Local["オンデバイスSTT (Soniqo / Apple Speech / Whisper)"]
    LLM_Local["ローカルLLM (Ollama / LM Studio)"]
  end

  subgraph CloudAI["外部BYOK / オプションAnarlog Cloud (米国)"]
    STT_Cloud["外部STT (Soniox / Scaleway / Zoom Scribe等)"]
    LLM_Cloud["外部LLM / Cloud API / E2EE同期"]
  end

  Audio -->|"マイク・システム音声"| STT_Local
  Audio -->|"選択時のみ送信"| STT_Cloud
  STT_Local --> DB
  STT_Cloud --> DB
  UI --> DB
  Search --> DB
  MCP --> DB
  DB -->|"テキスト・メモ"| LLM_Local
  DB -->|"選択時のみ送信"| LLM_Cloud
  LLM_Local --> DB
  LLM_Cloud --> DB
  Keychain -->|"暗号化キー"| CloudAI
```

* **アーキテクチャ**: Rustモノレポで構築されたローカルファースト・ネイティブデスクトップ構成です。Anarlog 2.0では従来のTauri＋システムWebViewを廃止し、Zedエディタ発のGPUアクセラレーションUIフレームワーク **GPUI** による単一プロセス構成へ移行しました。
* **パフォーマンス改善（Anarlog 1.4.35 Tauri vs 2.0 GPUI）**:
  * コールド起動（5,000ノート一覧）: macOS `4,404.8 ms → 248.7 ms`（-94.4% / 17.7倍高速化）、Linux `4,404.7 ms → 379.2 ms`（-91.4%）、Windows `5,129.6 ms → 448.6 ms`（-91.3%）。
  * アイドル時メモリ（10分間ウィンドウ表示）: macOS `985.1 MiB → 52.2 MiB`（-94.7%）、Linux `1,794.3 MiB → 251.5 MiB`（-86.0%）、Windows `412.6 MiB → 15.5 MiB`（-96.3%）。
* **主要コンポーネントとデータフロー**:
  * `apps/desktop`: GPUIベースのネイティブデスクトップアプリ。
  * `apps/cli`: ローカルCLIおよびMCPサーバー。
  * `apps/api` / `supabase/`: オプションのホスティングAI・E2EE同期・共有・課金基盤（米国リージョン）。
  * `apps/mobile` / `apps/watch/apple`: iOS/AndroidおよびwatchOSコンパニオンのソースコード。
  * `crates/*`: 音声キャプチャ（`audio`, `aec`, `vad`）、文字起こし（`transcribe-soniqo`, `transcribe-speechanalyzer`, `transcribe-whisper-local`）、話者分離（`pyannote-local`, `pyannote-cloud`）、E2EE（`e2ee`）、検索（`search-core`）などのRustライブラリ群。
* **特筆すべき要素技術**:
  * **E2EE同期（CloudSync）**: 端末上でリカバリーキー由来の鍵を用いて暗号化し、同期サーバー側には暗号文・メタデータのみ保存されます。リカバリーキーはOSキーチェーンから外部へ送信されません。
  * **データ保存パス**: macOSは `~/Library/Application Support/anarlog/app.db`、Windowsは `%APPDATA%\anarlog\app.db`。
  * **組織向け制御（`managed_settings.json`）**: EU/GDPR環境などで `cloud_sync_enabled`・`telemetry_consent`・`antigravity_enabled` を `false` にロック可能です。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * macOS 15以降（Apple SiliconまたはIntel）、Linux（Debian/Ubuntu/AppImage/Arch PKGBUILD、Beta）、またはWindows x64（Beta）。
  * ライブ・オンデバイス文字起こし（Soniqo / Apple Speech）には対応するApple Silicon Macが必要。内蔵Whisperのバッチ文字起こしはx86-64ではAVX2/FMA/F16C/BMI2対応CPUが必要。
  * ローカル録音・ノート作成にはアカウント登録・クレジットカード登録は不要。
* **インストール/導入**:
  * macOS（Homebrew）:

    ```bash
    brew install --cask anarlog
    ```

  * Debian / Ubuntu（署名付きAPTリポジトリ）:

    ```bash
    sudo install -d -m 0755 /etc/apt/keyrings
    curl -fsSL https://anarlog.so/apt/anarlog-archive-keyring.asc \
      | sudo tee /etc/apt/keyrings/anarlog.asc > /dev/null
    sudo chmod a+r /etc/apt/keyrings/anarlog.asc

    sudo tee /etc/apt/sources.list.d/anarlog.sources > /dev/null <<'EOF'
    Types: deb
    URIs: https://anarlog.so/apt
    Suites: stable
    Components: main
    Signed-By: /etc/apt/keyrings/anarlog.asc
    EOF

    sudo apt update && sudo apt install anarlog
    ```

  * Windows / macOS DMG / Linux AppImageは公式サイト（`https://anarlog.so/download`）またはGitHub Releases（SHA-256チェックサム付き）から入手可能。
* **初期設定**:
  * 初回起動時にマイク・画面/システム音声キャプチャ権限を付与する。
  * **Settings → Voice / Intelligence** で文字起こしエンジン（オンデバイスモデルまたはBYOK APIキー）とLLMプロバイダー（Ollama、LM Studio、またはOpenAI/Anthropic等の `<YOUR_API_KEY>`）を設定する。
* **クイックスタート**:
  * アプリを起動し、新規ノートを作成して **Record** を押す（または通話開始時の検出カウントダウンで自動録音）。会議終了後に自動で文字起こしと要約が生成され、ローカルSQLiteに保存されます。
  * 開発者向けソースビルド（Node.js 22+、pnpm 11.1.1、Rust、`process-compose` 1.122.0+）:

    ```bash
    pnpm install --frozen-lockfile
    pnpm dev:desktop
    ```

## **6. 特徴・強み (Pros)**

* **完全なデータ主権と監査可能性**: MITライセンスのOSSであり、ノート・文字起こし・録音がローカルSQLiteに保存されるため、ベンダーロックインや不透明なクラウド保存の懸念がありません。
* **ボットレス録画による自然な会議体験**: 会議参加者に違和感を与えず、ボット参加を禁止している顧客や社内会議でも問題なく利用できます。
* **Rust/GPUIによる圧倒的なパフォーマンス**: 2.0のネイティブ化により、Tauri/WebView世代と比べて起動時間が1/11〜1/17、メモリ使用量が1/7〜1/26に削減され、常駐ツールとして極めて軽快です。
* **STTとLLMを自由に組み合わせられる拡張性**: オンデバイス、ローカルサーバー（Ollama/LM Studio）、BYOK、Anarlog Cloudを目的に応じて独立選択でき、無料枠でも時間制限なくローカル運用できます。
* **開発者・AIエージェント向けエコシステム**: 内蔵MCPサーバー、CLI、ローカルAPI、Webhook、Agent Skill（`skills/anarlog`）を備え、ClaudeやCursorとの連携に優れています。

## **7. 弱み・注意点 (Cons)**

* **日本語UI・公式ドキュメント未整備**: UIや公式ドキュメントは英語中心です。文字起こし・要約自体は多言語モデルやBYOK LLMに日本語指示を与えることで活用できますが、英語環境が前提となります。
* **プラットフォーム間の機能差とBeta提供**: 2026年12月時点でWindows版・Linux版はBetaステータスです。また、ライブ・オンデバイス文字起こしはApple Silicon Mac限定で、Intel Macでは外部STTまたはローカルサーバー構成が必要です。
* **コンプライアンス認証の未取得**: GranolaやOtterがSOC 2 Type II報告書を持つ一方、Anarlogは現時点でSOC 2・ISO 27001・HIPAA認証を主張していません。
* **オプションクラウドのリージョン制約**: Anarlog ProのCloudSyncやホスト型AIゲートウェイは米国リージョンで稼働しており、EU専用クラウドSKUは未提供です（EUチーム向けにはLocal-OnlyやEU BYOK、Customer-Hosted Captureが案内されています）。
* **完全ローカル運用の初期設定コスト**: 完全オフラインでWhisperやローカルLLMを組み合わせる場合、Zero-configのSaaS型ツールより技術的なセットアップ手間がかかります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | 無料（$0/月） | 無制限のオンデバイス文字起こし、ローカル録音・再生、STT/AIのBYOK、ノート・フォルダ・コミュニティテンプレート、チャット・エクスポート、ローカルAPI・CLI・MCP・Webhook、手動話者ラベル |
| **Pro** | $14/人/月<br>（年払い: $140/人/年） | Freeの全機能に加え、自動録音・参加予約、カスタムテンプレート、高度なAIコンテキスト・Web検索、システムワイド音声入力、クラウド文字起こし・LLM、高精度話者識別、カスタム辞書、E2EEクラウド同期（端末数無制限）、共有・チームワークスペース・管理機能 |
| **Enterprise** | カスタム（要問い合わせ） | Proの全機能に加え、ドメインSSO・SCIM、共有/保持/同意ポリシー管理、利用・監査可視化、カスタムサブドメイン、Customer-Hosted Capture（自社VPCデプロイ）、創業者主導のセキュリティレビューと導入支援 |

* **課金体系**: 個人・チーム向けのユーザー単価（シート課金）。Freeプランにおけるローカル/BYOK利用にはアプリ側の会議時間上限はありません（外部APIプロバイダーの利用料は別途自己負担）。
* **無料トライアル**: Proプランに30日間の無料トライアルあり。また、YC創業者向け特典（YC founder perk）が案内されています。

## **9. 導入実績・事例**

* **導入企業**: 個別導入企業名の公式ケーススタディ一覧は公式サイト上では限定公開となっています。
* **導入事例**: YC採択プロジェクト（Y Combinator S25）を母体とし、プライバシー重視のスタートアップ創業者、ソフトウェアエンジニア、EU/GDPR対応を要する企業・法務・コンサルティングチームによるローカル運用・EU BYOK運用のユースケースが公式のEU/Securityページ等で想定・案内されています。GitHubスター数は12,800超（2026年12月時点）に達しています。
* **対象業界**: ソフトウェア開発、スタートアップ、VC、コンサルティング、法務・規制産業（防衛・公共等を含むローカル完結要件のある組織）。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://docs.anarlog.so](https://docs.anarlog.so)）でインストール、クイックスタート、ローカルモデル設定、CLI/MCP連携、管理ポリシーなどを網羅。
* **コミュニティ**: GitHub Issues / Discussions、Discord（`https://anarlog.so/discord`）、Reddit（`r/anarlog`）、X（`@anarlogapp`）で活発に情報共有・サポートが行われています。
* **公式サポート**: 通常の質問・バグ報告はコミュニティ/GitHub経由（英語中心）。Enterprise契約時は創業者主導のセキュリティレビュー・オンボーディング支援（英語）が提供されます。脆弱性報告はGitHub Security Advisories（`SECURITY.md`）で受付。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: ローカルAPI、CLI、内蔵MCPサーバー、WebhookをFreeプランから提供。ProではオプションのCloud API & Connectorsも利用可能です。
* **外部サービス連携**:
  * **カレンダー**: Google Calendar、Outlook Calendar、Apple Calendar
  * **ローカルLLM・STT**: Ollama、LM Studio、Unsloth、Apple Intelligence、Apple Speech、Soniqo、Whisper
  * **クラウドSTT/LLM（BYOK）**: OpenAI、Anthropic、OpenRouter、Soniox、Scaleway、Zoom Scribe、Mistral、Gladia、Speechmatics、Google Antigravity
  * **コラボレーション・チケット・CRM**: Slack、Notion、Linear、Zoom、Google Meet、Microsoft Teams、Nango（クレート群として統合）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Desktop / Cursor（MCP）** | ◎ | 内蔵MCPサーバーとAgent Skill（`skills/anarlog`）を標準提供 | クラウドMCP利用時はサーバー側コピー作成の挙動確認が必要 |
| **Ollama / LM Studio（ローカルLLM）** | ◎ | OpenAI互換エンドポイントで完全ローカル要約が可能（プロキシ環境にも対応） | ローカルGPU/メモリ性能に要約速度が依存 |
| **macOS（Apple Silicon）** | ◎ | Soniqo / Apple Speechによるライブ・オンデバイス文字起こしにネイティブ対応 | macOS 15以降が必要 |
| **Windows / Linux** | ◯ | 2.0 GPUIで超軽量動作、内蔵Whisperのバッチ文字起こし・APT配布に対応 | Betaステータス。ライブ・オンデバイスSTTは未対応 |
| **カスタムスクリプト / CLI自動化** | ◎ | ローカルSQLite直接参照・Markdown出力・CLI・Webhookが揃う | SQLiteスキーマ変更時の追従が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル利用時は認証不要。Pro/Enterpriseのクラウド利用時はSupabase Authベースの認証を利用し、EnterpriseではドメインSSOおよびSCIMプロビジョニングに対応しています。新規同期デバイスの追加は既存デバイスでのコード照合承認に対応（Mobile v0.1.14）。
* **データ管理**:
  * 会議ノート・文字起こし・録音は端末のローカルSQLiteおよびローカルファイルに保存。
  * オプションのCloudSyncはOSキーチェーンのリカバリーキーを用いたE2EE（端末側暗号化）で、通信はHTTPS/TLS。同期サーバーは暗号文とメタデータのみを保持します。
  * ノート共有とCloud API & Connectorsは、受信者や外部エージェントが読めるようサーバー側に可読コピーを作成するオプトイン経路として明確に分離されています（APIオフで削除）。
  * Fastreplはユーザーのノート・文字起こし・音声をAIモデルの学習に使用しません。
* **準拠規格**: 現時点で **SOC 2、ISO 27001、HIPAA の認証は取得していません**（公式セキュリティページで明示）。GDPR要件の厳しいEU/EEA/スイス/UK組織向けには、`managed_settings.json` でクラウド同期・テレメトリを無効化するLocal-Only運用、EU BYOK、および自社VPC内デプロイのCustomer-Hosted Capture構成とDPIA/Works Councilガイドを提供しています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Anarlog 2.0のGPUI刷新により、スクロール・検索・ノート切り替え・ウィンドウリサイズが非常に滑らかで、WebViewベースの競合と一線を画すネイティブアプリらしい操作感です。v2.0.13〜v2.0.17にかけてサイドバー・Home・Settings画面・`Cmd-K` が整理され、シンプルで見通しの良い導線へ洗練されています。
* **学習コスト**: デフォルトの録音・メモ・要約フローは直感的で低く抑えられています。一方、ローカルLLM・BYOK・MCPサーバー・`managed_settings.json` によるフリート管理といった高度な構成を使いこなす場合は、一定のCLI/API知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Apple Silicon環境でのハイブリッド運用**: ライブ文字起こしはオンデバイス（Soniqo / Apple Speech）で行い、要約だけ精度の高いBYOK LLM（または機密会議のみOllama）を使い分けることで、速度・コスト・プライバシーを最適化できます。
  * **定期バックアップとMarkdownエクスポート**: 重要会議はローカルSQLiteだけでなく定期的にMarkdownへエクスポートし、Obsidian等のナレッジベースと組み合わせると長期資産化できます。
  * **組織導入時の `managed_settings.json` ロック**: データ移転制約のあるチームでは、配布時に `cloud_sync_enabled`・`telemetry_consent`・`antigravity_enabled` を `false` に固定して運用します。
* **陥りやすい罠 (Antipatterns)**:
  * **クラウド経由の共有/API機能とE2EEの混同**: CloudSync自体はE2EEですが、ノート共有リンクやCloud API & Connectorsはサーバー可読コピーを作成する別経路であるため、機密会議での誤用を避けてください。
  * **Intel Macや非AVX2 CPUでのオンデバイス性能過信**: ライブ・オンデバイス文字起こしはApple Silicon限定であり、対象外環境では外部STTまたは別サーバーを用意する必要があります。
  * **同意取得プロセスの見落とし**: v2.0.20以降は未録音ノートの通話検出5秒カウントダウンによる自動録音開始がデフォルト有効です。社内規程や相手方への録音同意が必要な場合は、事前に設定（自動録音オフ）や同意運用を確認してください。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/macapps`, `r/LocalLLaMA`, `r/ProductHuntLaunches`）、Hacker News（Launch HN / YC S25）、Product Hunt、GitHub Issues/Discussions（G2、Capterra、ITreviewには現時点で独立したレビュー登録なし）。
* **総合評価**: G2/Capterra/ITreview上の公式平均スコアは未登録。GitHubでは約12,888スター（2026年12月時点）を獲得しており、OSS・開発者コミュニティでの支持が極めて厚い状況です。
* **ポジティブな評価**:
  * ボットが会議に割り込まないため、商談や1on1で非常に使いやすい（Reddit / Product Hunt）。
  * ローカルSQLite保存・MITライセンス・BYOK／ローカルLLM対応により、企業のクラウド禁止ポリシー下でも安心して使える点が絶賛されている（Hacker News / Reddit）。
  * Anarlog 2.0のGPUI刷新による起動速度と省メモリ性能、MCPサーバー対応がエンジニア層から高く評価されている（GitHub / Product Hunt）。
* **ネガティブな評価 / 改善要望**:
  * 完全ローカル（オフライン）のSTT＋LLMパイプラインを最適な精度で動かすには、SaaS型ツールと比べて初期設定の手間がかかる（Reddit / 技術レビュー）。
  * 話者分離（ダイアリゼーション）や設定項目はGranola等のクローズド商用ツールと比べて手動調整が必要になる場面がある（技術比較ブログ / Reddit）。
  * Windows/Linux版の成熟度向上や、UIの多言語対応を求める声がある。
* **特徴的なユースケース**:
  * 社内ポリシーでZoom/Meetへのクラウド型録画ボットが全面禁止されている開発チームや法務部門でのローカル完結運用。
  * Claude DesktopやCursorからMCP経由で直近の仕様会議のログを参照し、チケット作成や設計書更新を自動化するAI開発ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-18**: **Desktop v2.0.20** リリース。通話中に未録音ノートを開いていると5秒カウントダウン後に自動録音開始する機能、Scaleway・Zoom Scribeプロバイダー追加、自動要約のオン・オフ設定を追加。
* **2026-12-17**: **Desktop v2.0.19** リリース。Macセットアップ時の権限画面誘導改善、HomeからのCalendarアクセス改善、Windows録音バーのフォーカス奪取を修正。
* **2026-12-16**: **Desktop v2.0.18** リリース。リカバリー中でもSettingsや別ノートの録音を可能化し、次回の会議前ブリーフィング表示を追加。
* **2026-12-15**: **Desktop v2.0.17** リリース。SettingsのVoice/Intelligence再編（Add model対応）、下部バーのNew/Record配置、macOSネイティブ右クリックメニュー対応。
* **2026-12-14**: **Mobile v0.1.14 / Desktop v2.0.16** リリース。Mobileでコード照合による同期デバイス承認とAI送信データの同意制御を追加。DesktopでCmd-Kのフォルダ・組織検索やAnarlog入力欄へのディクテーション対応。
* **2026-12-13**: **Desktop v2.0.15** リリース。Cmd-Kでの人物・韓国語名検索、Cloud Syncの添付ファイル自動バックアップ、Linuxデスクトップネイティブタイトルバー対応、話者ラベル改善。
* **2026-12-10**: **Desktop v2.0.13** リリース。バックグラウンド自動アップデート（サイレント更新）、新ナビゲーションサイドバーとHome画面刷新、Google Antigravity要約対応を追加。
* **2026-11-26**: **Anarlog 2.0（GPUI全面刷新）** のクロスプラットフォーム性能ベンチマークを公開。Tauri＋WebViewからRust/GPUI単一プロセスへ移行し、起動時間90%超・メモリ使用量86〜96%削減を達成。
* **2026-06〜2026-11**: v1.1.3（2026-06-26）〜 v1.4.36（2026-11-25）にわたり継続的な安定性・同期・音声処理改善を実施。

(出典: [Anarlog GitHub Releases](https://github.com/fastrepl/anarlog/releases) / [Anarlog Changelog](https://anarlog.so/changelog))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Anarlog | Granola | Circleback | Otter.ai |
|:---:|:---|:---:|:---:|:---:|:---:|
| **録音方式** | ボットレス録音 | ◎<br><small>標準・ローカル保持</small> | ◎<br><small>標準（音声非保持）</small> | ◯<br><small>デスクトップ対応</small> | ◯<br><small>デスクトップ対応</small> |
| **プライバシー** | ローカルSQLite保存・OSS | ◎<br><small>MIT・ローカル完結可</small> | ×<br><small>プロプライエタリ・AWS</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ・AWS</small> |
| **AI拡張** | BYOK / ローカルLLM対応 | ◎<br><small>Ollama/API自由選択</small> | ×<br><small>クラウド固定</small> | ×<br><small>クラウド固定</small> | ×<br><small>クラウド固定</small> |
| **開発者連携** | MCP / CLI / API | ◎<br><small>MCP・CLI・Webhook完備</small> | ◯<br><small>MCP・REST API</small> | ◯<br><small>MCP・外部操作対応</small> | △<br><small>限定的</small> |
| **パフォーマンス** | ネイティブ軽量性 | ◎<br><small>Rust/GPUI刷新</small> | ◯<br><small>デスクトップアプリ</small> | ◯<br><small>デスクトップ/Web</small> | ◯<br><small>Web/デスクトップ</small> |
| **エンタープライズ** | SOC 2 Type II認証 | ×<br><small>未取得</small> | ◎<br><small>取得済み</small> | ◯<br><small>法人向け機能充実</small> | ◎<br><small>取得済み</small> |
| **機能幅** | 欠席会議へのボット参加 | ×<br><small>非対応</small> | ×<br><small>非対応</small> | ◯<br><small>ボット参加も可</small> | ◎<br><small>Notetaker対応</small> |
| **非機能要件** | 日本語UI対応 | △<br><small>UI英語中心</small> | △<br><small>UI英語中心</small> | △<br><small>UI英語中心</small> | △<br><small>UI英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Anarlog** | Rust/GPUI製・MITライセンスのローカルファーストAIミーティングノート | ボットレス、完全ローカルSQLite、BYOK/ローカルLLM、超軽量、MCP/CLI完備 | SOC 2未取得、Windows/LinuxはBeta、UI英語中心 | プライバシー・データ主権・OSS監査性・コスト最適化を最優先する場合 |
| **Granola** | 手書きメモとAI文字起こしを融合する商用ボットレスノート | 洗練されたUI/UX、Zero-config、SOC 2 Type II、Dictation標準搭載 | クローズドソース、BYOK/ローカルLLM非対応、AWS米国保管 | 設定不要ですぐ使える完成度とSOC 2準拠を重視する個人・チーム |
| **Circleback** | ボット参加・ボットレス両対応の自動化特化AIアシスタント | 外部アプリ操作（Linear/Notion/HubSpot）と強力な自動化、Apple Watch録音 | 無料プランなし（$20.83/月〜）、クラウド前提 | 会議後のCRM更新やタスク起票を高度に自動化したい営業・PMチーム |
| **Otter.ai** | クラウド型文字起こし・会議ボットの定番SaaS | 欠席会議へのボット自動参加、成熟した共有ワークスペース、SOC 2 Type II | クラウドアップロード前提、OSS/BYOK非対応、無料枠に時間制限 | 自分が参加しない会議の自動記録や既存エンタープライズ運用を重視する場合 |

## **18. 総評**

* **総合的な評価**:
  * Anarlogは、「会議ボットを入れたくない」「会議データをサードパーティクラウドへ送りたくない」「自分好みのモデルとローカル環境で運用したい」という開発者・プライバシー重視組織のニーズを正面から解決する、完成度の高いオープンソースAIミーティングノートです。特に2026年11〜12月の**Anarlog 2.0（Rust/GPUI刷新）**によってデスクトップアプリとしての軽快さが飛躍的に向上し、技術的完成度と開発スピードの両面で非常に魅力的な選択肢となっています。
* **推奨されるチームやプロジェクト**:
  * ボット禁止ポリシーや機密保持要件が厳しいエンジニアリングチーム・法務・コンサルティング組織。
  * Ollama / LM StudioやBYOKを活用し、ランニングコストを抑えつつMCP・CLIでAI開発ワークフローと連携したい個人開発者・スタートアップ。
  * EU/GDPR対応などデータ越境移転を厳格に管理したい組織（Local-Only／EU BYOK／Customer-Hosted Capture構成）。
* **選択時のポイント**:
  * **GranolaやOtter.ai**が「Zero-config＋SOC 2 Type II認証済みのマネージド体験」に強みを持つのに対し、**Anarlog**は「オープンソース・ローカルSQLite・BYOK/ローカルLLM・Rust/GPUIの超軽量設計」で差別化されています。現時点ではSOC 2未取得・Windows/Linux版のBetaステータス・英語UIという制約を踏まえた上で、データ主権と拡張性を重視するなら最優先で検証すべきツールです。
