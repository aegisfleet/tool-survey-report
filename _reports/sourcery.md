---
title: Sourcery 調査レポート
tool_name: Sourcery
tool_reading: ソーサリー
category: AIコードレビュー
developer: Sourcery AI
official_site: https://sourcery.ai/
date: '2026-03-05'
last_updated: '2026-12-23'
tags:
  - AI
  - オープンソース
  - コードレビュー
  - セキュリティ
  - 開発者ツール
description: AIコードレビューと包括的セキュリティスキャン（SAST/SCA/Secrets/IaC/ライセンス）を自動化し、MCPサーバーやIDE連携でAI主導開発の品質を担保するツール
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: $24/月（年払い）
  target_users:
    - 開発者
    - 開発チーム
    - OSSメンテナー
  latest_highlight: 2026年9月にv1.46.0をリリースし、リモートMCPサーバー・REST API・AGENTS.md連携・新料金体系（Team/Scale/Max）を提供
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 5
      reason: 高度な自動コードレビューとSAST/SCA/Secrets/IaC/ライセンスの包括的セキュリティスキャン
    - point: 4
      reason: オープンソースのパブリックリポジトリで月10,000行まで無料利用が可能
    - point: 4
      reason: リモートMCPサーバー・REST API・AGENTS.md連携によるコーディングエージェント親和性の高さ
    - point: 5
      reason: IDE統合（VS Code, JetBrains等）によるリアルタイムフィードバックとSOC 2 Type 2準拠
  minus_points:
    - point: -2
      reason: UI・ドキュメントが英語中心で、旧Proプラン廃止により有料プランの最低価格が上昇
  summary: AIコードレビュー・セキュリティスキャン・MCP連携を高水準で統合した、AI主導開発時代の品質ゲートツール
links:
  github: https://github.com/sourcery-ai/sourcery
  deepwiki: https://deepwiki.com/sourcery-ai/sourcery
  documentation: https://docs.sourcery.ai/
videos:
  youtube: https://youtu.be/m5eSoFvRVmE
  youtube_shorts: https://youtu.be/m_0rnhTsMZg
relationships:
  related_tools:
    - CodeRabbit
    - GitHub Copilot
    - SonarQube
    - Qodo
    - PR-Agent
    - Open Code Review
---

# **Sourcery 調査レポート**

## **1. 基本情報**

* **ツール名**: Sourcery
* **ツールの読み方**: ソーサリー
* **開発元**: Sourcery AI
* **公式サイト**: [https://sourcery.ai/](https://sourcery.ai/)
* **関連リンク**:
  * GitHub: [https://github.com/sourcery-ai/sourcery](https://github.com/sourcery-ai/sourcery)
  * DeepWiki: [https://deepwiki.com/sourcery-ai/sourcery](https://deepwiki.com/sourcery-ai/sourcery)
  * ドキュメント: [https://docs.sourcery.ai/](https://docs.sourcery.ai/)
* **カテゴリ**: AIコードレビュー
* **概要**: Sourceryは、AIを活用してGitHubやGitLabのプルリクエスト／マージリクエストに対する自動コードレビューと包括的なセキュリティスキャンを提供するツールです。IDE統合によるリアルタイムのリファクタリング提案に加え、リモートMCPサーバー・REST API・`AGENTS.md`/`CLAUDE.md` 連携を備え、人間とAIコーディングエージェントの両方が生み出すコードの品質とセキュリティを担保します。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIコーディングエージェントやLLMの普及によりコード生成量が急増する中で、従来の手動コードレビューでは追いつかず、ロジックエラー・エッジケース漏れ・セキュリティ脆弱性・技術的負債がマージ前に見逃されるという課題。
* **想定利用者**: ソフトウェアエンジニア、開発チーム、セキュリティ担当者、オープンソースプロジェクトのメンテナー。
* **利用シーン**:
  * プルリクエスト作成・更新時に自動でレビューとセキュリティチェックを実行し、バグや脆弱性をマージ前に検知・ワンクリック修正する。
  * Claude Code、Codex、Cursor、VS CodeなどのコーディングエージェントをリモートMCPサーバーに接続し、レビュー依頼から指摘対応・セキュリティ修正までを自律的に反復する。
  * デフォルトブランチに対するナイトリーの継続的セキュリティスキャン（Secrets、SAST、IaC、依存関係、ライセンス）を実施し、JiraやLinearと連携してトリアージ・修正を進める。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Dev["開発者・コーディングエージェント"]
    A["PR作成・コード更新"]
    E["修正提案の適用・マージ"]
  end
  subgraph SCM["GitHub / GitLab"]
    B["差分イベント送信"]
    D["PRサマリー・承認・ステータス反映"]
  end
  subgraph Sourcery["Sourcery"]
    C["AIレビュー・セキュリティスキャン実行"]
  end
  subgraph Ext["外部連携 (MCP / Jira / Linear)"]
    F["課題起票・エージェント修正指示"]
  end
  A --> B
  B --> C
  C -->|"レビュー結果・修正案"| D
  C -->|"高リスク検出時"| F
  D --> E
  F -->|"MCP経由で修正反復"| A
```

* **代表的な流れ**: 開発者またはコーディングエージェントがPRを作成すると、GitHub / GitLab経由でSourceryがAIコードレビューとセキュリティスキャンを自動実行し、サマリー・行単位の修正提案・自動承認をPRへ返します。重大なセキュリティ検出時はJira/Linear起票やMCPサーバー経由の修正指示につながり、高品質な状態でマージへ至るサイクルを形成します。

## **3. 主要機能**

* **プルリクエストの自動レビュー**: GitHub・GitLab（セルフホスト版含む）・GitHub Enterprise Serverで作成されたPRに対して、数分以内に変更サマリー、レビューガイド、行単位の指摘・ワンクリック修正提案を投稿。低リスクかつブロッキング指摘のないPRの自動承認にも対応。
* **包括的なセキュリティスキャン**: デフォルトブランチとPRの双方で、シークレット検出（BetterLeaks）、SAST（OpenGrep）、IaC設定ミス検出（Checkov）、依存関係脆弱性検出（Trivy）、オープンソースライセンス検査（Trivy）を実施。
* **リモートMCPサーバー連携**: `https://mcp.sourcery.ai/mcp` にOAuth認証で接続することで、Claude Code、Codex、Cursor、VS CodeなどのAIエージェントからPRレビュー依頼、未解決コメントの確認・修正、Critical/Highセキュリティ問題の解消が可能。
* **公開REST API**: `https://api.sourcery.ai/api` を通じて、PRレビュー依頼・ステータス確認、レビュールールのCRUD、レビュー分析データ取得、セキュリティ問題の取得・トリアージ（Teamプラン以上）を自動化。
* **エージェント指示ファイル連携**: リポジトリ内の `AGENTS.md` や `CLAUDE.md` を読み取ってコーディングガイドラインをPRレビューで強制・引用。逆にPRサマリー内の `<agent_instructions>` を介して、コーディングエージェントがSourceryのレビュー完了を待ってから修正を進める運用にも対応。
* **Copy agent prompt（修正プロンプト生成）**: 各セキュリティ検出結果から、コーディングエージェントにそのまま貼り付けて修正を依頼できる詳細プロンプトをワンクリックで生成。
* **IDEへの統合**: VS Code、JetBrains（PyCharm等）、CursorなどのIDEプラグインとして機能し、コーディング中のリアルタイムレビュー、リファクタリング提案（Python・JavaScript・TypeScriptを深くサポート）、コード解説、docstring・テスト生成を提供。
* **カスタムルール設定**: 自然言語のレビュールールや `.sourcery.yaml` により、チーム独自のコーディング規約や除外パスを柔軟に定義。
* **分析・レポーティング**: PRサイクルタイム分析、セキュリティトレンドレポート、リポジトリ単位のリスクプロファイル、Issuesダッシュボードを提供。
* **課題管理・エラー監視連携**: Jira（セキュリティ検出からの手動/自動タスク起票、重要度しきい値・1日上限設定）、Linear、Sentry（本番エラー調査・修正提案）との連携をサポート。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クラウド完結型SaaSを基本とし、Enterpriseプランではセルフホスティング構成にも対応。コードベース解析・LLMレビュー実行・セキュリティスキャナー群をバックエンドで統合し、SCM・IDE・MCPクライアント・課題管理ツールと連携するハイブリッド構成。

```mermaid
flowchart TB
  subgraph Client["クライアント・利用環境"]
    IDE["IDE拡張 (VS Code / JetBrains / Cursor)"]
    Agent["コーディングエージェント (Claude Code / Codex等)"]
    SCM["GitHub / GitLab / GHES"]
  end
  subgraph Core["Sourcery プラットフォーム"]
    ReviewEngine["AIレビューエンジン (差分・関連コンテキスト解析)"]
    Scanners["セキュリティスキャナー群"]
    API["REST API / リモートMCPサーバー"]
    Rules["カスタムルール / AGENTS.md 解析"]
  end
  subgraph ScannerTools["内蔵スキャナー (OSSエンジン)"]
    BetterLeaks["BetterLeaks (Secrets / 全履歴)"]
    OpenGrep["OpenGrep (SAST / 12言語)"]
    Checkov["Checkov (IaC / AWS・Azure・GCP)"]
    Trivy["Trivy (SCA・ライセンス)"]
  end
  subgraph External["外部LLM・連携先"]
    LLM["OpenAI / Anthropic (BYO LLM可)"]
    Tracker["Jira / Linear / Slack / Sentry"]
  end
  SCM -->|"Webhook / 差分・関連コード"| ReviewEngine
  IDE -->|"LSP / リアルタイム解析"| ReviewEngine
  Agent -->|"OAuth / HTTP (MCP)"| API
  API --> ReviewEngine
  Rules --> ReviewEngine
  ReviewEngine -->|"差分・必要コンテキスト"| LLM
  ReviewEngine --> Scanners
  Scanners --> BetterLeaks
  Scanners --> OpenGrep
  Scanners --> Checkov
  Scanners --> Trivy
  Scanners -->|"検出結果・トリアージ"| Tracker
  ReviewEngine -->|"レビュー結果・自動承認"| SCM
```

* **主要コンポーネントとデータフロー**:
  * **AIレビューエンジン**: PRのdiffに加え、変更された関数の呼び出し元など必要な関連コンテキストを抽出してOpenAI / AnthropicのLLMへ送信し、多角的なレビューコメントと修正提案を生成。レビュー完了後はコードを保持しない。
  * **セキュリティスキャナー群**: デフォルトブランチに対してBetterLeaks（Secrets）、OpenGrep（SAST）、Checkov（IaC）、Trivy（SCA・ライセンス）を実行し、結果を正規化してAPIの `issue_type`（`secret` / `sast` / `iac` / `dependency` / `license`）およびIssuesダッシュボードへ集約。
  * **API・MCPレイヤー**: リモートMCPサーバー（`https://mcp.sourcery.ai/mcp`）および公開REST API（`https://api.sourcery.ai/api`）を提供し、外部ワークフローやコーディングエージェントと双方向連携する（GraphQLエンドポイントは内部利用専用）。
* **特筆すべき要素技術**:
  * 静的セキュリティ解析（BetterLeaks / OpenGrep / Checkov / Trivy）とLLMによる文脈理解のハイブリッド構成。
  * 言語サーバープロトコル（LSP）ベースのIDE拡張（`sourcery-ai/sourcery` リポジトリにてLSPクライアント仕様を公開）。
  * Enterprise向けのセルフホスティングおよびBYO LLM（Bring Your Own LLM）キー対応。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * GitHub（GitHub.com / GitHub Enterprise Server）または GitLab（GitLab.com / セルフホスト版）のアカウント。
  * ローカルで利用する場合は、VS Code・JetBrains・Cursorなどの対応IDE。
  * MCP連携を行う場合は、Claude Code・Codex・Cursor・VS CodeなどのリモートMCP対応クライアント。
* **インストール/導入**:
  * **GitHub / GitLab**: Sourceryのダッシュボードからサインアップし、対象リポジトリにSourceryアプリをインストール（クレジットカード不要で14日間トライアル開始）。
  * **CLI / Pythonパッケージ**:

    ```bash
    pip install sourcery
    ```

  * **IDEプラグイン**: VS Code Marketplace または JetBrains Marketplace から「Sourcery」を検索してインストール。
  * **MCPサーバー接続（Claude Code の例）**:

    ```bash
    claude mcp add --transport http -s user sourcery https://mcp.sourcery.ai/mcp
    ```

* **初期設定**:
  * MCP接続後はクライアントの認証フロー（Claude Codeでは `/mcp` から `Authenticate`、Codexでは `codex mcp login sourcery`）でブラウザ認証を実行。
  * カスタムルールや除外パスを設定する場合は、管理画面またはリポジトリルートの `.sourcery.yaml`、`AGENTS.md` / `CLAUDE.md` にガイドラインを記述。
  * REST APIを利用する場合は、認証トークンを環境変数（例: `process.env.SOURCERY_API_TOKEN`）などに安全に設定して呼び出す。
* **クイックスタート**:
  * GitHub / GitLabでPRを作成すると自動レビューとセキュリティチェックが開始される。PRコメントで `@sourcery-ai review`（フルレビュー）や `@sourcery-ai summary`（サマリー再生成）などのコマンドも利用可能。
  * IDEではPythonやJavaScript/TypeScriptファイルを開くと、リファクタリング提案がハイライト表示され、1クリックで適用できる。

## **6. 特徴・強み (Pros)**

* AIによる文脈理解レビューと、BetterLeaks・OpenGrep・Checkov・Trivyによる実証済みOSSスキャナー群を単一プラットフォームに統合している。
* リモートMCPサーバー、`AGENTS.md` / `CLAUDE.md` 双方向連携、Copy agent promptにより、コーディングエージェント時代の開発ループにシームレスに組み込める。
* オープンソースのパブリックリポジトリでは月10,000行まで無料でPRレビュー・セキュリティチェックを利用可能。
* 低リスクPRの自動承認やワンクリック修正提案により、レビュー待ちのボトルネックを大幅に削減できる。
* コードはレビュー後に保持されず、OpenAI・Anthropic・Sourceryのいずれのモデル学習にも使用されない。SOC 2 Type 2認証を取得済み。

## **7. 弱み・注意点 (Cons)**

* 公式UI・ドキュメントは英語中心であり、日本語でのレビュー運用・サポートには一部制約がある。
* 旧「Pro（$12/月）」プランが新規向けプランから刷新され、プライベートリポジトリ向けの最低料金がTeamプラン（年払い$24/月・月払い$30/月）に引き上げられている。
* プランごとに月間／年間のレビュー行数上限（40k / 80k / 160k行/開発者）があり、大規模なリファクタリングやエージェント生成PRが多い場合はauto top-up（$20 / 10,000行）の追加コスト管理が必要。
* IDEでの高度なルールベースのリファクタリングはPython・JavaScript・TypeScriptに強みがある一方、その他の言語ではAIによる一般的なレビューが中心となる。

## **8. 料金プラン**

| プラン名 | 料金（開発者1名あたり） | 主な特徴 |
|---------|------|---------|
| **Open Source** | 無料 | パブリックリポジトリ向け、月10,000行レビュー、PRレビュー・PRセキュリティチェック |
| **Team** | $24/月（年払い）<br>$30/月（月払い） | プライベートリポジトリ対応、月40,000行レビュー、PRサマリー、PRセキュリティスキャン、ワンクリック修正、低リスクPR自動承認、カスタムルール、PRサイクルタイム分析、Jira/Linear連携 |
| **Scale** | $48/月（年払い）<br>$60/月（月払い） | Teamの全機能＋月80,000行レビュー、25リポジトリのナイトリースキャン、フルIssuesダッシュボード、オンデマンドスキャン、共有Slackチャンネル |
| **Max** | $96/月（年払い）<br>$120/月（月払い） | Scaleの全機能＋月160,000行レビュー、100リポジトリのナイトリースキャン |
| **Enterprise** | 要問い合わせ | セルフホスティング、SSO、GitHub Enterprise Server、請求書払い、カスタム行数枠、BYO LLMキー、専任CSM |

* **課金体系**: 開発者シート単位（年払いは月払い比20%割引）。年払い時は年間分のレビュー行数が一括付与され更新時にリセット。枠超過時はauto top-up有効時に **$20 / 10,000行** で追加購入（上限設定可、カード決済の有料プランのみ）。
* **無料トライアル**: 14日間（クレジットカード登録不要。組織全体でTeamプラン相当＋5リポジトリの定期スキャンを試用可能）。
* **補足**: 以前のレポートに記載していた個人向け「Pro（$12/月）」プランは、現行の公式サイト料金体系（Team / Scale / Max / Open Source / Enterprise）では新規提供が終了している。

## **9. 導入実績・事例**

* **導入企業・組織**: U.S. Department of Justice（米国司法省）、HelloFresh、Sky、Cisco、Presto、Red Hat、Motorola Solutions など。
* **導入事例**: オープンソースプロジェクト（Linux Foundation傘下の `prestodb/presto`、`Nuitka/Nuitka`、`django-cms/django-cms` 等）において、シリアライズ名のタイプミス、未インポートによるランタイム例外、URL処理の不具合などをマージ前に検知・修正した実例が公式サイトで公開されている。
* **対象業界**: 政府・公共機関、テクノロジー、通信、食品配送、オープンソースエコシステムなど、バグやセキュリティリスクを許容できない幅広い分野。

## **10. サポート体制**

* **ドキュメント**: 刷新された公式ドキュメント（[docs.sourcery.ai](https://docs.sourcery.ai/)）で、クイックスタート、レビュー設定、セキュリティスキャナー、MCP/REST API、Trust & Complianceを網羅。`llms.txt`（`https://docs.sourcery.ai/llms.txt`）も提供。
* **コミュニティ**: GitHubリポジトリ（[sourcery-ai/sourcery](https://github.com/sourcery-ai/sourcery)）のIssuesやX・LinkedInで情報発信・フィードバック受付。
* **公式サポート**: メール（<hello@sourcery.ai>）。Scaleプラン以上では共有Slackチャンネル、Enterpriseプランでは専任カスタマーサクセスマネージャー（CSM）が付帯。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**:
  * **REST API**: `https://api.sourcery.ai/api` を公開。レビュー依頼・ステータス確認、レビュールールのCRUD、分析データ取得、セキュリティ問題の取得・トリアージ（Teamプラン以上）に対応。
  * **リモートMCPサーバー**: `https://mcp.sourcery.ai/mcp`（HTTP/OAuth認証）を提供し、Claude Code・Codex・Cursor・VS Code等のAIエージェントから直接操作可能。
* **外部サービス連携**:
  * **ソースコード管理**: GitHub.com、GitHub Enterprise Server（Enterprise）、GitLab.com、セルフホスト版GitLab
  * **プロジェクト管理**: Jira（手動・自動タスク作成、重要度・1日上限設定）、Linear、GitHub Issues
  * **AIエージェント / IDE**: Claude Code、Codex、Cursor、VS Code、JetBrains（PyCharm等）
  * **エラー監視 / 通知**: Sentry、Slack（Scaleプラン以上の共有サポートチャンネル等）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python** | ◎ | IDEリファクタリング・静的解析・OpenGrep SASTのすべてで最も深いサポート。 | 特になし |
| **JavaScript / TypeScript** | ◎ | IDEリファクタリング・PRレビュー・OpenGrep SASTともに強力に対応。 | 特になし |
| **C / C# / Go / Java / Kotlin / PHP / Ruby / Rust / Scala** | ◯ | PRのAIレビューおよびOpenGrepによるSAST・Trivy依存関係スキャンに対応。 | IDEのルールベース自動リファクタリングは限定的 |
| **IaC (Terraform / CloudFormation / K8s / Docker / Ansible)** | ◎ | Checkov内蔵によりAWS・Azure・GCPの構成ミスを自動検出。 | デフォルトブランチの定期スキャンはScale以上推奨 |
| **コーディングエージェント環境 (Claude Code / Codex / Cursor)** | ◎ | リモートMCPサーバーと `AGENTS.md` / `CLAUDE.md` 連携にファーストクラス対応。 | 英語中心の指示・応答が前提 |

## **12. セキュリティとコンプライアンス**

* **認証**: GitHub / GitLabを通じたOAuth認証。MCPサーバー接続もブラウザ経由のOAuth認証を採用。EnterpriseプランではSSOおよびIP許可リストに対応。
* **データ管理**: PRレビュー時に差分および必要な関連コンテキストのみをOpenAI・Anthropicへ送信し、レビュー完了後はSourcery側にコードを保持しない。いずれのLLMプロバイダーおよびSourceryのモデル学習にもコードは使用されない。データ保持期間はAnthropicが**保持なし（zero retention）**、OpenAIが**最大30日**。
* **準拠規格**: **SOC 2 Type 2** 認証取得済み（レポートはSourcery Trust Center経由で請求可能）。GDPR準拠、データ処理契約（DPA）・データ保持ポリシーを公開。Enterprise向けにはセルフホスティングおよびBYO LLMキーも提供。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: GitHub / GitLabのPR上でサマリー・指摘・ワンクリック修正提案が直接完結し、低リスクPRは自動承認されるため、開発者が既存ワークフローから離れる必要がない。IDE拡張でもハイライトから1クリックでリファクタリングを適用できる。
* **学習コスト**: 基本導入は2分程度で完了し非常に容易。カスタムレビュールール・`AGENTS.md` 連携・セキュリティのトリアージ運用やJira自動起票ルールを最適化する際は、公式ドキュメントに沿った設定設計が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * リポジトリの `AGENTS.md` / `CLAUDE.md` に「PR作成後に `Sourcery review` チェックの完了を待ち、サマリー内の `<agent_instructions>` に従って修正する」旨を記載し、コーディングエージェントとSourceryによる自動品質ゲートを構築する。
  * Claude CodeやCursorにSourcery MCPサーバーを接続し、レビュー指摘やセキュリティ検出結果（Critical/High）の解消をエージェントに任せる。
  * 無視したい自動生成ファイルやベンダーディレクトリを除外パスに設定し、月間レビュー行数枠を重要コードに集中させる。
* **陥りやすい罠 (Antipatterns)**:
  * レビュー行数上限を把握せずにauto top-upを無制限有効化し、大規模リファクタリングやボットPRで予期せぬ超過課金を発生させること（上限額設定と除外パス設定を併用する）。
  * Python / JS / TS以外の言語でIDEの高度なルールベースリファクタリングを過度に期待すること。
  * 過去にコミットして削除済みのシークレットを放置すること（BetterLeaksは全Git履歴をスキャンするため、必ずキーの失効・ローテーションを行う）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: JetBrains Marketplace、Reddit、技術メディア等
* **総合評価**: 4.5/5.0 (JetBrains Marketplace)
* **ポジティブな評価**:
  * PythonやTypeScriptに対するリファクタリング提案・バグ検出の精度が高い。
  * オープンソースプロジェクトで無料でPRレビューとセキュリティチェックを使える点が好評。
  * 過度なコード自動補完でコーディングを邪魔しない点が、他のAIコーディング支援ツールと比べた安心感につながっている。
* **ネガティブな評価 / 改善要望**:
  * 個人・小規模チーム向けには旧Proプランに比べてTeamプラン以上の価格帯がやや高く感じられるという意見。
  * レビュー行数ベースの従量枠管理が必要な点や、AI特有の文脈誤解が稀に発生する点。
  * UIやレビューが英語中心で、日本語チームのオンボーディングコストが生じる点。
* **特徴的なユースケース**:
  * コーディングエージェント（Claude Code等）でPRを作成させ、Sourceryのレビュー・セキュリティスキャンをゲートとして通してから人間が最終承認する「AIレビュー×AI実装」の運用パターン。
  * Sentryと連携し、本番エラーの調査から修正案作成までのサイクルを短縮する事例。

## **16. 直近半年のアップデート情報**

* **2026-11-10**: `v1.46.1b54` プレリリースを公開（GitHub Releasesで2026年9月〜11月にかけて `v1.46.1b*` 系の継続的な改善を実施）。
* **2026-09-17**: 安定版 **`v1.46.0`** をリリース（GitHub Releases / PyPI / JetBrains Marketplaceで同日公開）。
* **2026-08-27**: 安定版 **`v1.45.0`** をリリース（GitHub Releases / PyPI / JetBrains Marketplace）。
* **2026-07-22**: 安定版 **`v1.44.0`** をリリース（GitHub Releases / PyPI / JetBrains Marketplace）。
* **2026年時点のプラットフォーム刷新（公式ドキュメント・料金ページ確認）**: リモートMCPサーバー（`https://mcp.sourcery.ai/mcp`）、公開REST API（`https://api.sourcery.ai/api`）、`AGENTS.md`/`CLAUDE.md` 双方向連携、Linear連携、Copy agent prompt、セキュリティスキャナー構成の明文化（BetterLeaks / OpenGrep / Checkov / Trivy）、および新料金体系（Open Source / Team / Scale / Max / Enterprise、行数ベース課金とauto top-up）を提供。
* **2026-01-19**: 安定版 **`v1.43.0`** をリリース。
* **2025-12-23**: 安定版 **`v1.42.0`** をリリース。包括的なセキュリティスキャン（SAST、SCA、シークレット検出、IaC構成チェック、ライセンス検出）およびJira連携によるIssue自動作成を拡充。
* **2025-10-30**: **`v1.41.1`** をリリース（10月に `v1.38.0`〜`v1.41.1` を連続リリース）。
* **2025-02-27**: 新しいAIモデル群への対応、カスタムプロンプト、IDEチャット履歴機能の追加、Sentry連携クローズドベータを開始。
* **2025-01-23**: IDEでの新チャット機能および1クリック変更適用を追加。
* **2025-01-08**: IDEチャット体験の改善、セルフホスト版GitLab・GitHubのサポート。
* **2024-12-10**: 新しいIDEレビュー体験を導入。
* **2024-11-18**: IDEレビューの改善とボット操作の向上。

(出典: [Sourcery GitHub Releases](https://github.com/sourcery-ai/sourcery/releases) / [Sourcery Documentation](https://docs.sourcery.ai/) / [Sourcery Blog](https://www.sourcery.ai/blog))
※旧URL `https://www.sourcery.ai/changelog` はトップページへリダイレクトされるため、最新の更新確認には上記永続リンクを参照。

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Sourcery | CodeRabbit | GitHub Copilot | SonarQube | Qodo |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | PR自動レビュー | ◎<br><small>高精度AI+ルール+自動承認</small> | ◎<br><small>文脈理解・図生成が強力</small> | ◯<br><small>Copilot Code Review対応</small> | ◯<br><small>主に静的解析</small> | ◎<br><small>テスト生成と連携したレビュー</small> |
| **セキュリティ** | 包括的セキュリティスキャン | ◎<br><small>BetterLeaks/OpenGrep/Checkov/Trivy</small> | ◯<br><small>40+静的解析と連携</small> | ◯<br><small>脆弱性フィルター等</small> | ◎<br><small>広範な静的解析・品質ゲート</small> | ◯<br><small>コード品質・問題検出</small> |
| **エージェント連携** | MCP / AGENTS.md 連携 | ◎<br><small>リモートMCP+REST API+指示ファイル</small> | ◯<br><small>CLI・外部連携対応</small> | ◎<br><small>GitHubエコシステム統合</small> | △<br><small>主にCI/IDE連携</small> | ◯<br><small>エージェントワークフロー対応</small> |
| **IDE体験** | IDE連携リファクタリング | ◎<br><small>1クリック適用（Python/JS/TS強）</small> | ◯<br><small>VS Code等の拡張機能あり</small> | ◎<br><small>補完・チャットで業界標準</small> | ◯<br><small>SonarQube for IDE</small> | ◎<br><small>IDEテスト生成・支援</small> |
| **エンタープライズ** | セルフホスト対応 | ◯<br><small>Enterpriseで対応</small> | ◯<br><small>Enterpriseで対応</small> | △<br><small>基本クラウド（GHES連携あり）</small> | ◎<br><small>オンプレミス完全対応</small> | ◯<br><small>Enterpriseで対応</small> |
| **非機能要件** | 日本語対応 | △<br><small>英語中心</small> | ◎<br><small>日本語レビューが自然</small> | ◎<br><small>日本語チャット対応</small> | ◯<br><small>UI日本語化対応</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Sourcery** | 高精度AIレビュー、包括的セキュリティスキャン、MCP連携を統合した品質ゲート。 | BetterLeaks/OpenGrep/Checkov/Trivy内蔵、リモートMCP・REST API・`AGENTS.md`連携、SOC 2 Type 2、OSS無料枠。 | 英語中心、レビュー行数上限による従量管理が必要。 | コーディングエージェントの出力を厳格に検証しつつ、PRレビューとセキュリティスキャンを一元化したい場合。 |
| **CodeRabbit** | AIコードレビュー専門ツール。 | 40以上の静的解析とAIによる高精度フィルタリング、自然な日本語レビュー、CLI/IDE連携。 | セキュリティスキャンの網羅性（IaC/ライセンス等）ではSourceryやSonarQubeに譲る面がある。 | 日本語でのPRレビュー体験やサマリー・図解の分かりやすさを最重視する場合。 |
| **GitHub Copilot** | 開発プロセス全般を支援するAIコーディング基盤。 | コード生成・補完・エージェント機能が業界標準でGitHubとの統合が最深。 | 専業のSAST/SCA/IaC管理基盤や独立した品質ゲートとしては機能が限定的。 | コード生成による開発速度向上を主目的とし、GitHub内で完結させたい場合。 |
| **SonarQube** | 伝統的かつ強力な静的コード解析・品質ゲートプラットフォーム。 | 圧倒的なルール数、多言語対応、厳格なオンプレミス運用と品質指標可視化。 | AIによる文脈理解レビューやコーディングエージェント連携は専業AIツールほど柔軟でない。 | 大規模・多言語のエンタープライズで厳格なコンプライアンスと長期品質メトリクス管理を求める場合。 |
| **Qodo** | コードレビュー・テスト生成・品質保証を統合したAIプラットフォーム。 | 自動テスト生成とPRレビューの組み合わせに強み。 | 日本語対応や価格体系は要確認。 | レビューと同時にユニットテストのカバレッジ向上を自動化したい場合。 |

## **18. 総評**

* **総合的な評価**:
  * Sourceryは、従来の「Python向けIDEリファクタリングツール」から進化し、**高精度なAIコードレビュー＋OSS基盤の包括的セキュリティスキャン＋MCP/REST APIによるコーディングエージェント連携**を備えた総合品質ゲートへと脱皮している。
  * SOC 2 Type 2準拠やコード非保持ポリシー、BYO LLM対応などエンタープライズ要件も整っており、2026年時点でも活発にバージョンアップ（安定版 `v1.46.0`・プレリリース `v1.46.1b*`）が継続している。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・Cursor等のコーディングエージェントを日常的に使い、生成コードのバグ・脆弱性混入を自動で防ぎたいチーム。
  * PRレビューとSAST/SCA/Secrets/IaC/ライセンス検査を1つのSaaSに集約したい開発組織。
  * パブリックリポジトリで無料の自動PRレビュー・セキュリティチェックを利用したいOSSメンテナー。
* **選択時のポイント**:
  * **日本語での自然なPRレビューや導入のしやすさ**を重視するならCodeRabbit、**厳格なオンプレミス運用と大規模な多言語品質ゲート**ならSonarQubeが有力となる。
  * 一方、**英語での運用に支障がなく、セキュリティスキャン・MCP連携・`AGENTS.md`連携・低リスクPR自動承認を一体で活用したい**場合、Sourceryは非常に強力な第一候補となる。
