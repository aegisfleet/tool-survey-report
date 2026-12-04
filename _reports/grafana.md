---
title: Grafana 調査レポート
tool_name: Grafana
tool_reading: グラファナ
category: オブザーバビリティ/APM
developer: Grafana Labs
official_site: https://grafana.com/
date: '2026-03-01'
last_updated: '2026-12-04'
tags:
  - オープンソース
  - SaaS
  - ダッシュボード
  - 可視化
  - 監視
description: メトリクス、ログ、トレースをどこからでもクエリ、可視化、アラート通知できる、オープンな可観測性プラットフォーム
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - DevOpsエンジニア
    - SRE
    - データアナリスト
  latest_highlight: 2026年10月〜11月にGrafana 13.3（大規模UI刷新プレビュー・Notebooks・クロスダッシュボード変数等）およびパッチ13.3.2をリリース
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 5
      reason: オープンソースであり、無料でも非常に高度な可視化が可能
    - point: 5
      reason: あらゆるデータソース（Prometheus, CloudWatch, SQL等）と接続できる柔軟性
    - point: 3
      reason: 活発なコミュニティと豊富なプラグインエコシステム
    - point: 2
      reason: Grafana AssistantやNotebooks、Git Syncによるダッシュボード構築・運用・共有の効率化
  minus_points:
    - point: 0
      reason: ''
  summary: 可視化ツールのデファクトスタンダードであり、データソースを選ばない柔軟性と強力な表現力、GitOpsやAI支援機能を備える。
links:
  github: https://github.com/grafana/grafana
  deepwiki: https://deepwiki.com/grafana/grafana
  codewiki: https://codewiki.google/github.com/grafana/grafana
  documentation: https://grafana.com/docs/grafana/latest/
relationships:
  related_tools:
    - Kibana
    - Datadog
    - Splunk
    - Kubernetes
    - Splunk AppDynamics
    - New Relic
    - Sentry
---

# **Grafana 調査レポート**

## **1. 基本情報**

* **ツール名**: Grafana
* **ツールの読み方**: グラファナ
* **開発元**: Grafana Labs
* **公式サイト**: [https://grafana.com/](https://grafana.com/)
* **関連リンク**:
  * GitHub: [https://github.com/grafana/grafana](https://github.com/grafana/grafana)
  * DeepWiki: [https://deepwiki.com/grafana/grafana](https://deepwiki.com/grafana/grafana)
  * CodeWiki: [https://codewiki.google/github.com/grafana/grafana](https://codewiki.google/github.com/grafana/grafana)
  * ドキュメント: [https://grafana.com/docs/grafana/latest/](https://grafana.com/docs/grafana/latest/)
* **カテゴリ**: オブザーバビリティ/APM
* **概要**: Grafanaは、あらゆる場所に保存されているメトリクス、ログ、トレースをクエリ、可視化、アラート通知、探索するためのオープンソースのプラットフォームです。時系列データの可視化に特化しており、Prometheus、Loki、Elasticsearch、InfluxDB、PostgreSQLなど、多様なデータソースを単一のダッシュボードに統合して表示できます。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 複数の監視ツールやデータベースに散在するデータのサイロ化
  * 複雑なメトリクスデータの直感的な可視化と共有
  * インフラからアプリケーションまでの統一的な可観測性の確保
* **想定利用者**:
  * DevOpsエンジニア / SRE
  * インフラエンジニア
  * アプリケーション開発者
  * データアナリスト
* **利用シーン**:
  * **インフラ監視**: サーバー（CPU、メモリ、ディスク）やネットワークの状態をリアルタイムで監視。
  * **アプリケーションモニタリング**: マイクロサービスのレイテンシ、エラー率、スループットを可視化。
  * **ビジネスBI**: SQLデータベースと連携し、ビジネスKPI（売上、ユーザー数など）を表示。
  * **ホームラボ/IoT**: Raspberry Piやスマートホームデバイスのセンサーデータを可視化（個人利用でも人気）。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー (SRE・開発者)"]
    A["ダッシュボード表示・クエリ実行"]
    E["可視化確認・調査結果の共有 (Notebooks)"]
  end
  subgraph Grafana["Grafana (UI・バックエンド)"]
    B["リクエスト受信・認証認可"]
    D["データ変換・アラート評価・描画"]
  end
  subgraph DataSource["データソース (Prometheus・Loki・SQL等)"]
    C["時系列メトリクス・ログ・トレース検索"]
  end
  subgraph External["外部連携 (Git・Slack・PagerDuty)"]
    F["Git Sync同期・アラート通知送信"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  D --> F
```

* **代表的な流れ**: ユーザーがダッシュボードやExplore画面からクエリを実行すると、Grafanaバックエンドが認証・認可を行った上で各データソースへクエリをプロキシします。返却されたデータはTransformationやアラートエンジンで処理されてブラウザ上に描画され、必要に応じてGit Syncによるバージョン管理や外部ツールへのアラート通知が行われます。

## **3. 主要機能**

* **ダッシュボードと可視化**: ヒートマップ、ヒストグラム、グラフ、ジオマップなど豊富なパネルを提供。Grafana 13シリーズでは、コンテキストに応じて動的に適応するDynamic Dashboards（GA）、組織・フォルダ単位で変数を共有できるクロスダッシュボード変数（v13.3 Public Preview）、大幅なUI刷新（v13.3 Public Preview）などが導入されています。
* **Git Sync（双方向GitOps）**: Grafana 13.0で一般提供（GA）され、GitHub/GitLab/Bitbucket等とダッシュボード・フォルダを直接同期可能。v13.1では署名付きコミット（GPG/SSH/S/MIME）やルートレベル同期、UIからのインポートにも対応し、v13.3ではフォルダ内Markdownのタブ表示・Mermaid描画にも対応しました。
* **AIアシスタント (Grafana Assistant)**: AIを活用してダッシュボード構築や調査を支援。ダッシュボード構築前の計画レビュー（v13.3 Public Preview）、変更のワンクリックUndo（v13.3 GA）、Snowflake/Jira/Dynatrace等の外部データソースへの直接クエリ（v13.1）が可能です。
* **Notebooks（調査ノートの共有）**: Grafana 13.3（Public Preview）で導入。ダッシュボードパネル、Exploreクエリ、Grafana Assistantの調査結果を1つの編集可能なノートブックにまとめ、チームメンバーと知見を共有できます。
* **SQL Expressions & Saved Queries**: 複数クエリの結果を標準SQLで結合・変換できるSQL Expressions（v13.0）や、再利用可能なクエリをコマンドパレット検索・Terraform管理できるSaved Queries（v13.2 GA）を備えます。
* **プラグインアーキテクチャ**: データソースプラグインとパネルプラグインにより、接続先と表現方法を柔軟に拡張可能。
* **アラート機能（Unified Alerting）**: 複数のデータソースにまたがるアラート条件を一元管理し、Slack、PagerDuty、Emailなどに通知。Alertmanager設定のインポートやAlert Advisor（v13.3 Public Preview）によるルール品質管理も利用可能です。
* **データ探索 (Explore) と Transformation**: ダッシュボードを作成せずにアドホックな深掘り分析が可能。クエリ結果に対してリネーム、集計、結合などの加工をUI上で適用でき、v13.3では静的refIdにより変換チェーンの安定性も向上しました。

## **4. 動作原理・システム構成**

```mermaid
flowchart LR
  subgraph Client["クライアント層"]
    Browser["Webブラウザ (TypeScript / React UI)"]
  end
  subgraph Server["Grafanaサーバー層 (Go単一バイナリ)"]
    API["HTTP API・認証・プロキシ"]
    Alert["Unified Alertingエンジン"]
    PluginHost["プラグインホスト (gRPC)"]
    MetaDB[("メタデータDB (SQLite / PostgreSQL)")]
  end
  subgraph Sources["外部データソース層"]
    Prom["Prometheus / Mimir (メトリクス)"]
    Loki["Loki (ログ)"]
    Tempo["Tempo (トレース)"]
    OtherDS["CloudWatch / SQL / BigQuery等"]
  end
  subgraph Ops["運用・外部連携層"]
    Git["Gitリポジトリ (Git Sync / Terraform)"]
    Notify["通知先 (Slack / PagerDuty)"]
  end

  Browser -->|"REST API / WebSocket"| API
  API --> MetaDB
  API --> PluginHost
  PluginHost -->|"クエリ実行"| Prom
  PluginHost -->|"クエリ実行"| Loki
  PluginHost -->|"クエリ実行"| Tempo
  PluginHost -->|"クエリ実行"| OtherDS
  API --> Alert
  Alert -->|"通知送信"| Notify
  Git -->|"プロビジョニング / 双方向同期"| API
```

* **アーキテクチャ**: フロントエンド（TypeScript / React）とバックエンド（Go製の単一バイナリサーバー）で構成されるクライアント・サーバー型アーキテクチャです。OSS版はオンプレミスやコンテナ上でセルフホストでき、Grafana Cloudはマルチテナント型マネージドSaaSとして提供されます。
* **主要コンポーネントとデータフロー**:
  * **データ非保持（ステートレスな可視化層）**: Grafana自体は時系列メトリクスやログ本体を保存せず、バックエンドがセキュアプロキシとして外部データソース（Prometheus、Mimir、Loki、Tempo、SQL等）へクエリを中継します。
  * **メタデータDB**: ダッシュボード定義（JSON）、ユーザー、権限、アラートルールなどの設定状態は、デフォルトの組み込みSQLite（単一ノード向け）または外部のPostgreSQL / MySQL（本番・Active-Active HA構成向け）に永続化されます。
  * **GitOps / プロビジョニング**: Dashboards API v2およびGit Syncにより、ダッシュボードやフォルダの定義をGitリポジトリと双方向同期し、コードとして管理できます。
* **特筆すべき要素技術**:
  * **gRPCプラグインシステム**: バックエンドデータソースプラグインはgRPCを介して独立プロセスとして通信・実行され、セキュリティと拡張性を両立しています。
  * **最新認証・レンダリング基盤**: Grafana 13.0以降ではレンダリング認証がJWTベースへ移行し（レガシーImage Rendererプラグインは廃止）、Grafana Cloudではv13.2からBigQuery/Google Cloud Monitoring向けにOIDCトークン交換を用いたGoogle Workload Identity Federation（WIF）に対応しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Linux（Debian / Ubuntu等）、macOS、Windows、またはDocker実行環境
  * インターネット接続（パッケージ取得時）
* **インストール/導入**:

  ```bash
  # Dockerで手軽に起動する場合（推奨）
  docker run -d -p 3000:3000 --name=grafana grafana/grafana-oss

  # Debian / Ubuntu でパッケージ導入する場合
  sudo apt-get install -y apt-transport-https wget gnupg
  sudo apt-get install grafana
  ```

* **初期設定**:
  * パッケージ導入後は `systemd` でサービスを起動・有効化する（Dockerの場合は起動時点で稼働）。
* **クイックスタート**:

  ```bash
  # Grafanaサーバーの起動（systemd利用時）
  sudo systemctl start grafana-server
  ```

  * 起動後、ブラウザで `http://localhost:3000` にアクセス
  * デフォルトの初期ログイン情報は `admin` / `admin`（初回ログイン時にパスワード変更を求められます）

## **6. 特徴・強み (Pros)**

* **圧倒的な柔軟性とデータソース対応**: 特定のベンダーにロックインされず、既存のあらゆるデータベースや監視ツール（Prometheus、AWS CloudWatch、Azure Monitor、Google Cloud Monitoring、SQLなど）と接続できる。
* **強力なコミュニティとエコシステム**: 世界中で広く使われており、公式・コミュニティ製のダッシュボードテンプレートやプラグインが数千種類公開されている。
* **オープンソースとコスト効率**: OSS版（AGPLv3）は無料で使用でき、自社サーバーで運用可能。クラウド版（Grafana Cloud）も無料枠が充実している。
* **進化し続けるUI・AI・GitOps機能**: Dynamic Dashboards、Git Sync、Notebooks、Grafana Assistantなど、モダンな運用ワークフローに即した機能が継続的に強化されている。

## **7. 弱み・注意点 (Cons)**

* **データストア機能は持たない**: Grafana自体はメトリクスやログを保存しない（可視化・クエリ層のみ）。別途Prometheus/Mimir/Lokiなどのデータソースを用意・運用する必要がある（Grafana Cloud等のマネージドサービスを除く）。
* **設定・クエリの学習コスト**: 自由度が高い反面、高度な可視化には各データソース固有のクエリ言語（PromQL、LogQLなど）の理解が必要。
* **バージョンアップ時の破壊的変更**: リリースサイクルが速く、メジャーアップデート（例: Grafana 13でのレガシーImage Renderer廃止等）に伴い、プラグイン互換性や設定の確認が求められる場合がある。
* **日本語対応**: 管理画面の一部は日本語化されているが、公式ドキュメントや最新機能のUI・コミュニティリソースは英語が中心。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **Grafana OSS** | 無料 | セルフホスト（AGPLv3）。コア機能・可視化機能がすべて利用可能。運用は自社負担。 |
| **Grafana Cloud Free** | 無料 | クレカ不要。最大3アクティブユーザー、10,000アクティブシリーズ、50GBログ・トレース・プロファイル、14日間データ保持、Grafana Assistant利用可。 |
| **Grafana Cloud Pro** | $19/月〜 + 従量課金 | 基本料に10kシリーズ・3ユーザー等を含む。超過メトリクスは$6.50/1,000シリーズ〜、追加ユーザー$8/月〜。メトリクス13ヶ月・ログ30日保持、8x5メールサポート。 |
| **Grafana Cloud Enterprise / Advanced** | $25,000/年〜（年間契約） | 大規模組織向け。ボリュームディスカウント、カスタム保持期間、24/7サポート、BYOC/Federal展開、高度なセキュリティ対応。 |
| **Grafana Enterprise (Self-hosted)** | 要問い合わせ | セルフホスト版にエンタープライズ機能（高度なRBAC、監査ログ、データソース権限管理、Saved Queries等）を追加。 |

* **課金体系**: クラウド版は基本料金に加え、アクティブシリーズ数・ログ/トレースデータ量・アクティブユーザー数などに応じた従量課金（ボリュームディスカウントあり）。
* **無料トライアル**: Grafana Cloud Proの14日間無料トライアルあり。Freeプランは期限なし。

## **9. 導入実績・事例**

* **導入企業**: PayPal、eBay、Intel、Salesforce、Bloombergなど、世界中のテック企業や金融機関で採用。
* **導入事例**:
  * **PayPal**: 数十万のサーバーからのメトリクスを一元管理し、障害検知時間を短縮。
  * **JP Morgan Chase**: 大規模な金融取引システムのモニタリング基盤として採用。
* **対象業界**: IT、通信、金融、製造、宇宙開発（NASAも利用）など全業界。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメントは非常に詳細で網羅的。チュートリアルやウェビナー、LLM向けインデックス（`llms.txt` / `.md`形式出力）も整備。
* **コミュニティ**: GitHub、Community Forum、Slackが非常に活発。日本にもユーザーグループ（Grafana Japan Community）があり、知見が共有されている。
* **公式サポート**: 有償プラン（Proでは8x5メールサポート、Enterprise/Advancedでは24/7のSLA付き公式サポート）が提供される。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / CLI**: HTTP APIおよびDashboards API v2を通じて、ダッシュボード作成、ユーザー管理、データソース設定を完全に自動化可能。公式Terraformプロバイダーや、`gcx` CLIも提供されている。
* **外部サービス連携**:
  * **データソース**: Prometheus、Mimir、Loki、Tempo、Graphite、InfluxDB、Elasticsearch、OpenSearch、AWS CloudWatch、Azure Monitor、Google Cloud Monitoring、BigQuery、Snowflake、MySQL、PostgreSQL、Splunk、Datadogなど多数。
  * **通知先**: Slack、Microsoft Teams、PagerDuty、OpsGenie、Webhookなど。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Prometheus / Mimir** | ◎ | 最も標準的な組み合わせ。PromQLエディタやAlertmanager連携が強力。 | データ構造（ラベル設計・カーディナリティ）の管理が重要。 |
| **Kubernetes** | ◎ | K8s監視用ダッシュボードが多数存在し、OpenTelemetryとも好相性。 | 監視対象が多すぎるとメトリクス爆発によるコスト増に注意。 |
| **AWS / Azure / GCP** | ◯ | クラウドネイティブのメトリクスを直接可視化可能。GCP向けWIF認証にも対応。 | クラウドAPIのリクエスト制限や課金に注意が必要な場合がある。 |
| **Python / Go** | ◯ | OpenTelemetryやPrometheusクライアントSDKで計装し、容易に可視化可能。 | アプリ側へのSDK組み込みとエクスポーター設定が必要。 |

## **12. セキュリティとコンプライアンス**

* **認証**: Google、GitHub、OAuth 2.0/OIDC、LDAP、SAML、SCIMなど多様な認証・プロビジョニングに対応。Grafana CloudではGoogle Workload Identity Federation（v13.2）によるキーレス認証も利用可能。
* **データ管理**: OSS版は自社管理のためデータガバナンスを完全に制御可能。Cloud版はコンプライアンス準拠のデータセンターで管理され、BYOC（Bring Your Own Cloud）オプションも用意。
* **準拠規格**: Grafana Cloudは SOC 2 Type 2、ISO 27001、GDPR、HIPAA などに準拠。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ダークモードを基調とした洗練されたUI。Grafana 13.3ではカラーシステムやタイポグラフィを含む大規模なビジュアルUI刷新（Public Preview）が進行中。また、マルチセレクトグループ化やパネルスタイルのコピー＆ペースト、Viewパネルサイドバーなど直感的な操作性が向上している。
* **学習コスト**: 既存テンプレートやSuggested Dashboardsを使えば即座に開始できるが、複雑なクエリ（PromQL等）や動的変数の設計には一定の学習が必要。Grafana AssistantやVisualization Suggestionsにより初期構築のハードルは下がっている。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **GitOpsによる構成管理**: Grafana 13でGAとなったGit SyncやTerraformプロバイダーを活用し、ダッシュボードやSaved Queriesをコードとしてレビュー・バージョン管理する。
  * **The RED Method / USE Method**: マイクロサービス監視にはRate・Errors・Durationの3指標（RED）を中心に構成し、組み込みテンプレートを活用する。
  * **Notebooksによるインシデント知見の蓄積**: 障害調査時のパネルやExploreクエリをNotebooksにまとめ、ポストモーテムやランブックとして共有する。
* **陥りやすい罠 (Antipatterns)**:
  * **重すぎるクエリ**: 長期間・高カーディナリティのデータをそのまま描画しようとして、ブラウザやバックエンドDBに過負荷をかける。
  * **ダッシュボードの乱立**: 似たようなダッシュボードが量産され管理不能になる（フォルダ整理、クロスダッシュボード変数、Git Syncでの統制が有効）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、X (Twitter)
* **総合評価**: 4.5/5.0 (G2より引用)
* **ポジティブな評価**:
  * 「複数のデータソースを一つの画面に並べられるのが最高。トラブルシューティングが格段に早くなった。」
  * 「見た目が美しく、経営層へのプレゼンにもそのまま使える。」
  * 「無料版（OSS/Cloud Free）でも機能制限が少なく、完成度が非常に高い。」
* **ネガティブな評価 / 改善要望**:
  * 「アラート機能の設定や権限管理が少し複雑で、直感的でない場合がある。」
  * 「バージョンアップの頻度が高く、プラグインの互換性や設定変更への追従が必要になることがある。」
  * 「ログ検索（LogQL）やPromQLの習得に少し時間がかかる。」
* **特徴的なユースケース**:
  * 工場のIoTセンサーデータを可視化し、設備の予知保全に活用。
  * 個人の資産管理や電力消費量の可視化（ホームダッシュボード）。

## **16. 直近半年のアップデート情報**

* **2026-11-24**: Grafana 13.3.2（および 13.2.7 / 13.1.11 / 13.0.14 / 12.4.16）リリース。セキュリティ修正（CVE-2026-107561、CVE-2026-88960）およびプロビジョニング時のフォルダID保持改善を実施。
* **2026-10-27**: Grafana 13.3.0 リリース。Grafana 7以来最大となるビジュアルUI刷新（Public Preview）、調査結果を共有できるNotebooks（Public Preview）、組織・フォルダ単位のクロスダッシュボード変数（Public Preview）、Grafana Assistantの計画レビュー（Public Preview）とUndo機能（GA）、Alert Advisor（Public Preview）、静的refIdによる変換チェーン安定化などを追加。
* **2026-08-18**: Grafana 13.2.0 リリース。Saved Queriesの一般提供（GA・コマンドパレット検索およびTerraformプロビジョニング対応）、Viewパネルサイドバー（Public Preview）、BigQuery/Google Cloud Monitoring向けGoogle Workload Identity Federation認証（Grafana Cloud GA）、クエリ変数エディタ刷新などを実装。
* **2026-06-23**: Grafana 13.1.0 リリース。Git Syncの署名付きコミット（GPG/SSH/S/MIME）・ルートレベル同期・UIインポート対応、Grafana AssistantのSnowflake/Jira/Dynatrace等への直接クエリ対応、パネルスタイルコピー＆ペースト（GA）などを追加。
* **2026-06-09**: Grafana 13.0.2 および 12.4.4 がリリース。バグ修正とセキュリティの向上。
* **2026-04-17**: Grafana 13.0 がリリース。ダッシュボードのGit Sync機能の一般提供（GA）、Dynamic Dashboards（GA）、SQL Expressions、AIアシスタント（Grafana Assistant）によるテンプレートカスタマイズ機能などが追加（レガシーImage Rendererプラグインは廃止）。
* **2026-02-25**: Grafana 12.4.0 リリース。アラート管理画面のUI改善やRBAC権限の追加など。
* **2026-01-22**: Visualization Suggestionsがアップデートされ、パネル可視化のデフォルトの選択方法となる。より適切な提案が可能に。
* **2025-12-19**: Suggested Dashboards機能の導入。接続されたデータソースに基づいて、事前に構築されたダッシュボードを提案し、初期構築の手間を削減。
* **2025-11-19**: Grafana 12.3 リリース。キャンバスパネルの強化や、アラート管理のUI改善が含まれる。
* **2025-09-23**: Grafana 12.2 リリース。相関付け（Correlations）機能の強化により、異なるデータソース間のドリルダウンが容易に。

(出典: [Grafana What's New](https://grafana.com/docs/grafana/latest/whatsnew/), [GitHub Releases](https://github.com/grafana/grafana/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Grafana | Datadog | Splunk | Kibana |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 可視化・ダッシュボード | ◎<br><small>業界最高水準・Git Sync/Notebooks対応</small> | ◎<br><small>直感的でリアルタイム共有に優れる</small> | ◯<br><small>多機能だがやや独特</small> | ◎<br><small>Lens等による表現力豊かな可視化</small> |
| **データ処理** | データ収集・保存 | △<br><small>外部データソース（Prometheus/Loki等）に依存</small> | ◎<br><small>オールインワンSaaSで完結</small> | ◎<br><small>強力なインデックスとSPL</small> | ◯<br><small>Elasticsearchとの完全統合</small> |
| **AI・自動化** | AIアシスタント | ◯<br><small>Grafana Assistantで構築・調査支援</small> | ◎<br><small>Bits AI等で監視・調査を高度に自動化</small> | ◎<br><small>AIエージェント連携・異常検知が強力</small> | ◯<br><small>Elastic AI Assistant・ES\|QL対応</small> |
| **エンタープライズ** | SaaS / マネージド | ◯<br><small>Grafana Cloud（Free枠も充実）</small> | ◎<br><small>SaaSネイティブ</small> | ◎<br><small>Splunk Cloud / Enterprise</small> | ◎<br><small>Elastic Cloud等で提供</small> |
| **非機能要件** | コスト | ◎<br><small>OSSは無料、Cloudも$19/月〜と安価</small> | △<br><small>ホスト・機能ごとの積み上げで高額化しやすい</small> | △<br><small>データ量・ライセンスが高額</small> | ◯<br><small>Basic無料、有償は機能や規模依存</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **Grafana** | 可視化特化のOSSプラットフォーム | データソースを選ばない柔軟性。OSSで無料で始められ、Git SyncやNotebooks等の運用機能も充実。 | データ自体の保存機能はない（別途DBが必要）。クエリや運用の学習コストがかかる。 | コストを抑えたい、既存のデータソース（Prometheus等）を活用したい、ベンダーロックインを避けたい場合。 |
| **Datadog** | 統合オブザーバビリティSaaS | エージェントを入れるだけで収集・APM・ログ・AI監視まで完結。UXが優れる。 | ホスト数やデータ量が増えるとコストが高くなりやすい。独自エコシステムへの依存。 | 運用負荷を最小化したい、オールインワンで即座にAPMを導入したい、予算に余裕がある場合。 |
| **Splunk** | ログ分析・SIEMの巨塔 | SPLによる非構造化データの検索・分析能力が圧倒的。セキュリティ（SIEM）用途に強い。 | ライセンス費用が非常に高価。SPLや運用の学習コストが高い。 | セキュリティ要件（SIEM）がメイン、または大規模な非構造化ログの高速分析が必要な場合。 |
| **Kibana** | Elastic Stackの可視化UI | Elasticsearchと一体化したペタバイト規模の高速全文検索とSIEM機能。 | 基本的にElasticsearchへの依存が前提となり、他社DBとの混在可視化には不向き。 | すでにElasticsearchをデータ基盤として採用しており、ログ分析・全文検索を中心に据える場合。 |

## **18. 総評**

* **総合的な評価**:
  Grafanaは、可観測性（Observability）の「可視化」レイヤーにおいて世界で最もポピュラーで強力なプラットフォームです。特定のベンダーにロックインされず、あらゆるデータを統合表示できる従来の強みに加え、2026年のGrafana 13シリーズではGit SyncのGA、Grafana Assistantの高度化、Notebooksによる調査共有、クロスダッシュボード変数など、チーム運用とGitOpsを支える機能が飛躍的に充実しました。
* **推奨されるチームやプロジェクト**:
  * Prometheus、Mimir、Loki、OpenTelemetryなどのOSS/オープン標準スタックを採用しているチーム。
  * マルチクラウドやハイブリッド環境で、監視データが複数の基盤に散在している組織。
  * コストを抑えつつ、高度な可視化・アラート基盤を構築したいスタートアップから大企業まで。
* **選択時のポイント**:
  * 「データの保存先」をどう設計するか（自前でPrometheus/Loki等を運用するか、Grafana CloudのマネージドLGTMスタックを利用するか）が導入の鍵となります。
  * 運用リソースを極力割きたくない場合はDatadog等のオールインワンSaaSと比較し、TCO（総所有コスト）とカスタマイズ性のバランスで判断するのが適切です。
