---
title: OrcaBot 調査レポート
tool_name: OrcaBot
tool_reading: オルカボット
category: エージェント実行環境/ランタイム
developer: Rob Macrae (Hyper-Int)
official_site: https://orcabot.com/
date: '2027-01-01'
last_updated: '2027-01-01'
tags:
  - AI
  - エージェント
  - 開発環境
  - セキュリティ
  - クラウド
description: Claude Code・Codex・Gemini CLIなどのAIコーディングエージェントを、シークレットブローカーとエグレス制御を備えた隔離Linux VM上で実行・協調運用できるマルチプレイヤーオーケストレーション基盤
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料（Desktop版）
  target_users:
    - 開発者
    - セキュリティ重視チーム
    - エンジニアリングチーム
  latest_highlight: 2026年12月に非ラテン文字表示名のWebアプリ対応修正およびPokerBench等のベンチマーク更新を実施
  update_frequency: 高
evaluation:
  score: 79
  base_score: 70
  plus_points:
    - point: 5
      reason: 隔離Linux VM・シークレットブローカー・エグレス監視・ポリシー制御付き連携など6層の多層防御を標準実装
    - point: 4
      reason: Figma風のマルチプレイヤーキャンバス上で複数エージェントと外部連携・内蔵Chromiumブラウザを統合管理可能
    - point: 3
      reason: macOS向けDesktop版がサブスクリプション不要で無料提供され、ローカル完結運用やCLI/TUI連携にも対応
    - point: 3
      reason: GitHub上での活発な更新と、SWE-bench ProやSlopCodeBench等を用いた継続的なベンチマーク公開
  minus_points:
    - point: -3
      reason: 公式サイト・ドキュメント・UIが英語中心で、Cloud版の具体的なサブスクリプション料金が未公開
    - point: -3
      reason: ソースコードは公開されているがLicenseRef-Proprietaryであり、OSI承認OSSではない
  summary: AIコーディングエージェントのセキュリティリスク（Lethal Trifecta）を環境層で抑止しつつブラウザから協調運用できる先進的な実行基盤
links:
  github: https://github.com/Hyper-Int/OrcaBot
  documentation: https://orcabot.com/docs
relationships:
  related_tools:
    - Orca
    - Docker Sandboxes
    - AWS Nitro Sandboxes
    - OpenHands
    - Claude Code
    - OpenAI Codex CLI
    - Devin
---

# **OrcaBot 調査レポート**

## **1. 基本情報**

* **ツール名**: OrcaBot
* **ツールの読み方**: オルカボット
* **開発元**: Rob Macrae（GitHub組織名: `Hyper-Int`）
* **公式サイト**: [https://orcabot.com/](https://orcabot.com/)
* **関連リンク**:
  * GitHub: [https://github.com/Hyper-Int/OrcaBot](https://github.com/Hyper-Int/OrcaBot)（ソース公開リポジトリ / ライセンス: `LicenseRef-Proprietary`）
  * ドキュメント: [https://orcabot.com/docs](https://orcabot.com/docs)
  * ブログ: [https://orcabot.com/blog](https://orcabot.com/blog)
  * ベンチマーク: [https://orcabot.com/benchmarks](https://orcabot.com/benchmarks)
  * ダウンロード（macOS）: [https://orcabot.com/download](https://orcabot.com/download)
* **カテゴリ**: エージェント実行環境/ランタイム
* **概要**: OrcaBotは、Claude Code・OpenAI Codex・Gemini CLIなどのサードパーティ製AIコーディングエージェントを、隔離されたLinux VM（サンドボックス）上で安全に実行・オーケストレーションするためのWeb・デスクトップ基盤である。Figma風のマルチプレイヤー無限キャンバス上にターミナル・内蔵Chromiumブラウザ・メモ・外部サービス連携ブロックを配置し、エッジで接続して協調作業を行える。APIキーをLLMに渡さないシークレットブローカーやアウトバウンド通信のエグレス監視など、多層防御のセキュリティ設計を標準で備える点が最大の特徴である。なお、stably.ai開発の別ツール「Orca（`orca.dev`）」やFiveM向けDiscord Botの同名プロジェクトとは異なる製品である。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIコーディングエージェントを個人PC上で直接動かした際に生じる「機密データへのアクセス」「外部通信」「信頼できないコンテンツ処理」の同時成立（Lethal Trifecta）による認証情報流出・破壊的操作リスクや、tmux・Tailscale等を用いた煩雑なローカル環境構築・セッション維持の課題を解決する。
* **想定利用者**: 複数のAIコーディングエージェントを安全に並列運用したいソフトウェア開発者、セキュリティ要件を重視するエンジニアリングチーム、リモート・非同期でエージェントの進捗を共有・レビューしたいスタートアップや開発組織。
* **利用シーン**:
  * ブラウザからゼロセットアップでClaude Code / Codex / Gemini CLIを隔離Linux VM上に起動し、APIキー漏洩を防ぎながら開発・デバッグを実行する。
  * 複数メンバーが同一のダッシュボード（キャンバス）をリアルタイムに共有し、ターミナル出力や内蔵ブラウザプレビューを見ながらレビュー・指示を行う。
  * あるエージェントにコードを実装させ、別プロバイダのモデルでレビューさせる相互検証ループ（Ralph Wiggum Loop）を構築する。
  * スケジューラー（Cron）やSlack・Discord・Gmail連携を組み合わせ、受信メールの条件付き返信やバックグラウンドの定型ワークフローを自律実行する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー・チーム"]
    A["ダッシュボード作成・タスク指示"]
    F["出力確認・ドメイン承認"]
  end
  subgraph ControlPlane["コントロールプレーン"]
    B["認証・ポリシー検証・シークレット保管"]
    D["OAuth API代理実行・監査ログ記録"]
  end
  subgraph Sandbox["隔離Linux VM (サンドボックス)"]
    C["AIエージェント実行・内蔵ブラウザ操作"]
    E["出力リダクション・結果返却"]
  end
  subgraph External["外部サービス・LLM API"]
    G["LLM推論・GitHub・Gmail等"]
  end
  A --> B
  B --> C
  C -->|"MCPツール要求"| D
  D -->|"ポリシー検証後"| G
  G -->|"応答・結果"| E
  E --> F
```

* **代表的な流れ**: ユーザーがダッシュボード上でターミナルにAIエージェントを起動しタスクを指示すると、コントロールプレーンが認証・ポリシー・シークレット注入を制御しながら隔離Linux VM内で処理が実行される。外部サービス連携や不明ドメインへの通信はコントロールプレーンのゲートウェイとエグレス監視を経由し、監査ログ記録と出力リダクションを経てユーザーへ返却される。

## **3. 主要機能**

* **ブラウザ完結のAIエージェント実行**: Claude Code、OpenAI Codex、Gemini CLI、通常シェルを、ローカルインストールやDocker設定なしでブラウザ上のターミナルから即座に起動できる。
* **Figma風マルチプレイヤーダッシュボード**: `@xyflow/react` ベースの無限キャンバス上に、ターミナル・メモ・Todoリスト・プロンプト・判断（Decision）ブロック・内蔵ブラウザ・外部連携ブロックを自由に配置・接続し、複数人でリアルタイム協調作業ができる。
* **内蔵Chromiumブラウザ（VNC配信）**: サンドボックスVM内で動作するChromiumブラウザをnoVNC経由でダッシュボードにライブ配信し、`localhost` 開発サーバーのプレビューやサブスクリプションログイン、Webアプリの動作確認を同じ画面で完結できる。
* **シークレットブローカーと出力リダクション**: APIキーはVMの環境変数には置かず、暗号化してコントロールプレーン側に保持し、許可されたAPIドメインへの通信時のみネットワーク層で代理注入する。万一ターミナル出力に秘密情報が含まれても自動マスキングされる。
* **エグレス通信監視（AI向けLittle Snitch）**: サンドボックスからのアウトバウンド通信を傍受し、未知のドメインへの接続を保留してユーザー承認を求める。60秒以内に承認されない場合は自動的に拒否（Fail-closed）される。
* **ポリシー制御付き外部連携（コンポーネントゲート）**: キャンバス上でターミナルブロックとエッジ接続した連携ブロックのみがMCPツールとしてLLMに公開され、送信先制限・リポジトリ限定・読み取り専用などのブール判定ポリシーで権限を厳格に制限する。
* **バックグラウンドワークフローとスケジューラー**: タブを閉じても動作し続ける永続VM上で、Cron形式の定期実行（Schedules）や複数ステップのレシピ（Recipes）、イベント駆動ワークフローを運用できる。
* **スキル・サブエージェント・MCP統合**: カスタムスキル、サブエージェントテンプレート、MCPサーバー、音声合成/認識（TTS/ASR）を数クリックで組み込める。
* **OrcaBot Desktopと`orcabot` CLI**: macOS向けネイティブTauriアプリで全スタック（`workerd`・SQLite D1シム・VM）をローカル完結で動作させられるほか、`orcabot` CLIによるヘッドレス起動、TUI操作、`cli` / `desktop` / `web` 間のセッション切替、`export` / `import` や `push` / `pull` によるワークスペース移行に対応している。
* **公開ベンチマークスイート**: SWE-bench ProやSlopCodeBenchを用いたエージェントスキル比較、オープンウェイトTTS評価、PokerBenchなどの検証結果を公式サイト上で継続的に公開している。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Client["クライアント層"]
    Web["Webブラウザ (Next.js 16 / xterm.js / noVNC)"]
    Desk["Desktopアプリ (Tauri v2 / orcabot CLI)"]
  end
  subgraph Control["コントロールプレーン層 (Cloudflare Workers / workerd)"]
    Auth["認証・Ed25519署名・PAT検証"]
    DO["ダッシュボード状態 (Durable Objects / D1)"]
    GW["統合APIゲートウェイ・ポリシー判定・監査ログ"]
    Sec["暗号化シークレット管理・OAuthトークン保管"]
  end
  subgraph VM["隔離サンドボックスVM (Fly.io / Apple Virtualization.framework / QEMU)"]
    GoSrv["Go サンドボックスサーバー (PTY / FS / MCP)"]
    Agents["AIエージェント (Claude Code / Codex / Gemini)"]
    Broker["セッション単位シークレットブローカー"]
    Egress["エグレスプロキシ (iptables / UIDプール)"]
    Chrome["内蔵 Chromium (VNC)"]
  end
  subgraph Ext["外部サービス層"]
    LLM["LLM API (Anthropic / OpenAI / Google)"]
    SaaS["連携SaaS (GitHub / Gmail / Drive / Slack等)"]
  end
  Web -->|"HTTPS / WebSocket"| Auth
  Desk -->|"ローカルIPC / HTTP"| Auth
  Auth --> DO
  DO -->|"Ed25519署名リクエスト"| GoSrv
  GoSrv --> Agents
  Agents -->|"ローカルMCP"| GoSrv
  GoSrv -->|"PTYトークン認証"| GW
  GW --> Sec
  GW -->|"フィルタ済みAPI呼出"| SaaS
  Agents -->|"プレースホルダー送信"| Broker
  Broker -->|"実キー注入・許可ドメインのみ"| LLM
  Agents --> Egress
  Egress -->|"承認済み通信のみ"| Ext
  Chrome -.->|"VNC配信"| Web
```

* **アーキテクチャ**: **Cloud構成**（Cloudflare Workersのコントロールプレーン＋Fly.io上の隔離Linux VM＋Next.jsフロントエンド）と、**Desktop構成**（Tauri v2アプリ内に`workerd`・SQLiteベースのD1シム・ローカルVMを同梱したローカルファースト構成）の2モードを持つ。フロントエンドはサンドボックスと直接通信せず、すべてのトラフィックがコントロールプレーンを経由する設計となっている。
* **主要コンポーネントとデータフロー**:
  * **コントロールプレーン (`controlplane/`)**: Cloudflare Workers（ローカル時は`workerd`）上で稼働し、Google OAuth認証、Durable Objectsによるダッシュボード同期、D1（ローカル時はSQLiteシム）での状態・監査ログ・統合ポリシー管理、OAuthトークンの暗号化保管、APIゲートウェイ処理を担当する。
  * **サンドボックス (`sandbox/`)**: Go製サーバーが隔離Linux VM内で稼働し、PTY管理、`/workspace` ファイルシステム、AIエージェントプロセス、内蔵Chromiumブラウザ、セッション単位のシークレットブローカー、ローカルMCPサーバー、エグレスプロキシを統括する。
  * **フロントエンド (`frontend/`)**: Next.js 16 / React 19で構築され、`@xyflow/react` によるキャンバスUI、`@xterm/xterm` によるターミナル、`@novnc/novnc` による内蔵ブラウザ表示を提供する。
  * **メッセージングブリッジ (`bridge/`)**: Node.js製サービス（Fly.io上）で、WhatsApp（Baileys経由）などの双方向メッセージング連携を仲介する。
* **特筆すべき要素技術**:
  * **マシン単位Ed25519署名**: コントロールプレーンからサンドボックスへのリクエストはEd25519で署名され、VM側には公開鍵のみを配布する（Desktop版は起動ごとに鍵ペアを生成）。
  * **セッション名前空間化ブローカー**: 同一VM内の複数ターミナル間でもシークレット設定や承認済みドメインを分離し、相互参照や上書きを防止する。
  * **PTY単位のローカル認証**: 各PTY作成時に固有の `ORCABOT_MCP_SECRET` を発行し、ローカルMCPサーバーやイベントAPI呼び出しに `X-MCP-Secret` ヘッダを必須とすることで、不正プロセスによるなりすましを防ぐ。
  * **7つのセキュリティ不変条件（Integration Policy Enforcement）**: 「エッジなしにツール公開なし」「リクエストからポリシーを読み取らない」「LLM判断に頼らないブール判定」「OAuthトークンをVMに置かない」「Fail-closed」「応答前の監査ログ記録」「フィルタ済みレスポンス返却」を徹底している。
  * **仮想化基盤の使い分け**: Cloud版はFly.io VM、Desktop版はmacOSでApple `Virtualization.framework`（VirtioFSマウント＋シンボリックリンク脱出防止）、Linux開発時はKVM/QEMUを利用する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Cloud版**: モダンWebブラウザ、Googleアカウント（認証にGoogle OAuthを使用）、および利用するAIプロバイダのAPIキーまたはサブスクリプション（Anthropic / OpenAI / Googleなど）。
  * **Desktop版**: macOS 13.5以降・Apple Silicon搭載Mac（公式サイトの配布対象）。
  * **ソースビルド / ローカル開発**: Rust（Cargo）、Go、Node.js / npm、Docker、`wrangler`（Cloudflare CLI）が必要。
* **インストール/導入**:
  * **Cloud版**: インストール不要。[https://orcabot.com/](https://orcabot.com/) にアクセスしてサインインする。
  * **Desktop版**: [https://orcabot.com/download](https://orcabot.com/download) からmacOS向けアプリをダウンロードして導入する（自動アップデート対応）。
  * **ソースビルド（Desktop・ローカルスタック）**:

    ```bash
    git clone https://github.com/Hyper-Int/OrcaBot.git
    cd OrcaBot/desktop
    BUILD_VM=force sh scripts/build-desktop-resources.sh
    cd app/src-tauri && cargo build --release
    # GUI起動
    VZ_CONSOLE_DIRECT=1 ./target/release/orcabot-desktop
    # またはヘッドレスCLI / TUI起動
    ./target/release/orcabot
    ```

* **初期設定**:
  * サインイン後、「New Dashboard」でプロジェクト用ダッシュボードを作成する。
  * キャンバス上の「+」ボタンから「Terminal」ブロックを追加し、Claude Code / Gemini CLI / Codex / Shellのいずれかを選択する。
  * ターミナルヘッダーの鍵アイコン（Secretsパネル）から `ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY` 等のキーを登録する（ブローカー保護を有効化推奨）。実際のキー値はプレースホルダーではなく、環境変数やSecretsパネルに `<YOUR_API_KEY>` 相当の実キーを安全に登録する。
* **クイックスタート**:
  * ターミナル上でエージェントに指示を送信するか、必要に応じて「Browser」ブロックを追加して `http://localhost:3000` などの開発サーバーを確認する。GmailやGitHub等の連携を使う場合は、連携ブロックをキャンバスに配置し、ターミナルからエッジで接続してポリシーを設定する。

## **6. 特徴・強み (Pros)**

* **多層防御による本質的なセキュリティ**: 隔離Linux VM、ネットワーク層でのAPIキー代理注入、出力リダクション、60秒タイムアウト付きエグレス承認、OAuthトークンのコントロールプレーン封じ込め、ブール判定の統合ポリシーなど、プロンプトインジェクションを前提とした設計が一貫している。
* **直感的なビジュアル・マルチプレイヤーUX**: 単なるCLIラッパーではなく、Figmaライクな無限キャンバス上でターミナル・内蔵ブラウザ・外部連携・プロンプト・判断ブロックを視覚的に配線し、チーム全員でリアルタイムに共有できる。
* **プロバイダ非依存とモデル横断ワークフロー**: Claude Code、OpenAI Codex、Gemini CLIを同一環境で扱えるため、実装とレビューを異なるモデル間で分担するなど柔軟なオーケストレーションが可能である。
* **Cloudと完全ローカルDesktopの両対応**: 手軽なクラウド版に加え、Apple `Virtualization.framework` を活用した無料のmacOS Desktop版を提供しており、ローカルLLMと組み合わせたプライベート運用や`orcabot` CLIによるヘッドレス運用にも対応する。
* **透明性の高いベンチマーク発信**: 開発者自身がSWE-bench ProやSlopCodeBenchなどでエージェントスキルの有効性を毎月再検証して公開しており、実運用に役立つ技術的知見が豊富である。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の状況**: 公式サイト・ドキュメント・UI・ブログはいずれも英語のみで提供されており、日本語UIや日本語サポートは用意されていない。
* **Cloud版の料金透明性が低い**: 公式サイト上にCloud版サブスクリプションの具体的な月額・年額価格表が掲載されておらず、正確な費用を把握するにはサインイン後の確認または個別確認が必要である。
* **OSSライセンスではない**: GitHubリポジトリは公開されているものの、ソースコードは `LicenseRef-Proprietary` であり、MITやApache 2.0のようなOSI承認オープンソースライセンスではないため、商用再配布や自社改変には注意が必要である。
* **Desktop版の対応OSと連携制約**: Desktop版パッケージは現時点でmacOS 13.5+（Apple Silicon）限定であり、Linux / Windows版は準備中とされている。また、Slack・Discord・WhatsApp等のインバウンドメッセージング連携や、機密OAuthクライアントシークレットを必要とするBox / X連携はCloud版ダッシュボードに限定される。
* **成熟度・実績の浅さ**: 2026年1月に開発が始まった新しいプロジェクトであり、外部レビューサイトでの評価や大企業の公開導入事例がまだ蓄積されていない。

## **8. 料金プラン**

公式サイトの公開情報およびリポジトリの実装（`controlplane/src/subscriptions/`）に基づく料金体系は以下の通りである。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OrcaBot Desktop（macOS）** | 無料 | Apple Virtualization.frameworkでローカルVMを実行するためサブスクリプション不要。Google/Microsoft（PKCE）やGitHub（デバイスフロー）連携、ローカルLLM併用に対応 |
| **OrcaBot Cloud** | 非公開（サブスクリプション制） | Fly.io上の隔離VM・Cloudflare Workersコントロールプレーンを利用。マルチプレイヤー共有、Slack/Discord/WhatsApp等のインバウンド連携、常時稼働スケジュールに対応。具体的な金額は公式サイト上で公開されていない |

* **課金体系**: Cloud版はStripe連携のサブスクリプション方式で提供されている。なお、OrcaBot自体はAIプロバイダではないため、Claude Code / Codex / Gemini CLI等のAPI利用料・サブスクリプション費用は別途各AIプロバイダと直接契約・負担する（BYOK方式）。
* **無料トライアル**: リポジトリのサブスクリプション判定実装上、新規アカウント作成から7日間の無料トライアル（`TRIAL_DURATION_DAYS = 7`）が設けられている。ただし最新の適用条件・Cloud版価格の詳細は公式サイトへのサインインまたは問い合わせで確認が必要。

## **9. 導入実績・事例**

* **導入企業**: 2026年1月リリースの新興プラットフォームのため、公式サイト上で具体的な導入企業名は公開されていない。
* **導入事例**: 公式サイトでは代表的な活用パターンとして、特定件名のメールにのみカレンダー招待で応答するパーソナルAIアシスタント、異なるAIプロバイダ間で実装とレビューを回す「Ralph Wiggum Loop」、複数モデルを同一ダッシュボード上で対戦させるベンチマーク構成（AI Chess TournamentやPokerBench）が紹介されている。
* **対象業界**: ソフトウェア開発、AIエージェント研究・評価、セキュリティ要件の高いエンジニアリングチームでの利用を主対象としている。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://orcabot.com/docs](https://orcabot.com/docs)）が整備されており、Getting Started、Google Workspace連携、各種メッセージング連携、Secrets、Terminals、Browser・Decision・Recipes・Schedulesなどのブロック別ガイドが公開されている。
* **コミュニティ**: GitHubリポジトリ（[https://github.com/Hyper-Int/OrcaBot](https://github.com/Hyper-Int/OrcaBot)）のIssuesが公開されており、2026年12月時点でスター14・フォーク2・オープンIssue 9件と小規模ながら活発に保守されている。
* **公式サポート**: 公式サイト上にSLA付きエンタープライズサポートや電話・日本語窓口に関する記載はない。問い合わせや不具合報告はGitHub Issuesや公式ドキュメント・ブログ等を通じて行う形態となっている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: コントロールプレーンにはWebクライアントおよび`orcabot` CLI向けのAPIがあり、Personal Access Token（`orca_pat_` プレフィックス、SHA-256ハッシュ保存、PATの自己発行・失効を禁止するメソッド制限付き）でスクリプト連携できる。また、サンドボックス内ではローカルMCPサーバー経由でエージェントへツールを提供する。
* **外部サービス連携**:
  * **AIエージェント**: Claude Code、OpenAI Codex、Gemini CLI
  * **Google Workspace**: Gmail、Google Drive、Google Calendar、Google Contacts、Google Sheets、Google Forms、Google Chat
  * **Microsoft**: Outlook / OneDrive / Calendar（Desktop版ブログ記載）、Microsoft Teams
  * **開発・メッセージング**: GitHub、Slack、Discord、Telegram、WhatsApp、Matrix、X（Twitter）
  * **音声系**: ElevenLabs（TTS）、Deepgram（ASR）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **TypeScript / Next.js / React** | ◎ | フロントエンドおよびコントロールプレーンがTypeScript/Next.jsで構築されており親和性が極めて高い | 独自リビジョンマーカー等の開発規約あり |
| **Cloudflare Workers / D1 / Durable Objects** | ◎ | Cloud版の基盤技術そのものであり、`workerd`によるローカル再現も可能 | 本番デプロイにはCloudflare環境が必要 |
| **Go** | ◎ | サンドボックスサーバーがGoで実装されており、PTY・ネットワークプロキシ制御との相性が良い | VMイメージ再ビルドに時間がかかる場合がある |
| **Rust / Tauri v2** | ◯ | Desktopアプリおよび`orcabot` CLIの実装基盤として標準採用 | macOS Apple Silicon以外へのパッケージ提供は未対応 |
| **MCP対応エージェント / ツール群** | ◎ | キャンバス上のエッジ配線とMCPツール公開が直結しており、ポリシー制御付きで安全に連携可能 | 外部MCP利用時はドメイン承認・ポリシー設計が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: Cloud版はGoogle OAuthで認証を行い、パスワードは収集しない。セッション管理には単一の認証Cookie（`orcabot_session`）のみを使用する。Desktop版・CLIではローカルランダムシークレットをOS資格情報ストアに保存し、リモート制御にはプレフィックス・メソッド制限付きのPersonal Access Token（PAT）を用いる。コントロールプレーンとサンドボックス間はマシン単位のEd25519署名で保護される。
* **データ管理**: APIキーはコントロールプレーンに暗号化保存され、VM環境変数には露出しない。OAuthトークンもコントロールプレーン側で暗号化保持され、サンドボックスへは一切配布されない。プライバシーポリシー上、Google Analytics・Mixpanel・Segment等のサードパーティ解析トラッカーや広告Cookieは一切使用していないと明記されている。すべての外部連携API呼び出しは応答前に監査ログへ記録される。
* **準拠規格**: 公式サイトのプライバシーポリシーおよび利用規約（いずれも2026年2月8日発効）は公開されているが、SOC 2・ISO 27001・ISMAP等の第三者セキュリティ認証の取得状況は公式サイトで公開されていない。個別の問い合わせが必要である。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Figmaライクな無限キャンバスにターミナルやブラウザを並べる構成は視覚的に分かりやすく、単一の黒画面ターミナルを複数タブで切り替える従来のワークフローに比べて状況把握が容易である。テーマもMidnight / Darkなどに対応している。
* **学習コスト**: Cloud版でエージェントを起動するまでの基本操作は数クリックと非常に低い。一方で、エグレス監視の承認フローやIntegration Policyの設計、Desktop版のソースビルド・CLIのTUI操作まで活用する場合は、ネットワーク・OAuth・MCPに関する基礎知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * ターミナルごとに必要最小限の連携ブロックのみをエッジで接続し、最小権限のブールポリシー（読み取り専用や送信先ドメイン限定）を適用する。
  * 実装用エージェントとレビュー用エージェントを別プロバイダ（例: Claude CodeとCodex）で並列配置し、相互レビューのループを組む。
  * APIキーは環境変数に直接エクスポートせず、必ずSecretsパネル経由でブローカー保護を有効にして登録する。
  * 機密ファイルをローカルに留めたい場合は、macOS向けOrcaBot DesktopとローカルLLMを組み合わせて利用する。
* **陥りやすい罠 (Antipatterns)**:
  * ターミナルにAPIキー文字列を直接貼り付けてしまうこと（LLMコンテキストや履歴に露出するリスクが高まる）。
  * 汎用的な高権限ポリシーを1つのターミナルにまとめて付与し、プロンプトインジェクション時の影響範囲を広げてしまうこと。
  * Desktop版でSlack・Discord・WhatsApp等のインバウンド連携やX連携を前提に設計してしまうこと（Cloud版限定）。
  * 「同名のOSSツール（`orca.dev`）」と混同し、MITライセンス前提で社内再配布・改変計画を立てること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreview、GitHub、Hacker News / Reddit等の公開情報（2026年12月時点）。
* **総合評価**: G2、Capterra、ITreviewにOrcaBot（`orcabot.com`）のレビュー登録および総合スコアはなし。GitHubリポジトリ（`Hyper-Int/OrcaBot`）はスター14件・フォーク2件（2026年12月時点）。
* **ポジティブな評価**:
  * **セキュリティ設計の明確さ**: APIキーをLLMプロセス空間に一切入れないシークレットブローカーの設計や、リバースプロキシ型の認証情報隔離パターンが技術系カタログ（LibHunt等）で高く注目されている。
  * **ゼロセットアップの体験**: ローカルでDockerやtmuxを組み立てずに、ブラウザからClaude CodeやCodexを隔離VMで試せる点が評価されている。
  * **客観的なベンチマーク活動**: SWE-bench ProやSlopCodeBenchを使ったエージェントスキルの定量評価を公開している点がコミュニティから関心を集めている。
* **ネガティブな評価 / 改善要望**:
  * **第三者レビュー・事例の不足**: 誕生から約1年の新興ツールであり、実運用に基づくユーザーレビューや導入事例がまだ少ない。
  * **Cloud版価格の不透明さ**: 外部から月額料金が確認しづらく、導入稟議や他社比較がしにくい。
  * **プラットフォーム対応の限定**: Desktop版の配布対象がmacOS（Apple Silicon）に限られており、Windows / LinuxユーザーはCloud版かソースビルドが必要である。
* **特徴的なユースケース**:
  * コーディングだけでなく、メールの条件付き自動対応アシスタントや、複数AIモデルの対戦ベンチマーク（PokerBench等）の実験場として利用されている点が特徴的である。

## **16. 直近半年のアップデート情報**

* **2026-12-24**: 非ラテン文字の表示名を持つユーザー向けにWebアプリの不具合を修正（PR #295）。
* **2026-12-03**: PokerBenchベンチマークページを更新し、ノーリミット実行の10シリーズ（10,000ハンド）完了結果を反映（PR #294）。
* **2026-11-26**: ターミナル管理を改善し、プロセスが終了したターミナルのみを置き換える挙動に変更（PR #287）。またPokerBenchページのライブチャート・結果表更新に対応（PR #286〜#289）。
* **2026-11-24**: 52構成を含むTTSベンチマークエクスポートデータを反映（PR #285）。
* **2026-11-17**: コントロールプレーン設定を強化し、VMから `INTERNAL_API_TOKEN` を分離・開発環境エグレスを無効化（PR #283）。
* **2026-10-16**: 第3回セキュリティレビューに基づく修正を反映（PR #282）。
* **2026-07-31**: SWE-bench ProとSlopCodeBenchを用いたエージェントスキル比較ベンチマークの2026年7月版を公開。
* **2026-07-21**: OrcaBot Desktop `v0.9.3` をリリース。
* **2026-07-18**: サブスクリプション不要の無料デスクトップ版「OrcaBot Desktop for macOS」を公式ブログで発表（`v0.9.2` / `vm-image-v4`）。

(出典: [GitHub Commits](https://github.com/Hyper-Int/OrcaBot/commits/main) / [GitHub Releases](https://github.com/Hyper-Int/OrcaBot/releases) / [OrcaBot Blog](https://orcabot.com/blog) / [OrcaBot Benchmarks](https://orcabot.com/benchmarks))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OrcaBot | Orca | Docker Sandboxes | OpenHands |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 複数AIエージェント並列実行 | ◎<br><small>キャンバス上で統合管理</small> | ◎<br><small>Gitワークツリー並列</small> | ◯<br><small>標準対応</small> | ◯<br><small>Dockerベース</small> |
| **基本機能** | ビジュアルキャンバスUI | ◎<br><small>Figma風・配線対応</small> | △<br><small>タブ/IDE風UI</small> | ×<br><small>CLI中心</small> | △<br><small>チャット/エディタUI</small> |
| **セキュリティ** | VMレベル隔離 | ◎<br><small>Linux VM標準</small> | △<br><small>ワークツリー隔離中心</small> | ◎<br><small>マイクロVM</small> | ◯<br><small>Dockerコンテナ</small> |
| **セキュリティ** | シークレットブローカー・エグレス制御 | ◎<br><small>6層防御・承認制</small> | △<br><small>環境依存</small> | ◯<br><small>Docker生態系連携</small> | △<br><small>標準環境変数中心</small> |
| **連携・拡張** | 外部SaaSポリシー制御連携 | ◎<br><small>Gmail/GitHub等・MCP制御</small> | ◯<br><small>MCP・プラグイン対応</small> | ×<br><small>非対応</small> | △<br><small>API/拡張経由</small> |
| **提供形態** | OSSライセンス | ×<br><small>LicenseRef-Proprietary</small> | ◎<br><small>MITライセンス</small> | ×<br><small>商用製品</small> | ◎<br><small>MITライセンス</small> |
| **非機能要件** | 日本語対応 | ×<br><small>英語のみ</small> | ×<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OrcaBot** | 多層防御VMとマルチプレイヤーキャンバスを備えたエージェント実行基盤 | シークレットブローカー、エグレス監視、内蔵ブラウザ、外部SaaSポリシー制御が一体 | 英語のみ、OSS非該当、実績・Cloud価格公開情報が少ない | APIキー漏洩や外部サービス誤操作を厳格に防ぎつつブラウザで協調運用したい場合 |
| **Orca** | Gitワークツリーで複数エージェントを並列管理するMITライセンスADE（`orca.dev`） | 圧倒的なコミュニティ規模、日次レベルの高速開発、SSH/モバイル連携 | VM隔離やシークレットブローカーはOrcaBotほど前面ではない | OSSライセンスでローカルGitワークツリー中心の高速並列開発をしたい場合 |
| **Docker Sandboxes** | Docker Inc.が提供する使い捨てマイクロVM実行環境 | 既存Dockerエコシステムとの親和性、YOLOモードの安全なローカル隔離 | キャンバスUIや外部SaaSポリシー連携機能は持たない | すでにDockerを中心に運用しており、軽量なローカル隔離環境だけを追加したい場合 |
| **OpenHands** | 自律的にコード作成から実行まで行うMITライセンスのAIエージェント | OSSで無料利用可能、BYOK対応、Cloud/Enterprise展開も豊富 | Dockerセットアップが必要で、複数SaaSの細粒度ポリシー制御は別途構築 | エージェント本体ごとオープンソースでカスタマイズ・自己ホストしたい場合 |

## **18. 総評**

* **総合的な評価**:
  * OrcaBotは、AIコーディングエージェントの普及に伴って深刻化する「権限過多と秘密情報漏洩」の問題に対し、プロンプトではなく**実行環境（隔離VM・シークレットブローカー・エグレス制御・Fail-closedポリシー）**で解決を図る設計思想が際立つプラットフォームである。Figma風のマルチプレイヤーUIと内蔵Chromiumブラウザ、macOS向け無料Desktop版、さらに継続的なベンチマーク発信まで揃えており、技術的完成度は高い。一方、2026年登場の新興ツールであるためコミュニティ実績やCloud版料金の透明性、日本語対応、ライセンス面（非OSI承認）には課題が残る。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・Gemini CLIを複数メンバーで共有しつつ、APIキーやOAuthトークンの漏洩リスクを構造的に抑えたい開発チーム。
  * Gmail・Calendar・GitHub・Slack等をエージェントに接続する際、厳密なポリシーゲートと監査ログを必須とするセキュリティ志向のプロジェクト。
  * macOS（Apple Silicon）上でローカルVM隔離とローカルLLMを組み合わせたプライベートなエージェント環境を構築したい個人開発者。
* **選択時のポイント**:
  * **環境層の多層防御・視覚的オーケストレーション・外部SaaSポリシー制御**を最優先するならOrcaBotが有力な候補となる。逆に、**MITライセンスの完全OSS・活発なコミュニティ・Gitワークツリー中心の軽量並列運用**を重視するならstably.aiの「Orca」、**既存Docker基盤への最小限の隔離追加**なら「Docker Sandboxes」、**エージェント本体のOSSカスタマイズ**なら「OpenHands」を選択するとよい。
