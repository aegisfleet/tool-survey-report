---
title: Kodus 調査レポート
tool_name: Kodus
tool_reading: コダス
category: AIコードレビュー
developer: Kodus
official_site: https://kodus.io/
date: '2026-03-05'
last_updated: '2026-12-21'
tags:
  - AI
  - オープンソース
  - コードレビュー
  - CI/CD
  - コーディング支援
  - 自動化
  - 開発者ツール
description: LLMを自由に選択でき、チームの規約を学習して自動でコードレビュー・実行検証を行うオープンソースのAIコードレビューエージェント。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: $10/月
  target_users:
    - 開発者
    - エンジニアリングチーム
  latest_highlight: 2026年12月にPRの変更を実環境で検証する「Kody Runtime (Proof)」を導入し、v2.2.27でマルチ環境・PRスコープ対応やHeavy Reviewの専門家エージェント可視化を強化
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 4
      reason: オープンソース（AGPLv3）であり、Docker ComposeやKubernetes（Helm）でのセルフホストが可能。
    - point: 4
      reason: 任意のLLM（Claude, GPT, Gemini, Amazon Bedrock, Ollama, vLLM等）を選択できる「Model Agnostic」設計で、APIトークンへのマージン（Zero Markup）がない。
    - point: 4
      reason: 自然言語でチームのレビュー基準（Kody Rules）を定義でき、Heavy Review（9体の専門家エージェント並列実行）やKody Runtime（実環境検証）まで統合。
    - point: 2
      reason: 2026年12月時点でv2.2.27まで継続的に高頻度リリースが行われ、MCP連携・Forgejo対応・セキュリティ強化が進んでいる。
  minus_points:
    - point: -2
      reason: 比較的新しいツールであり、G2などの主要レビュープラットフォームでの評価蓄積がまだ少ない。
  summary: モデル選択の自由度・コスト透明性・セルフホスト要件に加え、専門家エージェントによる深層レビューと実行検証を両立したい開発チームに適したオープンソースのAIコードレビュープラットフォーム。
links:
  github: https://github.com/kodustech/kodus-ai
  deepwiki: https://deepwiki.com/kodustech/kodus-ai
  documentation: https://docs.kodus.io/
relationships:
  related_tools:
    - CodeRabbit
    - PR-Agent
    - Qodo
    - GitHub Copilot
    - Bito
---

# **Kodus 調査レポート**

## **1. 基本情報**

* **ツール名**: Kodus
* **ツールの読み方**: コダス
* **開発元**: Kodus
* **公式サイト**: [https://kodus.io/](https://kodus.io/)
* **関連リンク**:
  * GitHub: [https://github.com/kodustech/kodus-ai](https://github.com/kodustech/kodus-ai)
  * DeepWiki: [https://deepwiki.com/kodustech/kodus-ai](https://deepwiki.com/kodustech/kodus-ai)
  * ドキュメント: [https://docs.kodus.io/](https://docs.kodus.io/)
* **カテゴリ**: AIコードレビュー
* **概要**: Kodusは、チームのワークフローとコード規約を学習し、品質・セキュリティ・パフォーマンスに関する高精度なレビューを提供するオープンソース（AGPLv3）のAIコードレビュープラットフォームです。「CodeRabbitのオープンソースの代替」として位置付けられており、LLM（大規模言語モデル）を自由に選択できるBYOK（Bring Your Own Key）設計とAPIトークンへの上乗せなし（Zero Markup）が大きな特徴です。2026年後半には複数の専門家エージェントを並列実行するHeavy Reviewや、PRの変更内容をサンドボックス環境で実動作検証する「Kody Runtime (Proof)」も導入されました。

## **2. 目的と主な利用シーン**

* **解決する課題**: コードレビューにかかる時間の削減、属人化しやすいレビュー基準の標準化、未実装の提案による技術的負債の可視化、および静的レビューだけでは検知しにくいリグレッションの事前発見。
* **想定利用者**: ソフトウェアエンジニア、テックリード、エンジニアリングマネージャー、DevOps / プラットフォームエンジニアリングチーム。
* **利用シーン**:
  * プルリクエスト（PR / MR）作成時の自動コードレビューによる、バグ・セキュリティ脆弱性・パフォーマンス劣化の早期発見。
  * チーム固有のアーキテクチャやコーディング規約（Kody Rules）や既存IDEルール（Cursor、Copilot、Claude、Windsurf、`.agents/rules/`）を適用した一貫性のあるレビューの実施。
  * `@kody review --heavy` やKodus CLIによる深層レビュー（9体の専門家エージェント並列実行）と、Kody Runtime (Proof) を用いたPR変更の実環境・E2E検証。
  * MCP（Model Context Protocol）サーバー連携により、Jira・Linear・Notion・Sentry・Kodus OSVなどのビジネス要件や外部コンテキストを紐づけたレビュー実行。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Developer["開発者"]
    A["PRを作成・CLIでレビュー実行"]
    F["指摘・検証結果を確認し修正・マージ"]
  end
  subgraph GitPlatform["Gitプラットフォーム"]
    B["Webhookイベント送信"]
    E["インラインコメント・判定表示"]
  end
  subgraph KodusPlatform["Kodus (Kody)"]
    C["ルール適用・専門家エージェント並列実行"]
    D["Kody Runtime検証・指摘統合"]
  end
  subgraph External["LLM・MCP外部連携"]
    G["推論・仕様コンテキスト取得"]
  end
  A --> B
  B --> C
  C --> G
  G --> D
  D --> E
  E --> F
```

* **代表的な流れ**: 開発者がPRを作成（またはCLIで差分を送信）すると、GitプラットフォームのWebhook経由でKodusが起動し、チーム規約の適用・LLM推論・MCPからの仕様コンテキスト取得・必要に応じたKody Runtime検証を経て、PR上にインラインコメントと判定結果（Balanced / Heavyタグ付き）が投稿されます。

## **3. 主要機能**

* **AIによる自動コードレビュー（Balanced / Heavy Mode）**: バグ、パフォーマンス懸念、セキュリティ脆弱性、スタイル違反を自動スキャンします。2026年11月に再構築された **Heavy Mode**（`--heavy`）では、通常のレビューに加えて9体の専門家エージェント（Specialist Agents）が並列実行され、PRタイムライン上で各エージェントの実行時間・ツール呼び出し数・指摘件数を確認できます。
* **Kody Runtime (Proof)**: 2026年12月（v2.2.21以降）に導入された実行検証機能です。Gitプラットフォーム非依存（PAT連携時もハブ経由でソース取得）かつサブモジュール対応のサンドボックス環境でPRの変更とベースラインを比較し、リグレッションや認証ウォールによる未検証箇所（Inconclusive）を明確に判定します。v2.2.27では1リポジトリに対する複数環境・PRスコープ設定にも対応しました。
* **モデル非依存（Model Agnostic）**: Anthropic Claude、OpenAI GPT系、Google Gemini、DeepSeek、Meta Llama、xAI Grok、Zhipu AI (GLM)、Amazon Bedrockに加え、Ollama / vLLM / LiteLLM等のローカル・OpenAI互換エンドポイントを自由に選択できます。
* **Kody Rules（カスタムルール）と自動検出**: 自然言語でレビューガイドラインを定義できるほか、リポジトリ内の `.agents/rules/` やCursor・GitHub Copilot・Claude・Windsurf等の既存ルールファイルを自動検出・同期してレビュー基準を統一できます。
* **コンテキスト学習とMCPマネージャー**: プロジェクト全体のAST構造・依存関係を解析するContext Engineに加え、管理画面のPluginsページからMCPサーバー（Linear、Notion、Sentry、Exa Search、Atlassian Rovo、Kodus OSV、Git Issues、Fireflies、カスタムHTTP/SSEサーバー等）を統合し、要件に沿ったレビューを実行できます。
* **技術的負債の追跡（Technical Debt Tracking）**: 採用されなかったAIレビューの提案を自動でIssue化し、技術的負債として蓄積・可視化できます。
* **エンジニアリングメトリクス（Cockpit）**: デプロイ頻度、サイクルタイム、バグ率、PRサイズ、トークン使用量などを監視できるダッシュボードを提供。2026年11月のCLI v0.4.22以降は、ターミナルから `kodus usage tokens` 等でJSON出力・分析も可能です。
* **集中管理（Centralized Config）**: チーム全体の設定（Config-as-Code）を中央のGitリポジトリから一元管理・同期できます。
* **Kodus CLI（`@kodus/cli`）**: PR作成前にローカルの作業ツリー、ステージ差分、ブランチ、コミットに対してターミナルからKody Rules準拠のレビューやエージェントスキルを実行できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: マルチサービス型のTypeScript / Node.jsアーキテクチャを採用し、Kodus Cloud（SaaS）およびDocker Compose・Kubernetes/OpenShift（Helmチャートの `kodus-installer`）による完全セルフホスト構成の双方に対応しています。
* **主要コンポーネントとデータフロー**:
  * **Webアプリ（Next.js 15）**: Cockpitダッシュボード、Kody Rules、MCP Plugins、Runtime環境設定（PRスコープ・マシンサイズ等）を提供する管理UI。
  * **APIサービス（NestJS） / Webhookレシーバー**: GitプラットフォームからのWebhook、CLIリクエスト、認証（SSO / Team Key）を受け付け、ジョブをキューへ投入。
  * **バックグラウンドワーカー**: RabbitMQからジョブを取得し、サンドボックス環境内でリポジトリのASTグラフ解析・差分解析・専門家エージェント並列実行を行い、LLMプロバイダーおよびMCPマネージャーと通信してPRコメントを生成。
  * **MCPマネージャー**: 外部MCPサーバーとの通信・ツール有効化・JWT署名検証を仲介。
  * **Kody Runtime（Proof）**: 隔離されたセルベース環境でアプリ・composeサービスを起動し、ベースラインとPR側の挙動差分を検証（GitのPATは製品外部に出さずハブ経由でソース取得）。
  * **データストア**: PostgreSQL（`pgvector` 拡張を含む）、MongoDB、RabbitMQの3基盤で状態・ベクトル・非同期ジョブを永続化。

```mermaid
flowchart TB
  subgraph Client["クライアント・外部連携"]
    Git["Git基盤 (GitHub / GitLab / Bitbucket / Azure DevOps / Forgejo)"]
    CLI["Kodus CLI (@kodus/cli)"]
    WebUI["Web管理画面 (Cockpit / 設定)"]
  end
  subgraph KodusCore["Kodusコアサービス (Docker / Kubernetes)"]
    Webhook["Webhookレシーバー"]
    WebApp["Webアプリ (Next.js 15)"]
    API["APIサービス (NestJS)"]
    Worker["バックグラウンドワーカー (レビュー・Heavy Mode)"]
    MCPMgr["MCPマネージャー (外部プラグイン管理)"]
    Runtime["Kody Runtime (Proof サンドボックス検証)"]
  end
  subgraph DataStore["データストア・メッセージ基盤"]
    PG["PostgreSQL (pgvector)"]
    Mongo["MongoDB"]
    RMQ["RabbitMQ"]
  end
  subgraph AIExt["AIモデル・外部コンテキスト"]
    LLM["LLMプロバイダー (BYOK / Ollama / vLLM / Bedrock)"]
    MCP["外部MCPサーバー (Linear / Notion / Sentry / Kodus OSV)"]
  end

  Git -->|"PRイベント"| Webhook
  CLI -->|"差分・ルール送信"| API
  WebUI --> WebApp
  WebApp --> API
  Webhook --> RMQ
  API --> PG
  API --> Mongo
  API --> RMQ
  RMQ --> Worker
  Worker --> Runtime
  Worker --> MCPMgr
  Worker -->|"AST解析・推論"| LLM
  MCPMgr -->|"JWT検証・コンテキスト取得"| MCP
  Worker -->|"コメント・検証結果投稿"| Git
```

* **特筆すべき要素技術**:
  * **コンテナ・サンドボックス隔離**: Docker ComposeおよびKubernetes（Helm）向けの `ghcr.io/kodustech/*` イメージ群、OpenBao連携、ローカルツールのサンドボックス隔離、テレメトリ無効化（`KODUS_TELEMETRY_DISABLED`）をサポート。
  * **安全設計と信頼性制御**: 50,000行超の大規模差分への安全トリミング、長大行（minifiedファイルやロックファイル）のフィルタリング、不完全なレビューを `partial` として扱う仕組み、ストールウォッチドッグなどを実装。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * GitHub、GitLab、Bitbucket、Azure DevOps、またはForgejoのリポジトリ。
  * 自身のLLM APIキー（BYOK）またはローカルLLMエンドポイント（Ollama / vLLM / LiteLLM）。
  * CLI利用時はNode.js環境（`kodus-ai` の要求Nodeバージョンはv2.2.8以降でNode.js 22.23.4系に対応）。
* **インストール/導入**:
  * クラウド版はGitプラットフォームからKodusアプリをインストールして開始します。
  * CLI（`@kodus/cli`）は以下のcurlインストーラー（推奨・ローカルAIエージェント用スキル自動設定付き）またはnpm/yarnで導入できます。

  ```bash
  # 推奨: CLIとバンドルスキルを一括インストール
  curl -fsSL https://www.review-skill.com/install | bash

  # または npm / yarn でインストール
  npm install -g @kodus/cli
  kodus skills install
  ```

  * セルフホスト版は公式ドキュメントに従い、Docker ComposeまたはKubernetes用Helmチャート（`kodus-installer`）で `ghcr.io/kodustech/*` イメージを展開します。
* **初期設定**:
  * 自身のLLM APIキー（例: `<YOUR_API_KEY>` や環境変数参照）を設定し、使用するモデルを選択。Amazon Bedrock利用時はアカウントで利用可能なテキストモデルをモデルピッカーから選択可能です。
  * CLIから接続する場合は `kodus auth login` またはCI用の `KODUS_TEAM_KEY` 環境変数で認証し、セルフホスト接続時は `KODUS_API_URL`（または `~/.kodus/config.json`）を指定します。
* **クイックスタート**:
  * PRを作成すると自動レビューが開始されます。深層レビューを手動実行する場合はPRコメントで `@kody review --heavy` を投稿するか、ローカルで `kodus review` を実行します。

## **6. 特徴・強み (Pros)**

* **AIコストの透明性と最小化**: BYOKによる「Zero Markup」モデルを採用しており、トークン利用料にマージンが上乗せされず原価で運用できます。
* **オープンソースと完全セルフホスト**: AGPLv3のもとソースコードが公開されており、Docker ComposeやKubernetes（Helm）で自社インフラ・エアギャップ環境への構築が可能です。
* **強力なカスタマイズ性とルール互換性**: 自然言語のKody Rulesに加え、`.agents/rules/` やCursor・Copilot・Claude・Windsurf等の既存ルールファイルを自動検出し、Centralized Configで複数リポジトリに一元適用できます。
* **深層レビューと実行検証の統合**: 9体の専門家エージェントを並列実行するHeavy Reviewや、PR変更を実環境で検証するKody Runtime (Proof) により、静的レビューを超えた品質保証が可能です。
* **幅広いGitプラットフォームとMCP対応**: GitHub / GitLab / Bitbucket / Azure DevOps に加えてForgejoにも対応し、MCPマネージャー経由で外部のタスク管理・監視ツールと容易に連携できます。

## **7. 弱み・注意点 (Cons)**

* **APIキーおよびインフラ管理の負担**: BYOKやセルフホストを最大限に活かす場合、各LLMプロバイダーのキー管理・請求管理や、PostgreSQL / MongoDB / RabbitMQを含むコンテナ群の運用保守が必要です。
* **Heavy Mode・Runtimeのリソース消費**: 専門家エージェントの並列実行（Heavy Mode）やサンドボックス検証（Kody Runtime）は、通常のBalancedレビューに比べてLLMトークンや計算リソース（メモリ・ホスト台数）を多く消費します。
* **新興ツールによる実績・レビューの少なさ**: CodeRabbitなどの先行商用に比べると、G2・Capterra等の外部レビューサイトでの評価蓄積や日本語のコミュニティ記事はまだ限られています。
* **日本語対応状況**: Web UIや公式ドキュメントは英語中心ですが、使用するLLMを通じて日本語でのPRレビュー指摘・コメント生成は問題なく利用できます。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Community** | 無料 | オープンソース（AGPLv3）。セルフホストまたはKodusホスト。BYOKで無制限PRレビュー・ワークスペースメンバー。最大10個のKody Rules、3つのアクティブプラグイン。 |
| **Teams** | $10/月/開発者（年額契約時 $8/月/開発者） | 成長中のチーム向け。BYOK。Kodusホスト。無制限のKody Rules・プラグイン、エンジニアリングメトリクス（Cockpit）、優先キュー・優先サポート。 |
| **Enterprise** | カスタム | 大規模組織向け。SSO、RBAC、監査ログ、コンプライアンス対応、セルフホスト/ホスト選択可、Kodus AI Tokens利用オプション、専任サポート。 |

* **課金体系**: 開発者単位の月額または年額課金（年額は20%割引）。Community / TeamsプランではBYOKのため、LLMプロバイダーへのトークン利用料が別途直接発生します（Kodus側のマージンなし）。
* **無料トライアル**: Teamsプランには14日間の無料トライアルがあります（クレジットカード不要）。

## **9. 導入実績・事例**

* **導入企業**: Purple Metrics, R10, Mecanizou, Cred Aluga, Ikatec, Mainô, Vixting, Doji, Brendi, Lerian, ClickBus, Notificações Inteligentes, Pilar, Origen など。
* **導入事例**:
  * **Conta Voltz**: レビュー時間が40%短縮され、本番環境のバグが半減。
  * **Pilar**: 平均レビュー時間が数時間から数分に短縮。
  * **Icatec**: コードレビューにかかる時間が約30%減少し、AIがパフォーマンスやセキュリティについて価値あるインサイトを提供。
* **対象業界**: SaaS、フィンテック、EC・モビリティなど、開発速度とコスト・データ主権の両立を求めるエンジニアリング組織で導入が進んでいます。

## **10. サポート体制**

* **ドキュメント**: [公式ドキュメント](https://docs.kodus.io/) にセルフホスト手順、アーキテクチャ解説、CLI、MCPマネージャー、Forgejo連携、Trust Center案内などが体系的に整備されています。
* **コミュニティ**: [Discord コミュニティ](https://discord.gg/TFZBRk9fT6) および [GitHub Issues / Releases](https://github.com/kodustech/kodus-ai) でセットアップ支援や不具合報告・議論が活発に行われています。
* **公式サポート**: CommunityプランはDiscordコミュニティサポート、Teamsプランはメールサポートおよび優先キュー、Enterpriseプランは専任サポートが提供されます。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / CLI**: REST APIおよびKodus CLI（`@kodus/cli`）を提供。2026年11月以降はCLIからToken Usage / Cockpit指標のJSON取得にも対応しています。
* **外部サービス連携**:
  * **Gitプラットフォーム**: GitHub, GitLab, Bitbucket, Azure DevOps, Forgejo（クラウドおよびセルフマネージド対応）
  * **LLMプロバイダー**: OpenAI, Anthropic, Google (Gemini), Amazon Bedrock, DeepSeek, Meta (Llama), xAI (Grok), Zhipu AI (GLM), ローカルモデル（Ollama, vLLM, LiteLLM等のOpenAI互換API）
  * **MCPプラグイン / 外部コンテキスト**: Jira / Atlassian Rovo, Notion, Linear, Sentry, Exa Search, Kodus OSV, Git Issues, Fireflies, カスタムMCPサーバー（HTTP / SSE、Bearer / Basic / API Key / OAuth 2.0対応）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **GitHub / GitLab** | ◎ | PR/MR上へのインラインコメント、Heavy Mode、Kody Runtime検証、Check表示までネイティブ対応。 | 大規模差分（50,000行超）では安全トリミングが働く。 |
| **Bitbucket / Azure DevOps / Forgejo** | ◯ | クラウド・セルフホスト双方に対応し、Webhook / PAT連携で自動レビューが可能。 | 一部プラットフォームではリアクション等の補助機能に差異がある。 |
| **Docker / Kubernetes (Helm)** | ◎ | `ghcr.io/kodustech/*` イメージと `kodus-installer` によりプライベート環境へ容易に展開可能。 | PostgreSQL / MongoDB / RabbitMQの永続化とバックアップ設計が必要。 |
| **CLI / CI/CDパイプライン** | ◎ | `@kodus/cli` と `KODUS_TEAM_KEY` でPR前レビューやCockpit/トークン指標のJSON出力が可能。 | セルフホスト接続時は `KODUS_API_URL` の設定が必要。 |

## **12. セキュリティとコンプライアンス**

* **認証**: EnterpriseプランでSSOおよびRBAC（ロールベースアクセス制御）に対応。MCPマネージャーでは2026年10月にJWT署名検証が強制化され、マルチテナントのスコープ分離も強化されています。
* **データ管理**: ソースコードはリアルタイム処理が基本で、転送中・静止時の暗号化に加え、GitHub Appインストールトークンの保存時暗号化（2026年10月実装）やトークンのマスキング（v2.2.21）に対応。Kody RuntimeでPAT連携する場合はトークンを製品外へ出さずハブ経由でソースを取得します。セルフホスト利用時は外部へのソース送信を最小化でき、`KODUS_TELEMETRY_DISABLED` でテレメトリも無効化可能です。
* **モデル学習**: 顧客のコードやデータはAIモデルの学習や改善には使用されません（BYOK利用時は選択したLLMプロバイダーの規約に準拠）。
* **準拠規格**: 公開の **Kodus Trust Center** にて **SOC 2 Type 2** コンプライアンス態勢およびセキュリティ方針を公開しているほか、GDPR・LGPDへの準拠を掲げています。2026年10月にはローカルツールのサンドボックス脱出対策やNode.jsセキュリティアップデート（CVE-2026-111497対応のv2.2.8）など迅速なセキュリティ修正を実施しています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: PR作成だけで自動レビューが実行され、Gitプラットフォーム上に直接コメントが返るため既存の開発フローを妨げません。2026年11月の更新で、PRタイムライン上に実行モード（Balanced / Heavy）とステータスが分離表示され、各専門家エージェントの実行時間や失敗理由が一覧しやすくなりました。また、2026年12月のKody Runtime UI改善により、メモリ不足時のマシンサイズ切り替えやPRスコープ設定も画面上から操作可能です。
* **学習コスト**: Kody Rulesは自然言語で記述できるため導入障壁が低く、Cursor等の既存ルールファイルを自動検出して再利用できます。一方、セルフホスト構成やKody Runtimeのレシピ・環境スコープ設計を行う場合は一定のDocker/インフラ知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **BalancedとHeavyの使い分け**: 通常の小さなPRはBalancedモードで高速に処理し、設計変更やセキュリティ影響の大きいPRに絞って `@kody review --heavy` やKody Runtimeを併用することで、トークンコストと検出率を最適化します。
  * **ルールの一元管理**: Centralized Configと `.agents/rules/` を活用し、リポジトリ間でコーディング規約やアーキテクチャ制約を統一します。
  * **MCPによる仕様整合レビュー**: Linear / Jira / NotionやKodus OSVをMCPプラグインとして接続し、単なる構文指摘ではなく要件適合性と依存関係の脆弱性チェックを同時に実施します。
* **陥りやすい罠 (Antipatterns)**:
  * **廃止済み設定項目の残存**: `groupingMode`、`limitationType`、`maxSuggestions`、`severityLimits` は2026年にCLI・スキーマ・APIから削除されたため、古い設定テンプレートを流用しないこと。
  * **ルール未設定のまま運用**: カスタムルールやコンテキスト連携を省くと一般的なAIレビューとの差が出にくいため、初期にチーム規約を定義すること。
  * **巨大な生成物の混入**: minifiedファイルやロックファイルは自動フィルタリングされますが、レビュー対象外パスを適切に管理することで誤検知や処理遅延を防げます。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: 公式サイトの顧客事例、Product Hunt、daily.dev、DEV Community、X (Twitter)。G2およびCapterraには主要評価スコアの登録はまだ確認できていません。
* **総合評価**: G2、Capterraでの総合評価スコアは未登録。
* **ポジティブな評価**:
  * 「レビューの時間が数時間から数分に短縮され、エンジニアの開発体験が大きく向上した」（公式顧客事例より要約）
  * 「エラーハンドリングの改善や、見過ごされがちなパフォーマンス・セキュリティ上の指摘が実用的である」（公式顧客事例より要約）
  * 「LLMのAPIキーを自前で持ち込めてマージンがかからず、セルフホストできるオープンソース設計が魅力」（コミュニティ紹介記事・Product Huntより要約）
* **ネガティブな評価 / 改善要望**:
  * 「公式サイト以外の第三者レビューサイト（G2 / Capterra / ITreview等）での評価件数がまだ少なく、客観的な長期運用実績の比較材料が限られている」
  * 「BYOK運用やセルフホスト環境（PostgreSQL / MongoDB / RabbitMQ）を自前で維持する場合、完全マネージド型SaaSに比べて初期構築・運用の手間がかかる」
  * 「Heavy Modeや実環境検証を有効にするとLLMトークンや計算リソースの消費が増えるため、適切なスコープ設定が必要になる」
* **特徴的なユースケース**:
  * 規制産業やオンプレミス要件のあるチームが、ForgejoやセルフマネージドGitLabとローカルLLM（Ollama / vLLM）を組み合わせ、ソースコードを社外に出さずに自動PRレビューを運用するケース。

## **16. 直近半年のアップデート情報**

* **2026-12-19**: (v2.2.27 / web-1.2.22) Kody Runtimeのホットフィックス。1リポジトリに複数のRuntime環境を定義しPRごとの適用スコープを指定可能に。直近ベースラインで同エラーの失敗テストの再実行を抑制し、プッシュ時のセットアップ負荷を分散。
* **2026-12-18**: (v2.2.26 / v2.2.25 / web-1.2.21) Kody Runtime (Proof) の判定文言を明確化し、認証ウォール（401/403）やステータスのみの確認をリグレッションではなく `inconclusive` として報告するよう改善。Gitサブモジュール（`submodules`）指定、NestJS DI依存経路の追跡強化、compose未起動サービスの明示、E2Eエリア選択改善を実施。
* **2026-12-17**: (v2.2.24 / web-1.2.20) Runtimeのマシンサイズ選択UIを改善し、メモリ不足（OOM）発生時にワンクリックで上位サイズへ保存・再セットアップできる導線を追加。
* **2026-12-15**: (v2.2.21 / selfhosted-2.2.15 / cli-v0.4.23 / mcp-manager-2.1.11) 大規模新機能 **Kody Runtime (Proof)** を導入（intent oracle搭載、全Gitプラットフォーム対応、PATハブ経由のソース取得による外部露出削減）。セルフホスト向け `ALPHA_FEATURES` オプトイン、GitHubトークン全体マスキング、Langfuse v4ルートトレースに対応。
* **2026-11-24**: (Changelog) **Heavy Mode**（`--heavy`）を再構築し、9体の専門家エージェントを並列実行できるよう刷新。PRタイムラインに「Specialist Agents」セクションと実行モード（Balanced / Heavy）タグを追加。Azure Repos大規模差分やminifiedファイルでのハング解消、重複コメント抑止、不完全レビューの `partial` 扱い、廃止設定項目（`groupingMode`等）の削除を実施。
* **2026-11-19**: (v2.2.17 / v2.2.16) ワーカーのフリーズを解消するホットフィックス（非ブロッキングAzure差分取得、ストールウォッチドッグ、カタストロフィック正規表現2件の修正）。
* **2026-11-12**: (v2.2.14) Forgejo Webhookが送信元インスタンス上で正しく解決されるよう修正。
* **2026-11-09**: (cli-v0.4.22 / v2.2.13) CLIからToken UsageおよびCockpitダッシュボード指標を取得可能に（JSON出力対応）。カスタムエージェントの失敗検知・引用ファイル提示を強化。
* **2026-10-22**: (v2.2.8) セキュリティホットフィックスとしてNode.js 22.23.4系へ更新（CVE-2026-111497等の脆弱性修正）。
* **2026-10-06**: (Changelog) セキュリティ・隔離の大幅強化。ローカルツールのサンドボックス脱出脆弱性を複数修正、MCPマネージャーでのJWT署名検証強制、テナントスコープ厳格化、GitHub Appインストールトークンの保存時暗号化を実装。
* **2026-09-25**: (Changelog) BYOK設定時のAmazon Bedrockモデルピッカーを拡張し、Anthropic推論プロファイル以外のテキストモデルにも対応。`.agents/rules/` の検出改善とモバイル画面サイドバー表示を修正。
* **2026-06-16**: (v2.1.22) Cockpit（エンジニアリングメトリクス）のアナリティクス運用ダッシュボードを強化。設定ファイル（Config-as-Code）のGitリポジトリ間同期・集中管理機能（Centralized Config）を導入。
* **2026-05-27**: (v2.1.19) Kody RulesのUI改善（孤立したルールのチップ数の修正など）、SSOログイン時のユーザープロビジョニング改善。
* **2025-12-12**: (v1.0.88) カスタムルールおよびプロンプト内でMCP (Model Context Protocol) が直接使用可能に。
* **2025-11-06**: (v1.0.82) BYOK (自身のAPIキー利用) のサポート開始、Context Engineの導入。
* **2025-10-02**: (v1.0.63) プラグイン連携機能 (Beta)、RBAC (ロールベースアクセス制御) の追加。
* **2025-09-09**: (v1.0.51) 新しいコードレビューエンジンの導入。
* **2025-08-29**: (v1.0.47) IDE（Cursorなど）のルールファイルとの自動同期機能を追加。

(出典: [Kodus GitHub Releases](https://github.com/kodustech/kodus-ai/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Kodus | CodeRabbit | PR-Agent | Qodo | GitHub Copilot |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | PRの自動レビュー | ◎<br><small>Balanced / Heavy並列</small> | ◎<br><small>CLI・マージブロック対応</small> | ◎<br><small>OSS標準機能</small> | ◎<br><small>PR・テスト生成連携</small> | ◯<br><small>Copilot機能の一部</small> |
| **柔軟性** | LLMの自由選択 (BYOK) | ◎<br><small>主要LLM・Bedrock・ローカル対応</small> | △<br><small>モデル固定/選択制限あり</small> | ◎<br><small>LiteLLM等で幅広く対応</small> | △<br><small>プランにより制限</small> | ◯<br><small>複数モデル選択可</small> |
| **検証機能** | 実環境・実行検証 | ◎<br><small>Kody Runtime (Proof)</small> | ◯<br><small>静的解析・セキュリティ連携</small> | ×<br><small>静的・LLMレビュー中心</small> | ◯<br><small>テスト生成に強み</small> | △<br><small>エージェント経由で実行</small> |
| **コスト** | AI利用料のマージン | ◎<br><small>Zero Markup (原価)</small> | △<br><small>バンドル課金 ($24/月〜)</small> | ◎<br><small>セルフホストはAPI原価のみ</small> | △<br><small>バンドル課金 ($30/月〜)</small> | ◯<br><small>定額プランに含む</small> |
| **カスタマイズ** | チームルールの学習 | ◎<br><small>自然言語＋既存ルール同期</small> | ◯<br><small>設定ファイルで調整</small> | ◯<br><small>設定ファイル・プロンプト</small> | ◯<br><small>コンテキスト・規約管理</small> | △<br><small>指示ファイル中心</small> |
| **集中管理** | 設定のリポジトリ間同期 | ◎<br><small>Centralized Config</small> | ◯<br><small>組織ポリシー設定</small> | △<br><small>自前でCI/設定共有</small> | ◯<br><small>組織向け管理機能</small> | ◯<br><small>Organization設定</small> |
| **デプロイ** | セルフホスト対応 | ◎<br><small>OSS (Docker / Helm)</small> | △<br><small>Enterpriseプラン限定</small> | ◎<br><small>OSS (Apache 2.0)</small> | △<br><small>Enterprise向け</small> | ×<br><small>クラウドのみ</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Kodus** | モデル非依存・実行検証対応のオープンソースAIレビュープラットフォーム。 | BYOKゼロマージン、完全セルフホスト、Heavy Mode（9体の専門家並列）、Kody Runtime (Proof)、MCPマネージャー、Forgejo対応。 | 新興ツールのため第三者レビューが少ない。セルフホスト時はDB/キュー運用が必要。 | コスト透明性・モデル自由度・データ主権を重視し、チーム規約の強制と実環境検証を両立したい場合。 |
| **CodeRabbit** | 商業的に確立されたAIコードレビュー自動化の代表格。 | 豊富な静的解析ツール連携、マージブロック機能、CLIのクラウドアシスタント機能、大規模な導入実績。 | LLMモデルの選択が限定的で、セルフホストはEnterprise向け。月額$24/開発者〜。 | 運用負荷を最小限に抑え、実績あるSaaSと既存Linter/SASTを即座に連携させたい場合。 |
| **PR-Agent** | Qodo（旧CodiumAI）発の軽量・定番オープンソースPRレビューツール。 | 導入が非常に軽く、GitHub Actions等で即稼働。API原価のみで運用でき、v0.51.0で `/improve` を `/review` へ統合するなど活発。 | Webダッシュボード（Cockpit）や実行環境検証（Runtime）のような統合プラットフォーム機能は薄い。 | 軽量なOSSレビューボットをCIパイプラインへ素早く組み込みたい場合。 |
| **Qodo** | コードレビューとテスト生成・品質保証を統合したエンタープライズ向けプラットフォーム。 | PRレビューだけでなく高品質なユニットテスト生成やリポジトリ全体の規約管理に強い。 | 有料プランは$30/月〜と比較的高め。 | レビューと同時に自動テスト生成・QA強化を包括的に進めたい場合。 |
| **GitHub Copilot** | IDE補完からエージェント開発・PRレビューまで網羅する総合AI開発プラットフォーム。 | 圧倒的なエコシステム、Copilot Fusion等の動的モデル連携、IDE〜PRまでシームレスな体験。 | PRレビューの細かなルール強制やオンプレミス・完全セルフホストには不向き。 | コーディング生産性向上とGitHubネイティブ体験を最優先とし、レビュー機能も標準統合したい場合。 |

## **18. 総評**

* **総合的な評価**:
  Kodusは、AIコードレビュー市場において「選択の自由」「コストの透明性」「セルフホストによるデータ主権」を核に急速な進化を遂げているオープンソースプラットフォームです。2026年後半には、9体の専門家エージェントを並列実行するHeavy Modeの再構築や、PR変更を実環境で検証するKody Runtime (Proof)、さらにMCPマネージャーのセキュリティ強化やForgejo対応など、単なる「安価な代替ツール」を超えた包括的な品質保証基盤へと成熟しつつあります。
* **推奨されるチームやプロジェクト**:
  * 特定のLLMベンダーにロックインされたくなく、BYOKやローカルLLM（Ollama / vLLM / Bedrock）でAPIコストを原価管理したいエンジニアリング組織。
  * 厳格なセキュリティ・コンプライアンス要件のもと、完全セルフホスト環境でAIコードレビューと実環境検証を運用したい企業。
  * Cursor / Claude / Windsurf等の既存AIルールや、Jira / Linear / Notion等の外部コンテキスト（MCP）をPRレビューへ統合したいチーム。
* **選択時のポイント**:
  * 運用手間を極力減らし、実績ある完全マネージドSaaSや豊富な静的解析連携を優先する場合は「CodeRabbit」が有力です。
  * 軽量なOSSボットをGitHub Actions等へシンプルに組み込みたい場合は「PR-Agent」、IDE開発体験とのシームレスな統合を重視する場合は「GitHub Copilot」が適しています。
  * 一方で、モデル選択の自由・コスト透明性・セルフホスト要件に加え、専門家エージェント並列レビューやKody Runtimeによる実行検証まで求める場合、Kodusは非常に競争力の高い選択肢となります。
