---
title: Qodo 調査レポート
tool_name: Qodo
tool_reading: コド
category: AIコードレビュー
developer: Qodo (旧 CodiumAI)
official_site: https://www.qodo.ai/
date: '2026-03-05'
last_updated: '2026-12-23'
tags:
  - AI
  - エージェント
  - コードレビュー
  - テスト自動化
  - CI/CD
description: エージェンティック開発時代のコード品質・ガバナンスに特化し、複数リポジトリのコンテキスト理解とマルチエージェントPRレビューを提供するエンタープライズ対応プラットフォーム。
quick_summary:
  has_free_plan: false
  is_oss: false
  starting_price: $30/月
  target_users:
    - 開発者
    - エンジニアリングチーム
    - エンタープライズ組織
  latest_highlight: 2026年12月13日にQodo 3.5をリリースし、AnalyticsのVelocityページ、Gerritの完全統合、Web検索プレビューを追加
  update_frequency: 高
evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 8
      reason: Qodo 3.x世代のSoftware Map・クロスリポジトリ影響範囲（Blast Radius）分析とマルチエージェントPRレビューにより、高いコード品質担保能力を持つ。
    - point: 6
      reason: Git連携（Qodo Git）と外部コーディングエージェント向けローカル検証（Agentic Toolbox CLI/MCP）の両面から、プリPRからマージ後分析まで一貫したガバナンスを提供。
    - point: 3
      reason: SOC 2 Type II、ゼロデータリテンション、BYOK、オンプレミス／VPC／エアギャップ環境への対応など、エンタープライズ要件への適合度が高い。
    - point: 3
      reason: ユーザー数無制限の共有クレジットプール課金（Pro Teams）により、チーム拡大時のシート課金コストを抑えやすい。
  minus_points:
    - point: -2
      reason: レビューのノイズ調整やRules/Skillsの整備など、チーム全体で効果的に運用するための初期設定とチューニングが必要。
    - point: -2
      reason: 2026年4月にIDEのコード生成・補完機能を廃止したため、コード記述自体はCursorやClaude Code等との併用が前提となる。
    - point: -3
      reason: 恒久的な無料プランがなく、14日間のトライアル後は有料プランが必須となる。
  summary: AIコーディングの「生成」から「検証・レビュー・ガバナンス」へ戦略的に特化した堅牢な品質基盤であり、コード生成エージェントとの併用を前提とする開発組織で真価を発揮する。
links:
  documentation: https://docs.qodo.ai/qodo-documentation
relationships:
  related_tools:
    - CodeRabbit
    - GitHub Copilot
    - GitLab Duo
    - Kodus
    - Open Code Review
    - PR-Agent
    - Bito
---

# **Qodo 調査レポート**

## **1. 基本情報**

* **ツール名**: Qodo (旧 CodiumAI)
* **ツールの読み方**: コド
* **開発元**: Qodo
* **公式サイト**: [https://www.qodo.ai/](https://www.qodo.ai/)
* **関連リンク**:
  * ドキュメント: [https://docs.qodo.ai/qodo-documentation](https://docs.qodo.ai/qodo-documentation)
  * Trust Center: [https://trust.qodo.ai](https://trust.qodo.ai)
  * レビューサイト: [G2](https://www.g2.com/products/qodo/reviews) | [Capterra](https://www.capterra.com/p/10023718/Qodo/)
* **カテゴリ**: AIコードレビュー
* **概要**: Qodoは、AIコーディングエージェントが大量のコードを生成する「エージェンティック・ソフトウェアファクトリー」時代に向けて設計された、AIコード品質・ガバナンスプラットフォームである。2026年4月にIDE向けのインライン補完・チャットによるコード生成機能を廃止し、複数リポジトリのコンテキスト理解（Context Engine）、マルチエージェントによるPR自動レビュー（Qodo Git）、ローカル開発時のプリPR検証（Agentic Toolbox）へ戦略的に集中している。オープンソース版の姉妹プロジェクトとしてPR-Agentも展開している。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIコーディングエージェントによる高速なコード生成の陰で増大するレビュー負荷と品質低下、複数リポジトリにまたがる破壊的変更（Blast Radius）の見落とし、および組織のコーディング規約・コンプライアンス基準の形骸化。
* **想定利用者**: 品質とガバナンスを重視するソフトウェア開発者、エンジニアリングリーダー、QA・DevOpsエンジニア、大規模エンタープライズの開発組織。
* **利用シーン**:
  * **プリPRローカルレビュー (Agentic Toolbox)**: Claude Code、Codex、KiroなどのコーディングエージェントとCLI/MCP経由で連携し、コミット前・未コミット変更（`/review-uncommitted`、`/review-committed`）を独立したレビューエージェントで検証する。
  * **PR自動レビュー・ガバナンス (Qodo Git)**: GitHub、GitLab、Bitbucket、Azure DevOps、Gerrit上でPR作成時にマルチエージェントレビューを実行し、ロジックエラー・セキュリティリスク・規約違反の指摘、タスク受け入れ条件（Asana等）との照合、低リスクPRの自動承認ワークフローを行う。
  * **クロスリポジトリ影響範囲分析 (Software Map)**: サービス間・リポジトリ間の依存関係や内部コンポーネントを可視化し、変更が下流システムに与える影響範囲を特定する。
  * **レビュー品質・速度の可視化 (Analytics / Velocity)**: エンジニアリングリーダーが指摘件数・採択率・問題ホットスポット、およびPRの作成からマージまでの所要時間（Time to Merge）を定量的に把握する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Dev["開発者"]
    A["機能実装・修正を指示"]
    G["指摘確認・マージ判断"]
  end
  subgraph Agent["コーディングエージェント"]
    B["コード変更を作成"]
    D["指摘に基づき修正・PR作成"]
  end
  subgraph Qodo["Qodoプラットフォーム"]
    C["Agentic ToolboxでプリPR検証"]
    F["マルチエージェントPRレビュー・影響範囲分析"]
  end
  subgraph Git["Gitプラットフォーム"]
    E["PR作成イベントを通知 (Webhook)"]
  end
  A --> B
  B --> C
  C -->|"レビュー結果・規約確認"| D
  D --> E
  E --> F
  F -->|"指摘コメント・自動承認判定"| G
```

* **代表的な流れ**: 開発者は外部のコーディングエージェント（Claude Code等）で実装した変更に対し、まずAgentic Toolbox（CLI/MCP）経由でQodoによるプリPRレビューを実行して初期の不具合を潰す。その後PRを作成するとGitプラットフォームのWebhookを通じてQodo Gitが起動し、Context EngineとSoftware Mapを用いた深層レビューおよび自動承認ワークフローの結果を開発者へ返す。

## **3. 主要機能**

* **Qodo Git (旧 Qodo Merge)**: GitHub、GitLab、Bitbucket、Azure DevOps、Gerrit（オンプレミス含む）上で動作するマルチエージェントPRレビュー機能。単一パスではなく複数の専門サブエージェントが並列でロジックエラー、セキュリティ脆弱性、規約違反、重複コードを分析し、指摘コメントや修正提案を行う。
* **Agentic Toolbox (CLI / MCP)**: 旧Qodo Genおよび旧Qodo Command（`@qodo/command`）を統合・刷新したローカル品質検証基盤。Claude Code、Codex、Kiroなどの外部コーディングエージェントからCLIやMCPサーバー経由で呼び出し、コードベース知識の参照、規約遵守チェック、プリPRレビューを実行する。
* **Context Engine (旧 Qodo Aware)**: 複数リポジトリにまたがるコードベース、設定ファイル、ドキュメント、CI定義、PR履歴をインデックス化する知識基盤。大規模モノレポやマイクロサービス群の依存関係を把握し、ノイズの少ない文脈依存レビューを実現する。
* **Software Map / Internal Component Map**: Qodo 3.0で導入され、3.4で再設計されたシステム構造の可視化機能。リポジトリ間・サービス間の接続関係と変更のBlast Radius（影響範囲）をミニマップ付きで探索でき、リサーチプレビューのInternal Component Mapではリポジトリ内部のエントリーポイントやモジュール構成も可視化する。
* **Rules & Skills 管理システム**: 組織固有のコーディング標準・コンプライアンス基準（Rules）と、エージェントが再利用する手順・ノウハウ（Skills）をポータル上の独立したページで管理する。チームが繰り返し無視するルールを自動で無効化する「Automated Rule Deactivation」によりレビュー疲れを防ぐ。
* **Analytics・Findings・Velocityダッシュボード**: コードベース全体のリスクを可視化する「Findings Page」、指摘の採択率・ホットスポットを分析する「Analytics Dashboard（GA）」、そしてQodoのレビュー状況別にPRのマージ所要時間（Time to Merge）を追跡する「Velocity Page」（Qodo 3.5追加）を備える。
* **自動承認ワークフロー (Research Preview)**: Qodo 3.3で導入された自動化機能。規約適合や指摘ゼロなどの事前条件を満たす低リスクPRを自動で承認・ラベル付与し、パス・リポジトリ単位の承認ガードで安全性を担保する。
* **タスク要件照合 (Asana連携等)**: PR説明文にリンクされたAsanaタスク等の受け入れ条件とコード変更を突き合わせ、要件の抜け漏れを自動検出する。
* **Web Search Context (Research Preview)**: Qodo 3.5で拡張された依存関係認識機能。サードパーティ製ライブラリの最新ドキュメントやリリースノートをWeb検索で参照し、レビュー精度を高める。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クラウドSaaS（マルチテナント／シングルテナント）、プライベートVPC、オンプレミス、およびエアギャップ環境に対応するハイブリッド・プラットフォーム。中核となる「Context Engine」は、取り込み（Ingestion）・構造化知識（Rigid Knowledge）・エージェント推論（Agentic Research）の3層構造を採用している。
* **主要コンポーネントとデータフロー**:
  1. **Ingestion Layer**: 接続されたGitリポジトリのコード、設定、ドキュメント、CI定義をクロールし、AST（抽象構文木）チャンキングによってモジュール・クラス・関数単位の論理境界を保持したまま解析する。
  2. **Rigid Knowledge Layer**: 解析結果を用途別に保存する。リポジトリ間の依存関係やコールグラフは**グラフデータベース**に、意味的類似検索用の埋め込みは**ベクトルデータベース**に、過去の設計判断やレビュー傾向は**PR・コミット履歴**に格納する。
  3. **Agentic Research Layer**: Qodo Git（Webhook駆動）やAgentic Toolbox（CLI/MCP駆動）からの要求に応じ、複数の推論エージェントが並列動作して知識層・Rules/Skills・外部タスク要件・（有効時は）Web検索情報をクロス参照し、最終的な指摘や承認判定を生成する。
* **特筆すべき要素技術**:
  * **ASTチャンキング＋マルチモーダル知識基盤**: 単純なテキスト分割ではなく構文構造と依存グラフを組み合わせ、破壊的変更や影響範囲（Blast Radius）の検出精度を高めている。
  * **MCP (Model Context Protocol) 統合**: 外部のAIコーディングエージェントから標準プロトコル経由でContext Engineとレビュー機能を利用できる。
  * **BYOK・モデルゲートウェイ対応**: OpenAI、Anthropic、Azure OpenAIなどのAPIキー持ち込み（BYOK）や、顧客環境のモデルゲートウェイ経由でのセルフホストモデル（Nemotron等）利用に対応する。

```mermaid
flowchart TB
  subgraph Clients["クライアント・連携層"]
    Dev["開発者 / 外部エージェント<br>(Claude Code / Codex / Kiro)"]
    GitSys["Gitプラットフォーム<br>(GitHub / GitLab / Bitbucket / Azure DevOps / Gerrit)"]
    PM["タスク管理<br>(Jira / Linear / Asana)"]
  end

  subgraph Entry["Qodo 実行エントリーポイント"]
    Toolbox["Agentic Toolbox<br>(CLI / MCPサーバー)"]
    QodoGit["Qodo Git<br>(Webhook PRレビュー)"]
  end

  subgraph Engine["Context Engine (3層構造)"]
    Ingest["Ingestion Layer<br>(ASTチャンキング・設定/CI解析)"]
    subgraph Knowledge["Rigid Knowledge Layer"]
      GraphDB["グラフDB<br>(依存関係・Software Map)"]
      VectorDB["ベクトルDB<br>(セマンティック検索)"]
      History["PR・コミット履歴"]
    end
    Agents["Agentic Research Layer<br>(並列マルチエージェント推論)"]
  end

  subgraph Governance["ガバナンス・可視化"]
    Rules["Rules / Skills 管理"]
    Analytics["Analytics / Findings / Velocity"]
  end

  Dev -->|"プリPR検証"| Toolbox
  GitSys -->|"Webhook通知"| QodoGit
  PM -->|"要件・受け入れ条件"| QodoGit
  GitSys -->|"リポジトリ同期"| Ingest
  Ingest --> GraphDB
  Ingest --> VectorDB
  Ingest --> History
  Toolbox --> Agents
  QodoGit --> Agents
  GraphDB --> Agents
  VectorDB --> Agents
  History --> Agents
  Rules --> Agents
  Agents -->|"指摘・自動承認判定"| GitSys
  Agents -->|"ローカル指摘"| Toolbox
  Agents --> Analytics
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Gitプラットフォームのアカウント（GitHub, GitLab, Bitbucket, Azure DevOps, またはセルフホストGerrit）
  * ローカル検証を利用する場合、対応するCLI環境およびAIコーディングエージェント（Claude Code, Codex, Kiro 等）
  * Qodoワークスペースのアカウント（14日間トライアル時はクレジットカード不要）
* **インストール/導入**:
  * **Git連携 (Qodo Git)**: GitHub MarketplaceやGitLab等の連携アプリからインストールし、対象リポジトリへのアクセス権を付与する（Gerritの場合はWebhookで接続）。
  * **ローカル検証 (Agentic Toolbox)**: 旧`@qodo/command`およびレガシーGitHub Actionは提供終了しているため、最新のCLIエコシステム（`@qodo/cli`）およびMCPサーバー連携を使用する。
* **初期設定**:
  * Qodoポータルでワークスペースを作成し、対象リポジトリをインポートしてContext Engineのインデックス化を開始する。
  * ポータルの設定画面（Display, Workflow, Context, Remediation, Prompts）でレビュー出力形式やルールを調整し、`Rules`・`Skills`ページで組織標準を登録する。
  * コーディングエージェントを利用する場合は、エージェント指示ファイル（`AGENTS.md` / `CLAUDE.md`）に規約を連携する。
* **クイックスタート**:
  * 対象リポジトリにテスト用のPRを作成すると、Qodo Gitが自動でマルチエージェントレビューを実行し、PR上に指摘コメントとリスク要約を投稿する。
  * ローカル環境ではAgentic Toolbox経由で `/review-uncommitted` や `/review-committed` を実行し、PR作成前に変更内容のレビュー結果を確認する。

## **6. 特徴・強み (Pros)**

* **コード品質・ガバナンスへの徹底特化**: 2026年にコード生成機能を廃止したことで、汎用コーディングアシスタントと競合するのではなく「どのエージェントが書いたコードでも独立して検証する品質レイヤー」として明確なポジションを確立している。
* **複数リポジトリの深い構造理解**: Context EngineとSoftware Mapにより、単一PRの差分だけでなくサービス間・リポジトリ間の依存関係やBlast Radiusを把握したレビューが可能。
* **ユーザー数無制限の課金モデル**: Pro Teamsプランではシート課金ではなくワークスペース共通のクレジットプール制を採用しており、組織全体のメンバーが追加ライセンス費なしで参加できる。
* **エンタープライズ級のデプロイ柔軟性とセキュリティ**: SOC 2 Type II認証、ゼロデータリテンション、BYOKに加え、シングルテナントSaaS・プライベートVPC・オンプレミス・エアギャップ環境やGerrit統合まで幅広く対応する。

## **7. 弱み・注意点 (Cons)**

* **コード生成機能の廃止**: 2026年4月にIDEのインライン補完・チャットによるコード生成が廃止されたため、コード作成自体はGitHub Copilot、Cursor、Claude Codeなどの別ツールと併用する必要がある。
* **恒久的な無料プランがない**: 14日間の無料トライアル終了後は有料契約が必要となる（姉妹OSSプロジェクトであるPR-Agentはセルフホストで無料利用可能）。
* **初期設定・ノイズ調整の運用コスト**: 多機能かつRules/Skills/Workflowが高度に構成できる反面、チームに合った運用基準を整えないと指摘の冗長化やレビュー疲れを招く場合がある（Automated Rule Deactivationで緩和されつつある）。
* **日本語対応の状況**: 公式サイト・ドキュメント・ポータルUIは英語が中心である。PRレビューの出力言語はプロンプトや設定で日本語を指定可能だが、公式サポートや最新リリース情報は英語ベースとなる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free Trial** | 無料 (14日間) | クレジットカード不要でフル機能を利用可能。全リポジトリ合計で最大100コードレビュー/日。恒久的な無料プランはなし。 |
| **Pro Teams** | $30/月〜 | セルフサーブのチーム向け。**ユーザー数無制限**で共有クレジットプールを消費。Agentic PRレビュー、Git/IDE/Agentic Toolbox連携、無制限のRules、Analyticsダッシュボードを利用可能。 |
| **Enterprise** | 要問い合わせ | カスタム年間契約。SSO/SAML、監査ログ、BYOK、柔軟なデプロイ（シングルテナントSaaS / プライベートVPC / オンプレミス / エアギャップ）、Gerrit完全統合、専任CSM。 |

* **課金体系**: ユーザー単位のシート課金ではなく、**ワークスペース単位の共有クレジットプール制（従量課金）**。変更のリスクプロファイルに応じて消費クレジットが動的に変動し、低リスクな小さな変更は少ないクレジットで処理される。月間クレジット枠を超過した場合は同一単価でのオーバーチャージ課金となり、上限額（Spending Cap）を設定できる。
* **無料トライアル**: 新規ワークスペース向けに14日間の無料トライアルが提供されている（クレジットカード登録不要）。恒久的な無料プランは提供されていない。

## **9. 導入実績・事例**

* **導入企業**: Monday.com, Intel, Percepto, Sansan, Walmart, Intuit など。
* **導入事例**:
  * **Monday.com**: 開発フローに旧Qodo Merge（現Qodo Git）を組み込み、1 PRあたりのレビュー時間を約1時間削減。月間800以上の潜在的なイシューを事前に防止し、レビュー品質と開発スピードを両立させている。
  * **グローバルFortune 100 小売企業**: 開発者1人当たり月間約50時間の工数削減を実現した事例が報告されている。
* **対象業界**: 大規模開発組織を持つエンタープライズ企業（製造、小売、テック、金融等）、およびコンプライアンスや厳格なレビュー基準が求められる開発チーム。

## **10. サポート体制**

* **ドキュメント**: [公式ドキュメント](https://docs.qodo.ai/qodo-documentation)にて、Qodo Git、Agentic Toolbox、Context Engine、Rules/Skills、Gerrit連携、デプロイ構成などのガイドと最新Changelogが体系的に整理されている。
* **コミュニティ**: Discordサーバーで開発者コミュニティが活動しているほか、アンバサダープログラム「Super Qodoers」やOSS版PR-Agent（MOSAICO Agent Community参加）を通じた情報交換が行われている。
* **公式サポート**: Enterpriseプランでは専任のCustomer Success Manager（CSM）とカスタムサポートが提供される。一般的な問い合わせは公式サイトおよびポータル経由（英語）で受け付けている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**: Webhook駆動のGitイベント連携、CLI（`@qodo/cli`）、およびMCP（Model Context Protocol）サーバーによる外部コーディングエージェント連携を提供。
* **外部サービス連携**:
  * **Gitプラットフォーム**: GitHub, GitLab, Bitbucket, Azure DevOps, Gerrit（マルチテナント／シングルテナント／オンプレミス）
  * **タスク・プロジェクト管理**: Jira, Linear, Asana（受け入れ条件との要件照合）
  * **コーディングエージェント / IDE連携**: Claude Code, Codex, Kiro, VS Code, JetBrains（Agentic Toolbox経由の検証連携）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python** | ◎ | 旧CodiumAI時代から最も実績がある主要言語。AST解析・コンテキスト理解・レビュー精度が非常に高い。 | 特になし。 |
| **JavaScript / TypeScript** | ◎ | ReactやNode.js等のモダン構成およびモノレポの依存関係把握に強い。 | フロントエンドの視覚的レイアウト崩れ等、実行結果の検証は別ツール併用が必要。 |
| **Java / C# / Go** | ◯ | 静的型付け言語の構造解析とマイクロサービス間の契約・依存グラフ追跡（Software Map）に優れる。 | 大規模リポジトリでは初回インデックス構築に時間を要する場合がある。 |
| **C / C++** | ◯ | レガシーコードや組み込み系のコードレビュー、意図要約、基本的なリスク検出に対応。 | 複雑なマクロやポインタ演算では文脈の完全把握が難しい場合がある。 |

## **12. セキュリティとコンプライアンス**

* **認証**: OAuth認証（GitHub / GitLab / Google 等）。EnterpriseプランではSAML/SSOおよび監査ログに対応。
* **データ管理**: 有料プランでは**ゼロデータリテンションポリシー**を適用し、ホスト型モデル利用時にもコードは分析後に破棄され、保存・ログ記録・AIモデルの学習には使用されない。通信はSSLで暗号化される。EnterpriseではBYOK（OpenAI, Anthropic, Azure OpenAI, セルフホストモデル）およびシングルテナントSaaS、プライベートVPC、オンプレミス、エアギャップ環境での運用を選択できる。
* **準拠規格**: **SOC 2 Type II**認証取得済み。セキュリティ態勢およびコンプライアンス情報は専用の [Trust Center](https://trust.qodo.ai) で公開されている。また、OWASP準拠の脆弱性チェックがレビューエージェントに組み込まれている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: PRレビュー結果はGitHub等の標準UIにコメントとして返却されるため、開発者は普段のレビュー画面で完結できる。Qodo 3.4/3.5ではSoftware Mapの再設計（ミニマップ付き）、Rules/Skillsの独立ページ化、設定画面の再編成（Display, Workflow, Context, Remediation, Prompts）とライブプレビュー導入により、管理者向けポータルの操作性が大きく向上した。
* **学習コスト**: リポジトリ接続後の基本的なPRレビューは短時間で開始できる。一方、Rules/Skillsの設計、自動承認ワークフローの条件設定、Agentic Toolbox（CLI/MCP）のチーム展開には一定の設計と試行錯誤が必要となる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **二段構えの品質ゲート**: コーディングエージェント（Claude Code等）での実装直後にAgentic Toolbox（`/review-uncommitted` 等）でプリPR検証を行い、PR作成後はQodo Gitでクロスリポジトリ影響範囲と規約違反を検証する。
  * **RulesとSkillsの分離運用**: 遵守必須のガバナンス基準は「Rules」に、エージェントが再利用する実装・レビュー手順は「Skills」に分けて管理し、不要になったルールは自動無効化（Automated Rule Deactivation）と併用してノイズを低く保つ。
  * **Velocity / Analyticsでの継続改善**: Qodo 3.5のVelocityページとAnalyticsの採択率を定期確認し、誤検知が多いルールやレビューのボトルネックとなっているリポジトリを改善する。
* **陥りやすい罠 (Antipatterns)**:
  * **AIレビュー結果の無批判な承認・無視**: 重要なビジネスロジックや設計妥当性は人間が確認し、定型的な規約・安全性チェックをAIに委譲する役割分担を行う。
  * **レガシー構成の放置**: 旧`@qodo/command`や旧IDEコード生成機能を前提としたワークフローを使い続けると動作停止や機能制限に直面するため、Agentic ToolboxとQodo Gitへ移行する。
  * **過剰なルール登録**: あらゆるスタイル指摘をRulesに詰め込むとレビューコメントが肥大化し、チームが指摘を読み飛ばす原因となる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2, Capterra, VS Code Marketplace, GitHub / Hacker News 等の開発者コミュニティ
* **総合評価**: **4.5 / 5.0 (G2 / 100件以上のレビュー)**。Capterraには製品情報・料金の掲載があるものの、G2と比較するとレビュー蓄積は少なめ。
* **ポジティブな評価**:
  * 「複数リポジトリのコンテキストを理解したPRレビューの精度が高く、単なる差分チェックよりも本質的なバグを見つけやすい」（G2レビュー要約）
  * 「PR要約や指摘事項が整理されており、レビュアーのコンテキスト把握時間が大幅に減った」
  * 「ユーザー数無制限のクレジットプール課金や、BYOK・オンプレミス対応などエンタープライズで導入しやすい設計になっている」
* **ネガティブな評価 / 改善要望**:
  * 「PRレビューのコメントが長くなったり、プロジェクト固有の文脈に合わないノイズが出ることがあるため、ルール調整が必須」
  * 「2026年のコード生成機能廃止により、IDEでのコード補完目当てのユーザーには代替ツールの併用が必要になった」
  * 「恒久的な無料プランがないため、個人開発者や小規模チームには導入ハードルがある」
* **特徴的なユースケース**:
  * 複数のAIコーディングエージェントを本番開発に投入した組織が、「エージェントが生成した大量PRの品質ゲートおよび自動承認基盤」としてQodo 3.xのSoftware MapとVelocity分析を活用する事例。

## **16. 直近半年のアップデート情報**

* **2026-12-13**: **Qodo 3.5** をリリース。AnalyticsダッシュボードにPRの作成からマージまでの所要時間をレビュー状況・指摘件数別に追跡できる「Velocity Page」を追加。Gerrit統合をマルチテナント／シングルテナント／オンプレミス環境へ完全対応させ、ポータル設定画面を再編成（Display / Workflow / Context / Remediation / Prompts）するとともにWeb Search（Research Preview）を強化。
* **2026-11-29**: **Qodo 3.4** をリリース。リポジトリ間接続の探索性を高めたSoftware Map再設計（ミニマップ・接続種別グループ化）、リポジトリ内部構造を可視化するInternal Component Map（Research Preview）、RulesとSkillsの独立管理ページ、Asana連携、装飾画像を非表示にできるDisplay設定を追加。
* **2026-11-17**: **Qodo 3.3** をリリース。条件を満たした低リスクPRを自動承認・ラベル付与する「Automated Pull Request Workflows（Research Preview）」および承認ガード、Agent Session Reviews（Research Preview）を導入。
* **2026-10**: **Qodo 3.0**（および3.1系）を発表。「エージェンティック・ソフトウェアファクトリー」向けのコード品質・ガバナンス基盤へ進化し、Cross-Repo Review、Software Map & Blast Radius、Agentic Toolbox、Gerrit初期対応、オンプレミス／エアギャップ展開、Automated Rule Deactivation、Analytics Dashboard GAを提供開始。
* **2026-06-17**: アンバサダープログラム「Super Qodoers」を発表。
* **2026-06-02**: PR-AgentがMOSAICO Agent CommunityにA2A経由で参加。
* **2026-05-13**: エンジニアリングリーダーがコードベース全体のリスクを可視化できる「Findings Page」を導入。
* **2026-04**: 戦略的方針転換を発表し、IDEプラグインのインライン補完・チャットによるコード生成機能の廃止を告知。コードレビュー・検証・ガバナンスへ全面集中。
* **2026-02-18**: **Qodo 2.0** の展開に合わせ、マルチエージェントPRレビューを一般提供（GA）。あわせてGPT-5.2-CodexやClaude 4.5等への対応強化、製品体系の刷新（Qodo Merge→Qodo Git、Qodo Aware→Context Engine等）を実施。
* **2025-09-17**: 「Qodo 2.1」および「Rules System (beta)」をリリース。過去のPRからチームのルールを自動学習・強制する機能を追加。
* **2025-08-15**: 社名および製品名を「CodiumAI」から「Qodo」へリブランディング。
* **2025-06-10**: Context Engineの機能強化により、大規模モノレポや複数リポジトリ間の依存関係解決精度が向上。

(出典: [Qodo 公式ドキュメント / Changelog](https://docs.qodo.ai/qodo-documentation) ・ [Qodo 公式ブログ](https://www.qodo.ai/blog/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (Qodo) | CodeRabbit | Kodus | GitHub Copilot | Cursor |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **コード生成** | 補完・チャット生成 | ×<br><small>2026年4月に廃止</small> | ×<br><small>レビュー特化</small> | ×<br><small>レビュー特化</small> | ◎<br><small>Copilot Fusion等</small> | ◎<br><small>強力なAIネイティブ編集</small> |
| **レビュー** | PR自動レビュー | ◎<br><small>Qodo Git / マルチエージェント</small> | ◎<br><small>静的解析連携・マージブロック</small> | ◎<br><small>Heavy Review (9体並列)</small> | ◯<br><small>標準PRレビュー</small> | △<br><small>エディタ内レビュー中心</small> |
| **コンテキスト** | 複数リポジトリ・影響分析 | ◎<br><small>Context Engine / Software Map</small> | ◯<br><small>リポジトリ設定継承</small> | ◯<br><small>Kody Rules・実行検証</small> | △<br><small>Enterprise機能依存</small> | ◯<br><small>プロジェクト内RAG</small> |
| **ガバナンス** | 規約強制・リスク/速度分析 | ◎<br><small>Rules/Skills・Findings・Velocity</small> | ◯<br><small>セキュリティゲート等</small> | ◯<br><small>Kody Rules</small> | △<br><small>Enterprise管理機能</small> | △<br><small>限定的</small> |
| **エージェント連携** | プリPR検証 (CLI/MCP) | ◎<br><small>Agentic Toolbox</small> | ◎<br><small>CLIクラウドアシスタント</small> | ◯<br><small>MCP連携対応</small> | ◎<br><small>Copilot CLI / App</small> | ◎<br><small>統合エージェント環境</small> |
| **導入形態** | セルフホスト / エアギャップ | ◎<br><small>VPC / オンプレ / エアギャップ</small> | ◯<br><small>エンタープライズ対応</small> | ◎<br><small>OSS (AGPLv3) セルフホスト</small> | △<br><small>クラウド中心</small> | △<br><small>Self-hosted machines対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Qodo** | エージェンティック開発時代のコード品質・ガバナンス基盤。 | Software MapとContext Engineによる複数リポジトリ影響分析、Rules/Skills管理、Velocity分析、ユーザー数無制限クレジット制、オンプレ/エアギャップ対応。 | コード生成機能は廃止されており併用が必須。恒久無料プランなし。 | 大規模組織で複数リポジトリの品質・ガバナンス・PR自動承認を一元化したい場合。 |
| **CodeRabbit** | PR自動レビューと静的解析連携に特化したAIレビューア。 | 既存の静的解析・セキュリティツールとAIを組み合わせた高精度な指摘とマージブロック機能、$24/月〜の明快な料金体系。 | 複数リポジトリ横断のSoftware Mapや組織レベルのVelocity分析はQodoに分がある。 | 既存のLint/SASTと組み合わせて素早くPRレビュー自動化を導入したい場合。 |
| **Kodus** | モデル非依存・セルフホスト対応のOSS AIコードレビューエージェント。 | AGPLv3のオープンソース、任意のLLM選択（Zero Markup）、9体並列のHeavy Reviewと実環境検証（Kody Runtime）。 | エンタープライズ実績やG2等のレビュー蓄積はQodoに及ばない。 | OSS・セルフホストとLLMコストの透明性を最優先したい場合。 |
| **GitHub Copilot** | GitHubエコシステム統合型のAI開発プラットフォーム。 | インライン補完・チャット・Copilot Fusion・CLI・Appまで開発体験を一貫提供。無料プランあり。 | 複数リポジトリ横断の深いガバナンスや独立レビュー層としての専門性はQodoが優位。 | コード記述からPR作成までをGitHub内でシームレスに効率化したい場合。 |
| **Cursor** | VS CodeベースのAIネイティブエディタ。 | 複数ファイルの一括編集、高速なエージェント操作、Origin App Marketplace等の拡張性。 | チーム横断のPRガバナンスやVelocity/リスク可視化機能は主軸ではない。 | 個々の開発者のコーディング生産性をエディタレベルで最大化したい場合。 |

## **18. 総評**

* **総合的な評価**:
  Qodoは2026年を通じて「AIでコードを書くツール」から「AIエージェントが書いたコードを検証・統治するプラットフォーム」へと明確に生まれ変わった。Qodo 3.0〜3.5にかけて導入されたSoftware Map、Agentic Toolbox、Rules/Skills分離管理、Velocityダッシュボード、そしてGerrit完全統合やエアギャップ対応は、AI生成コードの急増に直面するエンタープライズ開発組織の課題に真正面から応える内容である。
* **推奨されるチームやプロジェクト**:
  * Claude Code、Codex、Cursor、GitHub Copilotなど複数のAIコーディングツールを併用しており、中立的・独立した品質ゲートを必要とする組織。
  * マイクロサービスやモノレポなど複数リポジトリ間の依存関係・破壊的変更（Blast Radius）を正確に把握したいチーム。
  * オンプレミス、プライベートVPC、エアギャップ、BYOK、Gerrit連携など厳格なセキュリティ・インフラ要件を持つエンタープライズ企業。
* **選択時のポイント**:
  * コード記述そのものの効率化が主目的ならGitHub CopilotやCursor、OSSセルフホストやLLM自由度を最優先するならKodusや姉妹プロジェクトのPR-Agentが有力な選択肢となる。一方、「出荷するコードの品質・規約遵守・マージ速度のガバナンス」を組織スケールで担保したい場合は、14日間トライアルでQodo GitとAgentic Toolboxを実リポジトリに適用して効果を測定することを推奨する。
