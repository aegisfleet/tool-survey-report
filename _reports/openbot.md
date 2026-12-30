---
title: OpenBot 調査レポート
tool_name: OpenBot
tool_reading: オープンボット
category: エージェントプラットフォーム
developer: Synthetify Labs sp. z o.o.
official_site: https://openbot.run/
date: '2026-12-30'
last_updated: '2026-12-30'
tags:
  - AI
  - エージェント
  - ローカルAI
  - 自動化
  - 開発者ツール
description: Codex・Claude Code・Gemini・Grokなどの既存AIプランやローカルLLMを束ね、ローカルファースト環境で複数AIエージェントをチームとして協働させるデスクトップワークスペース。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料（非商用）/ €10/月〜（商用ライセンス）
  target_users:
    - 開発者
    - 個人ユーザー
    - スタートアップ・小規模チーム
  latest_highlight: 2026年12月にv0.97.0をリリースし、MCP経由のサーバー間連携（Server Links）やNEAR Intents決済機能に対応
  update_frequency: 高
evaluation:
  score: 78
  base_score: 70
  plus_points:
    - point: 6
      reason: Codex・Claude Code・Gemini・GrokやローカルLLMを横断利用し、複数エージェントが共有チャンネルやタスク委譲で協働できる独自構成
    - point: 4
      reason: 個人・非商用利用は全機能無料で、Docker・VPSセルフホスト・Nix・iOS/Android/Chrome拡張まで幅広く対応
    - point: 4
      reason: 2026年8月の初版公開から167リリース（v0.97.0）・GitHubスター20.4k超と極めて活発に開発が継続
    - point: 3
      reason: デスクトップ・Web・モバイルの各UIが日本語を含む18言語に対応
  minus_points:
    - point: -4
      reason: デフォルトでFull access権限のため、ローカル環境での誤操作やプロンプトインジェクション時のリスクが高い
    - point: -3
      reason: ソースアベイラブル（PolyForm Noncommercial 1.0.0）であり、業務・商用利用には別途有料の商用ライセンスが必要
    - point: -2
      reason: 2026年8月登場の新しい製品であり、G2・Capterra・ITreview等の主要レビューサイトでの評価実績がまだ少ない
  summary: 既存AIサブスクリプションを活かした高機能なローカルファースト型マルチエージェント基盤だが、デフォルト権限と商用ライセンス条件の確認が必須。
links:
  github: https://github.com/openbot-hub/openbot
  documentation: https://github.com/openbot-hub/openbot/tree/main/docs
relationships:
  related_tools:
    - Grok Bot
    - Hermes Agent
    - OpenClaw
    - Paperclip
    - Claude Cowork
    - Manus
    - Codex app
---

# **OpenBot 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenBot
* **ツールの読み方**: オープンボット
* **開発元**: Synthetify Labs sp. z o.o.（ポーランド・Trzebunia、KRS: 0000895882）
* **公式サイト**: [https://openbot.run/](https://openbot.run/)
* **関連リンク**:
  * GitHub: [https://github.com/openbot-hub/openbot](https://github.com/openbot-hub/openbot)（ソースアベイラブル・スター約20,459／2026年12月時点）
  * ドキュメント: [https://github.com/openbot-hub/openbot/tree/main/docs](https://github.com/openbot-hub/openbot/tree/main/docs)
  * ステータスページ: [https://status.openbot.run](https://status.openbot.run)
  * モバイル・拡張機能: [App Store (iOS)](https://apps.apple.com/us/app/openbot-run/id6807024266) | [Google Play (Android)](https://play.google.com/store/apps/details?id=run.openbot.mobile) | [Chrome ウェブストア](https://chromewebstore.google.com/detail/openbot/eggdpikcggoicfcfdpdihfkinajchpfj)
  * コミュニティ: [Discord](https://discord.openbot.run) | [X (@OpenBot_)](https://x.com/OpenBot_)
  * レビューサイト: [Product Hunt](https://www.producthunt.com/products/openbot-3)（G2・Capterra・ITreviewは2026年12月時点で登録なし）
* **カテゴリ**: エージェントプラットフォーム
* **概要**: OpenBot（`openbot.run`）は、ユーザーが既に契約しているAIサービス（Codex/ChatGPT、Claude Code、Gemini、Grokなど）やローカルLLM（Ollama、LM Studio等）を1つのデスクトップワークスペースに統合し、複数のAIエージェントを「チームメンバー」として協働させるローカルファースト型プラットフォームである。各エージェントは固有の役割・作業ディレクトリ・会話履歴・メッセージキューを保持し、共有チャンネルでのタスク委譲、組み込みブラウザ操作、MCP経由のサーバー間連携などを通じて自律的に業務を進める。なお、CopilotKitが提供する別プロジェクト（`open.bot`）とは異なる独立した製品である。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のAIチャットツールは単一モデル・単発スレッドでの利用が中心であり、複数モデルを使い分けながら継続的なプロジェクト文脈・ローカルファイル・ブラウザ作業を連携させる際に、コピペや手動でのタスク受け渡しがボトルネックになっていた。また、クラウド完結型エージェント基盤ではデータプライバシーや追加従量課金の負担が課題となっていた。
* **想定利用者**: 個人開発者、AIパワーユーザー、リサーチャー、コンテンツ制作者、スタートアップおよび小規模〜中規模チーム。
* **利用シーン**:
  * **コンテンツ・リサーチチームの編成**: Codexで情報収集・下書き作成、Claude Codeで検証・構造化、Grokで最新トレンド調査を分担させ、共有チャンネル内で成果物を引き継ぐ。
  * **ソフトウェア開発とマイグレーション**: 既存コードベースの解析・実装・テスト作成を役割別エージェントに並列実行させ、プランの利用上限到達時には別プロバイダーへワークスペースを維持したまま自動切替する。
  * **外出先からのエージェント運用・監視**: 自宅PCやVPS上のOpenBotサーバーにiOS/AndroidアプリやWhatsApp経由で指示を送り、進行状況の確認や承認を行う。
  * **定期フォローアップと業務自動化**: プロアクティブ機能により、締切前の確認・ドラフト提案・定型リサーチの毎朝実行を自動化する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph UserLane["ユーザー"]
    A["共有チャンネルでタスクを依頼"]
    F["結果の確認・承認・追加指示"]
  end
  subgraph OpenBotLane["OpenBotホスト"]
    B["タスク owner が計画・キュー登録"]
    D["ファイル転送・ブラウザ操作・結果集約"]
  end
  subgraph AgentLane["AIプロバイダー・ローカルLLM"]
    C["Codex・Claude Code・Gemini等で推論"]
  end
  subgraph ExtLane["外部サービス・MCP"]
    E["Notion・Linear・他サーバーMCP等と連携"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> D
  D --> F
```

* **代表的な流れ**: ユーザーがデスクトップやモバイルからタスクを依頼すると、OpenBotホスト上のタスク担当エージェントが計画を立ててFIFOキューに格納し、接続されたAIプロバイダーへ推論を委譲する。必要に応じてローカルファイル転送・組み込みブラウザ・外部MCPサービスを組み合わせて処理を進め、最終成果物をユーザーへ返却する。

## **3. 主要機能**

* **マルチプロバイダー統合（BYOS/BYOK）**: OpenBot自体はAIモデルを提供せず、Codex（ChatGPTプラン）、Claude Code（Claudeプラン）、Gemini（Google AI Pro/Ultra）、Grok CLI、OpenCode、Cursor CLI、Cline CLI、Kimi Code CLI、Devin CLI、GitHub Copilot CLI、Mistral Vibe、Hermes Agent（ACP経由）、OpenAI互換API、Ollama/LM Studioのローカルモデルを統合利用できる。
* **永続的なエージェントチームと共有チャンネル**: 各エージェントは専用のワークスペース（`~/OpenBot/Agents/<agent-id>`）、カスタム指示、アバター、会話履歴、コンテキスト監視を保持する。共有チャンネルではタスクオーナーの指定、明示的な委譲、停止・再開・再割り当て・アーカイブが可能。
* **プロバイダー切替とフォールバック**: アプリ再起動や別プロバイダーへの切り替え後もワークスペースと会話履歴を維持できる。契約プランの上限到達や障害時には、バックアップモデルの別プロバイダーへ自動移行し、チャット内に切り替え通知を残す。
* **プロアクティブ機能（Proactivity）**: デフォルトで有効化されており、メインチャットで予定やタスクを伝えると、締切前に確認質問やドラフト提案を自発的に送る。サーバーごとの通知頻度調整やメール・カレンダー連携、全体一時停止が可能。
* **組み込みサンドボックスブラウザ**: エージェントがページを開いて内容確認・操作・ダウンロードを行える永続的な埋め込みブラウザを搭載。Electronの別セッションで動作し、`window.openbot` や管理対象ローカル添付ファイルにはアクセスできない設計。
* **Glide（画面オーバーレイ音声・操作アシスタント）**: `Control+Space`（macOS）または `Ctrl+Space`（Windows/Linux）で任意のアプリ上に起動でき、音声またはテキストで質問・画面描画・アプリ操作・Webサイト表示を実行する。送信・決済・完全削除などの最終操作前には必ず確認を求める。
* **MCPサーバー & Server Links**: オプションのMCPサーバーを内蔵し、スコープ付きAPIキーで外部アプリや他のOpenBotサーバーと連携できる。2026年12月公開の「Server Links」により、ローカルPC上のエージェントからVPS上のエージェントへタスク・ファイルを直接受け渡せる。
* **多彩なクライアント・メッセージング連携**: macOS・Windows・Linuxのデスクトップアプリ、Webアプリ（`openbot.run/app`）、iOS/Androidアプリ、Chrome拡張機能、Obsidianプラグイン、WhatsApp連携、Google Meetへのゲスト参加（`/meet` コマンド）に対応。
* **クラッシュ耐性のあるFIFOキューと大容量添付**: メッセージはFIFOキューで一時停止・再開・キャンセル・クラッシュ復旧に対応。MP3/MOV/MP4/ZIP/SVG/その他任意ファイルを1ファイル100MB・1メッセージ250MB・最大50ファイルまで添付可能。
* **NEAR Intents暗号資産決済連携**: 2026年12月に追加されたウォレット機能により、エージェントごとに利用可否・1日あたりの上限額・自動承認ルールを設定し、チャット内の支払いカードで承認・却下できる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのクライアント・サーバー構成（Electron + SolidJS + Cloudflare Workersハイブリッド）。主要な処理・データ保存・エージェント実行はユーザー自身のPCまたはセルフホストVPS上で完結し、アカウント認証やWebRTCシグナリング・トンネル管理などの制御プレーンにのみCloudflare Workers（D1・R2）を利用する。

```mermaid
flowchart TB
  subgraph ClientLayer["クライアント層"]
    Desktop["デスクトップアプリ (SolidJS / Electron Renderer)"]
    Mobile["モバイルアプリ (iOS / Android / Expo Go)"]
    WebExt["Webクライアント / Chrome拡張"]
  end
  subgraph HostLayer["OpenBotホスト (ローカルPC / VPS / Docker)"]
    Main["Electron Mainプロセス (型付きIPC / セキュリティ制御)"]
    Backend["バックエンド (スケジューラー / 転送 / プロバイダーアダプター)"]
    SQLite["SQLite (openbot.db イベントログ・キュー)"]
    Workspaces["エージェント作業ディレクトリ (~/OpenBot/Agents)"]
    Browser["サンドボックスWebContentsView (埋め込みブラウザ)"]
    MCPServer["内蔵MCPサーバー (Server Links対応)"]
  end
  subgraph ProviderLayer["AIプロバイダー実行層"]
    Stdio["ローカルCLI (Codex App Server / Claude Code / Grok CLI等)"]
    LocalLLM["ローカルLLM (Ollama / LM Studio)"]
    ACP["ACPエージェント (Hermes Agent等)"]
  end
  subgraph ControlLayer["クラウド制御プレーン (Cloudflare Workers)"]
    AuthAPI["TanStack Start + Solid 2 アカウントAPI"]
    D1R2["D1 (アカウント・ハッシュ化セッション) / R2 (アバター)"]
    Signal["WebRTC Signal / TURN (セルフホスト可)"]
  end

  Desktop -->|"型付きPreloadブリッジ"| Main
  Mobile -->|"WebRTC v3 暗号化通信"| Signal
  WebExt -->|"WebRTC v3 暗号化通信"| Signal
  Signal --> Main
  Main --> Backend
  Backend --> SQLite
  Backend --> Workspaces
  Backend --> Browser
  Backend --> MCPServer
  Backend -->|"stdio JSONL / stream JSON"| Stdio
  Backend -->|"OpenAI互換API"| LocalLLM
  Backend -->|"ACP"| ACP
  Main -->|"HTTPS認証・ワンタイムコード"| AuthAPI
  AuthAPI --> D1R2
```

* **主要コンポーネントとデータフロー**:
  * **Electron Main / Preload / Renderer**: `src/main` がウィンドウセキュリティ・ローカルプロトコル・型付きIPCを管理し、`src/preload` が厳格に型付けされた `window.openbot` API のみを SolidJS ベースのレンダラー（`src/renderer`）へ公開する。
  * **バックエンドと永続化**: `src/backend` がプロバイダーアダプター、メッセージスケジューリング、ファイル転送（`~/OpenBot/Shared/Transfers`、SHA-256メタデータ入りマニフェスト付き）、埋め込みブラウザを統括する。会話履歴・イベントログ・キュー・プロバイダーセッション紐付けはローカルの `userData/openbot.db`（SQLite）に保存される。
  * **リモートアクセス・暗号化通信**: デスクトップやモバイルからのリモート接続には WebRTC protocol v3 を用い、RPC・イベント・バイナリファイルを暗号化転送する。Expo Go上でも隠しExpo DOMコンポーネントで `RTCPeerConnection` を実行する仕組みを採用。
  * **クラウド制御プレーン**: Cloudflare Workers 上の TanStack Start + Solid 2 API（`apps/auth-api`）がメールワンタイムコード認証（有効期限10分・ハッシュ保存）やトンネル情報をD1に保持し、R2にアカウントアバターを保存する。セルフホスト版Signal/TURNも構築可能。
* **特筆すべき要素技術**:
  * **Bunワークスペース + TypeScript + SolidJS + Electron**: デスクトップ、Web、モバイル、2つのCloudflare Workers、i18nパッケージ（18言語）を単一のBunモノレポで管理。
  * **Agent Client Protocol (ACP) & Model Context Protocol (MCP)**: 異種エージェントの接続にはACP、外部ツール連携およびOpenBotサーバー間通信にはMCPを標準採用。
  * **プロバイダーCLIの自動管理とバージョン追従**: `OPENBOT_*_PATH` による明示上書きがない限り、OpenBot管理下のCLIランタイムを自動ダウンロード・起動時および1時間おきの更新チェックで維持する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**:
    * macOS: macOS 13 Ventura 以降（Apple Silicon / Intel、Apple公証済みDMG）
    * Windows: Windows 10 または 11（x64、署名済み `.exe` インストーラー）
    * Linux: 64-bitディストリビューション（x64 / arm64 AppImage。リモートデスクトップはX11環境が必要、Wayland非対応）
    * モバイル（ホストPCへの接続用）: iOS 16.4以降 / Android 7.0以降
  * **アカウント**: 接続するAIプロバイダーの既存プラン（ChatGPT、Claude、Google AI Pro/Ultra等）またはAPIキー、もしくはOllama/LM Studioのローカル環境。
* **インストール/導入**:
  * デスクトップ版は公式サイトの [ダウンロードページ](https://openbot.run/download) または GitHub Releases からインストーラーを取得する。
  * **Linuxヘッドレスサーバー（Ubuntu 24.04 / 26.04 + systemd）の場合**:

    ```bash
    curl -fsSL https://raw.githubusercontent.com/openbot-hub/openbot/main/scripts/install-server.sh | sudo bash
    sudo openbot login
    ```

  * **Docker（`linux/amd64` / `linux/arm64`）の場合**:

    ```bash
    curl -fsSLO https://raw.githubusercontent.com/openbot-hub/openbot/main/docker/seccomp.json
    docker run -d --name openbot --restart unless-stopped \
      --security-opt seccomp=seccomp.json --security-opt no-new-privileges:true \
      --shm-size 1g --stop-timeout 60 -v openbot-data:/data \
      ghcr.io/openbot-hub/openbot:latest
    docker exec -it openbot openbot login
    ```

  * **Nixの場合**:

    ```bash
    nix run github:openbot-hub/openbot
    nix profile install github:openbot-hub/openbot
    ```

* **初期設定**:
  1. アプリを起動し、オンボーディング画面から利用するAIプロバイダーを選択する（必要に応じて管理対象CLIを「Download」で自動導入）。
  2. OpenAI互換エンドポイントやローカルLLM（Ollama、LM Studio）を使う場合は、自動検出されたサーバーまたはAPIキー・ベースURLを登録する（例: `process.env.OPENAI_API_KEY` に相当する認証情報をアプリ設定へ入力）。
  3. 必要に応じてエージェントの **Permissions** をデフォルトの「Full access」から「Workspace only」または「Ask first」へ変更する。
* **クイックスタート**:
  * 1つのプロンプトで作成したいエージェントの役割を記述し、自動生成された指示・アバター・各セクションを確認して保存する。あとはチャットにタスクを送信すればキューに積まれ、順次処理が開始される。

## **6. 特徴・強み (Pros)**

* **既存サブスクリプションを無駄にしない統合力**: 新たに高額なプラットフォーム課金をせず、手持ちのChatGPT・Claude・Google AI Pro/Ultra契約や無料モデル・ローカルLLMを組み合わせてマルチエージェントチームを構築できる。
* **ローカルファーストによるデータ主権**: 会話ログ・ワークスペース・添付ファイル・埋め込みブラウザデータが自分のPCやVPSに保持され、クラウド型ツールに比べて情報管理の透明性が高い（ソースコードもGitHubで公開）。
* **圧倒的な開発スピードとエコシステム対応**: 2026年8月13日のv0.1.0から同年12月29日のv0.97.0までほぼ毎日リリース（167件）され、MCP Server Links、WhatsApp、Google Meet、Obsidian、Glide、NEAR Intents決済など先進機能を矢継ぎ早に実装している。
* **充実した日本語を含む18言語対応**: デスクトップ・Web・モバイルの全クライアントが `@openbot/i18n` で日本語（`ja`）に翻訳済みであり、アラビア語・ヘブライ語のRTLレイアウトにも対応している。
* **プロバイダー障害・上限時の継続性**: 同一ワークスペースと会話履歴を保ったまま別プロバイダーへ移行・フォールバックできるため、レートリミットによる作業中断を防げる。

## **7. 弱み・注意点 (Cons)**

* **デフォルトの権限が広くセキュリティ管理が必須**: エージェントはデフォルトで「Full access」権限（確認なしでファイル変更・コマンド実行・ネットワーク利用・埋め込みブラウザ操作）を持つ。公式FAQやコミュニティでも、信頼できるタスクのみを任せること、バックアップを取ること、またはVPS/隔離環境での運用が推奨されている。
* **完全なOSS（OSI承認オープンソース）ではない**: GitHubでソースコードは公開されているが、v0.1.12以降のライセンスは **PolyForm Noncommercial 1.0.0** である（v0.1.11以前はApache-2.0）。業務・クライアントワーク・自社サービス組み込みなどの商用利用には別途有料の商用ライセンスが必要。
* **プロバイダー規約への配慮と外部送信**: データはローカル保存されるが、エージェントが送信するプロンプトや開いたWebページは接続先のAIプロバイダーや外部サイトへ通信される。
* **Linux Waylandやサーバー単体での制約**: Linuxのリモートデスクトップ機能はX11環境のみでWayland非対応。またGeminiのサインインは `127.0.0.1` コールバックが必要なため、デスクトップブラウザのないヘッドレスサーバー単体では完了できない。
* **成熟度とレビュー実績の少なさ**: 2026年8月に公開された新しいプロダクトであり、ほぼ毎日リリースされる反面、アップデート時に手動設定修正が必要になるケースがある（v0.97.0の「Ask first」複製時の注意など）。また日本語対応はUIが中心で、公式ガイド・ドキュメント・サポート窓口は英語が主である。

## **8. 料金プラン**

OpenBotは「自分のPCで動かす個人・非商用利用」は完全無料だが、**業務・商用利用（ライセンス）**および**24時間稼働クラウド環境（ホステッドサーバー）**は有料となる。以下は公式サイト（EUR表示・年払い時20%割引あり）の公開価格に基づく。

### **8.1 ホステッドサーバー（任意・24時間稼働）**

| プラン名 | 月額（年払時 / 月払時） | 主な特徴・対象ユーザー |
|---------|------|---------|
| **No server（ローカル実行）** | 無料（€0） | 自分のPCまたは自前VPSで実行。全機能が利用可能 |
| **Starter** | €24/月（月払 €30/月） | 個人向けマネージドサーバー |
| **Standard** | €40/月（月払 €50/月） | 小規模チーム向け（最大5メンバー目安・Best value） |
| **Pro** | €80/月（月払 €100/月） | 大規模なブラウザ操作・高負荷ワークロード向け |

### **8.2 商用ライセンス（業務利用時に必要）**

| プラン名 | 月額（年払時 / 月払時） | 主な特徴・対象ユーザー |
|---------|------|---------|
| **No license（非商用）** | 無料（€0） | 個人利用・学習・研究などの非商用利用（PolyForm Noncommercial 1.0.0） |
| **Starter license** | €7.20/月（月払 €10/月・サーバー併用10%引含む） | 1メンバー用・月50クレジット付与 |
| **Team license** | €18/月（月払 €25/月・サーバー併用10%引含む） | 2メンバー込み（追加1名ごと +€10.80/月）・月150クレジット付与 |
| **Enterprise** | 個別見積もり | 大規模サーバー・25メンバー超・専用エンタープライズサポート |

* **課金体系**: ホステッドサーバーはサーバープラン単位、商用ライセンスはシート（人間ユーザー）単位で課金される。**AIエージェント自体はシート数にカウントされない**。またAI推論費用は別途各AIプロバイダーへの支払い（既存プランまたはAPI従量課金）となる。通貨はEUR・USD・PLN・BRLから選択可能。
* **無料トライアル**: 個人・非商用利用自体が期限・機能制限なしの無料のため、導入検証にトライアル契約は不要。

## **9. 導入実績・事例**

* **導入企業**: 2026年8月リリースの比較的新しいプロダクトのため、公式サイト上で具体的な大手導入企業名や数値付きのケーススタディは公開されていない。
* **導入事例**: 公式ガイドやコミュニティでは、Codex・Claude・Grokを組み合わせたコンテンツリサーチチーム、ローカルPCとオフィスVPS間のServer Linksを使ったCSV分析連携、WhatsApp経由のリモート指示運用、自宅サーバー（Umbrel / Docker）での24時間稼働エージェントなどの活用パターンが紹介されている。
* **対象業界**: ソフトウェア開発、コンテンツ制作・マーケティング、個人リサーチ、Web3/DeFi自動化（Aaveプラグイン・NEAR Intents決済）などの分野で採用が進んでいる。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリの `docs/` 配下にアーキテクチャ、セルフホスト、Docker、AWS ECS、Umbrel、MCP、トラブルシューティング、i18n等の詳細な技術文書が整備されているほか、公式サイトの [Guides](https://openbot.run/guides) にステップバイステップの手順が公開されている（英語中心）。
* **コミュニティ**: 公式 [Discord](https://discord.openbot.run) および GitHub Issues/Discussions（`openbot-hub/openbot`）、X（`@OpenBot_`）が活発に運用されている。
* **公式サポート**: 公式サイトの問い合わせ窓口（`https://openbot.run/contact`）やプライバシー・ライセンス窓口（`privacy@openbot.run` / `licenses@openbot.run`）が提供されている。Teams・Enterprise契約向けには導入・テスト・オンボーディング・継続サポートを含むマネージド支援が用意されている。対応言語は英語が基本。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 内蔵MCPサーバー（ローカルおよびHTTPSリモートMCP、スコープ付きAPIキー・OAuthクライアント対応）、ローカルスクリプトAPI、外部サービスからルーティンを起動するWebhook機能、チーム向けStatus Webhookを提供。
* **外部サービス連携**:
  * **生産性・ナレッジ**: Notion、Linear、Obsidian（専用プラグインあり）、Figma、Canva
  * **コミュニケーション**: WhatsApp、Google Meet（`/meet` コマンドでゲスト参加）、メール・カレンダー（Proactivity連携）
  * **Web3・決済**: Aave、NEAR Intents（暗号資産決済ウォレット）
  * **AIプロバイダー**: Codex/ChatGPT、Claude Code、Gemini、Grok、Cursor CLI、Cline CLI、OpenCode、Kimi Code CLI、Devin CLI、GitHub Copilot CLI、Mistral Vibe、Hermes Agent、Ollama、LM Studio
  * **インフラ・デプロイ**: Docker、Ubuntu systemd、AWS ECS、Umbrel、Nix、Cloudflare Workers/D1/R2

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **TypeScript / Bun / SolidJS** | ◎ | 本体の開発スタックそのものであり、コントリビューション・プラグイン開発・カスタム拡張との親和性が極めて高い | 独自の社内変更を商用配布する場合はCLA/ライセンス確認が必要 |
| **MCP対応ツール・外部API** | ◎ | 標準MCPサーバーを内蔵し、Server LinksやサードパーティMCPサーバーと相互運用可能 | 公開WebhookやリモートMCP利用時はホストがオンラインである必要がある |
| **ローカルLLM (Ollama / LM Studio)** | ◯ | 自動検出に対応し、API費用ゼロ・完全ローカルで推論を完結できる | モデルの推論品質やツール呼び出し精度はローカルハードウェア性能に依存 |
| **Linux VPS / Docker / Umbrel** | ◯ | 公式インストーラー・seccompプロファイル付きDockerイメージ・AWS ECS/Umbrelガイドが充実 | Wayland上のリモートデスクトップ非対応。Gemini認証はヘッドレス不可 |
| **Windows / macOS デスクトップ** | ◯ | 署名・公証済みインストーラーを提供し、Glideオーバーレイやモバイル連携をフル活用可能 | デフォルトFull access権限のため、バックアップや権限見直しが推奨される |

## **12. セキュリティとコンプライアンス**

* **認証**: Cloudflare Workers上のアカウントAPIによるメールワンタイムコード認証（有効期限10分・ハッシュ保存、期限切れ/消費済みレコードは日次で自動削除）。クライアント側は暗号化されたセッショントークンのみを保存し、リモート接続にはWebRTC v3暗号化通信とスコープ付きMCP APIキー/OAuthを使用する。CodexやClaudeの認証情報は各CLI側が保持し、OpenBotストレージにはコピーされない。
* **データ管理**: ローカルファースト設計により、ワークスペース・会話履歴・添付ファイル・埋め込みブラウザデータは実行中のPCまたはセルフホストサーバーに保存される。埋め込みブラウザはサンドボックス化された別Electronセッションで動作し、特権IPCや管理ファイルへアクセスできない。一方でエージェント自体はデフォルトで **Full access** 権限を持つため、ホストから隔離されたサンドボックスではない（設定で **Workspace only** / **Ask first** に制限可能、対応範囲はプロバイダーとOS依存）。
* **準拠規格**: GDPRに対応しており、公式サイト上でプライバシーポリシー（2026年12月15日更新）およびデータ処理契約（DPA、2026年11月20日更新）を公開している（ポーランド法人としてEU圏法規に準拠）。ホステッドサーバー提供時にはOpenBotがデータ処理者（Data Processor）として機能する。SOC 2やISO 27001、ISMAPの取得状況は公式サイト上で公開されていない。個別の確認は問い合わせが必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Slackなどのチャットアプリに近い左サイドバー＋チャンネル／エージェント構成で、直感的に複数エージェントを切り替えられる。18言語（日本語含む）に対応し、カスタムテーマパレット（JSONファイルのホットリロード）やライト・ダークモードにも対応する。
* **学習コスト**: デスクトップアプリのダウンロードからプロバイダー接続・1プロンプトでのエージェント作成までの導入ハードルは低い。ただし、共有チャンネルのタスクオーナー制御、MCP Server Links、権限設定、セルフホストVPS運用、Docker/seccomp設定まで使いこなすには一定の技術知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **役割ごとのモデル最適化**: リサーチ・トレンド収集はGrokやGemini、コード生成・レビューはCodexやClaude Code、定型・軽量処理はローカルLLM（Ollama）やOpenCodeの無料モデルへと使い分け、コストと品質を両立させる。
  * **権限の段階的付与と専用ホスト運用**: 本番コードや機密ファイルを含む普段使いのPCではなく、専用のDockerコンテナやVPS上でOpenBotサーバーを常時稼働させ、ローカルPCからはServer Linksやモバイルアプリで接続する。
  * **フォールバック設定の事前構成**: レートリミットで長時間タスクが止まらないよう、別プロバイダーのバックアップモデルをあらかじめ設定しておく。
* **陥りやすい罠 (Antipatterns)**:
  * **Full accessのまま未信頼Web・外部入力を処理する**: プロンプトインジェクション等でローカルファイルやSSH鍵に触れられるリスクがある。重要なエージェントは **Workspace only** または **Ask first** に設定すること。
  * **商用業務での無償ライセンス誤用**: 「GitHubでソースコードが公開されている＝Apache/MITの自由なOSS」と誤認し、社内業務やクライアント案件で商用ライセンスなしに利用してしまうケース（v0.1.12以降はPolyForm Noncommercial 1.0.0）。
  * **更新後の設定確認漏れ**: 高頻度リリースのため、ホストとクライアントのバージョン不一致やアップグレード注記（例: v0.97.0の複製エージェント権限確認）を見落とすと一部機能が使えなくなる場合がある。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Product Hunt（`openbot-3`）、Reddit、Hacker News、Google Playストア（`run.openbot.mobile`）。※G2・Capterra・ITreviewには2026年12月時点でレビューの登録なし。また検索結果ではCopilotKitの `open.bot` と混同された投稿も見られるため、`openbot.run` に固有の評価のみを抽出した。
* **総合評価**: 定量スコアが確立した主要BtoBレビューサイトへの掲載は未確認。開発者コミュニティ（GitHubスター20.4k超・Product Hunt・Reddit・HN）では概ね高評価を得ている。
* **ポジティブな評価**:
  * 既存のClaude・Codex・Gemini・Grokプランを1つのワークスペースにまとめて使えるため、ベンダーロックインや高額な追加従量課金を避けられる点が高く評価されている（Reddit / Product Huntの要約）。
  * 単発チャットではなく、専門役割を持つ複数エージェントが互いにファイルやタスクを引き継ぐ「AIチーム」のUIが直感的で実用的だという声が多い（Product Hunt / Redditの要約）。
  * デスクトップアプリだけでなく、iOS/Androidアプリ・Chrome拡張・セルフホストVPSを組み合わせて外出先からもエージェントを操作できる柔軟性が支持されている（Google Play / Redditの要約）。
* **ネガティブな評価 / 改善要望**:
  * エージェントにシェル・ファイル・ブラウザへの深い権限を与える設計上、メインPCではなく専用VPSや隔離環境で動かす必要があるというセキュリティ上の注意喚起が目立つ（Reddit / Hacker Newsの要約）。
  * ほぼ毎日リリースされる開発速度の裏返しとして、セットアップや権限管理、セルフホスト設定には一定の技術知識が必要で、一般向けチャットアプリに比べると導入の工夫が求められる（コミュニティ投稿の要約）。
  * 商用利用には別途有料ライセンス（PolyForm Noncommercial 1.0.0）が必要な点について、純粋なOSSと区別して確認すべきとの指摘がある。
* **特徴的なユースケース**:
  * 自宅やオフィスのVPSにOpenBotサーバーを常時稼働させ、日中はPCとObsidianプラグインから、移動中はスマホやWhatsAppから指示を出す「パーソナルAI運用基盤」として利用されている。

## **16. 直近半年のアップデート情報**

2026年8月13日の初回リリース（v0.1.0）から同年12月29日の最新リリース（v0.97.0）まで、約4ヶ月半で167件のリリースが行われている。主なマイルストーンは以下の通り。

* **2026-12-29**: **v0.97.0** リリース。プロアクティブ提案のドラフトをチャット内に直接表示する改善、Piエージェントのコンテキスト圧縮20分タイムアウト保護、Traceのモデル呼び出し回数・待機時間の計測分離、Linked WhatsAppのグループ/DMリクエスト枠分離、エージェント削除時の添付・アクセス設定クリーンアップを実装。
* **2026-12-28**: **Server Links** ガイド・機能を公開。MCP経由で異なるOpenBotサーバー（ローカルPCとVPS、またはパートナーのサーバー）上のエージェント同士がタスクとファイルを相互連携できるようになった。
* **2026-12-22**: **NEAR Intents × OpenBot** の暗号資産決済機能をアップデート（初出は2026年12月1日）。エージェント単位の利用許可・日次上限額・自動承認条件・チャット内決済承認カードを提供。
* **2026-12-04**: **WhatsApp AI Agent** 連携ガイドを公開。リンクされたWhatsApp番号を通じてOpenBotエージェントと直接対話可能になった。
* **2026-12-02**: **OpenBot Referral Program** を開始。友人招待によるクレジット獲得の仕組みを導入。
* **2026-09-14**: 公式発表記事「Introducing OpenBot: A Shared Workspace for AI Agents」を公開。Grok Botに対するローカルファースト・ソースアベイラブルな代替として正式に訴求。
* **2026-09-08**: ローカルファースト設計の解説記事「Your work stays on your computer」を公開。データ境界・プライバシー設計を明確化。
* **2026-08-13**: **v0.1.0** 初回リリース公開（v0.1.11まではApache-2.0、以降のバージョンはPolyForm Noncommercial 1.0.0ライセンスに移行）。

（出典: [OpenBot GitHub Releases](https://github.com/openbot-hub/openbot/releases) / [OpenBot Changelog](https://openbot.run/changelog) / [OpenBot News](https://openbot.run/news)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenBot | Grok Bot | Hermes Agent | OpenClaw | Paperclip |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | マルチモデル・BYOS/BYOK | ◎<br><small>12種超CLI＋ACP＋ローカルLLM</small> | △<br><small>Grok中心</small> | ◯<br><small>複数プロバイダー対応</small> | ◯<br><small>複数LLM・ローカルAI対応</small> | ◯<br><small>外部エージェント統合型</small> |
| **基本機能** | 複数エージェント協働・共有チャンネル | ◎<br><small>タスク委譲・キュー・Server Links</small> | ◯<br><small>クラウドでチーム化</small> | △<br><small>単一エージェント中心</small> | △<br><small>ゲートウェイ型中心</small> | ◎<br><small>組織構造・ロール管理</small> |
| **実行環境** | ローカルファースト実行 | ◎<br><small>デスクトップ＋SQLite完結</small> | ×<br><small>クラウド中心</small> | ◎<br><small>CLI/ローカル実行</small> | ◎<br><small>ローカルファースト</small> | △<br><small>サーバー構築前提</small> |
| **実行環境** | 組み込みブラウザ・GUI操作 | ◎<br><small>WebContentsView＋Glide</small> | ◯<br><small>ブラウザ機能あり</small> | △<br><small>外部ツール依存</small> | ◯<br><small>ブラウザ・外部連携あり</small> | ×<br><small>オーケストレーション特化</small> |
| **クライアント** | デスクトップ/モバイルアプリ | ◎<br><small>Win/Mac/Linux/iOS/Android</small> | ◯<br><small>Web/モバイル対応</small> | △<br><small>CLI/WebUI中心</small> | ◯<br><small>各種メッセージング連携</small> | △<br><small>Webダッシュボード中心</small> |
| **ライセンス** | OSS / ソース公開 | △<br><small>ソース公開（非商用無料・商用有料）</small> | ×<br><small>プロプライエタリ</small> | ◎<br><small>オープンソース</small> | ◎<br><small>オープンソース</small> | ◎<br><small>オープンソース</small> |
| **非機能要件** | 日本語UI対応 | ◎<br><small>18言語完全翻訳（ja含む）</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenBot** | ローカルファーストのマルチエージェント・デスクトップワークスペース | 既存AIプラン統合、18言語UI、豊富なクライアント（iOS/Android/Chrome/Glide）、高頻度アップデート | デフォルトFull access権限、商用利用は別ライセンス必須 | 手持ちの複数AIプランとローカルPCを活かして安全・快適にAIチームを運用したい場合 |
| **Grok Bot** | クラウド完結型のAIエージェントワークスペース | 環境構築不要で即利用でき、マネージドに運用できる | ベンダーロックイン・利用枠課金・ローカルデータ制御の制約 | ローカルPC管理を避け、クラウド上で手軽に完結させたい場合 |
| **Hermes Agent** | オープンソースの自律型AIエージェント（OpenBot内からもACP連携可能） | OSSライセンスで自由度が高く、CLI/自動化との相性が良い | 非エンジニア向けGUIやマルチエージェント共有チャンネルが弱い | 開発者が完全OSSの自律エージェントをカスタマイズして運用したい場合 |
| **OpenClaw** | オープンソースのローカルファースト・パーソナルアシスタント | 完全OSS、多様なメッセージングツール連携と高い拡張性 | マルチエージェントのデスクトップ共有チャンネルやアプリ統合度はOpenBot優位 | 完全OSSかつメッセージング起点のパーソナル自動化基盤を求める場合 |
| **Paperclip** | 複数AIエージェントを企業組織のようにオーケストレーションするOSS基盤 | 組織図・ロール・予算・ガバナンス管理に特化 | サーバーセットアップが前提で、個人PCデスクトップアプリとしての手軽さは劣る | 複数エージェントの組織的ガバナンスをセルフホストサーバー上で構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * OpenBot（`openbot.run`）は、2026年8月の公開からわずか数ヶ月でGitHubスター20.4k超・167リリースに到達した、極めて勢いのあるローカルファースト型マルチエージェントプラットフォームである。最大の価値は、独自のモデルや高額課金を押し付けず、ユーザーが既に持つCodex・Claude Code・Gemini・Grok・ローカルLLMを「チーム」として束ね、共有チャンネル・埋め込みブラウザ・MCP Server Links・モバイル連携まで一貫して提供する点にある。一方、デフォルトのFull access権限と、v0.1.12以降のPolyForm Noncommercial 1.0.0ライセンス（商用利用は有料）は導入前に必ず把握すべき重要事項である。
* **推奨されるチームやプロジェクト**:
  * 複数のAIサブスクリプションを併用している個人開発者・パワーユーザー・リサーチャー。
  * データを手元や自社VPSに保持したまま、複数エージェントの分業・フォールバック・モバイルリモート操作を実現したい小規模チーム。
  * 日本語UIを備えたデスクトップアプリで、コーディングから調査・ドキュメント作成・定型自動化までを統合管理したいユーザー。
* **選択時のポイント**:
  * 個人・非商用で「既存AIプランを最大活用するローカルファースト環境」を求めるなら第一候補となる。一方、企業での業務利用・再販・商用組み込みを行う場合は **Starter / Team / Enterprise の商用ライセンス** 費用を見積もった上で、完全OSSの **Hermes Agent** / **OpenClaw** / **Paperclip** や、マネージド型クラウドサービスの **Manus** / **Grok Bot** / **Claude Cowork** と比較検討するのが合理的である。
