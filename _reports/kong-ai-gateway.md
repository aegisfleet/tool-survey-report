---
title: Kong AI Gateway 調査レポート
tool_name: Kong AI Gateway
tool_reading: コング エーアイ ゲートウェイ
category: AIゲートウェイ
developer: Kong Inc.
official_site: https://konghq.com/products/kong-ai-gateway
date: '2026-06-22'
last_updated: '2026-12-27'
tags:
  - AI
  - 大規模言語モデル
  - API
  - エンタープライズ
  - オープンソース
description: 専用AIランタイム上でマルチLLMのIntelligent Routing、MCPサーバーバンドリング、Cedarベースのアクセス・予算ポリシー制御、A2Aトラフィック管理を実現するエンタープライズ向けAIゲートウェイ
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料 (OSS版) / Konnect Plus $200/月〜（ハイブリッドAI CP）
  target_users:
    - プラットフォームエンジニア
    - バックエンドエンジニア
    - AIアプリ開発者
  latest_highlight: 2026年12月にKong AI Gateway 2.4（AI Management 2.4）をリリース。Intelligent Routing、CedarベースのAccess Policy Engine、組織階層対応の予算ポリシー、PQC（耐量子暗号）ハイブリッド鍵交換に対応
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 10
      reason: 強力なAPIゲートウェイ（Kong）としての実績に加え、AI Gateway 2.xで専用ランタイム・独立リリースサイクルを確立
    - point: 6
      reason: Intelligent Routing、MCPサーバーバンドリング、Cedarポリシーエンジン、A2A管理などエージェント時代の統制機能が極めて充実
    - point: 5
      reason: ハイブリッド展開、Kong Operator 2.4によるKubernetes/GitOps統合、PQC（耐量子暗号）TLS 1.3への先進対応
  minus_points:
    - point: -5
      reason: アーキテクチャやCedarポリシー等の学習コストが高く、Konnectのハイブリッド従量課金体系が複雑
  summary: 専用AIランタイム化とCedar/Intelligent Routingの追加により、エンタープライズ向けAI・エージェント統制基盤として一段進化したが、導入・価格設計には一定の専門知識が必要
links:
  github: https://github.com/Kong/kong
  documentation: https://developer.konghq.com/ai-gateway/
relationships:
  related_tools:
    - LiteLLM
    - Portkey
    - OmniRoute
    - FreeLLMAPI
---

# **Kong AI Gateway 調査レポート**

## **1. 基本情報**

* **ツール名**: Kong AI Gateway
* **ツールの読み方**: コング エーアイ ゲートウェイ
* **開発元**: Kong Inc.
* **公式サイト**: [https://konghq.com/products/kong-ai-gateway](https://konghq.com/products/kong-ai-gateway)
* **関連リンク**:
  * GitHub: [https://github.com/Kong/kong](https://github.com/Kong/kong)
  * ドキュメント: [https://developer.konghq.com/ai-gateway/](https://developer.konghq.com/ai-gateway/)
  * レビューサイト: [Gartner](https://www.gartner.com/reviews/product/kong-gateway) | [G2](https://www.g2.com/products/kong-inc-kong-konnect/reviews)
* **カテゴリ**: AIゲートウェイ
* **概要**: Kong AI Gatewayは、生成AIアプリケーションやAIエージェントと各種LLM・MCPサーバーの中間に配置されるエンタープライズ向けAIゲートウェイです。2026年9月のv2.0で従来のAPIゲートウェイ（3.x系）から独立した**専用AIランタイム**へと進化し、Intelligent Routing、MCPサーバーバンドリング、Cedarベースのアクセス・予算ポリシー制御、A2Aトラフィック管理、耐量子暗号（PQC）TLS 1.3までを一元的に提供します。

## **2. 目的と主な利用シーン**

* **解決する課題**: 複数のLLMプロバイダーへのアクセスが分散することによるガバナンスの欠如、高価なフロンティアモデルの過剰利用によるトークンコスト増大、APIキーや資格情報管理の複雑化、複数MCPサーバーやAIエージェント間通信（A2A）のセキュリティ統制・可視化不足を解決します。
* **想定利用者**: プラットフォームエンジニア、バックエンドエンジニア、DevOps/SREチーム、FinOps担当者、AIアプリケーション開発者。
* **利用シーン**:
  * 複数LLM（OpenAI、Anthropic、Amazon Bedrock、Google Gemini、DeepSeek、vLLM等）の資格情報をToken Vaultやゲートウェイで一元管理し、アプリケーション側から隠蔽する。
  * **Intelligent Routing**と仮想モデルグループを使い、タスク難易度に応じてコスト効率の高いモデルをゲートウェイ側で自動選択する。
  * **CedarベースのAccess Policy Engine**と予算ポリシーにより、ユーザー・部署・エージェント単位でモデル利用権限や消費上限を制御する。
  * **MCPサーバーバンドリング**により複数のMCPサーバーを単一エンドポイントへ集約し、呼び出し元の権限に応じて利用可能なツールを動的フィルタリングする。
  * Semantic Caching（意味的キャッシュ）を利用して類似プロンプトの応答遅延とコストを削減し、A2Aトラフィックを可視化・監査する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー / AIアプリ"]
    A["LLM・ツール呼び出しを送信"]
    F["応答・ツール実行結果を受信"]
  end
  subgraph Identity["Kong Identity / Policy"]
    B["認証・Cedarポリシー評価"]
  end
  subgraph Gateway["Kong AI Gateway"]
    C["Intelligent Routingでモデル選定"]
    E["PIIマスク・予算集計・OTel記録"]
  end
  subgraph Upstream["LLM / MCPサーバー"]
    D["推論処理・MCPツール実行"]
  end
  A --> B
  B -->|"許可・利用可能ツール絞込"| C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: クライアントやAIエージェントからのリクエストは、まずKong IdentityとCedarベースのポリシーエンジンで認証・認可（MCPツールのフィルタリングを含む）を受け、Intelligent Routingにより最適なLLMまたはバンドル済みMCPサーバーへ振り分けられます。推論・実行結果はトークン集計やPIIサニタイズ、OpenTelemetryログ出力を経てクライアントへ返却されます。

## **3. 主要機能**

* **専用AIランタイムとファーストクラスプリミティブ（v2.0+）**: 従来のKong Gateway 3.xのRESTプラグイン構成から独立した専用ランタイム・Admin APIを持ち、`AI Model`・`AI MCP Server`・`AI Agent`・`AI Policies` を直接設定できます。
* **Intelligent Routing・仮想モデルグループ（v2.4）**: アプリケーション側のコード変更なしに、タスク内容に応じて最もコスト効率の良いモデルをゲートウェイ層で自動選択します。複数プロバイダーのモデルをまとめた仮想モデルグループとしてKonnect上で公開でき、ルーティング判断やランキング情報はOpenTelemetryログへ出力されます。
* **CedarベースのAccess Policy Engine・予算ポリシー（v2.3 / v2.4）**: オープンなポリシー標準である**Cedar**を採用し、ユーザー・エージェント・部署単位のLLMアクセス制御やMCPツール利用制限、個人・組織階層ごとの消費予算とエスカレーション通知を一元管理します。
* **MCPサーバーバンドリングとA2A管理（v3.14 / v2.0 / v2.2）**: 複数のModel Context Protocol (MCP) サーバーを単一のKongルートに統合し、認証済みプリンシパルに応じて `tools/list` 応答やSSEストリーム内のツール一覧を動的フィルタリングします。Agent-to-Agent（A2A）通信のトラフィック制御・可視化にも対応します。
* **Token VaultとIdentity-Aware AI Policies（v2.2 / v2.3）**: プロバイダー資格情報やシークレットをToken Vaultで安全に保管し、Kong Identity経由の認証済みプリンシパルをキーにレート制限・コスト配賦・アクセス制御を適用します。
* **マルチプロバイダールーティングとトークンベースレート制限**: OpenAI、Anthropic、Amazon Bedrock（AgentCoreネイティブSigV4認証を含む）、Google Gemini/Vertex AI、Microsoft Foundry、Amazon SageMaker、Databricks、DeepSeek、Baseten、Kimi、vLLM等へ統一フォーマットでルーティングし、トークン数や資格情報単位で厳密に制限します。
* **Semantic Caching（意味的キャッシュ）と動的モデル価格設定（v2.3）**: 類似プロンプトに対する応答をキャッシュしてコストとレイテンシーを削減するとともに、モダリティ対応の動的コスト追跡・FinOps配賦をサポートします。
* **PIIマスク・ガードレール・耐量子暗号（PQC）**: 個人情報（PII）の匿名化、NeMoガードレール連携、ストリーミングAIカスタムポリシー（v2.4でデフォルト有効）、TLS 1.3の耐量子ハイブリッド鍵交換（PQC）を備えます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ハイブリッド型コントロールプレーン / データプレーン分離構成**。クラウド上の「Kong Konnect」（または自己ホスト型Admin API / Kong Operator）をコントロールプレーンとし、自社インフラ（Kubernetes、オンプレミス、VPC、エッジ）に配置するデータプレーン（Kong AI Gateway 2.x専用ランタイム）へ宣言的設定・ポリシーを配信します。
* **主要コンポーネントとデータフロー**:
  * **コントロールプレーン（Kong Konnect / Kong Operator 2.4）**: `AI Model`、`AI MCP Server`、仮想モデルグループ、Cedarポリシー、予算ルールを宣言的に管理し、データプレーンへ同期します。
  * **データプレーン（Kong AI Gateway 2.x ランタイム）**: Nginx/OpenRestyを基盤とした高スループットプロキシ上で、認証、Cedar評価（`/v1/acls` のグローバルポリシー同期＋ローカルポリシー併用、`forbid` 優先）、Intelligent Routing、PIIマスク、MCPバンドリング、Token Vault参照を実行します。
  * **観測・FinOps基盤（Advanced AI Observability）**: 推論リクエスト、MCPツール呼び出し、Intelligent Routingの判断理由（`kong.gen_ai.proxy.intelligent.*`）をOpenTelemetry（OTel）経由で外部監視・分析基盤へエクスポートします。
* **特筆すべき要素技術**:
  * **Cedar Policy Engine**: AWS発のオープン標準認可言語を採用し、人間・エージェント双方の委譲チェーン（actor chain）とMCPツール単位のアクセス制御を高速評価します。
  * **MCP Bundling / Stream Filtering**: JSONボディおよびSSE（Server-Sent Events）ストリームの `tools/list` 応答をゲートウェイ上でフィルタリングし、未認可ツールをエージェントに露出しません。
  * **Post-Quantum Cryptography (PQC)**: 標準（非FIPS）ビルドでTLS 1.3の耐量子ハイブリッド鍵交換をデフォルトサポートし、「Harvest Now, Decrypt Later」攻撃への耐性を確保します。

```mermaid
flowchart TB
  subgraph Client_Layer["クライアント・AIエージェント層"]
    App["生成AIアプリ"]
    Agent["自律型AIエージェント"]
  end
  subgraph CP_Layer["コントロールプレーン (Kong Konnect / Operator 2.4)"]
    UI["管理UI・GitOps"]
    PolicyMgr["Cedarポリシー・予算管理"]
    ModelRegistry["仮想モデル・MCP定義"]
  end
  subgraph DP_Layer["データプレーン (Kong AI Gateway 2.x 専用ランタイム)"]
    Auth["認証・Token Vault"]
    APE["Access Policy Engine (Cedar)"]
    Router["Intelligent Routing / キャッシュ"]
    MCPBundle["MCPサーバーバンドリング"]
    Guard["PIIマスク・ガードレール"]
  end
  subgraph Ext_Layer["外部サービス・観測層"]
    LLM["各種LLM (OpenAI / Bedrock / Gemini等)"]
    MCP["複数MCPサーバー"]
    OTel["OpenTelemetry / 監視基盤"]
  end
  App --> Auth
  Agent --> Auth
  UI --> PolicyMgr
  UI --> ModelRegistry
  PolicyMgr -->|"ポリシー同期 (/v1/acls)"| APE
  ModelRegistry -->|"宣言的設定配信"| Router
  Auth --> APE
  APE -->|"LLM要求"| Router
  APE -->|"MCP要求 (ツール絞込)"| MCPBundle
  Router --> Guard
  Guard --> LLM
  MCPBundle --> MCP
  Router -->|"判定・コスト指標"| OTel
  MCPBundle -->|"ツール実行ログ"| OTel
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Docker環境、またはKubernetesクラスタ（Kong Operator 2.4対応環境）。
  * Kong Konnectを使用する場合はKonnectアカウント。
* **インストール/導入**:

  ```bash
  # Dockerを用いたオープンソース版（Kong Gateway）の起動例
  docker run -d --name kong \
    -e "KONG_DATABASE=off" \
    -e "KONG_DECLARATIVE_CONFIG=/kong/declarative/kong.yml" \
    -e "KONG_PROXY_ACCESS_LOG=/dev/stdout" \
    -e "KONG_ADMIN_ACCESS_LOG=/dev/stdout" \
    -e "KONG_PROXY_ERROR_LOG=/dev/stderr" \
    -e "KONG_ADMIN_ERROR_LOG=/dev/stderr" \
    -e "KONG_ADMIN_LISTEN=0.0.0.0:8001, 0.0.0.0:8444 ssl" \
    -p 8000:8000 \
    -p 8443:8443 \
    -p 127.0.0.1:8001:8001 \
    -p 127.0.0.1:8444:8444 \
    kong:latest
  ```

* **初期設定**:
  * AI Gateway 2.xでは、Admin APIまたは宣言的設定（YAML / decK / Kong Operator）を通じて `AI Model`・`AI MCP Server`・`AI Policies` を定義します。
  * LLMプロバイダーの認証キーはソースコードにハードコードせず、環境変数（例: `process.env.OPENAI_API_KEY`）やToken Vault経由で `<YOUR_API_KEY>` 相当のシークレットを参照させます。
* **クイックスタート**:
  * 宣言的設定ファイル（YAML）で仮想モデルや `ai-proxy-advanced` ルートを作成し、アプリ側のベースURLをKongのエンドポイント（例: `http://localhost:8000/...`）に向けることで即座に疎通確認が可能です。v2.4以降、ストリーミングAIカスタムポリシー（`custom_plugin_streaming_enabled`）はデフォルトで `on` となっており、`/custom-plugins` Admin APIがすぐに利用できます。

## **6. 特徴・強み (Pros)**

* **専用AIランタイムによる高速進化とエンタープライズ安定性の両立**: 従来のAPIゲートウェイ（3.x系）からAI専用ランタイム（2.x系）を分離したことで、基幹API基盤の安定性を損なわずにエージェントAI向けの最新機能を迅速に取り込めます。
* **APIとAIの統合ガバナンス**: REST API・GraphQL・gRPCトラフィックの管理と、LLM・MCP・A2Aトラフィックの管理を単一のプラットフォーム（Kong Konnect）で統合できます。
* **Cedarポリシーと組織階層ベースのFinOps**: アクセス制御（誰がどのモデル・MCPツールを呼べるか）と予算統制（個人・部門別上限とエスカレーション）をゲートウェイ層で一貫適用できます。
* **MCPサーバーバンドリングによる運用簡素化**: 多数のMCPサーバーを1本のルートへ集約し、ツールカタログを権限別に動的フィルタリングできます。
* **先進的なセキュリティ（PQC / FIPS）**: TLS 1.3耐量子ハイブリッド鍵交換や、Kong Gateway 3.17での厳格なFIPS 140-3（OpenSSL 3.5.9 / HMAC最低14バイト強制）など、規制業界の要件に応える実装を備えています。

## **7. 弱み・注意点 (Cons)**

* **学習コストの高さと破壊的変更への追従**: 専用ランタイム化、Cedarポリシー記述、Kong独自のデータプレーン/コントロールプレーン設計など理解すべき概念が多く、シンプルなLLMプロキシと比べると導入ハードルが高めです。またv2.4ではMCPサーバーのデフォルトルート名変更（`<server>-route` → `<server>`）や `ai-proxy-advanced` のグローバル価格パーシャル廃止などの変更があり、アップグレード計画が必要です。
* **高度な機能は有料プラン依存**: OSS版でも基本プロキシは利用可能ですが、Konnect上のGUI管理、Intelligent Routing（仮想モデル）、組織階層予算ポリシー、SSO/RBAC、高度な分析は有料プランが中心となります。
* **価格体系の複雑さ**: Kong Konnect（SaaS版）はコントロールプレーン種別（Serverless / Hybrid AI）、モデル数、APIリクエスト数、帯域幅のハイブリッド課金であり、大規模利用時のコスト見積もりが複雑です。
* **日本語情報の少なさ**: 公式ドキュメントやリリースノート、Cedarポリシー解説は英語が主体であり、国内コミュニティによる日本語情報は限定的です。

## **8. 料金プラン**

Kongは統合プラットフォーム「Kong Konnect」内でAI Gateway機能を提供しています（LLMプロバイダー自体のトークン料金は別途必要）。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Kong Gateway OSS** | 無料 | 自己ホスト型のオープンソース。コアプロキシ機能と基本AIプラグインを利用可能（GUI・高度な分析なし）。 |
| **Konnect Free Trial** | 無料 | 30日間のエンタープライズ機能トライアル。 |
| **Konnect Plus** | $25/月〜（Serverless CP）<br>$200/月〜（Hybrid AI CP） | 従量課金制。AIモデルプロキシは **$100/月/モデル**（Plusは最大5モデルまで）。月間100万APIリクエストまで基本枠に含み、超過分は100万リクエストあたり約$200、DCGW帯域幅は約$0.15/GB。 |
| **Konnect Enterprise** | 要問い合わせ | 年間契約。モデル数・ポータル数の上限撤廃、高度なセキュリティ、監査ログ、SSO/RBAC、24/7/365 SLAサポート。 |

* **課金体系**: コントロールプレーン種別・数、プロキシ対象AIモデル数、APIリクエスト量、帯域幅を組み合わせたハイブリッド課金モデル。
* **無料トライアル**: 30日間のKonnect無料トライアルあり。

## **9. 導入実績・事例**

* **導入企業**: Kong Gateway全体としては、Wayfair、Nasdaq、PayPal、GSK、Yahoo! Japanなどの大手企業で導入実績があります。AI Gatewayはこれらの既存エンタープライズ基盤上で展開が進んでいます。
* **導入事例**:
  * アプリケーションごとに分散していたLLM APIキー管理をKongで一元化し、Token VaultとCedarポリシーでコンプライアンス要件を満たしたケース。
  * Semantic CachingとIntelligent Routingにより、フロンティアモデルの不要な呼び出しを削減し、ランニングコストを大幅に抑制した事例。
* **対象業界**: 金融、ヘルスケア、EC、テクノロジーなど、厳密なセキュリティとガバナンスが求められるエンタープライズ全般。

## **10. サポート体制**

* **ドキュメント**: [Kong Docs](https://developer.konghq.com/) および [AI Gateway Docs](https://developer.konghq.com/ai-gateway/) が提供されており、アーキテクチャからCedarポリシー、MCPバンドリングまで網羅されています（英語）。
* **コミュニティ**: [Kong Nation](https://discuss.konghq.com/) 公式フォーラムやGitHubでの活発な議論が行われています。
* **公式サポート**: Konnect Enterprise契約では、24時間365日のSLA付きエンタープライズサポート窓口（メール、チケットシステム等）が提供されます。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: AI Gateway専用Admin API（`/custom-plugins` 等を含む）やKong Identity ACL API（`/v1/acls`）を通じて動的に設定・ポリシーを管理できます。
* **外部サービス連携**: OpenAI、Anthropic、Amazon Bedrock（AgentCoreネイティブSigV4対応）、Google Gemini / Vertex AI、Microsoft Foundry、Amazon SageMaker、Databricks、DeepSeek、Baseten、Kimi、vLLM、Cohere、TypeSafe Jevなど多様なLLM・推論基盤に対応。監視・可観測性ではOpenTelemetry（`kong.gen_ai.proxy.intelligent.*` 属性を含む）、Datadog、Prometheus、Splunk等と連携します。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Kubernetes (K8s)** | ◎ | Kong Operator 2.4およびGateway API準拠により、オンプレ・クラウド問わずAIモデルやポリシーをCRDで宣言的管理可能 | K8sとGateway API、Operator設計の理解が必要 |
| **CI/CD (GitOps)** | ◎ | decKやTerraformプロバイダーで設定をコード（YAML/HCL）管理でき、ポリシー変更も監査可能 | v2.4のルート命名変更などバージョン差分への追従が必要 |
| **MCP / 自律エージェント** | ◎ | MCPサーバーバンドリング、ツール単位ACL、A2Aトラフィック管理にネイティブ対応 | ツールフィルタリングとCedarポリシーの事前設計が必要 |
| **Python / Node.js等 (アプリ側)** | ◯ | 既存SDKのベースURLをKongへ向けるだけで利用でき、言語非依存 | 独自モデルルーティングロジックはKong側へ寄せる設計推奨 |

## **12. セキュリティとコンプライアンス**

* **認証・認可**: OAuth2.0、OIDC、JWT、APIキー認証、mTLS、Kong Identity連携に加え、**CedarベースのAccess Policy Engine**（`access-policy-engine`）によるきめ細かな認可・委譲チェーン制御に対応しています。
* **データ管理**: ハイブリッド構成によりデータプレーンを自社インフラ内に保持でき、LLMプロンプトやキャッシュデータを外部クラウドへ送らずに処理可能です。Token Vaultによる資格情報隔離、PIIマスクプラグインによる機密情報サニタイズを備えます。
* **暗号化・準拠規格**: TLS 1.3の**耐量子暗号（PQC）ハイブリッド鍵交換**（非FIPSビルドでデフォルト有効）およびFIPS 140-3モード（Kong Gateway 3.17ではOpenSSL FIPS provider 3.5.9のもとHMAC/JWT/MCPセッション秘密鍵の最低14バイト長を厳格強制）に対応。Kong Inc.はSOC2 Type2、ISO 27001等の認証を取得しています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: OSS版はCUI/APIベースですが、Kong Konnectでは洗練されたGUIダッシュボード上で仮想モデルグループ、Cedarポリシー、予算アラート、MCPバンドル、マルチステップエージェントのトレースを直感的に管理できます。
* **学習コスト**: 「Workspace」「Service」「Route」「Consumer」「Plugin」といったKongの従来概念に加え、AI Gateway 2.xの専用プリミティブやCedar認可言語の習得が必要であり、学習コストはやや高めです。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **仮想モデルとIntelligent Routingの活用**: アプリコード内に具体的なモデル名を直書きせず、Konnect上の仮想モデルグループへ向け、コスト・品質バランスをゲートウェイ側で一元調整する。
  * **Cedarグローバル／ローカルポリシーの併用**: 全社共通の禁止ルール（`forbid`）をKong Identity経由のグローバルポリシーで配布し、チーム固有の許可ルールをローカルで運用する（`forbid` が優先されるため安全性が高い）。
  * **Token Vaultでの資格情報隔離**: プロバイダーAPIキーはアプリから排除し、Token Vaultと環境変数で無停止ローテーションを実現する。
* **陥りやすい罠 (Antipatterns)**:
  * **v2.4アップグレード時のMCPルート名差異の見落とし**: デフォルトルート名が `<server>-route` から `<server>` に変更されているため、旧IDに依存したRedisセッションやレート制限設定をそのまま移行しないよう注意する。
  * **OSS版での管理画面自作**: Admin APIを叩く独自ダッシュボードやFinOps集計基盤を自作すると、保守工数がKonnectのコストを上回りやすい。
  * **Semantic Caching閾値の過剰な緩和**: 類似度スコアを低く設定しすぎると、文脈が異なる質問に対して誤ったキャッシュ応答を返却するリスクがある。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2, Gartner Peer Insights
* **総合評価**: 約 4.5/5.0 (Kong Gateway全体として)
* **ポジティブな評価**:
  * 「豊富なプラグインエコシステムにより、認証やレート制限、AIプロキシなどの複雑な要件を素早く実装できる」
  * 「Kubernetesとの統合が優れており、パフォーマンスと安定性が非常に高い」
  * 「ハイブリッド展開（コントロールプレーンはクラウド、データプレーンはオンプレミス）がセキュリティ面で非常に助かる」
* **ネガティブな評価 / 改善要望**:
  * 「初期設定の複雑さと学習曲線の急峻さ。API管理の経験がないチームにはハードルが高い」
  * 「OSS版からEnterprise版へ移行する際の機能ギャップと価格のジャンプが大きい」
  * 「モデル課金とリクエスト超過課金が重なり、予算予測に手間がかかる」
* **特徴的なユースケース**:
  * 生成AIを社内展開するにあたり、部署ごとのトークン消費量と予算アラートをKongで一元管理し、チャージバック（部門別課金）の基礎データとして活用している。

## **16. 直近半年のアップデート情報**

* **2026-12-17**: **AI Management 2.4 / Kong AI Gateway 2.4** リリース。Intelligent Routing（プライベートベータ）と仮想モデルグループ、Konnect上のCedarベースポリシー、個人・組織階層ごとの予算・エスカレーション通知、Advanced AI Observabilityを追加。またMCPサーバーのデフォルトルート名変更（`<server>-route` → `<server>`）およびストリーミングAIカスタムポリシーのデフォルト有効化を実施。
* **2026-12**: **耐量子暗号（PQC）対応を強化**。Kong API Gateway / Kong AI Gateway双方でのTLS 1.3耐量子ハイブリッド鍵交換サポートを正式案内。
* **2026-12**: **Kong Gateway 3.17** リリース。OpenResty `1.31.9.1` へのアップグレードによるアップストリームHTTP/2ネイティブ対応、FIPSモード（OpenSSL 3.5.9）でのHMAC/JWT/MCPセッション秘密鍵14バイト以上強制、キュー単位のサーキットブレーカーを追加。
* **2026-11**: **Kong Operator 2.4** および **AI Cost Management** 強化を発表。オンプレミスAI Gateway運用とKubernetes Gateway API準拠、FinOps向け部門別コスト配賦を拡充。
* **2026-10 / 2026-Q4**: **Kong AI Gateway 2.3** リリース。Cedarベースの `access-policy-engine` プラグイン、Token Vaultプラグイン、動的モデル価格設定、Baseten対応を追加。
* **2026-09-30**: **Kong AI Gateway 2.2** リリース。MCPサーバーバンドリング、Kong IdentityベースのIdentity-Aware AI Policies、AWS Bedrock AgentCoreネイティブSigV4対応、TypeSafe Jev等の新モデルアーキテクチャ対応を追加。
* **2026-09**: **Kong AI Gateway 2.0** リリース。従来のKong Gateway 3.x系から分離された**専用AIランタイム・独立リリースサイクル**へ移行し、ファーストクラスプリミティブ（`AI Model` / `AI MCP Server` / `AI Agent` / `AI Policies`）を導入。
* **2026-09**: **Kong Gateway 3.16** リリース。FIPS 140-3対応強化、APIマネタイズ拡張、CEL式による `allow_when` / `deny_when` 条件制御を追加。
* **2026-07**: **Kong Gateway 3.15** リリース。条件付きプラグイン実行のCEL移行、Distrolessコンテナイメージ対応を実施。
* **2026-06-04**: Kong Gateway 3.14.0.5 パッチリリース。AI GatewayにおけるKonnectアナリティクスの不具合修正やPEMキー暗号化の修正を含む。
* **2026-04-14**: Kong Gateway 3.14（Agent Gateway機能追加）。Agent-to-Agent（A2A）トラフィックのネイティブサポート、MCPサーバープロキシ機能を追加。
* **2026-04**: AI GatewayにDatabricks、DeepSeek、vLLMモデルのサポートを追加。

(出典: [Kong Gateway Changelog](https://developer.konghq.com/gateway/changelog/) / [Kong Product Releases Blog](https://konghq.com/blog/product-releases) / [GitHub Kong/kong Releases](https://github.com/Kong/kong/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Kong AI Gateway | LiteLLM | Portkey | OmniRoute |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | マルチLLMルーティング | ◎<br><small>Intelligent Routing対応</small> | ◎<br><small>100以上のLLM・Rustコア</small> | ◎<br><small>250以上のLLM対応</small> | ◎<br><small>400超のプロバイダー対応</small> |
| **コスト最適化** | セマンティックキャッシュ / 予算管理 | ◎<br><small>組織階層予算・動的価格</small> | ◎<br><small>仮想キー別予算・コスト追跡</small> | ◎<br><small>高度なキャッシュ・分析</small> | ◯<br><small>多段トークン圧縮・クオータ認識</small> |
| **セキュリティ** | ポリシー制御 / PII保護 | ◎<br><small>Cedar・Token Vault・PQC</small> | ◯<br><small>ストリーミングガードレール</small> | ◎<br><small>SOC2/HIPAA・ガードレール</small> | △<br><small>コミュニティOSS中心</small> |
| **AI特化型機能** | A2A・MCPトラフィック管理 | ◎<br><small>MCPバンドリング・ACL完備</small> | ◎<br><small>MCP/A2Aルーティング対応</small> | ◯<br><small>MCP Gateway強化</small> | ◎<br><small>MCP 110ツール・A2A 6スキル</small> |
| **エンタープライズ** | RBAC / SSO / SLA・既存API統合 | ◎<br><small>API/AI統合・24/7 SLA</small> | ◯<br><small>Entra ID/OAuth対応</small> | ◎<br><small>Palo Alto Networks傘下</small> | ×<br><small>商用SLAなし</small> |
| **導入容易性** | 軽量さ・ローカル運用 | △<br><small>設定・インフラ知識が必要</small> | ◯<br><small>Docker 1コマンド導入</small> | ◎<br><small>SaaSですぐ開始可能</small> | ◎<br><small>完全無料ローカルファースト</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Kong AI Gateway** | 専用AIランタイムを備えたエンタープライズ統合AIゲートウェイ | API/AI統合管理、Intelligent Routing、Cedarポリシー、MCPバンドリング、PQC TLS 1.3 | 学習コストが高く、Konnectの価格設計が複雑 | 既存Kong利用企業、または全社のAPI・LLM・エージェントを厳格に統制したい大企業 |
| **LiteLLM** | OpenAI互換の定番OSSプロキシ（v1.108.1系） | Rustコアによる高速化、100超LLM対応、仮想キー予算管理、活発なOSSコミュニティ | 大規模YAML運用や日本語ドキュメント不足 | Python/Docker中心でOpenAI互換の標準AIゲートウェイを迅速に構築したいチーム |
| **Portkey** | Palo Alto Networks傘下のLLMOps統合AIゲートウェイ | 250超LLM対応、プロンプト管理・評価・ガードレール・MCP Gatewayが単一SaaSで完結 | 汎用APIゲートウェイとしての用途には不向き | AIアプリの開発速度とセキュリティ・可観測性を両立したい開発チーム・企業 |
| **OmniRoute** | MITライセンスのローカルファーストOSSゲートウェイ（v3.8.55系） | 400超プロバイダー、多段トークン圧縮、完全無料、66言語ドキュメント（日本語含む） | 商用SLAやSOC2/ISO27001非対応、利用規約リスク管理が必要 | 個人開発者や小中規模チームで、コストを抑えて多様なモデルを柔軟に束ねたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Kong AI Gatewayは、2026年9月のv2.0で従来のAPIゲートウェイから独立した専用AIランタイムへ移行し、さらに2026年12月のv2.4（AI Management 2.4）でIntelligent Routing、Cedarベースのポリシーエンジン、組織階層対応の予算統制、耐量子暗号（PQC）TLS 1.3を統合したことで、「マルチエージェント時代のエンタープライズAIコントロールプレーン」として確固たる地位を築きました。
* **推奨されるチームやプロジェクト**:
  * 全社規模で複数の生成AIアプリケーションや自律型エージェント、MCPサーバーを展開し、トークンコスト、アクセス権限、資格情報、コンプライアンスを一元的に管理・監査する必要がある大企業およびプラットフォームエンジニアリングチーム。
* **選択時のポイント**:
  * すでにKong GatewayやKubernetes（Gateway API）を運用している組織にとっては最も自然かつ強力な選択肢です。一方で、小規模プロジェクトや「手軽に複数のLLMを統一APIで叩きたい」という開発チームには、導入負荷やKonnect課金の複雑さが重くなりやすいため、LiteLLM、Portkey、OmniRouteなどの軽量・特化型ゲートウェイと比較検討することを推奨します。
