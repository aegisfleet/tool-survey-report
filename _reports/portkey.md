---
title: Portkey 調査レポート
tool_name: Portkey
tool_reading: ポートキー
category: AIゲートウェイ
developer: Portkey, Inc / Palo Alto Networks
official_site: https://portkey.ai/
date: '2026-06-22'
last_updated: '2026-12-28'
tags:
  - 大規模言語モデル
  - AIエージェント基盤
  - AI
  - API
  - オープンソース
  - SaaS
  - 開発者ツール
description: AIアプリケーションおよび自律型エージェントの構築・監視・ガバナンスを支援する、MCP Gateway・ガードレール・プロンプト管理を備えたオープンソースベースのエンタープライズAIゲートウェイ（Palo Alto Networks Prisma AIRS統合）。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - AIエンジニア
    - スタートアップから大企業
  latest_highlight: 2026年12月にEnterprise Gateway v2.37.0を公開しルート別ペイロード制限やPrometheus認証を強化。2026年5月のPalo Alto Networks買収完了後はPrisma AIRS AI Gatewayの中核として展開
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 5
      reason: 1,600以上のモデル・40以上のプロバイダーに対応し、ルーティングやフォールバック、キャッシュ機能が充実
    - point: 5
      reason: プロンプト管理、ガードレール、可観測性などプロダクション運用に必要な機能が単一プラットフォームで完結
    - point: 5
      reason: Palo Alto Networks買収（Prisma AIRS統合）によりSOC2・HIPAA対応やセキュリティパートナー連携が大幅に強化
    - point: 4
      reason: MCP Gateway（GA）およびAgent Gatewayにより、AIエージェントの認証・RBAC・ツール呼び出し可観測性を一元化
  minus_points:
    - point: -3
      reason: 日本語UIやドキュメントが未整備で、高度なルーティング・ガードレール設定には学習コストがかかる
  summary: AIアプリやエージェントの本番運用に向けた機能が網羅された強力なゲートウェイであり、Prisma AIRS統合によりエンタープライズLLMOps・セキュリティ基盤として非常に優れている。
links:
  github: https://github.com/Portkey-AI/gateway
  deepwiki: https://deepwiki.com/Portkey-AI/gateway
  documentation: https://portkey.ai/docs
relationships:
  related_tools:
    - LiteLLM
    - Cloudflare
    - Kong AI Gateway
    - Numes
    - FreeLLMAPI
    - Free Claude Code
    - OmniRoute
---

# **Portkey 調査レポート**

## **1. 基本情報**

* **ツール名**: Portkey
* **ツールの読み方**: ポートキー
* **開発元**: Portkey, Inc（2026年5月29日にPalo Alto Networksによる買収完了）
* **公式サイト**: [https://portkey.ai/](https://portkey.ai/)
* **関連リンク**:
  * GitHub: [https://github.com/Portkey-AI/gateway](https://github.com/Portkey-AI/gateway)
  * DeepWiki: [https://deepwiki.com/Portkey-AI/gateway](https://deepwiki.com/Portkey-AI/gateway)
  * ドキュメント: [https://portkey.ai/docs](https://portkey.ai/docs)
  * レビューサイト: [G2](https://www.g2.com/products/portkey-ai/reviews) | [Capterra](https://www.capterra.com/p/10018090/Portkey/)
* **カテゴリ**: AIゲートウェイ
* **概要**: Portkeyは、1,600以上のAIモデル・40以上のプロバイダーへの統合アクセス（AI Gateway）、ログ・トレース（可観測性）、プロンプト管理、ガードレール、MCP Gateway、Agent Gatewayを提供するエンタープライズ向けAIゲートウェイ・LLMOpsプラットフォームである。2026年5月にPalo Alto Networksへ統合され、**Prisma AIRS AI Gateway** の中核基盤としても展開されている一方、コアのゲートウェイ（`Portkey-AI/gateway`）はMITライセンスのオープンソースとして継続提供されている。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 複数のLLMプロバイダー（OpenAI、Anthropic、Google Gemini、AWS Bedrock、DeepSeekなど）のAPI仕様の差異による統合の手間。
  * プロダクション環境におけるLLMのレイテンシ、コスト、エラーの可視化と予算制御（FinOps）の不足。
  * AIの出力におけるハルシネーションや機密情報（PII）漏洩、プロンプトインジェクションなどのセキュリティリスク。
  * チーム内でのプロンプトのバージョン管理やA/Bテストプロセスの属人化。
  * MCP（Model Context Protocol）サーバーや自律型AIエージェントの社内展開時における認証・アクセス制御（シャドーMCP問題）と監査の欠如。
* **想定利用者**: AIアプリケーション開発者、ML/プラットフォームエンジニア、セキュリティチーム（SecOps）、プロダクトマネージャー、FinOpsチーム
* **利用シーン**:
  * 複数のLLMを動的に切り替えたり自動フォールバックさせながら、高可用なAIアプリケーションを運用する。
  * 本番環境で実行されているLLMのリクエスト、レスポンス、コスト、レイテンシをリアルタイムで監視・分析する。
  * AIエージェントのツール呼び出し（MCP経由）や推論プロセスをエンドツーエンドでトレースし、デバッグ・監査を行う。
  * 機密データのマスキングや不適切な出力のブロック、外部セキュリティエンジン（Zscaler AI Guard、Akto、Azure Shield等）と連携したガードレールをリアルタイム適用する。
  * チームでプロンプトのテンプレートをバージョン管理し、複数モデル横断で評価・A/Bテストを行う。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Client["クライアント (アプリ・エージェント)"]
    A["LLM・MCPリクエストを送信"]
    F["統一レスポンス・結果を受信"]
  end
  subgraph Gateway["Portkey AI / MCP Gateway"]
    B["認証・バーチャルキー・予算確認"]
    C["ルーティング・キャッシュ・前処理ガードレール"]
    E["出力ガードレール・ログ・トレース記録"]
  end
  subgraph Upstream["LLMプロバイダー・MCPサーバー"]
    D["モデル推論・ツール実行"]
  end
  A --> B
  B --> C
  C -->|"キャッシュミス時"| D
  D --> E
  C -->|"キャッシュヒット時"| E
  E --> F
```

* **代表的な流れ**: クライアントやAIエージェントからのリクエストは、まずPortkey Gatewayでバーチャルキー認証・レート制限・予算チェックを通過し、入力ガードレールおよびセマンティックキャッシュ判定が行われる。キャッシュミス時は最適なLLMプロバイダーまたはMCPサーバーへルーティングされ、応答は出力ガードレール検証とOpenTelemetry互換のトレース記録を経てクライアントへ返却される。

## **3. 主要機能**

* **AI Gateway**: 40以上のプロバイダー・1,600以上のモデル（テキスト、ビジョン、音声、画像）に対する単一のOpenAI互換APIインターフェース。スマートルーティング、自動フォールバック、リトライ、ロードバランシング、Messages APIとResponses API間の変換に対応。
* **MCP Gateway（2026年1月GA）**: Model Context Protocol (MCP) サーバーの統合レジストリおよびコントロールプレーン。OAuth 2.1・APIキー・エンタープライズIdP（Okta、Microsoft Entra ID）による認証一元化、ロールベースアクセス制御（RBAC）、ツール実行前後のガードレール、およびプライベート・ローカルMCPサーバーへの安全な接続（`@portkey-mcp`）を提供。
* **Agent Gateway（2026年4月導入）**: エージェント連携とエージェントサーバーをCRUD APIで管理し、スキル割り当てやユーザー・ワークスペース単位のアクセス制御を行う拡張コントロールプレーン。
* **Observability（可観測性）**: リクエスト/レスポンスの完全なロギング（変換前後のペイロード記録対応）、OpenTelemetry互換トレース、40以上のメトリクス分析、自動ユーザー帰属トラッキング機能。
* **Guardrails（ガードレール）**: PIIの秘匿化、JSONバリデーション、プロンプトインジェクション検知など60以上の事前定義ルールに加え、Zscaler AI Guard、Akto Agentic Security、Azure Shield、Bedrock Guardrails等の外部パートナー連携、StartHooksによるヘッダー検査、違反時にHTTP 200でフラグを返すソフトデナイモードを提供。
* **Prompt Management**: 複数モデルを横断テストできるプレイグラウンド、バージョン管理、A/Bテスト機能。
* **Secret References・Enterprise Vaults**: AWS Secrets Manager、Azure Key Vault、HashiCorp Vaultなどの外部シークレット管理サービスを参照し、バーチャルキーや統合資格情報を安全に管理。APIキーの手動・定期ローテーションや使用量リセットにも対応。
* **Semantic Caching・高度なレート制限**: 類似クエリのキャッシュ応答によるレイテンシ・コスト削減に加え、週次予算ウィンドウ（`rpw`）やエンドポイント単位のレート制限、組織全体のModel Catalogを提供。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **軽量プロキシ / コントロールプレーン・データプレーン分離のハイブリッド構成**。オープンソース版はTypeScriptおよびWebフレームワーク **Hono** ベースで構築された軽量（約100KBビルド）・ステートレスなプロキシとして、Cloudflare Workers等のエッジ環境からNode.js、Docker、Kubernetesまで柔軟に稼働する。エンタープライズ向けには、機密プロンプトを自社VPC内に留める **Data Plane** と、管理画面・ポリシー設定を担う **Control Plane** に分離した2プレーンモデルを採用している。

```mermaid
flowchart TD
  subgraph Client_Layer["クライアント層"]
    App["AIアプリ・SDK (Python / JS)"]
    Agent["AIエージェント (Claude Code等)"]
  end

  subgraph Control_Plane["コントロールプレーン (Portkey Cloud / Prisma AIRS)"]
    Dashboard["管理UI・Prompt管理・RBAC"]
    Policy["予算・ルーティング設定・Key管理"]
  end

  subgraph Data_Plane["データプレーン (Portkey Gateway / Hono)"]
    Auth["認証・StartHooks・レート制限"]
    PreGuard["入力ガードレール (PII・脅威検査)"]
    Cache["セマンティックキャッシュ (Redis / Vector DB)"]
    Router["ルーター・フォールバック・プロトコル変換"]
    PostGuard["出力ガードレール・ログ記録"]
  end

  subgraph Upstream_Layer["外部プロバイダー・ツール層"]
    LLM["LLMプロバイダー (40+ / 1,600+モデル)"]
    MCP["MCPサーバー (社内・SaaSツール)"]
    Obs["可観測性・Vault (OTel / AWS・Azure・HashiCorp)"]
  end

  App --> Auth
  Agent --> Auth
  Policy -->|"Delta Sync (設定同期)"| Auth
  Dashboard --> Policy
  Auth --> PreGuard
  PreGuard --> Cache
  Cache -->|"キャッシュミス"| Router
  Cache -->|"キャッシュヒット"| PostGuard
  Router -->|"モデル推論"| LLM
  Router -->|"ツール実行"| MCP
  LLM --> PostGuard
  MCP --> PostGuard
  PostGuard -->|"トレース・メトリクス"| Obs
  PostGuard -->|"統一レスポンス"| App
```

* **主要コンポーネントとデータフロー**:
  * **メインサーバー（`src/index.ts`）**: Honoフレームワーク上で `/v1/chat/completions`、`/v1/embeddings`、MCP/Agentエンドポイントなどをルーティングする。ルートグループごとのリクエストボディサイズ上限（`LLM_MAX_PAYLOAD_SIZE_IN_MB`、`AGENTS_MAX_PAYLOAD_SIZE_IN_MB`、`MCP_MAX_PAYLOAD_SIZE_IN_MB`）を個別に制御可能。
  * **プロバイダーアダプター層（`src/providers/`）**: 共通のOpenAI互換スキーマを各プロバイダー固有のAPI形式・ヘッダーへ変換するハブ＆スポーク構造を採用。
  * **ミドルウェア・フックパイプライン**: `requestValidator` → `StartHooks` → 入力ガードレール → キャッシュ（メモリ / Redis / セマンティックベクトルDB） → ルーティング・リトライ → 出力ガードレール → 非同期ログ出力の順で処理される。
  * **ハイブリッド同期・ストレージ**: 自社VPCのData PlaneはRedis/ElastiCache等でルーティング設定やバーチャルキーをローカル同期するため、Control Planeとの一時的な通信断でも独立稼働可能。ログ本体はS3等の自社ストレージへ直接書き出す構成も選択できる。
* **特筆すべき要素技術**:
  * **Honoランタイム & 低オーバーヘッド**: 小さなフットプリントとエッジ対応により、ゲートウェイ経由のレイテンシ増分を最小限に抑えながら高スループット処理を実現。
  * **Prometheusメトリクス制御**: Enterprise Gateway v2.37.0以降、セルフホスト版のPrometheusメトリクスはデフォルト無効化され、`ENABLE_PROMETHEUS=true` およびオプションの `PROMETHEUS_BEARER_TOKEN` でセキュアに公開する設計となっている。
  * **Gateway 2.0 オープンソース統合**: 従来分離していたエンタープライズ内部コードベースとOSSリポジトリのギャップを埋め、本番強化機能やガードレールをOSS側へ還元する取り組み（Gateway 2.0プレリリース）が進められている。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js / npm（ローカルでOSS版Gatewayを起動する場合）
  * Python または JavaScript / TypeScript 環境（SDKを使用する場合）
  * 利用する各LLMプロバイダーのAPIキー
  * Portkey Cloudを利用する場合はアカウント登録（Developerプランはクレジットカード不要）
* **インストール/導入**:

  ```bash
  # Python SDKのインストール
  pip install -qU portkey-ai

  # または、ローカルでOSS版AI Gatewayを起動する場合
  npx @portkey-ai/gateway
  ```

* **初期設定**:
  * Portkeyダッシュボードで `PORTKEY_API_KEY` を生成し、環境変数に設定する。
  * 本番環境ではプロバイダーのAPIキーをコードに直接記述せず、Portkeyのバーチャルキーまたは外部Vault（AWS Secrets Manager等）のSecret Referenceとして登録することを推奨。
* **クイックスタート**（Pythonの場合）:

  ```python
  import os
  from portkey_ai import Portkey

  client = Portkey(
      api_key=os.environ["PORTKEY_API_KEY"],
      provider="openai",
      Authorization=os.environ["OPENAI_API_KEY"],  # またはバーチャルキーを使用
  )

  response = client.chat.completions.create(
      messages=[{"role": "user", "content": "What's the weather like?"}],
      model="gpt-4o-mini",
  )
  print(response.choices[0].message.content)
  ```

## **6. 特徴・強み (Pros)**

* **OSSベースの透過性と軽量・高速アーキテクチャ**: コアのAI GatewayはMITライセンスのOSSで公開されており、Honoベースの軽量設計で1日100億トークン超を処理する実績を持つ。
* **フルスタックなLLMOps・ガバナンス機能**: ルーティングだけでなく、プロンプト管理、セマンティックキャッシュ、ガードレール、コスト管理、Vault連携まで単一プラットフォームで完結する。
* **MCP Gateway & Agent Gatewayの先駆性**: 2026年1月にMCP GatewayをGA化し、さらにAgent Gatewayも導入。シャドーMCP対策やツール呼び出し単位のRBAC・可観測性で業界をリードしている。
* **Palo Alto Networks統合による圧倒的エンタープライズ信頼性**: 2026年5月の買収完了によりPrisma AIRS AI Gatewayの中核となり、AIランタイムセキュリティ、エージェントID管理、大手セキュリティベンダー連携が強化された。
* **豊富なセキュリティ認証とデータレジデンシー**: SOC 2 Type 2、ISO 27001、GDPR、HIPAAに準拠し、Privacy Modeやリージョン別データレジデンシーにも対応。

## **7. 弱み・注意点 (Cons)**

* **多機能ゆえの学習コスト**: ルーティングJSON、StartHooks、ガードレール、RBAC、MCPサーバー設定など機能が豊富な反面、組織規模で最適構成を設計・運用するには概念理解が必要。
* **日本語対応の不完全さ**: 公式サイト、管理UI、ドキュメントは主に英語であり、日本語での公式サポート体制に関する明確な記載は少ない。
* **フル機能の利用にはクラウド版・エンタープライズ版が必要**: OSS版Gateway単体でセルフホストできる機能は限られており、プロンプト管理のUI、高度なガバナンス（SSO、RBAC、Vault参照、長期ログ保持）を利用するにはSaaSまたはEnterprise（Prisma AIRS含む）契約が必要。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Open Source (Self-Hosted)** | 無料 | MITライセンスのAI Gateway（ルーティング、リトライ、フォールバック、キャッシュ等）をリクエスト数無制限でセルフホスト可能。 |
| **Developer (Free Forever)** | 無料 | 月間1万ログ記録、3日間のログ保持（メトリクス30日）、基本的なGateway・可観測性・プロンプト管理（最大3テンプレート）。上限超過時はログ記録のみ停止。 |
| **Production** | $49/月 | 月間10万ログ記録（超過時は10万件ごとに$9、最大300万件/月）、30日間のログ保持（メトリクス90日）、高度ルーティング、セマンティックキャッシュ、ガードレール、無制限プロンプトテンプレート、基本RBAC。 |
| **Enterprise** | カスタム価格 | 月間1,000万ログ以上、カスタム保持期間・データレジデンシー、カスタムガードレールフック、SSO、プライベートクラウド/VPC/エアギャップデプロイ、HIPAA/BAA対応、専用サポート。 |

* **課金体系**: 主にクラウド側に記録される**ログ件数**に基づく（Gateway通過トラフィック自体は無制限で、上限超過後もプロキシ通信は継続し超過分のログのみ非記録となる）。各LLMプロバイダーのトークン利用料金は別途各プロバイダーへ支払う。
* **無料トライアル**: Developerプランとして永続無料で利用可能。

## **9. 導入実績・事例**

* **導入企業**: QA.tech、Qoala、Ario、Haptik、Figg などのスタートアップからFortune 500企業まで幅広く採用。
* **導入事例**:
  * **Qoala**: 25以上のGenAIユースケースで月間3,000万ポリシーを管理。プロンプト管理、ユースケース別のコスト追跡、可視性の確保に活用。
  * **Ario**: GitHubワークフローでのAI利用においてテスト結果のキャッシュ機能を活用し、変更のないテストの再実行を防いで数千ドルのコスト削減を実現。
* **対象業界**: テクノロジー企業、金融、製薬（Fortune 500製薬企業の事例あり）など、セキュリティ・コンプライアンス要件の厳しい業界での導入が進んでいる。

## **10. サポート体制**

* **ドキュメント**: [公式ドキュメント](https://portkey.ai/docs)、Changelog、クックブック、MCP Gatewayクイックスタートなどが充実。
* **コミュニティ**: DiscordコミュニティおよびGitHub Discussionsを通じたサポート・議論。
* **公式サポート**: メールサポート（`support@portkey.ai`）。Enterpriseプランでは専用オンボーディング、優先サポート、Slackチャンネル等を提供（Palo Alto Networks傘下のPrisma AIRSチャネルでのエンタープライズ支援も含む）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: OpenAI互換の統合API（Chat Completions、Responses、Messages、Embeddings、Rerank、Realtime Voice等）、Agent/MCP管理用CRUD API、Admin APIを提供。gRPCサポートも拡張されている。
* **外部サービス連携**:
  * **可観測性・監視**: Datadog、Splunk、New Relic、OpenTelemetry互換ツール、Prometheus
  * **ID・シークレット管理**: Okta、Microsoft Entra ID、AWS Secrets Manager、Azure Key Vault、HashiCorp Vault
  * **ガードレール・セキュリティ**: Zscaler AI Guard、Akto Agentic Security、Azure Shield、AWS Bedrock Guardrails、Patronus、Pillar、Pangea
  * **クラウド・モデルプロバイダー**: AWS（Bedrock）、Azure、GCP（Vertex AI）、OpenAI、Anthropic、DeepSeek、DeepInfra、xAI（Grok / Realtime Voice / 画像生成）、ElevenLabs（TTS/STTストリーミング）など40以上

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (`portkey-ai` / OpenAI SDK)** | ◎ | 公式SDKがOpenAI SDKのドロップインリプレイスとして機能し、仮想キーやトレース設定が容易。 | 特になし |
| **Node.js / TypeScript (Vercel AI SDK)** | ◎ | 公式SDKおよびVercel AI SDK統合ガイドが整備されている。Honoベースでカスタム拡張もしやすい。 | 特になし |
| **LangChain / LlamaIndex** | ◎ | 公式インテグレーションとコールバックハンドラがあり、複数ステップのトレースが容易。 | フレームワーク側のメジャー更新への追従が必要 |
| **CrewAI / AutoGen / Claude Code** | ◎ | エージェントフレームワークやClaude Codeのロギング統合、MCP Gateway経由のツール統制に対応。 | 高度なRBAC設計は事前計画が推奨される |
| **Terraform / Kubernetes** | ◯ | Terraform ProviderおよびDocker/Kubernetesセルフホスト構成が提供されている。 | 大規模VPC構成ではRedisやログストレージ設計が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: OAuth 2.1、APIトークン、バーチャルキー。EnterpriseプランではSAML/OIDCプロバイダー（Okta、Microsoft Entra ID等）によるSSOと、チーム・ワークスペース・ツール単位の細粒度RBACに対応。
* **データ管理**: 通信中・保存時のAES-256暗号化。プロンプト・レスポンスをPortkey側に保存しない「Privacy Mode」、リージョン別データレジデンシー、PIIの自動秘匿化（Redaction）を提供。Secret Referencesにより外部Vaultから資格情報を参照でき、APIキーの定期・手動ローテーションにも対応。
* **準拠規格**: SOC 2 Type 2、ISO 27001、GDPR、HIPAA（EnterpriseでBAA対応）、CCPA。2026年5月のPalo Alto Networks買収により、Prisma AIRSのランタイム脅威防御やエージェントIDセキュリティ基盤との統合が進んでいる。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ダッシュボードはモダンでクリーンな設計。ログの高度なフィルタリング、変換前後のリクエスト/レスポンス差分確認、ウォーターフォール形式のトレース表示、複数モデル同時比較できるプロンプトプレイグラウンドなど、開発者が直感的に運用できるUIを備える。
* **学習コスト**: AI Gateway単体の利用であれば既存のOpenAI SDKの接続先とヘッダーを変更する数行の修正で導入できる。一方、フォールバック戦略、StartHooks、週次予算ウィンドウ、MCPサーバーのRBAC設計、外部Vault連携などのエンタープライズ機能を使いこなすにはドキュメント理解と設計工数が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 単一プロバイダー障害への備えとして、常にフォールバック先（例: OpenAI → Anthropic → Bedrock）を設定し可用性を高める。
  * 開発・ステージング・本番やチーム単位でバーチャルキーを発行し、週次予算ウィンドウ（`rpw`）やエンドポイント単位のレート制限を設定してFinOpsを徹底する。
  * 認証情報はコードにハードコードせず、外部Vault（AWS Secrets Manager、Azure Key Vault、HashiCorp Vault）へのSecret Referencesおよび定期キーローテーションを活用する。
  * ガードレールは最初からブロック適用せず、モニタリングモードやソフトデナイモード（HTTP 200で違反フラグ返却）で誤検知率を検証してから本番強制へ移行する。
* **陥りやすい罠 (Antipatterns)**:
  * セルフホスト版でPrometheusメトリクスを認証なしに外部公開してしまうこと（v2.37.0以降は `ENABLE_PROMETHEUS=true` と `PROMETHEUS_BEARER_TOKEN` を明示設定する）。
  * ローカル/VPCから各チームが独自にMCPサーバーへ直接接続する「シャドーMCP」状態を放置すること（MCP Gatewayのレジストリに集約して監査する）。
  * ルートグループ別のペイロード上限を考慮せず大容量マルチモーダルやエージェントコンテキストを送信してエラーになること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、Product Hunt
* **総合評価**: **4.6/5.0 (G2、18件の認証済みレビュー)**、**5.0/5.0 (Product Hunt、Prompt Engineering Studio)**。Capterraには製品プロファイルが登録されているが、現時点で公開の集計スター評価は未形成。
* **ポジティブな評価**:
  * プロバイダー統合が非常に簡単で、直感的なダッシュボードからリクエスト・プロンプト・コストを一元的に可視化できる点が高く評価されている（G2より引用）。
  * 自動フェイルオーバーやカスタムルーティングの設定が高速で、LLMの価格・モデル変更への追従コストを下げられる（Product Huntより引用）。
  * キャッシュ機能のROIが明確で、テストや反復処理時の不要なAPI再実行コストを大幅に削減できる（導入事例より要約）。
* **ネガティブな評価 / 改善要望**:
  * 高度なガードレールやルーティング設定など、多機能ゆえに新規ユーザーには一定の学習コスト・複雑さがある（G2より引用）。
  * GUI設定だけでなくIaC（Terraform等）での構成管理をさらに充実させたいという要望がある（コミュニティフィードバックより要約）。
  * 日本語の公式ドキュメント・UIサポートが限られているため、英語での情報収集が必要になる。
* **特徴的なユースケース**:
  * 複数ステップにわたるAIエージェントの推論・ツール呼び出し（MCP含む）において、Trace機能によるボトルネック特定やエラークラスタリング、コスト配賦に活用されている。

## **16. 直近半年のアップデート情報**

* **2026-12**: Enterprise Gateway v2.37.0をリリース。ルートグループ別リクエストペイロード上限（`LLM_MAX_PAYLOAD_SIZE_IN_MB`、`AGENTS_MAX_PAYLOAD_SIZE_IN_MB`、`MCP_MAX_PAYLOAD_SIZE_IN_MB`）を導入し、セルフホスト版Prometheusメトリクスをデフォルト無効化（`ENABLE_PROMETHEUS=true` と `PROMETHEUS_BEARER_TOKEN` で制御）。新プロバイダーApplied Compute等への対応を追加。
* **2026-05-29**: Palo Alto NetworksがPortkeyの買収を完了（2026-04-30に買収合意を発表）。Portkeyの技術は **Prisma AIRS** プラットフォームの中核AI Gatewayとして統合され、AIランタイムセキュリティおよびエージェントIDセキュリティ（Idira等）とのネイティブ連携が発表された。
* **2026-04**: **Agent Gateway** を導入し、エージェントサーバーのCRUD管理・スキル割り当て・ユーザー/ワークスペース単位のアクセス制御を提供。あわせてAPIキーの手動・定期ローテーションおよび使用量リセット機能を追加。
* **2026-03**: **Secret References** を追加し、AWS Secrets Manager・Azure Key Vault・HashiCorp Vaultなどの外部Vault連携に対応。週次予算ウィンドウ（`rpw`）やエンドポイント単位レート制限、Azure Shieldガードレール連携、DeepInfra・xAI（音声・画像）等の対応を拡張。
* **2026-02**: Elevation Capital主導（Lightspeed参加）で **1,500万ドル（$15M）のシリーズA** 資金調達を発表。
* **2026-01**: **MCP Gateway** を一般提供（GA）開始。中央MCPサーバーレジストリ、OAuth 2.1/エンタープライズ認証、細粒度RBAC、ツール呼び出しのエンドツーエンド可観測性を提供。あわせてZscaler AI GuardやAkto Agentic Securityなどのガードレールパートナー連携を強化。
* **2025（過去履歴）**: 2兆トークン超の稼働データに基づく「LLMs in Prod 2025」レポートを公開。DeepSeek-R1、OpenAI o3/o3-mini、Claude Codeロギング統合など主要モデル・ツールへのDay-0対応を拡大。

(出典: [Portkey Documentation Changelog](https://portkey.ai/docs/changelog) / [Portkey-AI/gateway GitHub Releases](https://github.com/Portkey-AI/gateway/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Portkey | LiteLLM | Kong AI Gateway | Cloudflare AI Gateway |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | マルチモデルルーティング | ◎<br><small>40+プロバイダー / 1,600+モデル</small> | ◎<br><small>100+プロバイダー、Rustコア高速処理</small> | ◎<br><small>Intelligent Routing・仮想モデルグループ</small> | ◯<br><small>主要プロバイダーに対応</small> |
| **運用管理** | ログ・可観測性 | ◎<br><small>リッチUI・OTel・変換前後ログ</small> | ◯<br><small>コスト追跡・ダッシュボードあり</small> | ◎<br><small>OTel連携・動的モデル価格設定</small> | ◯<br><small>Cloudflareダッシュボード統合</small> |
| **セキュリティ** | ガードレール・ポリシー | ◎<br><small>60+ルール、Zscaler・Akto等連携</small> | ◯<br><small>ストリーミングPost-callガードレール</small> | ◎<br><small>Cedarポリシー・NeMo連携・PQC</small> | △<br><small>基本的な保護・DLP等中心</small> |
| **開発支援** | プロンプト管理・A/Bテスト | ◎<br><small>プレイグラウンド・版管理完備</small> | △<br><small>主眼ではない</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **新技術** | MCP・エージェント統制 | ◎<br><small>MCP Gateway(GA)・Agent Gateway</small> | ◎<br><small>MCPツールゲートウェイ・A2A対応</small> | ◎<br><small>MCPバンドリング・A2A管理</small> | ×<br><small>非対応</small> |
| **OSS・拡張性** | セルフホスト・ライセンス | ◯<br><small>コアOSS (MIT) / 高度機能は商用</small> | ◎<br><small>OSSコミュニティ活発・Python SDK</small> | ◯<br><small>OSS版あり / Konnect商用拡張</small> | ×<br><small>マネージドエッジ限定</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Portkey** | フルスタックLLMOps・AI/MCPゲートウェイ。2026年にPalo Alto Networks Prisma AIRSへ統合。 | プロンプト管理、豊富な外部ガードレール連携、MCP/Agent Gateway、軽量Honoアーキテクチャ、SOC2/HIPAA等のエンタープライズ適合性。 | フル機能にはSaaS/Enterprise契約が必要。日本語UI・ドキュメントが未整備。 | 本格的なAIエージェント運用や、セキュリティ・FinOps・プロンプト管理を一元化したい企業。 |
| **LiteLLM** | OpenAI互換デファクトのPython SDKおよびプロキシ（v1.108.1）。 | Rustコア採用による高速化、活発なOSSコミュニティ、MCP/A2Aおよびストリーミングガードレールへの迅速な対応。 | プロンプト管理などのGUI機能ではPortkeyに劣り、大規模YAML構成の運用設計に手間がかかる。 | OSS主体・Python環境で柔軟にセルフホストし、コスト統制とマルチモデル互換性を重視する場合。 |
| **Kong AI Gateway** | APIゲートウェイ大手Kongによる専用AIランタイム（v2.4）。 | Intelligent Routing、CedarベースのAccess Policy Engine、MCPサーバーバンドリング、PQC TLS 1.3などインフラ/セキュリティ統制が非常に強力。 | Cedarポリシー等の学習コストが高く、Konnectのハイブリッド課金体系が複雑。 | 既にKongやKubernetes/GitOps基盤を運用し、API管理とAI/エージェント統制を統合したい大企業。 |
| **Cloudflare** | Cloudflare Workers網上で動作するエッジAIゲートウェイ。 | Cloudflareエコシステムとの親和性とエッジ低遅延、導入の容易さ。 | プロンプト管理、MCPガバナンス、高度なガードレール機能は限定的。 | 既にCloudflareをインフラとして利用しており、手軽に基本的なログ・キャッシュ・ルーティングを導入したい場合。 |

## **18. 総評**

* **総合的な評価**:
  * Portkeyは単なるLLMプロキシの枠を超え、AIアプリケーションおよび自律型AIエージェントを本番環境で安全に運用するための包括的コントロールプレーンへと進化した。2026年のMCP Gateway一般提供、Agent Gateway導入、外部Vault連携、そしてPalo Alto Networksによる買収完了（Prisma AIRS AI Gateway統合）により、可観測性・FinOps・セキュリティの三拍子が揃ったエンタープライズAI基盤として極めて高い競争力を確立している。
* **推奨されるチームやプロジェクト**:
  * 複数のLLMプロバイダーとMCPサーバーを組み合わせた自律型AIエージェントを開発・運用しているチーム。
  * Palo Alto Networks（Prisma AIRS）やZscaler、Okta等の既存セキュリティスタックと連携し、厳格なコンプライアンス・監査要件を満たす必要がある大企業。
  * プロンプトのバージョン管理、ガードレール検証、コスト追跡を単一のUIで効率化したいAIプラットフォーム/FinOpsチーム。
* **選択時のポイント**:
  * Python中心のOSSセルフホストや手軽さを最優先するならLiteLLM、既存のKong/Kubernetes基盤との統合やCedarによる細かなポリシー記述を重視するならKong AI Gatewayが有力な対抗馬となる。一方、「運用フェーズの可視化・トラブルシューティング」「プロンプト開発効率」「MCP/エージェントを含むエンタープライズセキュリティ統合」を重視するなら、Portkeyが最も有力な選択肢となる。
