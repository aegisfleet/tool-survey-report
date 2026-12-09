---
title: Infisical 調査レポート
tool_name: Infisical
tool_reading: インフィジカル
category: セキュリティ
developer: Infisical, Inc.
official_site: https://infisical.com/
date: '2026-12-09'
last_updated: '2026-12-09'
tags:
  - オープンソース
  - セキュリティ
  - 開発者ツール
  - SaaS
  - DevOps
description: シークレット管理・KMS・PKI・特権アクセス管理（PAM）・AIエージェント向け認証基盤を統合したオープンソースのセキュリティプラットフォーム。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - DevOpsエンジニア
    - セキュリティチーム
  latest_highlight: 2026年10月に$40MのシリーズB資金調達を実施し、AIエージェント向けAgent VaultやMCP連携を強化
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 6
      reason: シークレット管理に加え、KMS・PKI・PAM・AIエージェント向け認証（Agent Vault / MCP）まで統合した包括的な機能性
    - point: 5
      reason: MITライセンスのOSSコアによるセルフホストとクラウドSaaSの双方で無料プランから利用可能な高い導入柔軟性
    - point: 5
      reason: SOC 2 Type II・ISO 27001・HIPAA準拠およびKMS階層暗号化・動的シークレットによる高いセキュリティ水準
    - point: 4
      reason: 33,000超のGitHubスターと高頻度リリースによる活発な開発体制、およびG2での高評価（4.8/5.0）
  minus_points:
    - point: -3
      reason: UIおよび公式ドキュメントが英語中心であり、日本語サポートが限定的
    - point: -2
      reason: セルフホスト時のPostgreSQL/Redis運用負荷、およびクラウド版のマシンアイデンティティ課金によるスケール時のコスト増
  summary: 優れた開発者体験（DX）とオープンソースの透明性を両立し、従来のVault代替からAIエージェント時代のアイデンティティ・シークレット基盤へと進化した有力プラットフォーム。
links:
  github: https://github.com/Infisical/infisical
  deepwiki: https://deepwiki.com/Infisical/infisical
  codewiki: https://codewiki.google/github.com/Infisical/infisical
  documentation: https://infisical.com/docs
relationships:
  related_tools:
    - Bitwarden
    - GitHub Secret Scanning
    - Secretlint
---

# **Infisical 調査レポート**

## **1. 基本情報**

* **ツール名**: Infisical
* **ツールの読み方**: インフィジカル
* **開発元**: Infisical, Inc.（2022年設立、米国サンフランシスコ拠点、Y Combinator W23出身）
* **公式サイト**: [https://infisical.com/](https://infisical.com/)
* **関連リンク**:
  * GitHub: [https://github.com/Infisical/infisical](https://github.com/Infisical/infisical)
  * DeepWiki: [https://deepwiki.com/Infisical/infisical](https://deepwiki.com/Infisical/infisical)
  * CodeWiki: [https://codewiki.google/github.com/Infisical/infisical](https://codewiki.google/github.com/Infisical/infisical)
  * ドキュメント: [https://infisical.com/docs](https://infisical.com/docs)
  * レビューサイト: [G2](https://www.g2.com/products/infisical/reviews)
* **カテゴリ**: セキュリティ
* **概要**: Infisicalは、アプリケーションの環境変数やAPIキー、データベース認証情報などのシークレットを一元管理し、開発環境・CI/CD・本番インフラへ安全に同期・注入するオープンソース（オープンコア）のセキュリティプラットフォームである。シークレット管理にとどまらず、KMS（鍵管理サービス）、PKI（証明書ライフサイクル管理）、PAM（特権アクセス管理）、シークレットスキャン、さらにはAIエージェント向けの認証・権限制御（Agent Vault / MCP連携）までを単一基盤として提供している。

## **2. 目的と主な利用シーン**

* **解決する課題**: `.env`ファイルのSlackやメールでの共有、ソースコードへの認証情報のハードコード、サービスごとに散在したAPIキー管理、静的・長期有効な認証情報による漏洩リスク、およびAIエージェントへ生クレデンシャルを直接渡すことによる権限過剰・悪用リスクを解消する。
* **想定利用者**: ソフトウェア開発者、DevOps / SREエンジニア、プラットフォームエンジニアリングチーム、情報セキュリティ部門。
* **利用シーン**:
  * ローカル開発環境における`.env`ファイルの置き換えとチーム間での環境変数の即時同期
  * GitHub ActionsやKubernetesクラスタへのシークレット自動注入・ローテーション
  * データベースやクラウドプロバイダーに対する短寿命（動的）シークレットの発行と自動失効
  * 社内CAの構築・X.509/TLS証明書の自動発行および更新管理（PKI）
  * コーディングエージェントや自律型AIエージェントに対する、生クレデンシャル非開示での安全な外部ツール・リソースアクセス制御

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者・管理者"]
    A["シークレット・アクセス権限を登録"]
    E["アプリケーション実行・結果確認"]
  end
  subgraph Infisical["Infisical (CLI / Operator / API)"]
    B["KMS階層で暗号化して保存"]
    D["認可検証後に復号・注入"]
  end
  subgraph Runtime["CI/CD・Kubernetes・AIエージェント"]
    C["マシンアイデンティティで認証要求"]
  end
  A --> B
  C -->|"トークン提示"| D
  B -->|"暗号化シークレット供給"| D
  D -->|"環境変数・K8s Secretとして注入"| E
```

* **代表的な流れ**: 開発者や管理者がInfisicalのダッシュボードまたはCLIからシークレットとアクセス権限を設定すると、KMS階層で暗号化されて保管される。実行時にはCI/CDパイプラインやKubernetes Operator、AIエージェントがマシンアイデンティティを用いて認証を行い、認可された環境のシークレットのみが復号・注入されてアプリケーションが動作する。

## **3. 主要機能**

* **シークレット管理・バージョニング**: プロジェクトおよび環境（`dev` / `staging` / `prod`等）ごとにシークレットを階層管理し、変更履歴のバージョニング、ポイントインタイムリカバリ（PITR）、シークレット参照・上書き機能を提供する。
* **動的シークレット（Dynamic Secrets）**: PostgreSQL、MySQL、Redis、AWS IAMなどの認証情報をリクエストごとにオンデマンドで生成し、指定したTTL（有効期限）経過後に自動で失効させる。
* **シークレットローテーションと即時同期**: 外部サービスのAPIキーやDBパスワードをスケジュールに従って自動ローテーションし、100以上の外部連携先（AWS、Vercel、GitHub Actions、Kubernetes等）へ即時同期する。
* **シークレットスキャン（Secret Scanning）**: Gitリポジトリのコミットやプルリクエストを監視し、APIキーや秘密鍵の誤コミットをリアルタイムで検知・アラート通知する。
* **統合KMS（Key Management Service）**: 暗号化・復号・デジタル署名・MAC生成をAPI経由で提供する。エクスポート不可ポリシー（`Allow Export: false`）やKMIPプロトコル、セルフホスト時のHSM連携にも対応する。
* **PKI・証明書ライフサイクル管理**: 内部認証局（CA）を構築し、X.509/TLS証明書の発行・更新・失効・承認ワークフローを一元的に自動化する。
* **特権アクセス管理（PAM）**: Infisical GatewayおよびSSHリバーストンネルを用い、短寿命の証明書ベース認証によるサーバー・データベース・Kubernetes・RedisへのJust-in-Time（JIT）アクセス制御とセッション記録を提供する。
* **AIエージェント向けセキュリティ（Agent Vault / MCP）**: Model Context Protocol（MCP）やマシンアイデンティティを活用し、AIエージェントに生クレデンシャルを渡すことなくツール実行やリソースアクセスを認可・監査する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クラウド完結型SaaS（Infisical Cloud：共有クラウド／専用クラウド）および完全セルフホスト型（Docker / Docker Compose / Kubernetes Helmチャート）の双方に対応するクライアント・サーバー型アーキテクチャを採用している。バックエンドはPostgreSQL（永続データ）とRedis（キャッシュ・キュー・イベント処理）を基盤とする。
* **主要コンポーネントとデータフロー**:
  * クライアント層（Web UI、Infisical CLI、各種言語SDK、Kubernetes Operator）はTLS通信でInfisicalサーバーのREST API / SSEエンドポイントと通信する。
  * 各プロジェクトには固有の**ワークスペース鍵（Workspace Key）**が割り当てられ、個々のシークレット値は対称暗号で保護される。ワークスペース鍵自体はInfisicalネイティブKMSまたは外部KMS（AWS KMS、GCP KMS等）の階層によって暗号化管理される。
  * セルフホストやゼロ知識構成を選択した場合、クライアント側で導出した鍵を用いてローカルで暗号化してからサーバーへ送信する構成も選択可能であり、バックエンド侵害時の平文漏洩を防ぐ。

```mermaid
flowchart LR
  subgraph ClientLayer["クライアント層"]
    UI["Webダッシュボード"]
    CLI["Infisical CLI / SDK"]
    K8s["Kubernetes Operator"]
  end
  subgraph CoreServer["Infisical コアサーバー"]
    API["API・認証認可 (RBAC / ABAC)"]
    KMS["統合KMS / PKI / PAMエンジン"]
    SSE["SSEリアルタイム通知"]
  end
  subgraph StorageLayer["データ・外部連携層"]
    PG[("PostgreSQL (暗号化済みシークレット)")]
    RD[("Redis (キャッシュ・イベント)")]
    Ext["外部KMS / HSM / クラウド環境"]
  end
  UI -->|"TLS通信"| API
  CLI -->|"TLS通信"| API
  K8s -->|"TLS通信"| API
  API --> KMS
  API --> SSE
  KMS --> PG
  API --> RD
  KMS -->|"鍵暗号化・同期"| Ext
```

* **特筆すべき要素技術**:
  * **マシンアイデンティティ認証**: Universal Auth、Kubernetes Auth、AWS/GCP/Azure IAM Auth、OIDCなど多様なマシン間認証方式をサポート。
  * **Server-Sent Events（SSE）**: シークレットの作成・更新・削除イベントをポーリングなしでリアルタイム購読可能。
  * **Infisical Gateway & SSHリバーストンネル**: プライベートネットワーク内のリソースへ安全に接続するためのトンネル機構と短寿命証明書認証。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Infisical Cloudを利用する場合：ブラウザとアカウント登録（無料プランはクレジットカード不要）。
  * CLIを利用する場合：Node.js環境（npm経由）またはHomebrew / apt / apk等のパッケージマネージャー。
  * セルフホストする場合：Docker / Docker Compose、またはKubernetesクラスタ（PostgreSQLとRedisが必要）。
* **インストール/導入**:

  ```bash
  # npmを使用したInfisical CLIのグローバルインストール
  npm install -g @infisical/cli

  # macOS (Homebrew) の場合
  brew install infisical/get-cli/infisical
  ```

* **初期設定**:
  * `infisical login` でクラウドまたはセルフホストインスタンスへ認証する。
  * 対象リポジトリのルートディレクトリで `infisical init` を実行し、Infisical上のプロジェクトとローカル環境を紐付ける（`.infisical.json` が生成される）。
  * CI/CDや本番サーバーから利用する場合は、ダッシュボードでMachine Identity（Universal Auth等）を作成し、環境変数 `INFISICAL_CLIENT_ID` と `INFISICAL_CLIENT_SECRET` を設定する。
* **クイックスタート**:

  ```bash
  # 開発環境（dev）のシークレットを環境変数として注入し、アプリケーションを起動
  infisical run --env=dev -- node index.js
  ```

  Node.js SDK（`@infisical/sdk`）を用いてコード内から直接取得する場合の例：

  ```javascript
  import { InfisicalSDKClient } from '@infisical/sdk';

  const client = new InfisicalSDKClient({
    host: "https://app.infisical.com"
  });

  await client.auth().universalAuth.login({
    clientId: process.env.INFISICAL_CLIENT_ID,
    clientSecret: process.env.INFISICAL_CLIENT_SECRET,
  });

  const secret = await client.secrets().getSecret({
    environment: "dev",
    projectId: "<YOUR_PROJECT_ID>",
    secretKey: "DATABASE_URL"
  });
  ```

## **6. 特徴・強み (Pros)**

* **優れた開発者体験（DX）と導入の容易さ**: HashiCorp Vaultのような複雑なクラスタ運用やアンシール（Unseal）作業が不要で、モダンなWeb UIと直感的なCLI（`infisical run`）により数分で導入できる。
* **OSSコアと高いデプロイ柔軟性**: MITライセンスのオープンコアモデルを採用しており、コードの監査が可能であるほか、DockerやHelmを用いて自社インフラへ無料でセルフホストできる。
* **シークレット管理を超えた統合プラットフォーム**: 静的シークレットだけでなく、動的シークレット、KMS、PKI、PAM、シークレットスキャン、AIエージェント向けAgent Vaultまで1つのツールに統合されており、セキュリティツールの乱立を防げる。
* **100以上のネイティブ連携とKubernetes親和性**: GitHub Actions、Vercel、AWS、GCP、Terraform、Kubernetes Operator（`InfisicalStaticSecret`等のCRD）とシームレスに連携する。

## **7. 弱み・注意点 (Cons)**

* **日本語対応が限定的**: 管理画面（Web UI）、CLIメッセージ、公式ドキュメント、サポート窓口はいずれも英語が中心であり、日本語での公式リソースは整備されていない。
* **クラウド版のアイデンティティ課金体系**: クラウド版は人間ユーザーだけでなく、CIパイプラインやサービスアカウント、AIエージェントなどの「マシンアイデンティティ」も課金対象（1アイデンティティ単位）となるため、マイクロサービスやエージェント数が急増するとコストが膨らみやすい。
* **セルフホスト時のインフラ運用負荷**: セルフホスト自体は無料だが、本番運用においてはPostgreSQLのレプリケーション、Redis、バックアップ、バージョンアップの運用を自社チームで担う必要がある。また、SAML SSOや高度な承認ワークフロー等のエンタープライズ機能は有償ライセンスが必要となる。

## **8. 料金プラン**

Infisical Cloud（Secrets Management）は「アイデンティティ（人間ユーザーおよびマシンアイデンティティ）」単位の課金体系を採用している（2026年12月時点）。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | 無料 | 最大5アイデンティティ、プロジェクト数無制限、100以上の外部連携、シークレット共有・参照・上書き、2FA |
| **Pro** | $20/アイデンティティ/月（年払い）<br>$23/アイデンティティ/月（月払い） | アイデンティティ数無制限、RBACアクセス制御、シークレットローテーション、SAML SSO、監査ログ保持30日、PITR |
| **Advanced** | $40/アイデンティティ/月（年払い）<br>$46/アイデンティティ/月（月払い） | 動的シークレット、カスタムロール、高レート制限、SOC 2 Type IIアクセス、監査ログ保持90日 |
| **Enterprise** | 要問い合わせ | SCIMプロビジョニング、LDAP、承認ワークフロー、KMIP、SLA 99.99%、カスタムレート制限 |

* **課金体系**: アイデンティティ数（人間＋マシンアイデンティティ）に基づく従量・月額課金。PKI（1 CA・最大10証明書まで無料）やPAM（Proプランで$20〜$22/ユーザー/月相当）などのモジュール別プランも提供されている。セルフホスト（OSSコア）は無料。
* **無料トライアル**: Freeプランが期間無制限で利用可能なほか、有料プランやエンタープライズ機能の検証用トライアルを提供。

## **9. 導入実績・事例**

* **導入企業**: LG、Wise、Hugging Face、Greptile、米国政府機関（US Government）など、スタートアップからFortune 500企業まで1,300以上の組織が導入している。
* **導入事例**:
  * **AIスタートアップ・テック企業（Hugging Face, Greptile等）**: 急成長する開発チームやAIワークロードにおいて、散在していた環境変数やAPIキーの統合管理、および開発者オンボーディングの高速化を実現。
  * **エンタープライズ・金融（LG, Wise等）**: 厳格なコンプライアンス要件（SOC 2 / ISO 27001等）の下で、監査ログの完全追跡と最小権限のアクセス制御（RBAC）を徹底。
* **対象業界**: AI・SaaSスタートアップ、フィンテック、エンタープライズIT、公共機関など、クラウドネイティブ開発を行う幅広い組織。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://infisical.com/docs](https://infisical.com/docs)）が非常に充実しており、CLI・各言語SDK・Kubernetes・セルフホスト手順まで体系的に網羅されている（英語）。
* **コミュニティ**: GitHub Discussions / Issues（33,000超のスター）および公式Slackコミュニティが存在し、開発者同士やメンテナーとの活発な情報交換が行われている。
* **公式サポート**: プランに応じたサポートを提供。Enterpriseプランでは専任サポートやSLA（99.99%）が用意されている。対応言語は原則英語。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 包括的なREST APIおよびリアルタイム通知用のSSE（Server-Sent Events）を提供。OpenAPI仕様に基づくドキュメントが公開されている。
* **外部サービス連携**:
  * **CI/CD・Git**: GitHub Actions、GitLab CI、CircleCI、Bitbucket、Jenkins
  * **クラウド・ホスティング**: AWS（Secrets Manager / Parameter Store / IAM）、GCP、Azure、Vercel、Netlify、Cloudflare、Fly.io、Railway
  * **インフラ・コンテナ**: Kubernetes（Secrets Operator）、Docker、Terraform（公式Provider）、Ansible
  * **ID基盤・通知**: Okta、Google Workspace、Microsoft Entra ID（旧Azure AD）、Slack、PagerDuty

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Node.js / TypeScript (Next.js等)** | ◎ | 公式SDK（`@infisical/sdk`）とCLI注入（`infisical run`）の双方が充実し、導入が極めて容易 | SDK利用時はNode.js 20以上が推奨される |
| **Python (Django / FastAPI等)** | ◎ | 公式SDK（`infisicalsdk`）が提供されており、動的シークレットやフォルダ取得にネイティブ対応 | 旧SDKからの移行時はAPI変更点に注意が必要 |
| **Go** | ◎ | 公式Go SDK（`github.com/infisical/go-sdk`）によりバックエンドサービスやCLIツールへ直接組み込み可能 | 特になし |
| **Kubernetes / Helm** | ◎ | 公式Secrets OperatorとHelmチャートにより、`InfisicalStaticSecret`等を通じた自動同期が可能 | 複雑なマルチクラスタ構成ではCRD設計の学習が必要 |
| **Terraform / IaC** | ◎ | 公式Terraform Providerが提供されており、シークレットやプロジェクト権限自体をコード管理可能 | Stateファイル内のシークレット取り扱いに注意が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: SAML 2.0 SSO、OIDC、SCIMプロビジョニング（Enterprise）、LDAP、二段階認証（2FA）、およびWebAuthnによるパスワードレスログインに対応。マシン間認証にはUniversal AuthやクラウドIAM認証を採用。
* **データ管理**: 転送時（TLS）および保管時（KMS階層＋対称暗号）の暗号化を標準実装。AWS KMSやGCP KMS、セルフホスト時のHSMをルート鍵として利用可能で、クラウド版は共有クラウド・専用クラウド・BYOC/セルフホストからデータ保管形態を選択できる。
* **準拠規格**: **SOC 2 Type II**、**ISO 27001**、**HIPAA**に準拠しており、Trust Centerを通じて監査レポートやブリッジレターを開示している。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: モダンで視認性の高いWebダッシュボードを備えており、環境別（dev/staging/prod）のシークレット比較や差分確認、アクセス権限の設定が直感的に行える。エンジニア以外のセキュリティ担当者にも扱いやすい設計となっている。
* **学習コスト**: 基本的なシークレット管理とCLIによる環境変数注入は数十分程度で習得でき、学習コストは低い。一方、動的シークレット、PKI（内部CA設計）、PAM（Gateway・SSHリバーストンネル）、Kubernetes Operatorの高度な構成を使いこなすには、インフラ・セキュリティの基礎知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **マシンアイデンティティの活用**: CI/CDや本番アプリケーションでは個人ユーザーのトークンを使い回さず、環境ごとに最小権限（Least Privilege）を付与したMachine Identity（Universal AuthやOIDC/Kubernetes Auth）を割り当てる。
  * **シークレット参照と共通化**: 複数環境で共通する設定や接続文字列の組み立てにはSecret References機能を活用し、重複登録による更新漏れを防ぐ。
  * **AIエージェントへのAgent Vault適用**: 自律型AIエージェントにAPIキーを直接プロンプトや環境変数で渡さず、Agent VaultおよびMCP経由で権限を限定した仲介アクセスを行う。
* **陥りやすい罠 (Antipatterns)**:
  * **`.infisical.json` やローカルキャッシュの誤扱い**: `infisical init` で生成されるプロジェクトID設定以外の認証トークン等を誤ってリポジトリへコミットしないよう、シークレットスキャンを併用する。
  * **セルフホスト時のKMSルート鍵・DBバックアップ漏れ**: セルフホスト環境でPostgreSQLのみをバックアップし、暗号化ルート鍵（またはKMS設定）の保全を怠るとシークレットの復号が不可能になるリスクがある。
  * **開発・本番環境の権限分離不足**: 開発者が本番環境（`prod`）のシークレットを無制限に閲覧できる状態のまま運用すると、ローカル端末侵害時の影響範囲が拡大する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Reddit（`r/devops`）、Hacker News、PeerSpot（注：2026年時点でCapterraには有効な評価スコアが掲載されていない）
* **総合評価**: **4.8 / 5.0**（G2）
* **ポジティブな評価**:
  * 「HashiCorp Vaultと比べてUIが圧倒的にクリーンで直感的。専任のセキュリティチームがいなくてもすぐに運用に乗せられた」（G2 / Redditより要約）
  * 「`.env`ファイルの管理から解放され、CLIやKubernetes、GitHub Actionsへの同期がスムーズで開発者のオンボーディング時間が大幅に短縮された」（G2より要約）
  * 「MITライセンスのオープンコアでセルフホストできる安心感があり、かつPKIや動的シークレットまで機能が揃っている」（開発者フォーラムより要約）
* **ネガティブな評価 / 改善要望**:
  * 「クラウド版はチームやマシンアイデンティティが増えると上位プランや従量コストが急に高くなるケースがある」（Hacker News等より要約）
  * 「セルフホストする場合はPostgreSQLやRedisの冗長化・バックアップ・アップグレードを自社で保守する手間がかかる」（技術ブログ・レビューより要約）
  * 「複雑なKubernetes/Helm構成でシークレットを配信する際、一部エッジケースで独自のワークアラウンドが必要になることがあった」（G2より要約）
* **特徴的なユースケース**: 従来の`.env`代替にとどまらず、多数のマイクロサービスやCI/CDランナー、さらには社内AIエージェントのクレデンシャルを一元統制する「統合アイデンティティ基盤」としての採用が増えている。

## **16. 直近半年のアップデート情報**

* **2026-12-04**: プラットフォーム最新版 `v0.167.23` をリリース。Machine Identityログインへの組織プラン別書き込み制限の適用、MCPツールの拡張（インポートツール・陳腐化シークレット検出ツール追加）、PKIのADCSコネクタにおけるKerberos認証専用サポート、PAMのSlack DM承認リクエスト通知などを順次実装。
* **2026-12**: Infisical Cloud上のアクティブなAIエージェント利用数が前年比174倍に増加した年次動向レポートを公開し、MCPツール連携とランタイムポリシー強制の強化を発表。
* **2026-10**: Elad Gil主導（Y Combinator、Gradient Ventures等参加）で評価額6億ドル・**4,000万ドル（$40M）のシリーズB資金調達**を発表。AIエージェント時代に生クレデンシャルを渡さず操作権限を制御する「**Agent Vault**」の展開と、1,300超の導入組織・30,000超のGitHubスター達成を公表。
* **2026年後半（継続アップデート）**: Unix/Linux・Windowsローカルアカウント・OpenRouter等への自動シークレットローテーション対応拡大、Kubernetes/Redis向けJust-in-Time PAM強化、WebAuthnによるパスワードレスログイン、SSEによるリアルタイムイベント購読機能を提供。

（出典: [Infisical GitHub Releases](https://github.com/Infisical/infisical/releases) / [Infisical Official Blog](https://infisical.com/blog)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Infisical | HashiCorp Vault | Doppler | AWS Secrets Manager | Bitwarden (Secrets Manager) |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | シークレット管理・環境同期 | ◎<br><small>UI/CLIと100+連携で即時同期</small> | ◯<br><small>標準対応だが同期は工夫が必要</small> | ◎<br><small>SaaS連携とDXが非常に高い</small> | ◯<br><small>AWSサービス内連携に特化</small> | ◯<br><small>開発者向けAPI/CLIを提供</small> |
| **高度セキュリティ** | 動的シークレット・PKI・PAM | ◎<br><small>動的鍵・PKI・PAM・Agent Vault統合</small> | ◎<br><small>動的シークレット・PKIの業界標準</small> | △<br><small>静的シークレット同期が中心</small> | △<br><small>RDS等のローテーションに対応</small> | ×<br><small>静的シークレット保管が中心</small> |
| **運用・展開** | セルフホスト対応 (OSS) | ◎<br><small>MITコアでDocker/K8s構築可</small> | ◯<br><small>BSLライセンス（Community版あり）</small> | ×<br><small>標準はSaaSのみ（高額Enterprise限定）</small> | ×<br><small>AWSマネージド専用</small> | ◎<br><small>OSS・セルフホスト対応</small> |
| **AI時代対応** | AIエージェント / MCP連携 | ◎<br><small>Agent Vault・MCPネイティブ対応</small> | △<br><small>汎用API/OIDC経由での構築が必要</small> | △<br><small>汎用CLI/API経由での利用</small> | △<br><small>IAMロール経由での利用</small> | △<br><small>マシンアカウントAPI経由で利用</small> |
| **エンタープライズ** | SAML SSO / 監査ログ | ◯<br><small>Pro/Enterpriseプランで対応</small> | ◎<br><small>エンタープライズ標準で高機能</small> | ◯<br><small>Team/Enterpriseプランで対応</small> | ◎<br><small>AWS IAM / CloudTrail統合</small> | ◯<br><small>Enterpriseプランで対応</small> |
| **非機能要件** | 日本語対応 | △<br><small>UI・ドキュメントとも英語中心</small> | △<br><small>公式ドキュメントは英語中心</small> | △<br><small>UI・ドキュメントとも英語中心</small> | ◎<br><small>コンソール・ドキュメントとも日本語対応</small> | ◯<br><small>パスワード管理UIは日本語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Infisical** | OSSコアの統合シークレット・アイデンティティ管理基盤 | 優れたDX、セルフホストの自由度、KMS/PKI/PAM/AIエージェント対応まで網羅 | 英語中心のUI、クラウド版のマシンアイデンティティ課金 | - |
| **HashiCorp Vault** | 大規模インフラ向けシークレット管理のデファクトスタンダード | 成熟した動的シークレットエンジン、Terraform連携、実績 | 高い運用負荷（Unseal/HA管理）、急峻な学習曲線、BSLライセンス | 専任のプラットフォームチームがあり、複雑なオンプレ・マルチクラウドの動的認証基盤を構築したい場合 |
| **Doppler** | 開発者体験（DX）に特化したクラウド型シークレット同期SaaS | ゼロ運用で即座に導入可能、洗練されたUIとプラットフォーム同期 | セルフホストが実質Enterprise限定、PKIやPAM等の周辺機能は限定的 | インフラ運用を一切行わず、クラウドSaaS上でシンプルに環境変数同期だけを行いたい場合 |
| **AWS Secrets Manager** | AWSネイティブのフルマネージド・シークレット保管サービス | AWS IAM・Lambda・RDSとの完全統合、日本語ドキュメント充実 | マルチクラウド・ローカル開発のDXが弱い、シークレット数＋APIコール課金 | ワークロードが完全にAWS内に閉じており、AWS標準のIAM統制のみで完結させたい場合 |
| **Bitwarden (Secrets Manager)** | ゼロ知識暗号化パスワード管理で有名なBitwardenの開発者向け機能 | 個人・企業向けパスワード管理と同一プラットフォームで運用可能、高い透明性 | 動的シークレット・PKI・PAM・AIエージェント特化機能は未成熟 | すでに社内でパスワード管理としてBitwardenを導入しており、簡易的なシークレット管理も統合したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Infisicalは、従来の「HashiCorp Vaultは重厚すぎて運用が大変だが、DopplerのようなSaaS専業ツールはセルフホストできない」という開発現場のジレンマを見事に解消したプラットフォームである。さらに2026年に入り、KMS・PKI・PAMといったエンタープライズ基盤の拡充に加え、AIエージェント向けのAgent VaultやMCP連携へいち早く踏み込んだことで、現代のDevSecOpsにおける非常に競争力の高い選択肢となっている。
* **推奨されるチームやプロジェクト**:
  * `.env`ファイルの手動共有から脱却し、CI/CDやKubernetesへ安全にシークレットを統合したいスタートアップ〜中堅・大規模開発チーム
  * データを自社インフラ内に留めたい（セルフホスト要件がある）が、Vaultの構築・保守コストは避けたい組織
  * 社内で複数のAIエージェントやMCPツールを運用し、エージェントへのクレデンシャル露出を統制したいチーム
* **選択時のポイント**:
  * AWS完結の環境であればAWS Secrets Manager、すでに大規模なVault運用ノウハウがある場合はHashiCorp Vaultが依然として有力だが、**「オープンソースの透明性」「モダンな開発者体験」「シークレット〜PKI/PAM〜AIエージェントまでの一元管理」**を重視する場合、Infisicalが最有力候補となる。導入前には、クラウド版のマシンアイデンティティ数に応じたコスト試算、またはセルフホスト時のDB保守体制を事前に確認しておくことが推奨される。
