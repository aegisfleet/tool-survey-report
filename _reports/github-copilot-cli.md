---
title: GitHub Copilot CLI 調査レポート
tool_name: GitHub Copilot CLI
tool_reading: ギットハブ コパイロット シーエルアイ
category: AIコーディング支援
developer: GitHub (Microsoft)
official_site: https://github.com/github/copilot-cli
date: '2026-01-26'
last_updated: '2026-12-12'
tags:
  - AI
  - エージェント
  - コーディング支援
  - 開発者ツール
  - CLI
description: GitHub Copilotの自律型コーディングエージェント機能をターミナルに拡張し、自然言語でのコマンド生成・コード編集・デバッグ・GitHub連携を支援するツール。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料
  target_users:
    - 開発者
    - DevOpsエンジニア
  latest_highlight: 2026年12月にv1.0.125/v1.0.126系をリリースし、Programmatic Tool CallingやACPターン中追従メッセージ、macOSサンドボックス強化に対応
  update_frequency: 高
evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 5
      reason: Copilot Fusionによるターン毎の動的モデルルーティングと、Plan/Autopilot・サブエージェントによる高い自律性
    - point: 4
      reason: ローカル/クラウドサンドボックスおよびCopilot-assisted permissionsによる安全な実行隔離
    - point: 4
      reason: MCP標準対応（ビルトインGitHub MCP含む）、ACPサーバー化、Programmatic Tool Callingによる高い拡張性
    - point: 3
      reason: Copilot Freeプランでの無料枠提供と、GitHub Issue/PRとのシームレスな統合
  minus_points:
    - point: -2
      reason: GitHub AI Credits（トークン従量制）により、大規模な自律タスクでは月間クレジット消費が速い場合がある
  summary: ターミナルから離れずにCopilotの自律エージェント機能、サンドボックス、MCP連携を活用できる強力な開発者向けCLIツール。
links:
  github: https://github.com/github/copilot-cli
  deepwiki: https://deepwiki.com/github/copilot-cli
  documentation: https://docs.github.com/copilot/concepts/agents/about-copilot-cli
relationships:
  parent: GitHub Copilot
  related_tools:
    - Playwright CLI
    - Claude Code
    - GitHub Copilot app
    - Amazon Q Developer
    - TAKT
    - Headroom
    - Agentic Workflows
---
# **GitHub Copilot CLI 調査レポート**

## **1. 基本情報**

* **ツール名**: GitHub Copilot CLI
* **ツールの読み方**: ギットハブ コパイロット シーエルアイ
* **開発元**: GitHub (Microsoft)
* **公式サイト**: [https://github.com/github/copilot-cli](https://github.com/github/copilot-cli)
* **関連リンク**:
  * GitHub: [https://github.com/github/copilot-cli](https://github.com/github/copilot-cli)
  * DeepWiki: [https://deepwiki.com/github/copilot-cli](https://deepwiki.com/github/copilot-cli)
  * ドキュメント: [https://docs.github.com/copilot/concepts/agents/about-copilot-cli](https://docs.github.com/copilot/concepts/agents/about-copilot-cli)
* **カテゴリ**: AIコーディング支援
* **概要**: GitHub Copilot CLIは、GitHub Copilotの自律型AIコーディングエージェント機能をターミナル環境へ直接もたらすコマンドラインツールです。2026年2月の一般提供（GA）以降、自然言語でのコマンド生成や対話型デバッグにとどまらず、Plan/Autopilotモード、専門サブエージェントの並列実行、OSレベルのサンドボックス隔離、MCP（Model Context Protocol）およびACP（Agent Client Protocol）連携を備えた包括的なターミナル開発環境へと進化しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 複雑なコマンドラインオプションの記憶、複数ファイルにまたがる調査やリファクタリングの手間、エラーログの解析、GitHub操作のためのブラウザ・IDE間の画面切り替えといった、ターミナル作業における認知負荷とコンテキストスイッチの削減。
* **想定利用者**: 日常的にターミナルを使用するソフトウェア開発者、DevOpsエンジニア、SRE、システム管理者。
* **利用シーン**:
  * **自律的な機能実装・修正**: Planモードで設計を固め、Autopilotモードでコード編集・ビルド・テスト実行までを一気通貫で実施。
  * **コマンド生成・トラブルシューティング**: 自然言語での複雑なCLIコマンド生成や、エラーログを起点とした原因特定と修正。
  * **Git・GitHubワークフロー連携**: ターミナルから離れずにIssueやPull Requestのコンテキスト参照、コードレビュー（`/review`）、バックグラウンドタスク委譲（`&`プレフィックス）を実行。
  * **スクリプト・CI連携**: `copilot sessions list --json` によるセッション管理や、ACPサーバーとしての外部ツール・カスタムパイプライン統合。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者"]
    A["目的・タスクを入力"]
    E["Diff・結果を確認し承認"]
  end
  subgraph CLI["Copilot CLI (Agent Host)"]
    B["モード判定 (Plan / Autopilot)"]
    D["サブエージェント統合・回答生成"]
  end
  subgraph Fusion["Copilot Fusion / LLM"]
    C1["最適モデルと推論強度を選択"]
  end
  subgraph Sandbox["サンドボックス・MCP・GitHub"]
    C2["コマンド・MCP・GitHub操作を実行"]
  end
  A --> B
  B --> C1
  C1 -->|"ツール呼び出し / run_program"| C2
  C2 --> D
  D --> E
```

* **代表的な流れ**: 開発者がターミナルで指示を入力すると、Copilot CLIのAgent Hostがモード（通常・Plan・Autopilot）に応じて処理を開始し、Copilot Fusionがターン毎に最適なLLMと推論強度を選択します。モデルはローカル/クラウドのサンドボックスやMCPサーバー経由で安全に調査・コマンド実行を行い、最終的に統合された結果とDiffを開発者が確認・承認します。

## **3. 主要機能**

* **Planモード & Autopilotモード**: `Shift + Tab` で切り替え可能。Planモードではコード変更前に質問・設計・ステップ分解を行い、Autopilotモードでは複数ステップの実装・テスト・修正を自律的に反復実行します。
* **Copilot Fusion（動的モデルルーティング）**: 単一モデルに固定せず、ターン毎にタスクの難易度に応じて最適モデルと推論強度（Standard / High / Max）を自動選択し、Single / Cascade / Critique などのオーケストレーションを実行します。
* **専門サブエージェント & バックグラウンド委譲**: コードベース調査用の *Explore*、ビルド/テスト実行用の *Task*、設計用の *Plan*、不具合検出用の *Code Review* 各サブエージェントを並列委譲します。また、プロンプト先頭に `&` を付けることでクラウド上のコーディングエージェントへバックグラウンド委譲し、`/resume` で行き来できます。
* **Programmatic Tool Calling（v1.0.123+ パブリックプレビュー）**: モデルがツールを1回ずつ往復呼び出しする代わりに、`run_program` ツール経由で制限付きJavaScriptを実行し、複数ツール呼び出しの連鎖・ループ・データ抽出をローカルで一括処理してトークン消費とレイテンシを削減します。
* **ローカル & クラウドサンドボックス**: Bubblewrap（Linux）やWindows ProcessContainers、macOS Machサービス制御を用いたOSレベルのローカルサンドボックス、およびGitHubホストの一時的なクラウドサンドボックスにより、ファイル書き込み・ネットワーク・認証情報アクセスを厳格に制限します。
* **MCP & ACP（Agent Client Protocol）対応**: ビルトインのGitHub MCPサーバーに加え、`/mcp add` や `/config mcp` で外部MCPサーバーを統合可能。またCLI自体をACPサーバーとして動作させ、アクティブターン中の追従メッセージ送信など外部IDE・ツールとの双方向連携を実現します。
* **ローカルモデル探索 & マルチモデル選択**: クラウド上の最新モデル（Claude、GPT系など）に加え、Ollama等のツール呼び出し・ストリーミング対応ローカルモデルの検出・利用に対応しています。
* **プラグイン拡張 & リッチUI**: プラグインの同梱・マーケットプレイス導入、音声入力（`/voice`）、アプリ連携（`/app`）、インタラクティブ設定（`/settings`）、Diffビューでの検索・ハイライト、スクリプト向け `copilot sessions list --json` を提供します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのターミナルネイティブ・クライアント（Agent Hostランタイム）と、クラウド側の推論・オーケストレーション基盤（Copilot Fusion / GitHub API / クラウドサンドボックス）を組み合わせたハイブリッド構成です。また、ACPサーバーとしてヘッドレス起動し、外部クライアントからの指示を受け付けることも可能です。

```mermaid
flowchart TB
  subgraph LocalEnv["ローカル開発環境"]
    UserTerm["開発者ターミナル (CUI)"]
    ACPClient["外部ACPクライアント / IDE"]
    AgentHost["Copilot CLI (Agent Host)"]
    SubAgents["サブエージェント群 (Explore / Task / Review)"]
    ProgRunner["制限付きJSランタイム (run_program)"]
    PermGate["権限ゲート (Copilot-assisted permissions)"]
    LocalSandbox["ローカルサンドボックス (OS隔離)"]
    LocalMCP["ローカルMCP / Ollama等"]
  end
  subgraph CloudEnv["GitHubクラウド基盤"]
    Fusion["Copilot Fusion (動的モデルルーター)"]
    LLM["クラウドLLM群 (Claude / GPT等)"]
    GitHubMCP["GitHub API / ビルトインGitHub MCP"]
    CloudSandbox["クラウドサンドボックス (一時Linux環境)"]
  end

  UserTerm --> AgentHost
  ACPClient -->|"ACP (ストリーミング)"| AgentHost
  AgentHost <--> SubAgents
  AgentHost <-->|"JSON-RPC / HTTPS"| Fusion
  Fusion <--> LLM
  Fusion <-->|"ローカルモデル利用時"| LocalMCP
  AgentHost --> ProgRunner
  ProgRunner --> PermGate
  PermGate -->|"コマンド・ファイル操作"| LocalSandbox
  PermGate -->|"stdio / HTTP・SSE"| LocalMCP
  PermGate -->|"リポジトリ・Issue・PR"| GitHubMCP
  AgentHost -->|"バックグラウンド委譲 (&)"| CloudSandbox
```

* **主要コンポーネントとデータフロー**:
  * **Agent Host & サブエージェント**: メインの会話コンテキストを肥大化させないよう、ExploreやTask等のサブエージェントへ調査・テスト実行を委譲し、要約結果のみを親コンテキストへ返却します。
  * **Programmatic Tool Calling & 権限ゲート**: `run_program` 内で実行されるJSコードにはネットワークやシェルへの直接アクセス権がなく、すべてのツール呼び出しは通常の権限確認・Copilot-assisted permissions（LLMによるコマンド/URLの安全性評価）およびサンドボックス境界を通過します。
* **特筆すべき要素技術**:
  * **OSレベル隔離**: LinuxのBubblewrap / slirp4netns、WindowsのProcessContainers、macOSのサンドボックスプロファイル（Machサービスプレフィックス制御や `GH_CONFIG_DIR` 隔離）を採用。
  * **標準プロトコル**: ツール拡張にMCP（`stdio` / HTTP・SSE上のJSON-RPC）、エージェント間・IDE間接続にACP（Agent Client Protocol）を採用。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * GitHubアカウント（Copilot Freeプランでも利用可能。クレジットカード登録不要）
  * 対応OS: Linux、macOS、Windows（PowerShell / WSL）
  * npm経由でインストールする場合は Node.js 22 以上
* **インストール/導入**:

  ```bash
  # npmを使用する場合（推奨・クロスプラットフォーム）
  npm install -g @github/copilot

  # Homebrewを使用する場合（macOS / Linux）
  brew install --cask copilot-cli

  # WinGetを使用する場合（Windows PowerShell）
  winget install GitHub.Copilot

  # 公式インストールスクリプトを使用する場合（macOS / Linux）
  curl -fsSL https://gh.io/copilot-install | bash
  ```

* **初期設定**:
  * `copilot login` を実行（または初回 `copilot` 起動時）に画面の指示に従ってGitHubアカウントのOAuth / デバイス認証を完了させ、ワークスペースのアクセス権限を設定します。
  * 必要に応じて `/settings` からモデル、Copilot Fusion、Programmatic Tool Calling（`/settings programmaticToolCalling on`）、サンドボックス（`/sandbox enable`）を構成します。
* **クイックスタート**:
  * バージョン確認: `copilot --version`
  * 対話モードの開始: `copilot`
  * ワンショット実行: `copilot -p "直近のコミットを取り消すコマンドを提案して"`
  * セッション一覧の取得: `copilot sessions list --json`

## **6. 特徴・強み (Pros)**

* **一般提供（GA）による成熟した自律機能**: Planモード、Autopilotモード、専門サブエージェント並列実行、バックグラウンド委譲により、単なるコマンド補完を超えた高度なタスク完遂が可能です。
* **強固な多層防御とサンドボックス**: ローカル/クラウドのサンドボックス隔離に加え、LLMが安全性を事前評価するCopilot-assisted permissionsにより、自律実行時の破壊的操作リスクを大幅に低減します。
* **Copilot Fusionによる最適化**: ターン毎のモデル・推論強度ルーティングとProgrammatic Tool Callingにより、精度とトークン効率・応答速度を両立します。
* **GitHubエコシステムとの深い統合**: ビルトインのGitHub MCPや `/review` 機能により、Issue・PR・コードレビューをターミナルからシームレスに完結できます。

## **7. 弱み・注意点 (Cons)**

* **AIクレジットの消費速度**: 有料プランではトークン消費ベースの **GitHub AI Credits** が適用されるため、大規模なAutopilot処理やコンテキスト肥大化を放置すると月間クレジットを急速に消費する場合があります。
* **コンテキスト・権限管理の学習**: Programmatic Tool Callingやローカルサンドボックス、MCPレジストリポリシーなどを最大限に安全活用するには、初期のルール設計（`/sandbox policy` 等）が必要です。
* **日本語対応の状況**: 自然言語での日本語プロンプトや日本語での回答生成には高精度に対応していますが、CLIのコマンドヘルプや一部UI・公式リリースノートは英語中心で提供されています。

## **8. 料金プラン**

GitHub Copilot CLIは、無料プランを含むGitHub Copilotの各プランに含まれており、追加の専用ライセンスは不要です。有料プランではトークン消費に応じた **GitHub AI Credits**（1クレジット = $0.01相当）の月間プールから消費されます。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Copilot Free** | 無料 ($0/月) | 月間2,000コード補完に加え、制限付きでCopilot CLIおよびエージェントモードを利用可能（クレカ不要）。 |
| **Copilot Pro** | $10/月 | 個人向け。コード補完無制限、月間AIクレジット枠（$15相当目安）、モデル選択やクラウド機能を利用可能。 |
| **Copilot Pro+** | $39/月 | ヘビーユーザー向け。上位モデル（Opus等）への広範なアクセス、大容量AIクレジット枠（$70相当目安）。 |
| **Copilot Max** | $100/月 | 大規模自律エージェント向け。最大級の個人向けAIクレジット枠（$200相当目安）と新モデルの優先利用。 |
| **Copilot Business** | $19/ユーザー/月 | 組織向け。組織プールのAIクレジット、IP補償、MCPレジストリやサンドボックス等の管理ポリシー制御。 |
| **Copilot Enterprise** | $39/ユーザー/月 | 大規模組織向け。大容量クレジットプール、高度なガバナンス、データレジデンシ、エンタープライズ監査機能。 |

* **課金体系**: ユーザー単位のサブスクリプション＋月間GitHub AI Credits（トークン従量制プール）
* **無料トライアル / 無料枠**: Copilot Freeプランで常時無料枠が提供されているほか、学生向けのCopilot Student（$0/月）やProの無料トライアルも用意されています。

## **9. 導入実績・事例**

* **導入企業**: Microsoft、GitHub社内の開発組織をはじめ、世界中のGitHub Copilot Business/Enterprise導入企業で採用されています。
* **導入事例**: 既存のIDE外（SSH先、コンテナ内、CI/CD検証環境、ターミナル中心のワークフロー）でエージェント機能を活用するケースや、Enterpriseメトリクスを用いたCLI利用状況の可視化が進んでいます。
* **対象業界**: ソフトウェア開発、クラウドインフラ/SRE、エンタープライズIT全般。

## **10. サポート体制**

* **ドキュメント**: [GitHub Docs](https://docs.github.com/copilot/concepts/agents/about-copilot-cli) にインストール、コマンドリファレンス、サンドボックス・MCP設定の詳細ガイドが整備されています。
* **コミュニティ**: [GitHubリポジトリ](https://github.com/github/copilot-cli) のIssuesやDiscussions、Reddit（r/GithubCopilot）などで活発なフィードバックと情報交換が行われています。
* **公式サポート**: GitHub Copilotの契約プランに応じた公式サポート窓口（Enterprise向け優先サポート含む）が提供されます。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **GitHub API / ビルトインGitHub MCP**: 追加設定なしでリポジトリ、Issue、Pull Request、コード検索と連携可能。
* **MCP (Model Context Protocol)**: `stdio` や HTTP/SSE 経由で任意の外部MCPサーバーを接続でき、組織管理下のレジストリやallowlistにも対応。
* **ACP (Agent Client Protocol)**: CLIをACPサーバーとして起動し、他社IDEやカスタムオーケストレーション基盤からストリーミング制御が可能。
* **ローカルLLM (Ollama等)**: ツール呼び出し対応のローカルモデルを自動検出して利用可能。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Bash / Zsh (Linux/macOS)** | ◎ | BubblewrapやmacOSサンドボックスを含めネイティブに安定動作。 | 特になし |
| **PowerShell (Windows)** | ◯ | WinGet対応やProcessContainersによる隔離など充実。 | PowerShell要件やパス表記の差異に注意。 |
| **IDE / ACPクライアント** | ◎ | ACPサーバー化により他ツールやエディタと標準プロトコルで連携可能。 | ターン中の追従メッセージ等は最新版の維持が必要。 |
| **CI/CD・自動化スクリプト** | ◯ | `copilot -p` や `copilot sessions list --json`、クラウドサンドボックスが利用可能。 | 対話承認をバイパスする際は `--yolo` や管理ポリシー設計が必須。 |

## **12. セキュリティとコンプライアンス**

* **認証**: GitHub OAuth（`copilot login`）、デバイスフロー、Personal Access Token (PAT)、およびMCPサーバー向けOAuth統合に対応。
* **データ管理**: GitHub Copilotのデータプライバシーポリシーに準拠し、Business/Enterpriseプランではプロンプト・コードスニペットの学習利用除外やデータレジデンシ設定が可能です。
* **準拠規格**: GitHub Enterpriseのコンプライアンス基準（SOC 2、ISO 27001等）に準拠。
* **多層実行隔離**:
  * **サンドボックス**: ファイルシステム書き込みを原則作業ディレクトリ等に限定し、ネットワークや `GH_CONFIG_DIR` 等の認証情報への露出を遮断。
  * **Copilot-assisted permissions & `--yolo`保護**: コマンド・URLアクセスをLLMが事前評価して安全性を判定。管理設定の取得失敗時には `--yolo` の自動承認を無効化するフェイルセーフも備えます。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: タブ表示対応の洗練されたターミナルUIを備え、`Shift + Tab` でのモード切替、`/model`、`/settings`、`/config mcp`、Diffビューの検索・ハイライト、音声入力（`/voice`）など直感的な操作性を実現しています。
* **学習コスト**: 自然言語での指示と基本的なスラッシュコマンドは数分で習得可能です。サブエージェント設計、サンドボックスポリシー、Programmatic Tool Callingのチューニングには一定の慣れを要します。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Plan → Autopilotの段階実行**: いきなり変更させず、まず `Shift + Tab` でPlanモードに入って要件と設計を固めてからAutopilotへ移行する。
  * **Programmatic Tool Callingの有効化**: 複数ファイルの調査や集計が多いタスクでは `/settings programmaticToolCalling on` を有効化し、トークン消費と待機時間を削減する。
  * **サンドボックスとコンテキスト整理**: `/sandbox enable` を常用して安全性を確保しつつ、不要なセッション履歴を避けてAIクレジット消費を抑える。
* **陥りやすい罠 (Antipatterns)**:
  * **コンテキスト無制限での自律実行**: 無関係な巨大ディレクトリを含めたまま重いタスクを連続実行すると、AIクレジットを急速に消耗する原因になります。
  * **検証なしでの `--yolo` 多用**: 自動承認フラグはサンドボックスや管理ポリシーと併用せずに使うと意図しない変更を招きます。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Reddit（r/GithubCopilot）、X (Twitter)、GitHub Discussions
* **総合評価**: 4.5/5.0 (G2等のコミュニティ評価に基づく)
* **ポジティブな評価**:
  * 「IDEへ切り替えずにターミナルだけでファイル編集からPRレビュー（`/review`）まで完結できるのが快適。」
  * 「Microsoft/GitHub基盤によるSOC 2準拠や管理ポリシーなど、企業導入での安心感が強い。」
  * 「Copilot Fusionやモデル切替により、軽い作業と重い設計でコストと精度を使い分けられる。」
* **ネガティブな評価 / 改善要望**:
  * 「GitHub AI Credits（トークン従量制）への移行後、大規模な自律リファクタリングを回すとクレジット消費が速く感じる。」
  * 「複雑なマルチファイル編集の体験では、Claude CodeやCursorの方が柔軟・高速と感じる場面がある。」
* **特徴的なユースケース**:
  * `&` プレフィックスでクラウド側のエージェントに重い修正を投げつつ、ローカルのターミナルでは別作業を進め、完了後に `/resume` で確認・マージするワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-12**: (v1.0.126-2) 必須の管理設定リフレッシュに失敗した際、`--yolo` による自動ツール承認を無効のまま維持する安全制御を追加。長い引数名を含むツール検索リプレイ時の会話圧縮エラーを修正。
* **2026-12-11**: (v1.0.125 / v1.0.126-0 / v1.0.126-1) ACPクライアントからアクティブターン中にキャンセル・再起動なしで追従メッセージを送信可能に。macOSサンドボックスでのMachサービスプレフィックス許可設定、`/config mcp` でのConnectorドキュメント表示（`i`キー）、`GH_CONFIG_DIR` のサンドボックス分離、スリープ復帰後のネットワーク遅延低減を実施。
* **2026-12-10**: (v1.0.125-1) 対話CLIを開かずにローカル/リモートセッションを一覧取得できる `copilot sessions list`（スクリプト連携向け `--json` 出力対応）を追加。
* **2026-12 (上旬)**: (v1.0.123+) **Programmatic Tool Calling**（パブリックプレビュー）を導入。`run_program` ツールにより制限付きJavaScriptでツール呼び出しを連鎖・フィルタリングし、トークン消費とレイテンシを大幅に削減。
* **2026-10**: **Copilot-assisted permissions** が一般提供（GA）となり、コマンド・ファイル・URLアクセスをLLMが評価して安全な自動承認を補助。また、Ollama等のツール呼び出し対応**ローカルモデル探索**に対応。
* **2026-07 〜 2026-09**: GitHub Copilot SDKとのアーキテクチャ統合を進め、バックグラウンド委譲（`&` プレフィックス・`/resume`）やローカル/クラウドのサンドボックス隔離境界を強化。
* **2026-06-13**: (v1.0.62) プラグインの拡張機能サポート、`/app` コマンドの追加、Diffビューでの検索・ハイライト機能が導入されました。
* **2026-06-09**: (v1.0.61) インタラクティブな設定ダイアログ (`/settings`) の追加、`Claude Fable 5` モデルのサポート、MCPサーバーの自動ロード機能が追加されました。
* **2026-06-05**: (v1.0.60) Anthropicモデルの reasoning effort レベルの追加や、UI/UXの改善が行われました。
* **2026-06-02**: (v1.0.59 / v1.0.58) 音声入力コマンド (`/voice`) の追加、および Rubber Duck（ラバーダック）エージェントがデフォルトで有効になりました。
* **2026-01-24**: (v0.0.394) バグ修正と安定性向上。
* **2026-01-14**: 「Plan」「Task」などのカスタムエージェント機能と、コンテキスト管理機能が強化。

(出典: [GitHub Releases](https://github.com/github/copilot-cli/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | GitHub Copilot CLI | Claude Code | Warp | Amazon Q Developer |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 自律タスク実行 | ◎<br><small>Plan/Autopilot・サブエージェント</small> | ◎<br><small>Claude 4.5/Opus 5による高い自律性</small> | ◯<br><small>ターミナル一体型のエージェント補助</small> | ◯<br><small>CLI補完・エージェント機能</small> |
| **コンテキスト** | GitHub連携 | ◎<br><small>ビルトインMCPでIssue/PR直結</small> | ◯<br><small>リポジトリ・Git操作に強力</small> | △<br><small>一般的な参照に留まる</small> | △<br><small>一般的な参照に留まる</small> |
| **安全性** | サンドボックス隔離 | ◎<br><small>ローカルOS隔離・クラウド隔離対応</small> | ◎<br><small>権限確認・隔離環境対応</small> | ◯<br><small>コマンド実行確認</small> | ◯<br><small>AWS IAM連携・確認フロー</small> |
| **拡張性** | MCP / プロトコル連携 | ◎<br><small>MCP・ACP・Programmatic Tool Calling</small> | ◎<br><small>MCP標準対応・高い拡張性</small> | △<br><small>独自ワークフロー中心</small> | ◯<br><small>一部連携に対応</small> |
| **料金** | 無料枠・始めやすさ | ◎<br><small>Copilot Freeで無料枠あり</small> | △<br><small>有料プランまたはAPI従量課金</small> | ◯<br><small>無料プランあり</small> | ◯<br><small>Builder IDで無料枠あり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **GitHub Copilot CLI** | 既存ターミナルで動作するGitHub公式の自律型CLI。 | GitHub統合、Copilot Fusion、サンドボックス、ACP、無料枠。 | AI Credits消費の調整が必要。 | GitHub中心の開発で、無料枠や既存Copilot契約を活かしつつ安全に自律エージェントを使いたい場合。 |
| **Claude Code** | Anthropicが提供する自律型CLIコーディングエージェント。 | Claude 4.5 / Opus 5の推論力と深いコードベース理解。 | 別途Anthropic契約やAPIコストが発生。 | 複雑な大規模リファクタリングや高度な推論を最優先したい場合。 |
| **Warp** | AI機能を内蔵した次世代ターミナルアプリ。 | ターミナルUI/UX自体が高速でモダン。 | 既存ターミナルからの乗り換えが必要。 | ターミナルアプリそのものを刷新して生産性を上げたい場合。 |
| **Amazon Q Developer** | AWS環境に最適化されたAIアシスタント。 | AWS CLIやAWSリソース管理との親和性。 | GitHub固有ワークフロー統合は限定的。 | AWSインフラ構築・運用の比重が極めて高い場合。 |

## **18. 総評**

* **総合的な評価**:
  * GitHub Copilot CLIは2026年2月のGA以降、単なるコマンド提案CLIから、Copilot Fusionによる動的モデルルーティング、専門サブエージェント、OSレベルのサンドボックス、Programmatic Tool Calling、ACP連携を備えた本格的な自律型開発環境へと飛躍しました。さらにCopilot Freeプランでの提供開始により導入障壁も大きく下がっています。
* **推奨されるチームやプロジェクト**:
  * すでにGitHubおよびGitHub Copilotを導入している開発組織・個人。
  * セキュリティポリシーやサンドボックス隔離を重視しながらターミナル上でAIエージェントを活用したいチーム。
* **選択時のポイント**:
  * GitHubエコシステムとの統合性・企業ガバナンス・コスト効率（無料枠や既存Pro/Business枠の活用）を重視するならGitHub Copilot CLIが有力な第一選択となります。一方、純粋な大規模リファクタリングの推論品質を追求する場合はClaude Codeとの併用・比較検討が有効です。
