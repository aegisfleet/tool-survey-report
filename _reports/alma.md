---
title: Alma 調査レポート
tool_name: Alma
tool_reading: アルマ
category: エージェントハーネス
developer: yetone
official_site: https://alma.now/
date: '2026-12-27'
last_updated: '2026-12-27'
tags:
  - AI
  - オープンソース
  - エージェント
  - 開発者ツール
  - ローカルAI
description: macOS・Windows・Linux・iOS・Androidに対応したローカルファーストのAIエージェントハーネスおよびherdr向けクロスプラットフォームGUIクライアント。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - マルチエージェント運用チーム
    - AIパワーユーザー
  latest_highlight: 2026年12月24日にMITライセンスでOSS公開され、v0.4.3114（2026-12-26）でAndroidのスワイプ操作改善やブロック時プッシュ通知の強化を実施
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 5
      reason: macOS・Windows・Linux・iOS・AndroidをネイティブGUIで統一カバーする希少なクロスプラットフォーム対応
    - point: 4
      reason: 日本語UI・日本語リリースノートに正式対応し、英語・中国語・ロシア語を含む多言語ロケールを備える
    - point: 4
      reason: MITライセンスで完全無料、Go + MyGoネイティブ化やE2E暗号化リレーなど設計水準が高い
    - point: 3
      reason: Swarm・Lead・Boardsなど複数エージェントの高度な協調ワークフローを標準搭載
    - point: 3
      reason: 数十分〜数時間単位でリリースを重ねる極めて活発な開発ペース（公開直後で6,100スター超）
  minus_points:
    - point: -3
      reason: 2026年12月24日にOSS公開された直後で、server-goへの移行途上などアーキテクチャが高速に変化している
  summary: 複数コーディングエージェントの統合管理と自前エージェントハーネスをネイティブUI・E2E暗号化モバイル連携で実現する先進的OSSツール。
links:
  github: https://github.com/yetone/alma
videos:
  youtube: https://youtu.be/C-84dhBWZwA
  youtube_shorts: https://youtu.be/SgmThCSZFfc
relationships:
  related_tools:
    - Pi
    - T3 Code
    - Paseo
    - Orca
    - Claude Code
    - OpenCode
    - Antigravity CLI
---

# **Alma 調査レポート**

## **1. 基本情報**

* **ツール名**: Alma
* **ツールの読み方**: アルマ
* **開発元**: yetone（Avante.nvim や openai-translator などで知られる個人開発者）
* **公式サイト**: [https://alma.now/](https://alma.now/)
* **関連リンク**:
  * GitHub: [https://github.com/yetone/alma](https://github.com/yetone/alma)
  * リリース配布リポジトリ: [https://github.com/yetone/alma-releases](https://github.com/yetone/alma-releases)
  * リレーサーバー（OSS）: [https://github.com/yetone/alma-relay](https://github.com/yetone/alma-relay)
  * 連携ランタイム（herdr）: [https://herdr.dev/](https://herdr.dev/)
* **カテゴリ**: エージェントハーネス
* **概要**: Almaは、macOS・Windows・Linux・iPhone（iPad）・Android向けに提供されるオープンソース（MITライセンス）のAIエージェントハーネスおよび [herdr](https://herdr.dev/) 用GUIクライアントである。Claude Code、Codex、Pi、OpenCode、Antigravity CLIなどのターミナルベースコーディングエージェントをチャット形式で統合管理できるほか、主要LLMプロバイダー・MCP・スキル・内蔵ブラウザ・ローカルメモリを備えた独自のエージェント環境を内包する。エンドツーエンド暗号化（E2EE）リレーを通じて、外出先からスマートフォンでエージェントの状態確認や承認・応答を行える点が大きな特徴である。

## **2. 目的と主な利用シーン**

* **解決する課題**: 複数のターミナルやtmuxセッションに散在するAIコーディングエージェント（Claude Code、Codex、Piなど）の進捗・承認待ち状態を一元把握しづらい課題や、デスクから離れた際にスマートフォンから安全に応答・指示出しできない課題を解決する。
* **想定利用者**: 複数のAIコーディングエージェントを並列運用するソフトウェアエンジニア、リモートマシン上で長時間エージェントを走らせる開発者、マルチプロバイダー環境をローカルファーストで管理したい技術チーム。
* **利用シーン**:
  * 複数のプロジェクトで起動した Claude Code・Codex・Pi セッションを1つの受信トレイ型チャットUIで監視し、人間の承認や入力が必要なエージェントへ即座に応答する。
  * Swarm機能やLead機能を使い、コーディネーター役にタスクを分解させ、複数のワーカーエージェントへ並列に実装・調査を委譲する。
  * カンバンボード（Boards）上のカードを「In progress」へ動かすことでエージェントのherdrチャットを自動起動し、完了後の「Review」までを自動追跡する。
  * 外出中にiPhoneやAndroidアプリからプッシュ通知を受け取り、E2EEリレー経由でコマンド実行の承認や追加指示を行う。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー (PC・スマホ)"]
    A["タスク入力・承認操作"]
    F["結果確認・追加指示"]
  end
  subgraph AlmaClient["Almaクライアント (Go/MyGo・Mobile)"]
    B["チャットUI・状態表示"]
    E["プッシュ通知・差分表示"]
  end
  subgraph Backend["alma-server・E2EEリレー"]
    C["ルーティング・暗号化中継"]
  end
  subgraph Runtime["herdr・AIエージェント群"]
    D["Claude Code・Codex・Pi実行"]
  end
  A -->|"指示・応答"| B
  B -->|"REST・WebSocket"| C
  C -->|"セッション制御"| D
  D -->|"実行状況・承認要求"| C
  C -->|"E2EE配信"| E
  E -->|"確認・返信"| F
```

* **代表的な流れ**: ユーザーはPC（Go + MyGo製ネイティブアプリ）またはスマートフォン（iOS/Android）のチャットUIからタスクを投入する。`alma-server` がローカルのherdrセッションや内蔵エージェントへ処理をルーティングし、エージェントが承認待ちや完了状態に遷移すると、必要に応じてE2EEリレーとAPNs/FCMプッシュ通知経由でクライアントへ即時通知される。

## **3. 主要機能**

* **herdr向け統一チャットGUI**: Claude Code、Codex、Pi、OpenCode、Antigravity CLI、Devin、Grok Buildなどのターミナルエージェントをチャットスレッドとして一覧表示し、「作業中」「完了」「承認待ち（needsYou）」をサイドバーで即時識別できる。
* **マルチプロバイダー対応の独自エージェントハーネス**: Anthropic、OpenAI、Azure、Google Gemini、DeepSeek、OpenRouterなどの主要LLMプロバイダーおよびACP（Agent Client Protocol）経由の接続に標準対応し、自身のAPIキーやサブスクリプションで動作する。
* **Swarm（共有ボード型マルチエージェント協調）**: `/swarm <タスク>` により複数のherdrチャットが共有ボード（`main` や任意チャンネル）上で `@name` メンションによるウェイクアップや進捗報告（`[done]`）を行い、3分間活動が途絶えた際のストール監視（stall monitor）も備える。
* **Lead（思考と実行の分離モード）**: リーダー役のスレッドが計画・分解・進捗ダイジェスト集約に専念し、実作業を別コンテキストの子スレッド（ローカルまたは他PCのherdr）へ参照ベース（`alma:<id>`, `herdr:<pane>`）で委譲する。
* **Boards（カンバン連動型タスク実行）**: `To do` / `In progress` / `Review` / `Done` の4列カンバン上でカードを管理し、同時実行数（`parallel`: 1〜20、既定5）に応じた自動起動やチャット終了時の自動 `Review` 移動を行う。
* **E2EEリレーとモバイルリモート操作**: Cloudflare Durable Objects上で動作するオープンソースの `alma-relay`（セルフホスト可能）とAPNs/FCM通知を組み合わせ、iPhone・Androidからターミナル表示・チャット返信・コマンド承認を安全に実行できる。
* **MCP・スキル・プラグイン拡張**: Model Context Protocol（MCP）サーバー接続、再利用可能なスキル（Skills）、およびTypeScriptベースのプラグインシステム（ツール・UI・テーマ・プロバイダー・フック拡張）をサポートする。
* **内蔵ブラウザ・ローカルメモリ・外部チャネル連携**: エージェントが参照可能な内蔵ブラウザ、SQLite（Drizzle ORM）ベースのローカルメモリ、さらにDiscord・Feishu/Lark・メール（IMAP）等のチャネル連携機能を備える。
* **デスクトップ/モバイル自動操作ヘルパー**: `computer-use`、`caltool`、`haptictool`、`simtool` といったネイティブヘルパーおよびiOS/Androidシミュレーターパネルを備え、GUIや端末検証までを同一環境内で扱える。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファーストのマルチプロセス・クライアント／サーバー構成**。デスクトップアプリ（`desktop-native/`）はGoと [Mygo](https://github.com/egoist/mygo) によるネイティブUI（旧React/Electronシェルは廃止済み）であり、ブラウザ向けWeb UIも同じGoコードをWebAssembly（`GOOS=js GOARCH=wasm`）へビルドして提供する。
* **主要コンポーネントとデータフロー**:
  * **`alma-server`（`electron/` および `server-go/`）**: デスクトップアプリがサイドカーとして起動するヘッドレスサーバー（ポート23001+）。REST + WebSocket API、SQLite（WALモード / Drizzle ORM）、AI SDKプロバイダー群、チャネル連携、リレー接続を担う。現在、Node.js（`electron/`）からGo（`server-go/`）へストラングラーパターンで段階移行中であり、`server-go` が公開ポートを保持しつつ未移植ルートをNode.js子プロセスへリバースプロキシする。
  * **`desktop-native/`（Go + MyGo）**: macOS・Windows・Linux向けのネイティブウィンドウ描画と、パッケージングツール `cmd/almapack` を内包する。
  * **`ios-native/`（Swift 6 / SwiftUI）・`android-native/`（Kotlin / Jetpack Compose）**: モバイル専用ネイティブクライアント。
  * **`relay-server/`（`alma-relay`）**: デスクトップとモバイル間を仲介するE2EEリレー（デフォルトはCloudflare Workers + Durable Objects運用の `relay.alma.now`）。リレーサーバー上には平文が届かない設計となっている。
  * **`shared/`**: 言語ロケール（`en`/`ja`/`ru`/`zh`）、スレッド状態台帳（thread ledger）仕様、E2E暗号化仕様、API型定義、テーマを全クライアントで共有する契約層。
* **特筆すべき要素技術**:
  * Go 1.27.3 + MyGo v0.7.4（およびWebAssemblyビルド）による非Electronの高速・軽量ネイティブUI。
  * `pion/webrtc` によるリアルタイム映像/画面伝送および `coder/websocket` による双方向通信。
  * Vercel AI SDK v7（`ai` / `@ai-sdk/*`）のGoポート（`server-go/ai`）とブラックボックス契約テスト（`server-go/contract`）。
  * `herdr` によるバックグラウンドセッション分離（Alma本体を閉じたり更新してもエージェントのターミナル実行が継続する）。
  * `better-sqlite3`（WALモード）、`node-pty`、`@modelcontextprotocol/sdk`、`@anthropic-ai/sandbox-runtime` の統合。

```mermaid
flowchart TB
  subgraph Clients["クライアント層 (Go/MyGo・Native Mobile)"]
    Desktop["デスクトップアプリ (macOS・Win・Linux)"]
    WebUI["Web UI (Go Wasmビルド)"]
    Mobile["モバイルアプリ (iOS SwiftUI・Android Compose)"]
  end

  subgraph Relay["リモート仲介層 (E2EE)"]
    AlmaRelay["alma-relay (Cloudflare Durable Objects)"]
    Push["プッシュ通知 (APNs・FCM)"]
  end

  subgraph LocalHost["ローカルホスト (開発者のPC)"]
    ServerGo["server-go (ポート23001+・プロキシ)"]
    ServerNode["alma-server Node.js (SQLite WAL・AI SDK)"]
    Herdr["herdr-core (永続ターミナルセッション)"]
    Agents["Claude Code・Codex・Pi・OpenCode等"]
    SharedDB["SQLite DB・ローカルメモリ・Swarm台帳"]
  end

  subgraph External["外部サービス"]
    LLM["LLMプロバイダー (Anthropic・OpenAI・Gemini等)"]
    MCP["MCPサーバー・外部チャネル (Discord・Lark等)"]
  end

  Desktop -->|"REST・WebSocket"| ServerGo
  WebUI -->|"REST・WebSocket"| ServerGo
  Mobile -->|"E2EEトンネル"| AlmaRelay
  AlmaRelay -->|"暗号化フレーム"| ServerNode
  ServerNode -->|"通知送信"| Push
  Push -->|"承認・完了通知"| Mobile

  ServerGo -->|"未移植ルート転送"| ServerNode
  ServerGo -->|"共有参照"| SharedDB
  ServerNode -->|"読み書き"| SharedDB
  ServerNode -->|"セッション管理"| Herdr
  Herdr -->|"プロセス維持"| Agents
  ServerNode -->|"API呼び出し"| LLM
  ServerNode -->|"ツール・メッセージ連携"| MCP
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * エンドユーザーとして利用する場合: [alma.now](https://alma.now/#download) または [alma-releases](https://github.com/yetone/alma-releases/releases) から各OS向けインストーラー（macOS / Windows / Linux / Android APK / iOS TestFlight）を取得すればビルド不要。
  * ソースからビルドする場合: Go（`desktop-native/go.mod` 指定バージョン。2026年12月時点で `go 1.27.3`）、Node.js 22以上、pnpm 10。
  * 外部コーディングエージェントを管理する場合: 連携先となる `herdr` や各CLI（Claude Code、Codex、Pi等）。
* **インストール/導入（ソースビルドの場合）**:

  ```bash
  git clone https://github.com/yetone/alma.git
  cd alma
  pnpm install
  pnpm build:server              # bin/server.mjs (alma-serverバンドル) を生成
  cd desktop-native && go run .  # デスクトップアプリを起動（ポート23001+でサーバー自動起動）
  ```

  モバイルアプリのビルド例:

  ```bash
  # iOS / iPadOS
  cd ios-native && xcodegen generate && open Alma.xcodeproj

  # Android
  cd android-native && ./gradlew :app:assembleDebug
  ```

* **初期設定**:
  * デスクトップアプリ起動後、使用するLLMプロバイダーのAPIキー（環境変数またはアプリ設定内の `<YOUR_API_KEY>` 形式の入力欄）またはサブスクリプション認証を設定する。
  * モバイル連携を行う場合は、**Settings → Remote Access → Alma account token** に `alma.now/connect-desktop` で発行したリレートークンを設定するか、セルフホストの `alma-relay` URLを指定してQRコードでペアリングする。
* **クイックスタート**:
  * ローカルで起動したAlma上で新規チャットを開きモデルを選択すれば、内蔵エージェントとして即座に利用開始できる。
  * 既存の `herdr` セッションがある場合はサイドバーに自動表示され、チャット内で `/swarm <タスク>` を入力すると共有ボードによるマルチエージェント協調を開始できる。

## **6. 特徴・強み (Pros)**

* **非Electronの軽量ネイティブGUIを全主要OSに展開**: 旧Electron/React UIを廃止し、Go + MyGoによるネイティブアプリ（デスクトップ）とSwiftUI / Jetpack Compose（モバイル）へ刷新されており、Web UIまで同一GoコードのWasmビルドで共有している。
* **外部エージェント統合と独自ハーネスのハイブリッド**: `herdr` 上の既存エージェント（Claude Code・Codex・Pi等）の監視GUIとして使いつつ、Alma自身のマルチプロバイダー対応エージェントやSwarm・Lead・Boardsで上位オーケストレーションも行える。
* **設計透明性とE2EEモバイル連携**: `alma-relay` を含めオープンソース（MIT）で公開されており、平文がリレーに到達しないことを検証するE2Eテスト（`relay-e2e-crypto.mjs`）やインシデント記録（`postmortem/`）まで公開されている。
* **日本語・中国語・英語・ロシア語への標準対応**: アプリのロケール（`shared/locales/ja.json`）およびリリースノートが日本語に対応しており、国内開発者でも導入しやすい。
* **極めて高い開発速度とコミュニティ連携**: 2026年12月24日のOSS公開直後から数十分〜数時間おきにリリースが重ねられ、Issue報告者のクレジット記録の仕組みなどオープンな改善サイクルが回っている。

## **7. 弱み・注意点 (Cons)**

* **公開直後による変更の激しさと移行期**: GitHub上でのOSS公開は2026年12月24日であり、Node.js（`electron/`）からGo（`server-go/`）へのバックエンド移植が進行中のため、仕様変更やマイナーな不具合修正が頻繁に発生している。
* **公式ドキュメント・ソースビルド環境の要求水準**: UIとリリースノートは日本語化されているものの、リポジトリ内の詳細設計ドキュメントやIssue議論は英語・中国語が中心である。またソースビルドにはGo 1.27.3やNode.js 22+・ネイティブモジュール再ビルドが必要となる（一般ユーザーは配布バイナリ利用が推奨される）。
* **プラグインにサンドボックスがない**: 公式設計書（`docs/plugin-system-design.md`）で明記されている通り、プラグインはAlmaのサーバープロセス内でユーザー自身の権限で実行されるため、信頼できるプラグインのみをインストールする必要がある。
* **パブリックリレー利用時のアカウント要件**: デフォルトの `relay.alma.now` はコミュニティアカウント認証ゲート（`RELAY_TOKEN_SECRET`）を導入しているため、アカウントなしでリモート連携したい場合は `alma-relay` のセルフホストが必要になる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Alma 本体（OSS / 配布バイナリ）** | 無料 | MITライセンス。デスクトップ（macOS / Windows / Linux）、モバイル（iOS TestFlight / Android APK）、セルフホスト用 `alma-relay` すべて無料 |
| **LLM API / 外部サービス利用料** | 従量課金（各社規定） | Anthropic、OpenAI、Google Gemini、DeepSeek、OpenRouterなど、利用者自身が契約・登録したAPIキーやサブスクリプションの費用が直接発生 |

* **課金体系**: Almaソフトウェア自体は完全無料（オープンソース）。AIモデル利用料はBYOK（Bring Your Own Key）または各AIツールの既存サブスクリプションに依存する。
* **無料トライアル**: 該当なし（恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業**: 公式サイトおよびリポジトリにおいて、特定の法人導入事例やエンタープライズロゴ一覧は公開されていない。
* **導入事例**: 2026年12月24日にMITライセンスでGitHub公開されてからわずか数日で6,100スター・960フォーク超を獲得しており、個人開発者やAIコーディングエージェントを複数並列で運用するエンジニア層を中心に急速に利用が広がっている。
* **対象業界**: ソフトウェア開発、AIエンジニアリング、スタートアップ、個人開発者。

## **10. サポート体制**

* **ドキュメント**: 公式サイト（[https://alma.now/](https://alma.now/)）にダウンロード・ドキュメントが用意されているほか、リポジトリ内の `docs/`（`swarm.md`, `board.md`, `lead.md`, `plugin-system-design.md` 等）および `postmortem/` に詳細な設計・障害記録が公開されている。
* **コミュニティ**: GitHub Issues（[yetone/alma](https://github.com/yetone/alma) / [yetone/alma-releases](https://github.com/yetone/alma-releases)）、Discord、X（@yetone 等）で活発なフィードバックと開発が行われている。
* **公式サポート**: 商用SLA付きの有償サポート窓口は公開されていない。セキュリティ脆弱性はGitHubのPrivate Vulnerability Reporting（`SECURITY.md` 参照）での非公開報告を受け付けている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `alma-server` がREST APIおよびWebSocket API（デフォルトポート23001+）を提供し、`alma` CLI（`alma swarm`, `alma board`, `alma lead`, `alma herdr`）からもプログラム的に制御可能。
* **外部サービス連携**:
  * **コーディングエージェント / ランタイム**: `herdr`、Claude Code、Codex、Pi、OpenCode、Antigravity CLI、Devin、Grok Build、Hermes、omp、Amp
  * **LLMプロバイダー**: Anthropic、OpenAI、Azure OpenAI、Google Gemini、DeepSeek、OpenRouter、その他OpenAI互換エンドポイント
  * **プロトコル・拡張**: Model Context Protocol（MCP）、ACP（Agent Client Protocol）、ローカル/NPMプラグイン
  * **チャネル・通知**: Discord、Feishu/Lark（`@larksuiteoapi/node-sdk`）、メール（IMAP / `imapflow`）、APNs（iOS通知）、FCM（Android通知）
  * **インフラ・観測**: Cloudflare Workers / Durable Objects（`alma-relay`）、Tailscale、PostHog（テレメトリ、ビルド時キー設定）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Go / MyGo（ネイティブUI）** | ◎ | デスクトップおよびWeb UI（Wasm）のファーストクラス基盤。型安全かつ高速 | Go 1.27.3など新しいツールチェーンが必要 |
| **TypeScript / Node.js 22+** | ◎ | `alma-server` のAI SDK連携・MCP・プラグイン開発の標準言語 | `better-sqlite3` や `node-pty` などネイティブ依存のビルドが必要 |
| **Swift 6 / SwiftUI（iOS・iPadOS）** | ◎ | 公式ネイティブアプリ `ios-native/` が提供されており高いUI品質 | ビルドにはmacOSとXcodeGenが必要 |
| **Kotlin / Jetpack Compose（Android）** | ◎ | 公式ネイティブアプリ `android-native/` が提供されている | 一部VPN/ネットワーク環境（Tailscale等）では個別設定確認が必要 |
| **Python / その他言語** | ◯ | REST・WebSocket・CLI・MCP経由でエージェントツールとして容易に連携可能 | プラグイン本体はTypeScript前提のため直接組み込みは非対応 |

## **12. セキュリティとコンプライアンス**

* **認証**:
  * パブリックリレー（`relay.alma.now`）接続時はHS256署名付きトークン（`audience: alma-relay`、有効期限・`sub` クレーム検証あり）によるコミュニティアカウント認証ゲートを実装。無効なトークンはステータスコード `4401` で切断される。
  * LLMプロバイダー認証は利用者自身のAPIキー（環境変数やローカル設定で保持）または各ツールの既存認証を利用する。
* **データ管理**:
  * ローカルファースト設計により、APIキー・会話履歴・スレッド状態台帳・ローカルメモリは利用者PC上のSQLiteデータベース等に保存される。
  * モバイル・デスクトップ間のリモート通信は `alma-relay` を介したエンドツーエンド暗号化（E2EE）で保護され、リレーサーバーに平文が到達しないことを自動テストで検証している。
  * リリースバイナリのビルドパイプラインにはコード署名・macOS公証（notarization）・SHA-256検証の仕組みが組み込まれている。
  * なお、プラグインはサンドボックス化されずサーバープロセス権限で実行されるため、導入元の信頼確認が必須である。
* **準拠規格**: 個人開発主導のOSSプロジェクトであり、SOC 2・ISO 27001・ISMAPなどの企業向け第三者認証は公式サイト上で公開されていない。脆弱性報告はGitHubのPrivate Vulnerability Reportingへ非公開で行う運用（`SECURITY.md`）であり、セキュリティ修正は最新リリースでのみ提供される。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 複数のターミナルウィンドウを行き来する代わりに、メッセージングアプリライクな「受信トレイ」形式で全エージェントの状態を一覧できる。サイドバーで承認待ち（`needsYou`）が一目でわかり、Androidでのスワイプ操作・Undo削除やコマンドパレット、テーマ切替など日常的な操作性が磨き込まれている。
* **学習コスト**: 単体のAIチャットや既存エージェントの閲覧GUIとして使い始める場合は非常に低い。一方、`herdr` を前提としたSwarm・Lead・Boards・セルフホストリレーなどの高度なマルチエージェント運用を使いこなすには、CLIやワークスペース構成に関する一定の理解が必要となる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 実装・テスト・調査など複数のタスクを並列化する際は、1つのチャットに全コンテキストを詰め込まず、`Lead` モードや `Boards` を使ってワーカーごとに独立したコンテキストウィンドウとワークツリーへ分離する。
  * モバイルから長時間タスクを監視する場合は、Tailscaleやセルフホストの `alma-relay` とプッシュ通知を組み合わせ、ブロック発生時（コマンド承認待ち）のみ即座に介入する運用にする。
  * 公開リポジトリの `postmortem/` に蓄積されている知見（ツールカタログ漏洩防止やスレッド状態台帳の整合性など）を参照し、カスタムプラグインやMCP連携時の落とし穴を事前に回避する。
* **陥りやすい罠 (Antipatterns)**:
  * 出所不明のサードパーティ製プラグインを無検証でインストールすること（非サンドボックス実行のためローカル権限をそのまま持つ）。
  * Antigravity CLIのスキルディレクトリ（`~/.agents/skills` 等）へAlma独自の `alma-swarm` スキルを手動コピーしてしまい、ネイティブ `/swarm` コマンドと競合させること（Alma側はこれを回避するガードを実装済み）。
  * `server-go` への段階移行期に、古いバージョンのデスクトップバイナリと手動変更したNodeバックエンドを混在させて運用すること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub（`yetone/alma`, `yetone/alma-releases`）、Web上の技術記事・レビュー、Reddit・Hacker Newsにおける関連エージェントハーネス議論。なお、2026年12月24日のOSS公開直後のため、G2・Capterra・ITreviewへのレビュー登録はない。
* **総合評価**: 公開から数日で GitHub スター 6,122・フォーク 968（2026-12-27時点）。レビューサイトでの数値スコアは未登録。
* **ポジティブな評価**:
  * 「ばらばらに開いていた Claude Code や Codex のターミナルを一つの受信トレイに集約でき、どのエージェントが承認待ちか一目で分かる」（技術記事・YouTube紹介より要約）
  * 「Electronを捨ててGo + MyGoのネイティブアプリへ移行しており、さらにiPhone/Androidまで公式アプリで揃っているクロスプラットフォーム体験が魅力」（GitHub・技術解説より要約）
  * 「MITライセンスで完全無料、E2EEリレーまでオープンソース化されており、プロプライエタリな統合プラットフォーム疲れに対する有力な選択肢になっている」（Reddit/Hacker Newsの関連議論より要約）
* **ネガティブな評価 / 改善要望**:
  * 「更新頻度が非常に高く、公開直後ということもあって細かなバグ修正や挙動変更（UI表示・タイムアウト・プロキシ処理など）が連日続いている」（GitHub Issues・コミット履歴より要約）
  * 「バックエンドがNode.jsとGoのハイブリッド移行期間にあり、内部構成を追う開発者にとっては変更点の把握が難しい」（リポジトリ構造より要約）
  * 「プラグインが非サンドボックスで動作するため、企業環境やセキュリティ要件の厳しい現場では導入ポリシーの整理が必要」（設計ドキュメントより要約）
* **特徴的なユースケース**:
  * 外出中にスマートフォンのプッシュ通知から、自宅・開発サーバーで実行中のAIエージェントが求めるコマンド実行承認をピンポイントで返答するモバイル開発監視。
  * Claude Codeを「Lead」役として、CodexやPiのワーカーへ並列にサブタスクを振り分けるマルチエージェント協調開発。

## **16. 直近半年のアップデート情報**

* **2026-12-26**: `v0.4.3114` をリリース。Androidのチャット行スワイプ操作（半分以上でアクション実行・確認表示・削除Undo）、iOS Appsメニューの位置修正、エージェントのコマンド実行待ち時のプッシュ通知に必要コマンドを明示して該当コマンドのみ応答許可する改善、モバイルターミナルの差分領域更新による高速化を実施。
* **2026-12-26**: `yetone/alma` 本体リポジトリにて多数の修正を統合（`network.proxy` 未設定時の環境変数プロキシフォールバック、事前ナレーションやthinkブロックを除外した最終応答プレビュー通知、`server-go` でのcron通知前Node起動待機、サブエージェント承認カード同期、GPT Chatメッセージプレフィックス安定化、Tailscaleアドレス検出改善など）。
* **2026-12-26**: `v0.4.3100`〜`v0.4.3113` を連続リリースし、デスクトップ・モバイル双方の安定性向上とバグ修正を短サイクルで反映。
* **2026-12-24**: `yetone/alma` をMITライセンスでGitHub上にオープンソース公開。Go + MyGoネイティブデスクトップ、`server-go`、iOS/Androidネイティブアプリ、`relay-server`、`shared/` を含むモノレポ構成で提供開始。

(出典: [Alma リリース一覧](https://github.com/yetone/alma-releases/releases)、[Alma GitHubリポジトリ](https://github.com/yetone/alma))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Alma | T3 Code | Paseo | Orca | Pi |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 複数エージェント統合管理 | ◎<br><small>herdr上の複数CLIをチャット化</small> | ◎<br><small>複数エージェントを統合制御</small> | ◎<br><small>複数プロバイダーを統合管理</small> | ◎<br><small>Gitワークツリー並列管理</small> | △<br><small>単体ハーネス中心</small> |
| **基本機能** | 独自エージェント内蔵 | ◎<br><small>マルチプロバイダー・MCP対応</small> | ◯<br><small>既存API/サブスク活用</small> | ◯<br><small>CLI/デスクトップ連携</small> | ◯<br><small>Orca Bots搭載</small> | ◎<br><small>極小コア＋高い拡張性</small> |
| **マルチエージェント** | 協調ワークフロー | ◎<br><small>Swarm・Lead・Boards搭載</small> | ◯<br><small>複数セッション切替</small> | ◯<br><small>オーケストレーション機能</small> | ◎<br><small>ネスト型並列実行</small> | △<br><small>拡張パッケージ依存</small> |
| **プラットフォーム** | デスクトップネイティブGUI | ◎<br><small>Go + MyGo (非Electron)</small> | ◯<br><small>デスクトップアプリ提供</small> | ◯<br><small>デスクトップアプリ提供</small> | ◎<br><small>Chat/CLI相互切替ADE</small> | ×<br><small>ターミナルベース</small> |
| **プラットフォーム** | モバイル連携 (iOS/Android) | ◎<br><small>SwiftUI/Compose + E2EE</small> | ◎<br><small>iOS/Androidアプリ対応</small> | ◎<br><small>E2EEリレーでスマホ操作</small> | ◯<br><small>モバイル連携対応</small> | ×<br><small>非対応</small> |
| **ライセンス** | オープンソース / 無料 | ◎<br><small>MITライセンス・無料</small> | ◎<br><small>OSS・無料</small> | ◎<br><small>OSS・無料</small> | ◎<br><small>MITライセンス・無料</small> | ◎<br><small>OSS・無料</small> |
| **非機能要件** | 日本語UI対応 | ◎<br><small>UI・リリースノート日本語対応</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Alma** | herdr向けGUIクライアント兼エージェントハーネス | Go + MyGoの非ElectronネイティブUI、E2EEモバイル連携、Swarm/Lead/Boards、日本語対応 | OSS公開直後で仕様変更が速い。プラグイン非サンドボックス | 軽量ネイティブGUIとモバイル承認を重視し、日本語環境で複数エージェントを協調させたい場合 |
| **T3 Code** | 複数コーディングエージェントのコントロールプレーン | 既存サブスク・APIを活かした統合UXとモバイル対応 | 開発初期段階で不安定さが報告される場合がある | シンプルなコントロールプレーン構成で複数モデル・エージェントを横断利用したい場合 |
| **Paseo** | デスクトップ・スマホ・CLI対応のオーケストレーター | E2EEリレーによる安全なリモートアクセス、ブラウザ操作・スケジュール実行 | 日本語対応が限定的 | 既存のOSSオーケストレーターでスケジュール実行やリモート操作を重視する場合 |
| **Orca** | Gitワークツリー分離型エージェント開発環境（ADE） | 圧倒的なコミュニティ規模、DiffアノテーションやDesign Mode、ネスト実行 | 英語UI中心でGitワークツリー前提の学習コストがある | Gitワークツリー隔離を軸に多数の並列タスクをデスクトップADEで回したい場合 |
| **Pi** | 極小システムプロンプトのターミナル型ハーネス | CodemodeやMCPネイティブ対応による極めて高い拡張性・透明性 | ターミナル・TypeScript拡張前提でGUIやモバイルアプリがない | 軽量なCLI中心で自分専用のエージェント基盤を徹底的に作り込みたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Almaは、2026年12月のOSS公開直後から極めて高い注目を集めている次世代AIエージェントハーネス兼GUIクライアントである。ElectronからGo + MyGoネイティブUI（およびWasm Web UI）への刷新、iOS/AndroidネイティブアプリとE2EEリレーによるモバイル承認体験、Swarm・Lead・Boardsといった多層的なマルチエージェント協調機能、そして標準的な日本語対応とMITライセンスによる透明性がバランスよく揃っている。現時点では `server-go` 移行途上であることや更新頻度の高さから安定性の観点で注意は必要だが、完成度と将来性の双方で頭一つ抜けたプロダクトといえる。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・Piなど複数のターミナル型コーディングエージェントを日常的に並列運用しており、状態管理と承認フローを効率化したいエンジニア。
  * 外出先や移動中にスマートフォンから安全にエージェントへ応答・承認を行いたい個人開発者やスタートアップチーム。
  * 日本語UI・ローカルファースト・セルフホスト可能なE2EEリレーを重視する開発環境。
* **選択時のポイント**:
  * ターミナル中心で極限までシンプルに拡張したい場合は **Pi**、Gitワークツリー分離と成熟した大規模コミュニティを重視する場合は **Orca** が有力候補となる。一方、**軽量なネイティブGUI・iOS/Android連携・日本語対応・Swarm/Leadによるエージェント協調**を一気通貫で求めるのであれば、**Alma** が最有力な選択肢となる。
