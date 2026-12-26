---
title: Orca 調査レポート
tool_name: Orca
tool_reading: オルカ
category: エージェント実行環境/ランタイム
developer: stably.ai
official_site: https://orca.dev/
date: '2026-10-01'
last_updated: '2026-12-24'
tags:
  - エージェント
  - CLI
  - 開発環境
  - オープンソース
  - 自律型
description: 複数のAIコーディングエージェントやボットをGitワークツリーで並列実行・管理できるオープンソースのエージェント開発環境（ADE）
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - スタートアップ
  latest_highlight: カスタマイズ可能なサイドバー、タブ間ドラッグ対応ターミナル、エージェント自動更新に対応 (v1.4.321)
  update_frequency: 高
evaluation:
  score: 88
  base_score: 70
  plus_points:
    - point: 5
      reason: Gitワークツリー分離とネスト型オーケストレーションで複数エージェントを並列実行可能
    - point: 5
      reason: デスクトップ・モバイル・SSH/リモートランタイムを統合した高い柔軟性
    - point: 4
      reason: MITライセンスのOSSで約21万GitHubスター、日次レベルの極めて活発な開発
    - point: 4
      reason: Orca Bots・MCP対応・プラグインマーケットプレイスなど充実した拡張エコシステム
    - point: 3
      reason: Chat UIとCLIターミナルの相互切替、Design Mode、Diffアノテーションなど優れたUX
  minus_points:
    - point: -3
      reason: 公式ドキュメントやUIが英語中心で、Gitワークツリー・CLIの前提知識が必要
  summary: 複数の自律型コーディングエージェントを安全かつ効率的に並列管理できる次世代ADEの有力選択肢
links:
  github: https://github.com/stablyai/orca
  codewiki: https://codewiki.google/github.com/stablyai/orca
  documentation: https://orca.dev/docs
relationships:
  related_tools:
    - Alma
    - Claude Code
    - GitHub Copilot
    - Cursor
    - OpenHands
    - Paseo
    - Docker Sandboxes
---

# **Orca 調査レポート**

## **1. 基本情報**

* **ツール名**: Orca
* **ツールの読み方**: オルカ
* **開発元**: stably.ai (YC-backed)
* **公式サイト**: [https://orca.dev/](https://orca.dev/)（旧 `https://www.onorca.dev/` は公式サイトへ308リダイレクト）
* **関連リンク**:
  * GitHub: [https://github.com/stablyai/orca](https://github.com/stablyai/orca)（MITライセンス、約209,800スター / 2026年12月時点）
  * CodeWiki: [https://codewiki.google/github.com/stablyai/orca](https://codewiki.google/github.com/stablyai/orca)
  * ドキュメント: [https://orca.dev/docs](https://orca.dev/docs)
  * モバイルアプリ: [iOS App Store](https://apps.apple.com/us/app/orca-ide/id6766130217) | [Google Play](https://play.google.com/store/apps/details?id=dev.orca.app)
  * コミュニティ: [Discord](https://discord.gg/fzjDKHxv8Q) | [X (@orca_build)](https://x.com/orca_build)
* **カテゴリ**: エージェント実行環境/ランタイム
* **概要**: Orcaは、複数のAIコーディングエージェント（Claude Code、Codex、Cursor CLI、Grok、Gemini CLI、GitHub Copilot等）を並列実行・管理するためのオープンソースのエージェント開発環境（ADE: Agent Development Environment）です。各エージェントを独立したGitワークツリーやリモート環境で実行し、Slack・Linear・GitHub・モバイルアプリとも連携する「Orca Bots」によって、開発ワークフロー全体をオーケストレーションします。

## **2. 目的と主な利用シーン**

* **解決する課題**: 複数のAIコーディングエージェントを同時に活用する際の管理の煩雑さ、エージェント同士のファイル競合（ワークツリーの衝突）、ローカルPCのスリープによる作業中断、および外部ツールとのコンテキストスイッチを防ぐこと。
* **想定利用者**: ソフトウェアエンジニア、開発マネージャー、AI駆動開発（AI-driven development）を推進するチーム・スタートアップ
* **利用シーン**:
  * 複数の機能開発やバグ修正を、それぞれ異なるAIエージェントに並列割り当てし、差分を比較・統合する
  * Slack・Linear・GitHub・Telegram等からOrca Botsへバグ修正を依頼し、テスト済みPRを受け取る
  * モバイルアプリ（iOS/Android）から外出先でもエージェントの進捗確認・ファイル変更確認・チャット承認を行う
  * SSHホスト・Remote Orca Server・クラウドVM上で長時間タスクを実行し、ノートPCを閉じても作業を継続する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者"]
    A["タスク・プロンプトを指示"]
    F["差分レビュー・PR承認"]
  end
  subgraph External["外部サービス (GitHub / Slack / モバイル)"]
    B["Issue・メンションを送信"]
    E["通知受信・外出先から返信"]
  end
  subgraph OrcaApp["Orca (ADE / Bots)"]
    C["タスク分解・エージェント割当"]
    D["進捗統合・Diff表示"]
  end
  subgraph Runtime["隔離環境 (Git Worktree / リモート)"]
    G["並列エージェントが実装・テスト"]
  end
  A --> C
  B --> C
  C --> G
  G --> D
  D --> E
  E --> F
  D --> F
```

* **代表的な流れ**: 開発者または外部サービス（GitHub/Slack等）から渡されたタスクをOrcaが受け取り、専用のGitワークツリーやリモート環境上で複数エージェントを並列実行します。進捗や要確認事項はActivity Centerやモバイルアプリへ通知され、開発者は差分アノテーションとレビューを経てPRを承認・マージします。

## **3. 主要機能**

* **Orca Bots（ボット連携・フォルダ管理）**: Slack・Linear・GitHub・Telegram・Feishu/Lark・iMessage等からボットにバグ修正やタスクを依頼でき、Bot Foldersで整理・ファイル送受信・ペアリング済みPC横断の `@` メンションに対応しています。
* **エージェントの並列実行とネスト型オーケストレーション**: Claude Code、Codex、Cursor CLI、Grok、Antigravity、DeepSeek Harness等のCLIエージェントを並列起動でき、Orchestrator V3およびNested Workersにより、親エージェントが子ワーカーを自動起動して結果を統合します。
* **独立したGitワークツリー管理とマルチリポ対応**: タスクごとに専用のGitワークツリーを自動生成してファイル競合を防止し、複数リポジトリをまとめたフォルダを1プロジェクトとして扱うMulti Repo Source Control Viewを提供します。
* **Chat UI と CLI ターミナルの相互切り替え**: 同一のエージェント会話をコンテキストを失わずにネイティブChat UIと生CLIターミナル間で行き来でき、ドラッグによるペイン移動やマルチウィンドウ表示にも対応しています。
* **クロスプラットフォーム & モバイルコンパニオンアプリ**: macOS・Windows・Linux向けデスクトップアプリに加え、iOS/Androidアプリを提供。E2EEペアリングにより外出先からステータス監視、チャット返信、変更ファイルサマリー確認が可能です。
* **リモート実行（Remote Orca Server / SSH / Cloud VM / WSL 2.0）**: ローカルだけでなくSSHホスト・クラウドVM・WSL 2.0ホスト上でワークツリーを実行でき、PCスリープ時もエージェント作業を継続できます。
* **内蔵Chromiumブラウザ & Design Mode**: ワークツリー単位の内蔵ブラウザでUI要素をクリックすると、HTML・計算済みCSS・スクリーンショットを直接プロンプトへ渡せます。
* **Diffアノテーション & マルチGitホスティング連携**: 差分の特定行に直接コメントしてエージェントへ再修正を指示でき、GitHub・GitLab・Bitbucket・Azure DevOps・GiteaのPR/Checksタブに対応しています。
* **拡張性（MCPサーバー・プラグインマーケットプレイス）**: Orca上から直接MCPサーバーを追加でき、チャット内でのMCP Apps表示やプラグインマーケットプレイス（テーマ・機能拡張）を利用できます。
* **BYOK / BYOS & 自動アカウント切り替え**: ユーザー自身のサブスクリプションやAPIキーを利用し、`/usage` でのクォータ確認、利用上限到達時の自動アカウント切替、クォータリセット時のキュー済みメッセージ自動送信を備えています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのデスクトップアプリとリモートランタイムを組み合わせたハイブリッド構成です。Electron / TypeScript / Node.jsベースのデスクトップ層に加え、ネイティブRust製ファイルウォッチャー（`orca-sidecar`）やヘッドレスCLI（`orca`）/ RPCインターフェースを備えています。
* **主要コンポーネントとデータフロー**:
  * **コントロールプレーン（Orca Desktop / Remote Server）**: ワークツリー、エージェントセッション、ボット、Activity Center（要対応アイテム）の状態を一元管理します。
  * **実行環境（PTY / Git Worktrees）**: 各エージェントは専用のPTY（疑似端末）と独立したGitワークツリー上で動作し、同一リポジトリ内での並列編集・テストを実現します。
  * **通信・同期層**: デスクトップとモバイルアプリ間はE2EE（エンドツーエンド暗号化）ペアリングで接続され、リモート実行時はSSHやRemote Orca Server経由で状態を同期します。
* **特筆すべき要素技術**:
  * **Git Worktrees**: 履歴を共有しながら作業ディレクトリとブランチを分離し、並列実行時の競合を根本から回避（大規模プロジェクトでも最大22倍高速にワークスペースを起動可能）。
  * **ネイティブRustファイルウォッチャー（`orca-sidecar`）**: 低オーバーヘッドかつ安定したファイル監視とリカバリーを提供。
  * **MCP（Model Context Protocol）**: 外部ツール・データソースをOrca全体およびチャット内MCP Appsから横断的に利用。

```mermaid
flowchart TD
    subgraph Client_Layer["クライアント層 (UI・操作)"]
        Desktop["デスクトップアプリ (macOS / Windows / Linux)"]
        Mobile["モバイルアプリ (iOS / Android)"]
        CLI["Orca CLI / RPC"]
    end
    subgraph Core_Layer["オーケストレーション層 (Orca Core)"]
        Manager["セッション・Bots・Activity管理"]
        Sidecar["ネイティブRustファイルウォッチャー (orca-sidecar)"]
        MCP["MCPサーバー / プラグイン基盤"]
    end
    subgraph Runtime_Layer["実行・隔離層 (Worktrees / PTY)"]
        WT1["Git Worktree 1 (Claude Code)"]
        WT2["Git Worktree 2 (Codex)"]
        WT3["リモート / SSH / WSL 2.0"]
    end
    subgraph External_Layer["外部サービス連携"]
        Git["GitHub / GitLab / Bitbucket / Gitea"]
        Msg["Slack / Linear / Telegram / Feishu"]
    end
    Desktop -->|"IPC / 操作"| Manager
    Mobile -->|"E2EEペアリング"| Manager
    CLI -->|"RPC指示"| Manager
    Manager --> Sidecar
    Manager --> MCP
    Manager -->|"PTY起動・監視"| WT1
    Manager -->|"PTY起動・監視"| WT2
    Manager -->|"SSH / Remote Server"| WT3
    Git -->|"PR・Issue・Checks"| Manager
    Msg -->|"Botsトリガー・通知"| Manager
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * macOS、Windows、または Linux 環境（Windows ARM64は一部リリースでバージョン追従にラグあり）
  * 各種AIコーディングエージェントのCLI（Claude Code、Codex等）およびユーザー自身のサブスクリプションまたはAPIキー
  * Git（ワークツリー機能を使用）
* **インストール/導入**:
  公式サイト（[https://orca.dev/download](https://orca.dev/download)）からデスクトップアプリをダウンロード、またはパッケージマネージャーで導入できます。

  ```bash
  # macOS (Homebrew)
  brew install --cask stablyai/orca/orca

  # Arch Linux (AUR)
  yay -S stably-orca-bin
  ```

  モバイルアプリは iOS App Store / Google Play、またはGitHub ReleasesのAndroid APKからインストール可能です。
* **初期設定**:
  * Orcaを起動し、対象のGitリポジトリ（または複数リポジトリを含む親フォルダ）を追加する。
  * 利用するAIエージェントのログイン／環境変数（例: `process.env.ANTHROPIC_API_KEY` 等の既存CLI設定）を認識させる。
  * 必要に応じてモバイルアプリとのペアリング、Slack・Linear・GitHub等のコネクタ設定、MCPサーバーの追加を行う。
* **クイックスタート**:
  1. プロジェクトから新しいワークツリー（タスク）を作成し、使用エージェントを選択する。
  2. プロンプトを入力し、Chat UIまたはターミナルで並列作業を開始する。
  3. 完了後、内蔵ブラウザやDiffビューで変更を確認し、問題なければPRを作成・マージする。

## **6. 特徴・強み (Pros)**

* 複数のエージェントを完全に分離されたGitワークツリーで並列実行でき、ファイル衝突を防ぎながら複数案の比較や大量タスク処理が可能。
* 100%無料・MITライセンスのOSSであり、特定のLLMベンダーにロックインされず既存のサブスクリプション（BYOK/BYOS）をそのまま活用できる。
* デスクトップ・モバイル・Remote Orca Server・SSH・WSL 2.0・主要チャットツール（Slack/Telegram/Feishu等）までを横断する統合体験。
* Chat UIとCLIターミナルのシームレスな切替、Design Mode、Diffアノテーション、マルチウィンドウなど、開発者体験（DX）への磨き込みが非常に速い。
* 日次レベルでリリースが続く極めて活発な開発ペースと、約21万GitHubスターに裏付けられた巨大なコミュニティ。

## **7. 弱み・注意点 (Cons)**

* 公式ドキュメントやUIの大半が英語であり、日本語リソースは `README.ja.md` などの一部にとどまる（日本語でのトラブルシューティング情報はまだ発展途上）。
* 複数のエージェントを並列実行する性質上、各プロバイダーのAPIコストやサブスクリプションのレート制限（クォータ）を通常より早く消費しやすい。
* GitワークツリーやCLIエージェントの基礎知識が前提となるため、ノーコード層や完全な初心者には学習コストが高い。
* 内蔵のローカルLLM推論機能は持たず、外部CLIエージェントのセットアップが別途必要。
* 機能追加が非常に速いため、実験的機能（Threads等）の仕様変更やWindows ARM64の追従遅れなどに注意が必要。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **無料 / OSS版** | 無料（MITライセンス） | デスクトップ・モバイル・リモートランタイムすべて無料。BYOK/BYOSモデル |
| **Enterprise** | 要問い合わせ | 大規模導入・セキュリティ要件・カスタム対応向け（公開価格表なし） |

* **課金体系**: Orca自体のライセンス料・シート課金・トークンマークアップは一切ありません。AIモデルの利用料金は、接続する各プロバイダー（Anthropic、OpenAI、Google等）の契約に依存します。
* **無料トライアル**: 本体自体が完全無料のため、トライアル期間の制限なし。

## **9. 導入実績・事例**

* **導入企業**: Y Combinatorの支援を受けており（YC-backed）、スタートアップやAI駆動開発を積極推進するエンジニアチームを中心に広く利用されています。特定の大企業名による公式導入事例ページは公開されていませんが、GitHubで約209,800スター（2026年12月時点）を獲得しています。
* **導入事例**:
  * 複数チケットを夜間にエージェント群へキュー投入し、翌朝にテスト済みPRをまとめてレビュー・マージする「ナイトシフト」運用。
  * 同一プロンプトをClaude Code・Codex・Cursor CLIに同時投入し、それぞれの差分を比較して最良の実装を採用するワークフロー。
  * 外出先からモバイルアプリ経由でボットの質問に回答し、CI通過後にPRを完了させる非同期開発。
* **対象業界**: ソフトウェア開発、SaaS、AIスタートアップ、個人・フリーランス開発

## **10. サポート体制**

* **ドキュメント**: 公式サイトの [ドキュメント](https://orca.dev/docs) に、Bots・Native Chat・Orchestration・Mobile・Remote Runtime・Security等のガイドが整備されています。
* **コミュニティ**: 公式 [Discord](https://discord.gg/fzjDKHxv8Q)、[X (@orca_build)](https://x.com/orca_build)、Reddit等での活発な議論。
* **公式サポート**: [GitHub Issues](https://github.com/stablyai/orca/issues) でのバグ報告・要望受付（主に英語対応）。Enterprise向けには個別問い合わせ窓口あり。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / CLI**: ヘッドレスCLI（`orca`）およびRPCインターフェースを提供し、エージェント自身からのオーケストレーション操作やサイドチャット管理（`orca bot chats close` 等）に対応しています。またMCPサーバーをOrca上で直接登録・利用できます。
* **外部サービス連携**: GitHub、GitLab、Bitbucket、Azure DevOps、Gitea、Linear、Slack、Telegram、Feishu/Lark、iMessage、Claude Code、Codex、Cursor CLI、Grok、Gemini CLI、GitHub Copilot、Antigravity、DeepSeek Harness など。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **各種CLIエージェント (Claude Code / Codex 等)** | ◎ | ネイティブ統合、Chat UI/CLI切替、自動更新・アカウント切替対応 | レート制限の消費管理が必要 |
| **GitHub / GitLab / Bitbucket / Gitea** | ◎ | PR・Issue・Checksタブを統合し、タスク起票から確認まで完結 | 一部ホストは順次拡張中 |
| **Webフロントエンド開発** | ◎ | 内蔵ChromiumとDesign ModeでUI要素・CSS・スクショを即座に送信可能 | ビルド・サーバー起動設定はリポジトリ依存 |
| **WSL 2.0 / SSHリモート環境** | ◎ | ローカルPCスリープ時も継続実行、WSL自動再接続・スリープ維持に対応 | 初期SSH/環境構築の知識が必要 |
| **Slack / Linear / Telegram / Feishu** | ◯ | Orca Botsコネクタ経由でタスク依頼・ファイル送受信・通知が可能 | 各プラットフォーム側の権限設定が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: BYOK / BYOSモデルを採用し、各AIエージェントの認証情報やAPIキーはユーザー自身の環境（ローカル／リモートホスト）で管理されます。モバイルアプリとデスクトップ間の接続にはE2EE（エンドツーエンド暗号化）ペアリングが採用されています。
* **データ管理**: ソースコードや変更差分はユーザーのローカルワークツリーまたは自身で管理するSSH/クラウドVM上で処理されます。Orca Botsのセキュリティ設計は [公式Bots Securityドキュメント](https://orca.dev/docs/bots/security) で公開されています。
* **準拠規格**: SOC2・ISO27001等の取得状況は公式サイト上で公開されておらず、エンタープライズ要件については個別の問い合わせが必要です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: WebGLアクセラレーション対応の高速ターミナル、ネイティブChat UI、App rail・Activity Center、カスタマイズ可能な左サイドバー、タブ間ドラッグ対応ターミナルペイン、マルチウィンドウ、Vimモード対応エディタなど、極めてモダンで洗練された操作感です。モバイルアプリも一新され、変更ファイルサマリーカードにより視認性が大幅に向上しています。
* **学習コスト**: 単一エディタ型のAIツール（Cursor等）と比べると、「ワークツリー分離」「複数ボット・ワーカーの並列監督」というADE特有の概念やGitワークツリー／CLIの基礎知識が求められるため、中程度の学習コストがあります。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **1ワーカー・1ゴール**を原則とし、大きなタスクは親エージェントに分解させてNested Workers（ネスト型ワーカー）へ並列委譲する。
  * 複数リポジトリを含む親ディレクトリを1プロジェクトとして登録し、Multi Repo Source Control Viewで横断変更を管理する。
  * Diffアノテーションで行単位の具体的なフィードバックを返し、再修正ループを最小化する。
* **陥りやすい罠 (Antipatterns)**:
  * 同一のファイル群を編集するタスクを複数ワーカーへ同時に投げ、後からマージコンフリクトが大量発生する構成。
  * 並列実行時のクォータ消費を見落とし、意図せずプロバイダーの利用上限に到達する（`/usage` や自動アカウント切替機能の活用を推奨）。
  * 1つのエージェントセッションに無関係な複数タスクを詰め込み、コンテキストを肥大化させる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、Product Hunt、X (Twitter) などのコミュニティ言及（G2・Capterra・ITreviewには現時点で主要レビュー登録なし）
* **総合評価**: 複数のCLIコーディングエージェントを並列運用するパワーユーザー層から非常に高い評価を得ています。
* **ポジティブな評価**:
  * 「Gitワークツリー分離のおかげで、複数エージェントを同時稼働させてもファイル衝突が起きず、比較して勝った実装を選べる。」（Reddit / Medium記事より要約）
  * 「Design Modeでブラウザ要素をクリックするだけでHTML・CSS・スクショがプロンプトに渡るのが便利すぎる。」（Redditより要約）
  * 「スマホ通知から外出先でも質問に答えてPRを前に進められる体験が新しい。」（X / コミュニティ言及より要約）
* **ネガティブな評価 / 改善要望**:
  * 「GitワークツリーやCLIエージェントに慣れていない初心者にはハードルが高い。」（レビュー記事・コミュニティより要約）
  * 「複数エージェントが同じ領域を触ると、最終的な調整・レビュー負荷が人間側のボトルネックになり得る。」（Redditより要約）
  * 「日本語での解説記事や公式UI翻訳がもっと増えてほしい。」
* **特徴的なユースケース**: 複数チケットを夜間に並列実行して朝レビューする「ナイトシフト開発」や、Claude CodeとCodexへ同一課題を出して品質比較する運用。

## **16. 直近半年のアップデート情報**

* **2026-12-23**: `v1.4.321` / `v1.4.320` リリース。左サイドバーの表示セクションカスタマイズ（Projects/Bots/Threads）、セッションを保持したままタブ間でドラッグ可能なターミナルペイン、CLIからのボットサイドチャット一括クローズ（`orca bot chats close`）を追加。
* **2026-12-22**: `v1.4.319` / `v1.4.318` および `android-v0.0.82` リリース。Claude Code等のエージェント自動更新、実験的Threadsビュー、モバイルチャット再設計（変更ファイルサマリーカード）、クォータリセット時のキュー済みボットメッセージ自動送信、統合Bot Folders、ペアリング済みPC横断の `@` メンションを追加。
* **2026-12-21**: `v1.4.317` リリース。Itemsパネルからの直接ボット応答と検索、Bitbucket・Azure DevOps・GiteaのChecksタブ対応、停止中WSLディストロのスリープ維持を追加。
* **2026-12-19**: `v1.4.315` リリース。ボットとグループチャットを整理できる **Bot Folders**、一時停止動画への注釈をエージェントへ送信できるビデオノート機能を追加。
* **2026-12-18**: `v1.4.314` リリース。大規模プロジェクトでのワークスペース起動を**最大22倍高速化**、バックグラウンドコンパクション、新モバイルHome・利用上限時アカウント切替を追加。
* **2026-12-16**: `v1.4.312` リリース。App rail・Activity Center、チャット内 `/usage` コマンド、プラグインマーケットプレイス、クロス・マシンフォルダワークスペースを導入。
* **2026-12-14〜15**: `v1.4.310` / `v1.4.311` リリース。**マルチウィンドウ対応**（タブ・ワークスペースの別ウィンドウ化）、Telegramコネクタ、Antigravity新サインイン、Codex Auto-switchを追加。
* **2026-12-04〜06**: `v1.4.290` / `v1.4.292` リリース。**Multi Repo Source Control View**、**WSL 2.0**の正式化、GitHub Copilot・Antigravity・DeepSeekのネイティブチャット対応を追加。
* **2026-12-01**: `v1.4.285` リリース。ネイティブRustファイルウォッチャー（`orca-sidecar`）のデフォルト有効化、**MCPサーバーサポート**を追加。
* **2026-10-01**: 調査時点での最新版。デスクトップ、モバイル（iOS/Android）、リモートランタイムをサポート。
* **2026-09**: iOS/Android向けモバイルアプリのリリース。外出先からのエージェント管理機能が追加。

(出典: [GitHub Releases](https://github.com/stablyai/orca/releases) / [Orca ドキュメント](https://orca.dev/docs))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Orca | Paseo | OpenHands | Cursor | Claude Code |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 並列エージェント実行 | ◎<br><small>Gitワークツリー+ネスト型ワーカー</small> | ◎<br><small>Gitワークツリー隔離</small> | ◯<br><small>Docker環境で実行</small> | △<br><small>単一エディタ中心</small> | △<br><small>単一CLI中心</small> |
| **連携・管理** | 複数プロバイダー対応 | ◎<br><small>Claude/Codex/Cursor/Copilot等</small> | ◎<br><small>複数CLIエージェント統合</small> | ◎<br><small>各種LLM API対応</small> | ◎<br><small>複数モデル選択可能</small> | ×<br><small>Claude専用</small> |
| **プラットフォーム** | モバイルアプリ連携 | ◎<br><small>iOS/Android・E2EE対応</small> | ◎<br><small>モバイル/Web/CLI対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **UI・UX** | エディタ／補完体験 | ◯<br><small>内蔵エディタ・Vim・Design Mode</small> | ◯<br><small>分割パネル・プレビュー</small> | △<br><small>エージェント操作中心</small> | ◎<br><small>VS Code互換・最高水準の補完</small> | △<br><small>CLIターミナルのみ</small> |
| **非機能要件** | オープンソース | ◎<br><small>MITライセンス</small> | ◎<br><small>OSS公開あり</small> | ◎<br><small>完全オープンソース</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Orca** | 複数エージェントの並列管理・Bots連携に特化したADE | ワークツリー分離、Orca Bots、Design Mode、モバイル/リモート統合、MIT OSS | 英語中心、CLI/Gitワークツリー前提 | 複数エージェントをチーム規模・非同期で並列運用したい開発者 |
| **Paseo** | デーモン構成のマルチプロバイダーAIオーケストレーター | 音声制御、自動ポート管理、E2EEリレー、Web/モバイル対応 | エコシステム規模はOrcaに比べ小さめ | 音声操作やローカルWeb UIも含めて複数エージェントを統括したい場合 |
| **OpenHands** | 汎用的なオープンソース自律型AIエージェント | Dockerベースの強固なサンドボックス、コミュニティ主導 | 複数CLIエージェントの統合管理やモバイル連携は弱い | サンドボックス環境で単一の自律型OSSエージェントを動かしたい場合 |
| **Cursor** | AIファーストのコードエディタ | 圧倒的な手動コーディング補完体験、VS Code互換 | 並列ワークツリー管理や外部ボット連携は限定的 | 手元でコードを読み書きしながら高速にAI支援を受けたい場合 |
| **Claude Code** | Anthropic公式のCLIコーディングエージェント | Claude最新モデルの性能を最大限引き出せるネイティブ体験 | 単体ではGUI・並列管理・モバイル連携がない | ターミナル中心でClaudeに集中して作業したい場合（Orca上で併用可） |

## **18. 総評**

* **総合的な評価**:
  Orcaは、「AIに1つずつコードを書かせる」段階を超え、「複数のAIエージェントやボットを並列に監督する」ための次世代ADE（Agent Development Environment）を牽引する存在です。MITライセンスの完全無料OSSでありながら、Gitワークツリー分離、ネスト型オーケストレーション、Slack/Linear/モバイル連携、マルチウィンドウ、MCP対応までを日次レベルの速度で進化させている点が最大の強みです。
* **推奨されるチームやプロジェクト**:
  複数のイシューやPRを並列処理したいスタートアップ・開発チーム、Claude CodeやCodexなど複数エージェントを使い分けたいパワーユーザー、外出先やリモートサーバーを活用して非同期開発を推進したいエンジニアに強く推奨されます。
* **選択時のポイント**:
  既存のエディタ（Cursor等）を置き換えるのではなく、複数のCLIエージェント群を束ねる「コントロールセンター／マネージャー」として導入するのが最適です。なお、英語中心のドキュメント環境や並列実行による各AIプロバイダーのクォータ消費量にはあらかじめ留意してください。
