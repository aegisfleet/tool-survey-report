---
title: Open VSX 調査レポート
tool_name: Open VSX
tool_reading: オープン ブイエスエックス
category: IDE/エディタ
developer: Eclipse Foundation
official_site: https://open-vsx.org
date: '2026-06-21'
last_updated: '2026-12-24'
tags:
  - オープンソース
  - 開発者ツール
  - IDE
  - 拡張機能
description: VS Code互換エディタ向けに拡張機能を提供する、ベンダー中立のオープンソースレジストリ
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - スタートアップ
    - エンタープライズ
  latest_highlight: 2026年12月のv1.5.0で名前類似度スキャナー（NAME_SIMILARITY）やTrusted Publishers・Name Squatting管理画面を追加
  update_frequency: 高
evaluation:
  score: 76
  base_score: 70
  plus_points:
    - point: 5
      reason: ベンダー中立なガバナンス（EPL-2.0）と主要クラウド・AIエディタ企業によるエコシステム支援
    - point: 5
      reason: 企業内でのセルフホストとSLA 99.95%対応のマネージドレジストリの双方を提供
    - point: 4
      reason: Trusted Publishing・事前スキャン・名前類似度スキャンなど活発なセキュリティ機能強化と高頻度な更新
  minus_points:
    - point: -3
      reason: Microsoft製のプロプライエタリな拡張機能はライセンス制限により利用できない
    - point: -3
      reason: 過去のサプライチェーン攻撃や障害を踏まえ、中央集権レジストリとしての運用信頼性・審査体制の継続強化が必要
    - point: -2
      reason: 公式Web UI・ドキュメント・サポートが英語中心で日本語対応が限定的
  summary: ベンダーロックインを回避したい企業や代替IDE・AIエディタを支える中核インフラであり、2026年はマネージド提供とセキュリティ強化が急速に進展している
links:
  github: https://github.com/eclipse-openvsx/openvsx
  deepwiki: https://deepwiki.com/eclipse-openvsx/openvsx
  documentation: https://github.com/eclipse-openvsx/openvsx/wiki
relationships:
  related_tools:
    - Visual Studio Code
    - Eclipse IDE
    - VSCodium
    - Cursor
    - Google Antigravity
    - Kiro
---

# **Open VSX 調査レポート**

## **1. 基本情報**

* **ツール名**: Open VSX
* **ツールの読み方**: オープン ブイエスエックス
* **開発元**: Eclipse Foundation
* **公式サイト**: [https://open-vsx.org](https://open-vsx.org)
* **関連リンク**:
  * GitHub: [https://github.com/eclipse-openvsx/openvsx](https://github.com/eclipse-openvsx/openvsx)
  * DeepWiki: [https://deepwiki.com/eclipse-openvsx/openvsx](https://deepwiki.com/eclipse-openvsx/openvsx)
  * ドキュメント: [https://github.com/eclipse-openvsx/openvsx/wiki](https://github.com/eclipse-openvsx/openvsx/wiki)
* **カテゴリ**: IDE/エディタ
* **概要**: Open VSXは、Visual Studio Codeの拡張機能APIと互換性のある拡張機能を提供するための、オープンソース（Eclipse Public License 2.0）のレジストリです。MicrosoftのVisual Studio Marketplaceのベンダー中立な代替として機能し、VSCodium、Eclipse Theia、Cursor、Kiro、Google Antigravityなどの様々なIDE・AIエディタから利用されています。2026年時点で月間ダウンロード数は3億件を超え、公開拡張機能は12,000件以上（パブリッシャー8,000件以上）に成長した重要インフラです。

## **2. 目的と主な利用シーン**

* **解決する課題**: Visual Studio Marketplaceのライセンス規約により、Microsoft製品以外のIDEからMarketplaceを利用できないという制限を回避し、オープンなガバナンスの下で拡張機能を配布・取得する。
* **想定利用者**: 代替IDE・AIエディタ（VSCodium、Eclipse Theia、Cursor、Kiro、Google Antigravityなど）のユーザー、拡張機能の開発者、社内専用の拡張機能レジストリを構築・運用したいエンタープライズ企業。
* **利用シーン**:
  * VSCodium、Eclipse Theia、AIネイティブIDEなどの環境における拡張機能の検索とインストール。
  * `ovsx`コマンドラインツールやTrusted Publishing（OIDC連携）を用いた、拡張機能のパッケージ化・公開・管理。
  * 企業ネットワーク内でのプライベートなOpen VSXインスタンスのセルフホスト運用、またはSLA付きのOpen VSX Managed Registryの契約利用。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Publisher["拡張機能開発者"]
    A["ovsx CLIまたはWeb UIで公開要求"]
    F["公開ステータス・検証結果を確認"]
  end
  subgraph OpenVSX["Open VSX Registry"]
    B["VSIX検証・事前セキュリティスキャン"]
    C["名前空間の所有権確認・隔離判定"]
    D["ストレージ保存・検索インデックス更新"]
  end
  subgraph IDEUser["IDE利用者"]
    E["対応IDEから拡張機能を検索・導入"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  D --> F
```

* **代表的な流れ**: 拡張機能開発者が`ovsx` CLI（またはWeb UIの`/publish`ページ）からパッケージを送信すると、Open VSX側でVSIX構造検証・セキュリティスキャン・名前空間所有権チェックが実行されます。問題がなければストレージへの保存と検索インデックス更新が行われ、開発者への結果通知と同時に各対応IDEから拡張機能が検索・導入可能になります。

## **3. 主要機能**

* **ベンダー中立な公開レジストリ**: 開発者が拡張機能を自由に公開・利用できるプラットフォーム（`open-vsx.org`）の提供。2026年時点では月間数億件規模のダウンロードを処理するインフラとして稼働。
* **CLIツール (`ovsx`)**: 拡張機能のパッケージ化・公開・検索・管理を行うNode.jsベースのコマンドラインツール。v1.2〜v1.5で`search`、`list`、`show`、`unpublish`コマンド、`--follow-symlinks`、`--registrationCode`、ホスト別トークン管理などが拡充され、`vsce`からの移行性がさらに向上。
* **Web UIと`/publish`ドロップ公開**: Visual Studio Marketplaceに似た検索・詳細閲覧画面に加え、v1.1.0のUI刷新とv1.3.0の`/publish`ページ追加（ナビゲーションバーへの`.vsix`ドラッグ＆ドロップ公開）を実装。v1.5.0ではAntigravity・Cursor・Kiro・Positron・VS Code Insiders等から直接開ける「Install」メニューも追加。
* **Trusted Publishing（信頼済みパブリッシャー）**: v1.2.0で導入され、v1.4.0では非公開リポジトリ向けの単回利用登録コード（`registrationCode`、有効期限7日間）にも対応。長期的なアクセストークンに依存しないCI/CD公開が可能。
* **多層セキュリティスキャンと名前空間保護**: 事前スキャンパイプライン（シークレット漏洩検知、マルウェア検知、VSIX ZIP構造検証）に加え、v1.5.0で`pg_trgm`を活用した名前類似度スキャナー（`NAME_SIMILARITY`）を追加し、管理画面から衝突レビュー・許可リスト管理が可能。
* **不変バージョンと変更フィードAPI**: v1.1.0で拡張機能バージョンの不変性（immutable extension versions）をサポートし、変更履歴を取得できる`/api/-/version-changes`エンドポイントを提供。
* **スコープ付きトークンと細粒度な管理権限**: v1.3.0で名前空間・拡張機能単位にスコープを限定したPAT（Personal Access Token）および公開専用トークンを追加。管理画面側でも権限フィルタリングやデータ整合性チェック（Data Consistency）・検索インデックス・キャッシュ管理ページを整備。
* **時系列ダウンロード分析と読み取り専用モード**: v1.3.0で独立した時系列DBを用いたダウンロード分析とアクセスログからのバックフィルに対応。v1.0.0以降、メンテナンス時の読み取り専用モードもサポート。
* **セルフホスト機能とクラウドストレージ連携**: Docker・Kubernetes・OpenShift向けの公式イメージ・マニフェストを提供。保存先としてAWS S3、Azure Blob Storage、Google Cloud Storage、ローカルストレージを選択可能。
* **検索エンジン連携**: デフォルトでElasticsearch（v1.1.0以降で9.2.8対応）を用いた高速検索を提供。小規模デプロイ向けにデータベースクエリ検索にも対応。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クライアント・サーバー型の分散Webアプリケーション構成。バックエンド（Java / Spring Boot 4）がVS Code互換REST APIと非同期ジョブ処理を担い、フロントエンド（React / Vite 8）がWeb UIおよび管理ダッシュボードを提供する。

```mermaid
flowchart TB
  subgraph Clients["クライアント層"]
    IDE["VS Code互換IDE<br>(VSCodium・Cursor・Theia・Kiro等)"]
    CLI["ovsx CLI<br>(Node.js / npm)"]
    WebUI["Web UI<br>(React / Vite 8)"]
  end
  subgraph ServerLayer["Open VSX Server (Spring Boot 4 / Java)"]
    API["REST API・VS Code互換エンドポイント"]
    Auth["認証・認可<br>(OAuth2 / Scoped PAT / Trusted Publishing)"]
    Scanner["セキュリティスキャナー<br>(シークレット・マルウェア・NAME_SIMILARITY)"]
    Jobs["非同期ジョブ管理<br>(JobRunr)"]
  end
  subgraph DataLayer["データ・ストレージ層"]
    DB[("PostgreSQL<br>(pg_trgm・Flyway)")]
    Cache[("Redis / Valkey<br>(キャッシュ・レート制限)")]
    Search[("Elasticsearch 9.2<br>(またはDB検索)")]
    Storage[("オブジェクトストレージ<br>(S3・Azure Blob・GCS・ローカル)")]
    Analytics[("ダウンロード分析DB<br>(時系列データ)")]
  end
  IDE -->|"検索・VSIX取得"| API
  CLI -->|"公開・管理"| API
  WebUI -->|"閲覧・管理画面"| API
  API --> Auth
  API --> Jobs
  Jobs --> Scanner
  API --> DB
  API --> Cache
  API --> Search
  API --> Storage
  API --> Analytics
```

* **主要コンポーネントとデータフロー**:
  * **クライアント層**: 代替IDE・AIエディタ、`ovsx` CLI、Web UIがHTTP/REST経由でOpen VSX Serverへアクセスする。
  * **Open VSX Server**: Spring Boot 4ベースのJavaサーバー。OAuth2（`ExternalLoginProvider`拡張ポイント経由）、パブリッシャー規約管理（`PublisherAgreementProvider`）、スコープ付きPAT、Trusted Publishingで認証・認可を実施し、公開リクエスト時はJobRunr経由で非同期スキャンや名前空間照合ジョブを実行する。
  * **データ・ストレージ層**: メタデータと`pg_trgm`による類似名検索インデックスをPostgreSQLに保存し、Redis/Valkeyでキャッシュ・レート制限（クラスターノード自動再接続対応）・設定更新通知を行う。VSIXバイナリはオブジェクトストレージへ格納され、検索はElasticsearch 9.2（またはDB検索）、ダウンロード統計は独立した時系列DBで管理される。
* **特筆すべき要素技術**:
  * Spring Boot 4、Java、Flywayマイグレーション（セッション単位のPostgreSQL advisory lock対応）、JobRunr、Vite 8、Elasticsearch 9.2.8。
  * 上流レジストリをミラーリングしつつリクエスト間隔を平滑化するレート制御（`ovsx.data.mirror.requests-per-second`）。
  * 公開前に実行される自動検証パイプラインおよび、非同期スキャン失敗時に最大3回リトライ（エラー時は停止）してパッケージを保持する耐障害設計。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * （公開レジストリを利用する場合）アカウント作成とPublisher Agreementへの同意が必要。
  * （拡張機能を公開する場合）Node.js環境（`ovsx` CLI実行用）。
  * （セルフホストする場合）Docker、PostgreSQL（v1.5.0以降は`pg_trgm`拡張を利用）、必要に応じてRedis/Valkey・Elasticsearch・オブジェクトストレージ。
* **インストール/導入**:

  ```bash
  # ovsx CLIのインストール
  npm install -g ovsx
  ```

* **初期設定**:
  * `open-vsx.org`にログインし、対象の名前空間・拡張機能にスコープを絞ったアクセストークンを生成（またはCI/CD向けにTrusted Publishingを設定）。
* **クイックスタート**:
  * 名前空間の作成: `ovsx create-namespace <PUBLISHER_NAME> -p <YOUR_OVSX_TOKEN>`
  * 拡張機能の公開: `ovsx publish <PACKAGE.vsix> -p <YOUR_OVSX_TOKEN>`
  * 拡張機能の検索・確認（v1.2〜v1.3以降）: `ovsx search <QUERY>` / `ovsx show <NAMESPACE.EXTENSION>`
  * 非公開リポジトリのTrusted Publishing初回登録（v1.4.0以降）: `ovsx publish --registrationCode <REGISTRATION_CODE>`（または環境変数 `OVSX_REGISTRATION_CODE` を利用）

## **6. 特徴・強み (Pros)**

* **ベンダーロックインの回避**: 特定の企業（Microsoft）に依存せず、オープンなガバナンス（Eclipse Foundation）とEPL-2.0ライセンスの下で運営されている。
* **エコシステムの広がりと商用支援**: AWSによる複数年・7桁ドル規模の戦略的投資やCursor等の主要AIエディタ企業による支援を受け、中立インフラとしての持続可能性が高まっている。
* **セルフホストとマネージドの両立**: 公式DockerイメージやKubernetes/OpenShiftマニフェストで容易に社内構築できるほか、2026年4月からはSLA 99.95%付きのマネージドレジストリも選択できる。
* **柔軟なインフラ構成**: ストレージ（ローカル、S3、Azure Blob、GCS）、検索エンジン（Elasticsearch、DB検索）、認証・規約プロバイダーを要件に合わせて拡張・選択可能。
* **CLI互換性とTrusted Publishing**: `vsce`に近い操作感の`ovsx` CLI（`search`/`list`/`show`/`unpublish`対応）に加え、OIDCベースのTrusted Publishingやスコープ付きトークンにより安全なCI/CD公開がしやすい。

## **7. 弱み・注意点 (Cons)**

* **一部の拡張機能の欠如**: Microsoftが提供する一部のプロプライエタリな拡張機能（公式C/C++拡張やRemote-SSH等）は、ライセンス制限によりOpen VSXには公開されていない。
* **サプライチェーン攻撃への継続的対応**: 過去には漏洩トークンの悪用や偽拡張機能（「Evil Twin」キャンペーン）、2026年3月のスキャンパイプラインにおけるfail-open不具合などが報告されており、利用者・管理者ともに検証済み名前空間やバージョン確認を徹底する必要がある。
* **Marketplaceとの二重管理**: 拡張機能開発者は、より多くのユーザーにリーチするためにVS MarketplaceとOpen VSXの両方へ公開・保守する手間が生じることがある。
* **大規模アップグレード時の移行手間**: v1.1.0ではSpring Boot 4化に伴いElasticsearch 9.2.8への直接アップグレード不可（PVC再作成または8.9.x経由が必要）となるなど、セルフホスト運用ではメジャー変更時の移行手順確認が求められる。
* **日本語対応の状況**: 公式Web UI、ドキュメント、コミュニティサポート（GitHub Issues・Slack）はいずれも英語が中心であり、日本語での公式サポートやローカライズされた管理画面は提供されていない。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **無料プラン（Community / Open Source）** | 無料（€0） | 個人開発者、オープンソースプロジェクト、教育機関、非営利団体向け。最大3 RPS（約10,800リクエスト/時、OSS向けはallow-listで緩和可能）。ベストエフォート提供。 |
| **Enterprise** | €100,000/年 | 中規模な商用開発者プラットフォーム・社内基盤向け。最大15 RPS。可用性ターゲット、インシデントレスポンス、マルチリージョン運用。 |
| **Enterprise XL** | €500,000/年 | クラウドIDE・AIツール基盤などの大規模商用利用向け。最大50 RPS。99.95% SLA、サービスクレジット、優先サポート。 |

* **課金体系**: Open VSX Managed RegistryはSustained usage（月間の95パーセンタイル RPS）に基づく年額課金。
* **無料トライアル**: パブリックレジストリ（`open-vsx.org`）は個人・OSS用途で無料枠が恒常的に提供されており、セルフホスト版はEPL-2.0で無償利用可能。商用プランの個別トライアル条件は公式サイトでは公開されておらず、問い合わせが必要。

## **9. 導入実績・事例**

* **導入企業・採用プロダクト**:
  * **VSCodium**: テレメトリを排除したVS Code互換ビルドで、デフォルトの拡張機能レジストリとして採用。
  * **Eclipse Theia**: クラウドおよびデスクトップIDEのオープンソースプラットフォーム。
  * **Cursor / Kiro（AWS） / Google Antigravity / IBM Bob**: VS Code互換のAIネイティブIDE・エディタ群が拡張機能エコシステムとして利用。
  * **Gitpod（Ona）**: クラウドベースの開発環境。
* **導入事例**: 2025年の月間平均1.1億ダウンロードから、2026年には月間3億ダウンロード超（ピーク時は6億規模・日次5,000万〜2億リクエスト）へと急拡大しており、AIエディタやクラウドIDEを支えるデファクトの代替レジストリとして定着している。
* **対象業界**: 開発者ツールベンダー、クラウドIDE/AIコーディング基盤提供企業、厳格なネットワーク分離・社内ガバナンスが求められるエンタープライズ開発組織。

## **10. サポート体制**

* **ドキュメント**: [GitHub Wiki](https://github.com/eclipse-openvsx/openvsx/wiki)およびリポジトリ内の`doc/`ディレクトリに、デプロイ手順・スキャン設定・公開方法の詳細ドキュメントが整備されている。
* **コミュニティ**: GitHub Issuesでの課題追跡・ディスカッションおよびOpen VSX Working GroupのSlackワークスペースを中心にコミュニティサポートを提供。
* **公式サポート**: Open VSX Managed Registry（Enterprise / Enterprise XL）を契約しているエンタープライズ顧客向けに、SLAおよびインシデントレスポンス基準に基づくプロフェッショナルサポートを提供（英語中心）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: VS Codeの拡張機能APIと互換性のあるREST APIに加え、管理API（`/admin/api/*`）、設定取得API（`/api/-/settings`）、変更フィードAPI（`/api/-/version-changes`）を提供。
* **外部サービス連携**:
  * GitHub（OAuthログイン、GitHub Actionsによる自動公開、`HaaLeo/publish-vscode-extension`等）
  * Trusted Publishing対応CI/CDプロバイダー（OIDC連携によるトークンレス公開）
  * AWS S3 / Azure Blob Storage / Google Cloud Storage（VSIXファイルストレージ）
  * Elasticsearch 9.2（高速検索） / Redis・Valkey（キャッシュ・レート制限）
  * PostgreSQL（メタデータ・`pg_trgm`類似名検索） / 時系列データベース（ダウンロード分析）
  * Antigravity・Cursor・Kiro・Positron・VS Code Insiders等（Web UIからの直接インストール連携）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Docker / Kubernetes / OpenShift** | ◎ | 公式コンテナイメージとデプロイマニフェストが提供され、構築・スケールが容易 | v1.1以降Elasticsearch 9.2移行やv1.5の`pg_trgm`拡張準備などUpgrade Noteの確認が必要 |
| **Node.js / npm** | ◎ | 公式CLI（`ovsx`）およびWeb UIライブラリ（`openvsx-webui`）がnpmパッケージで提供 | CLIの認証情報保存形式やオプションはマイナー更新で改善が続くため最新版利用を推奨 |
| **Java (Spring Boot 4)** | ◯ | サーバーサイドの実装基盤であり、`ExternalLoginProvider`等の拡張ポイントで柔軟にカスタマイズ可能 | 本格的な独自拡張にはSpring Boot・Flyway・JobRunrの知識が必要 |
| **GitHub Actions** | ◎ | 公式アクションやコミュニティ製アクション、Trusted Publishingによる自動化実績が豊富 | トークン利用時は秘密情報の厳格な管理とスコープ限定が必須 |

## **12. セキュリティとコンプライアンス**

* **認証**: OAuth2認証（`ExternalLoginProvider`で拡張可能）、名前空間・拡張機能単位にスコープを限定できるPAT（v1.3.0〜）、およびTrusted Publishing（v1.2.0〜、非公開リポジトリ登録コードはv1.4.0〜）に対応。
* **データ管理**: 拡張機能ファイルはローカルまたはAWS S3・Azure Blob・GCSに保存可能。Redis接続のTLS対応（v1.0.0）、XXE攻撃対策、VSIX ZIP構造バリデーション強化（v1.5.0）、不変バージョン（v1.1.0）など多層防御を実装。
* **スキャンと名前空間検証**: 事前スキャンパイプライン（シークレット漏洩検知、マルウェア検知等）と、v1.5.0の`NAME_SIMILARITY`スキャナー（旧Levenshteinベースの`NAME_SQUATTING`は非推奨）により類似名・なりすましを検知。VS Code Marketplace上に既存パブリッシャーがある名前空間へ`OWNER`権限なしで公開された拡張機能は自動的に隔離（under review）される仕組みを採用。
* **準拠規格**: Eclipse FoundationのセキュリティポリシーおよびOpen VSX Researcher Recognition Programを公開。マネージドサービス固有のISO27001・SOC2等の認証取得状況は公式サイト上では明示されていないため、エンタープライズ導入時は個別の問い合わせが必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: v1.1.0でのデザイン刷新により、検索・詳細閲覧・管理ダッシュボードの視認性とアクセシビリティ（`aria-busy`属性対応等）が向上。v1.3.0の`/publish`ドラッグ＆ドロップ公開やv1.5.0の各種IDE直接インストールメニューなど、利用者と公開者の双方にとって直感的な操作性を備える。
* **学習コスト**: `vsce`でVS Code拡張機能を公開した経験がある開発者であれば、`ovsx` CLIは同様の操作体系のため学習コストは非常に低い。セルフホスト運用では、PostgreSQL・Redis/Valkey・Elasticsearch・JobRunr等のインフラ運用知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * CI/CDからの公開には長期的なPATを避け、Trusted Publishingまたは名前空間・拡張機能スコープ付きの公開専用トークンを利用する。
  * GitHub Actions等でリリースタグ作成時にVS MarketplaceとOpen VSXの両方へ自動公開するパイプラインを構築する（認証情報は必ず `{% raw %}${{ secrets.OVSX_PAT }}{% endraw %}` のようにシークレット変数で参照する）。
  * 企業内セルフホストでは`ovsx.upstream.url`で公開レジストリと連携しつつ、`ovsx.publisher-agreement.*`で社内規約同意フローを組み込み、管理画面の「Name Squatting」「Data Consistency」「Search Index」ページで定期的に健全性を確認する。
* **陥りやすい罠 (Antipatterns)**:
  * 公開トークンをソースコードやログに出力・コミットしてしまう（実際に2025年のサプライチェーン攻撃で漏洩トークンが悪用された事例がある）。
  * `NAME_SIMILARITY`移行後も非推奨となった旧`ovsx.scanning.similarity.*`設定に依存し続ける。
  * セルフホストでv1.1.0以降やv1.5.0へ更新する際、Upgrade Note（Elasticsearch 9.2移行、`pg_trgm`拡張、Flywayのsession-mode lock）を確認せずにローリングアップデートを実行する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News, Reddit（r/vscode, r/programming）, XDA Developers（G2、Capterra、ITreviewにまとまったレビュー登録は確認できず）
* **総合評価**: 公開レビューサイト上の定量スコアは未掲載。コミュニティでは「代替IDEに不可欠なオープンインフラ」として支持される一方、セキュリティと可用性への要求水準が非常に高まっている。
* **ポジティブな評価**:
  * Microsoftのライセンス制約やエコシステムに縛られない、ベンダー中立なガバナンスモデルが高く評価されている。
  * VSCodium・Cursor・Theia等の多様なエディタからシームレスに拡張機能を導入できる自由度が支持されている。
  * 2026年の事前セキュリティスキャン導入やTrusted Publishing、AWS等の商用支援により、持続可能性と防御力が改善方向にある点が好意的に受け止められている。
* **ネガティブな評価 / 改善要望**:
  * Microsoft公式のプロプライエタリな拡張機能がライセンス制限で利用できない点への不満が根強い。
  * 過去の漏洩トークン悪用や「Evil Twin」型マルウェア拡張機能混入の報告を受け、審査体制のさらなる厳格化を求める声が多い。
  * 過去の障害時に複数の代替IDEが影響を受けた経緯から、単一障害点とならない冗長性・ミラーリングの強化を望む意見がある。
* **特徴的なユースケース**:
  * AIコーディングIDE各社が自社ユーザーの拡張機能インストール基盤として採用するケースや、金融・製造などのエンタープライズが社内承認済み拡張機能のみを配布するプライベートレジストリとして運用するケースが増加している。

## **16. 直近半年のアップデート情報**

* **2026-12-10**: v1.5.0 - 名前類似度スキャナー（`NAME_SIMILARITY`）および管理画面のName Squattingレビュー・Trusted Publishers一覧ページを追加。Web UIにAntigravity・Cursor・Kiro・Positron・VS Code Insiders等向けのInstallメニューを追加。CLIはホスト別PAT保存に対応し、サーバー側でVSIX ZIP構造検証強化・非同期公開リトライ改善・Redisクラスターのノード自動更新（60秒周期）を実施。
* **2026-11-09**: v1.4.0 - 外部サービス不要で組み込めるPublisher Agreement機能を追加し、OAuthログイン・規約管理を`ExternalLoginProvider` / `PublisherAgreementProvider`拡張ポイントへ移行。非公開リポジトリ向けのTrusted Publishing登録コード（`registrationCode`、CLI `--registrationCode` / `OVSX_REGISTRATION_CODE`）に対応。
* **2026-10-27**: v1.3.2 - ダウンロード取り込み後のRedisキャッシュ一括evict（keyspace scanによる過負荷）を修正。
* **2026-10-24**: v1.3.1 - GitHub OAuthトークン応答の長大ヘッダー対応および`namespaceOwnershipConflict`表示不具合を修正。
* **2026-10-16**: v1.3.0 - 細粒度な管理権限、名前空間単位の拡張機能サイズ上限上書き、時系列DBによるダウンロード分析とアクセスログバックフィル、スコープ付き・公開専用PAT、Web UIの`/publish`ドラッグ＆ドロップ公開ページを追加。CLIには`search`・`list`・`show`・`unpublish`・`--follow-symlinks`を実装。
* **2026-09-10**: v1.2.0 - Trusted Publishing（#1980）を導入。Data Consistency管理ページ、検証済みチェックスキャナー、CLIの`unpublish`コマンド・アップロード前サイズチェック、ファイルサイズ保持・バックフィル機能を追加（2026-10-23にログイン・所有権衝突修正をバックポートしたv1.2.1をリリース）。
* **2026-08-20**: v1.1.2 - v1.1系の安定化・不具合修正リリース。
* **2026-08-09**: v1.1.1 - v1.1系の不具合修正リリース。
* **2026-08-02**: v1.1.0 - バックエンドをSpring Boot 4、フロントエンドビルドをVite 8、検索をElasticsearch 9.2.8へ刷新。Web UIの全面リデザイン、不変拡張機能バージョン（immutable versions）、変更フィードAPI（`/api/-/version-changes`）を追加。
* **2026-06-23**: v1.0.2 - v1.0系の不具合修正リリース。
* **2026-06-11**: v1.0.1 - CLIのパスエンコード修正、拡張機能削除時のキャッシュクリア修正、パラメーターバリデーションの追加。
* **2026-05-28**: v1.0.0 - 読み取り専用モードの追加、Redis接続のTLSサポート、サイトマップ解析のXXE攻撃対策、失敗したスキャナージョブの再試行改善などを実施。
* **2026-05-22**: v0.34.6 - 失敗したスキャナージョブの再試行機能、キャッシュ制御ヘッダーの微調整、最新エンドポイントのセマンティックソート修正。

(出典: [GitHub Releases](https://github.com/eclipse-openvsx/openvsx/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール（Open VSX） | Visual Studio Marketplace | 社内セルフホスト（Open VSX独自運用） |
|:---:|:---|:---:|:---:|:---:|
| **基本機能** | 拡張機能の公開・検索 | ◯<br><small>12,000件超</small> | ◎<br><small>最大のエコシステム</small> | ◯<br><small>社内拡張＋upstream連携</small> |
| **ライセンス** | 代替IDEでの利用 | ◎<br><small>任意の互換IDEから利用可</small> | ×<br><small>Microsoft製品に限定</small> | ◎<br><small>組織ポリシーで自由制御</small> |
| **運用** | セルフホスト・閉域運用 | ◯<br><small>公式イメージ提供</small> | ×<br><small>クラウドのみ</small> | ◎<br><small>完全閉域にも対応</small> |
| **セキュリティ** | 事前スキャン・Trusted Publishing | ◯<br><small>2026年に大幅強化</small> | ◎<br><small>Microsoftによる審査・署名</small> | ◯<br><small>独自スキャン・承認フロー構築可</small> |
| **ガバナンス** | 運営母体・中立性 | ◎<br><small>Eclipse Foundation</small> | △<br><small>Microsoft単独</small> | ◎<br><small>自社ガバナンス</small> |
| **マネージドSLA** | 商用サポート | ◎<br><small>最大99.95% SLA</small> | ◯<br><small>Microsoft公式SLA</small> | △<br><small>自社運用体制依存</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール（Open VSX）** | オープンソースでベンダー中立なパブリック/マネージドレジストリ。 | 任意の互換IDEで利用可能。EPL-2.0で透明性が高く、マネージドSLAも提供。 | Microsoft独自の拡張機能が存在しない。 | VSCodium・Cursor・Kiro等の互換IDEを利用する場合。ベンダーロックインを避けたい場合。 |
| **Visual Studio Marketplace** | Microsoftが運営するVS Code公式レジストリ。 | 圧倒的な拡張機能数と公式プロプライエタリ拡張の提供、成熟した審査基盤。 | 非Microsoft製IDEからの利用を制限するライセンス規約。セルフホスト不可。 | 公式のVS Codeを使用し、制約なく全拡張機能を利用したい場合。 |
| **社内セルフホスト（Open VSX独自運用）** | Open VSX Serverを自社インフラ（K8s/Docker等）へ導入する構成。 | 社内専用拡張の閉域配布、独自規約・スキャン・承認ルールの適用が可能。 | Elasticsearch・PostgreSQL等の運用・アップグレード保守負荷が発生する。 | 厳格なセキュリティ要件の下で拡張機能の導入経路を完全統制したい企業。 |

## **18. 総評**

* **総合的な評価**:
  Open VSXは、VS Code互換エディタおよびAIネイティブIDEの急速な普及に伴い、オープンソース開発エコシステムの生命線となる中核インフラへと進化しています。2026年はマネージドレジストリの提供開始、AWS等からの大規模支援、Spring Boot 4 / Vite 8への刷新（v1.1.0）、Trusted Publishing（v1.2.0 / v1.4.0）、そして`NAME_SIMILARITY`スキャナー（v1.5.0）など、スケーラビリティとセキュリティの両面で飛躍的なアップデートが続いています。
* **推奨されるチームやプロジェクト**:
  VSCodium、Eclipse Theia、Cursor、Kiro、Google Antigravityなどをベースとした開発環境を採用するチーム、拡張機能開発者、ならびにセキュリティ・コンプライアンスの観点からプライベート拡張機能レジストリを運用したいエンタープライズ企業に強く推奨されます。
* **選択時のポイント**:
  利用したい拡張機能がMicrosoftのプロプライエタリなライセンスに縛られていないかを事前に確認することが重要です。オープンソースまたはライセンス制約のない拡張機能であれば、Open VSX（あるいは大規模商用利用でのManaged Registry）が最も合理的で将来性の高い選択肢となります。
