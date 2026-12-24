---
title: Dependency-Check 調査レポート
tool_name: Dependency-Check
tool_reading: ディペンデンシーチェック
category: SCA/OSS依存関係管理
developer: OWASP
official_site: https://owasp.org/www-project-dependency-check/
date: '2026-06-22'
last_updated: '2026-12-25'
tags:
  - SCA
  - セキュリティ
  - オープンソース
  - 脆弱性診断
  - CI/CD
  - DevSecOps
description: プロジェクトの依存関係に潜む既知の脆弱性を検出し、安全な開発を支援するオープンソースのSCAツール。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - セキュリティエンジニア
  latest_highlight: 2026年12月にv13.1.0がリリースされ、Rust Cargo AuditおよびGolang Vulncheckアナライザー、未使用サプレッション報告機能を追加。
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 5
      reason: オープンソースであり、CI/CD環境に容易に組み込める
    - point: 5
      reason: Java・Node.js・Python・.NET・Rust・Goなど多様な言語の依存関係をスキャン可能
    - point: 3
      reason: OWASPのフラッグシッププロジェクトとしての高い信頼性
    - point: 2
      reason: v13.x系で新アナライザー追加や誤検知削減など活発に継続開発されている
  minus_points:
    - point: -3
      reason: NVDデータの初回同期に時間がかかる場合がある
  summary: オープンソースで手軽に導入でき、v13.x系でRust・Go対応や誤検知削減が進んだSCAツール。NVD初回同期の最適化とサプレッション管理が運用の鍵。
links:
  github: https://github.com/dependency-check/DependencyCheck
  deepwiki: https://deepwiki.com/dependency-check/DependencyCheck
  documentation: https://dependency-check.github.io/DependencyCheck/
relationships:
  related_tools:
    - Dependabot
    - Trivy
    - FOSSology
    - OSV-Scanner
---

# **Dependency-Check 調査レポート**

## **1. 基本情報**

* **ツール名**: OWASP Dependency-Check
* **ツールの読み方**: ディペンデンシーチェック
* **開発元**: OWASP Foundation
* **公式サイト**: [https://owasp.org/www-project-dependency-check/](https://owasp.org/www-project-dependency-check/)
* **関連リンク**:
  * GitHub: [https://github.com/dependency-check/DependencyCheck](https://github.com/dependency-check/DependencyCheck)
  * DeepWiki: [https://deepwiki.com/dependency-check/DependencyCheck](https://deepwiki.com/dependency-check/DependencyCheck)
  * ドキュメント: [https://dependency-check.github.io/DependencyCheck/](https://dependency-check.github.io/DependencyCheck/)
* **カテゴリ**: SCA/OSS依存関係管理
* **概要**: OWASP Dependency-Checkは、アプリケーションの依存ライブラリに既知の脆弱性が含まれていないかを検出するオープンソースのソフトウェアコンポジション解析（SCA）ツールである。NVD（National Vulnerability Database）などの脆弱性データベースから情報を取得し、対象の依存関係に関連するCVEやGHSAをレポートする。2026年8月にメジャーバージョン13.0.0、2026年12月に最新バージョン13.1.0がリリースされている。

## **2. 目的と主な利用シーン**

* **解決する課題**: サードパーティ製のオープンソースコンポーネントを使用する際に生じる、既知の脆弱性を利用された攻撃リスクの低減。
* **想定利用者**: ソフトウェア開発者、セキュリティエンジニア、DevSecOps担当者。
* **利用シーン**:
  * CI/CDパイプラインに組み込み、ビルドごとに自動で脆弱性をスキャンし、一定のCVSSスコア以上でビルドを失敗させる。
  * ローカル環境でコードの依存関係をスキャンし、開発の初期段階で問題を検出する。
  * プロジェクトの監査時に、HTML・JSON・XML・CSV等の形式でレポートを生成してセキュリティ状況を可視化する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者・CI"]
    A["スキャンを実行 (CLI/ビルドプラグイン)"]
    F["レポートを確認・ビルド合否判定"]
    G["誤検知をサプレッション設定"]
  end
  subgraph Engine["Dependency-Check エンジン"]
    B["依存ファイル・アーティファクトを解析"]
    D["EvidenceをCPE・CVEと照合"]
    E["脆弱性レポートを生成"]
  end
  subgraph External["外部データソース"]
    C["NVD・OSS Index等から脆弱性情報を取得"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> G
  G --> A
```

* **代表的な流れ**: 開発者またはCI/CDがCLIやMaven/Gradleプラグインからスキャンを起動すると、エンジンが依存関係を解析してEvidenceを抽出し、NVDや各種外部API（OSS Index・NPM Audit等）の脆弱性データと照合する。生成されたレポートを基にビルド合否の判定や未使用サプレッションルールの点検を行い、誤検知があればサプレッションXMLで調整して再実行する。

## **3. 主要機能**

* **広範な依存関係スキャン**: Java、.NET、JavaScript（npm・yarn audit・pnpm）、Ruby（Bundle Audit）、Python（pip・Pipfile.lock）、Swift、Elixir、そしてv13.1.0で追加されたRust（Cargo Audit）やGo（Golang Vulncheck v1）など、多様な言語・パッケージマネージャに対応。
* **CVE・脆弱性マッピング**: 検出されたコンポーネントから抽出したEvidenceをNVDデータのCPE（Common Platform Enumeration）と照合し、関連するCVEエントリーを特定する。Bundle Auditなど一部アナライザーではGHSAやOSVDB識別子のみの脆弱性も報告可能。
* **多様な連携形式**: コマンドライン（CLI）ツールのほか、Maven、Gradle、Antなどのビルドツール用プラグインやDockerイメージが提供されている。
* **サプレッション（誤検知抑制）と監査機能**: XMLファイルによる誤検知ルール管理に加え、v13.1.0ではサプレッションルール内の未使用エントリを報告する機能を追加し、ルールの陳腐化・形骸化を防げる。
* **CI/CDインテグレーションとビルドゲート**: Jenkins、SonarQube、GitHub Actions、Azure DevOpsなどへの統合が提供され、指定したCVSSスコアしきい値（CVSSv4の`baseScore = 0.0`出力修正済み）を超過した場合にビルドを失敗させることができる。
* **多様なレポート生成**: HTML、XML、JSON、CSV、SARIFなど様々な形式で詳細な脆弱性レポートを出力できる。JSONレポートではPURL（`package.id`）エンコーディングやNVD検索リンクが適切に生成される。
* **NVD 2.0データフィード・キャッシュ管理**: NVD API 2.0およびNVD 2.0データフィードに対応し、ローカルDBキャッシュを保持できる。v13.1.0では完了順のダウンロード確認・処理による効率化やTLS設定のJavaシステムプロパティ制御にも対応した。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカル実行型（CLI・ビルドプラグイン・コンテナ）の単体解析エンジン構成。解析対象のソースコードやバイナリを外部SaaSへアップロードせず、実行環境内で処理を完結させる。
* **主要コンポーネントとデータフロー**:
  1. **スキャン・Evidence抽出フェーズ**: 複数のアナライザー（JarAnalyzer、AssemblyAnalyzer、NodeAuditAnalyzer、YarnAuditAnalyzer、PnpmAuditAnalyzer、CargoAuditAnalyzer、GolangVulncheckAnalyzer等）が対象プロジェクトを走査し、ベンダー・製品・バージョン情報（Evidence）を収集する。
  2. **脆弱性データベース更新フェーズ**: ローカルのデータベース（デフォルトは組み込みH2 DB、大規模運用時はPostgreSQLやMySQL等）へ、NVD API 2.0やデータフィードから取得した脆弱性情報を取り込む。
  3. **照合・サプレッションフェーズ**: 抽出したEvidenceとDB内のCPE/CVE情報を照合し、OSS IndexやRetireJSなどの外部補完データ、およびユーザー指定のサプレッションXMLルールを適用して誤検知を除外する。
  4. **レポート出力フェーズ**: 確定した脆弱性一覧とCVSSスコアをHTML/JSON/XML/CSV等の形式へレンダリングして出力する。

```mermaid
flowchart TD
  subgraph Input["入力対象"]
    Src["ソースコード・ロックファイル・バイナリ"]
    Sup["サプレッションXML・ヒントファイル"]
  end
  subgraph Core["Dependency-Check コアエンジン"]
    An["各言語アナライザー群<br>(Jar/Cargo/Go/Node/Python等)"]
    Ev["Evidence収集・PURL生成"]
    Match["CPE/CVE照合・誤検知フィルタ"]
    Rep["レポートジェネレーター"]
  end
  subgraph DB["データベース層"]
    LocalDB["ローカルキャッシュDB<br>(H2 / PostgreSQL / MySQL)"]
  end
  subgraph Ext["外部脆弱性データソース"]
    NVD["NVD API 2.0 / データフィード"]
    Other["OSS Index / RetireJS / 監査API"]
  end
  subgraph Output["出力・判定"]
    Files["HTML / JSON / XML / CSVレポート"]
    Gate["CI/CDビルド判定 (CVSSしきい値)"]
  end
  Src --> An
  An --> Ev
  NVD -->|"ダウンロード完了順に同期"| LocalDB
  LocalDB --> Match
  Other -->|"補完照会 (任意)"| Match
  Ev --> Match
  Sup --> Match
  Match --> Rep
  Rep --> Files
  Rep --> Gate
```

* **特筆すべき要素技術**:
  * **Evidenceベースのヒューリスティック照合**: ファイル名・マニフェスト・POMメタデータ等からベンダー/製品/バージョンを推定する仕組み。v13.1.0ではJarAnalyzerにおける低シグナル情報由来の誤検知抑制が強化されている。
  * **プラグイン可能なアナライザー構造**: 言語ごとのアナライザーを独立して有効・無効化でき、v13.0.0では非推奨のNexus V2 Searchサポートおよび旧設定オプションが削除され、v13.1.0では動作不良だった旧Yarn v1アナライザーが削除される一方、Rust Cargo AuditとGolang Vulncheck（v1）が追加された。
  * **柔軟なTLS・認証設定**: v13.1.0からダウンローダーのTLS設定をJavaシステムプロパティ経由で指定可能となり、企業プロキシや独自CA環境でも運用しやすい。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Java 11以降（JDK 11+）**のインストール（JDK 17や21などのLTS推奨）。
  * Mavenプラグインを利用する場合は**Maven 3.8.1以降**（v13.0.0で最小要件が3.6.3から引き上げ）。
  * インターネット接続（NVDデータのダウンロードに使用）。
* **インストール/導入**:

  ```bash
  # Mac (Homebrewの場合)
  brew install dependency-check

  # Dockerの場合
  docker pull owasp/dependency-check
  ```

* **初期設定**:
  * 特別なアカウント登録は不要。CLIやプラグインを導入するだけで利用開始できる。
  * NVD APIのレート制限を回避し同期時間を短縮するため、NVD APIキーを取得して環境変数等で渡すことが推奨される。
  * OSS Indexを利用する場合、v13.1.0以降のMavenプラグインではパスワードを環境変数から直接読み込める。
  * 設定例（CLIでのNVD APIキー指定。`<YOUR_NVD_API_KEY>` は自身のキーに置き換えること）：

    ```bash
    export NVD_API_KEY="<YOUR_NVD_API_KEY>"
    dependency-check --project "My Project" --scan . --nvdApiKey "$NVD_API_KEY"
    ```

* **クイックスタート**:
  * プロジェクトのルートディレクトリで以下のコマンドを実行する（CLIの場合）。

    ```bash
    dependency-check --project "My Project" --scan .
    ```

  * 初回実行時はNVDデータのダウンロードに10分以上の時間がかかる場合がある。

## **6. 特徴・強み (Pros)**

* **オープンソースで完全無料**: エンタープライズ向けのSCAツールが高価な中、Apache 2.0ライセンスで完全無料で利用できる点は非常に強力。
* **プラットフォームと言語カバレッジの広さ**: CLI、Maven、Gradle、Ant、Dockerなど導入手段が豊富で、v13.1.0ではRust Cargo AuditやGolang Vulncheck（v1）も加わり、幅広い技術スタックへ統合できる。
* **ローカル完結による高い秘匿性**: ソースコードや成果物を外部SaaSに送信せず手元や閉域CI環境内でスキャンを完結できる。
* **OWASPのフラッグシッププロジェクト**: 信頼性の高いOWASP（Open Worldwide Application Security Project）の下で継続的に開発・保守されている。
* **サプレッション運用の改善**: XMLによる柔軟な誤検知除外に加え、v13.1.0では未使用サプレッションエントリの報告に対応し、長期運用の保守性が向上している。

## **7. 弱み・注意点 (Cons)**

* **初回スキャンの遅延**: NVDデータセットの初回ダウンロードに時間がかかる。キャッシュ戦略やNVD 2.0データフィード・ローカルミラーの設定を行わないと、CI/CD環境での実行にボトルネックが生じやすい。
* **誤検知（False Positives）**: ハッシュや厳密なロックファイルだけでなくメタデータからのヒューリスティックな照合も併用するため、誤検知や検知漏れが発生する可能性がある。定期的なサプレッションXMLのチューニングが必要になる。
* **v13.x系での破壊的変更・移行注意点**: Maven最小要件が3.8.1以上に引き上げられ、Nexus V2 Searchサポート、旧設定オプション、旧Yarn v1アナライザー、`nvd.api.datafeed.startyear`が削除されているため、既存パイプラインの更新時は設定の見直しが必要。
* **日本語対応**: UIや生成されるレポートは基本的に英語であり、日本語へのローカライズは提供されていない。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版** | 無料 | すべての機能が無料で利用可能。コミュニティベースのサポート。 |

* **課金体系**: 完全無料（Apache 2.0 License）。
* **無料トライアル**: なし（常に無料）。

## **9. 導入実績・事例**

* **導入企業**: 世界中の多数の企業、オープンソースプロジェクト、政府機関などで採用されている。
* **導入事例**: DevSecOpsの推進において、CI/CDパイプラインの脆弱性スキャンの第一歩として導入されるケースが多い。
* **対象業界**: ソフトウェア開発を行うあらゆる業界。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[GitHub Pages](https://dependency-check.github.io/DependencyCheck/)）に、アーキテクチャ、NVD 2.0データフィード、各プラグインの設定方法、サプレッション記述例などが網羅されている。
* **コミュニティ**: GitHub IssuesやOWASPのSlackチャンネルで活発な議論やサポートが行われている。
* **公式サポート**: オープンソースであるため、企業向けの有償公式サポートは提供されていない（コミュニティサポートのみ）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: サードパーティサービス（NPM Audit、OSS Index、RetireJS、Cargo Audit、govulncheck等）と連携して脆弱性情報を補完する仕組みを持つ。
* **外部サービス連携**: Jenkins、SonarQube、GitHub Actions、Azure DevOpsなど、様々なCI/CDツールとの連携用プラグインが存在する。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Java (Maven/Gradle)** | ◎ | 公式プラグインが提供され、`pom.xml`や`build.gradle`から直接スキャン可能。v13.1.0でJarAnalyzer誤検知も削減。 | MavenプラグインはMaven 3.8.1以上・JDK 11以上が必要。 |
| **Node.js (npm/yarn/pnpm)** | ◯ | `package.json`・ロックファイル解析や`yarn audit`・`pnpm`監査に対応。 | v13.1.0で旧Yarn v1アナライザーが削除されたため、モダンな監査方式へ移行が必要。 |
| **Python (pip/Pipfile.lock)** | ◯ | v13.1.0でPEP 440バージョン・マーカー・インラインコメント解析、Pipfile.lockのdefaultセクション読込に対応。 | 一部アナライザーは継続改善中であり、検知結果の検証を推奨。 |
| **.NET** | ◯ | AssemblyやNuGetパッケージの解析に対応。v13.1.0でGrokAssemblyが新しい.NETランタイムでの実行に対応。 | 実行環境として.NETランタイムが必要になる場合がある。 |
| **Rust / Go** | ◯ | v13.1.0でCargo AuditアナライザーとGolang Vulncheck（v1）アナライザーが新たに追加。 | Golang Vulncheckはv1のため、今後の成熟度に注視が必要。 |

## **12. セキュリティとコンプライアンス**

* **認証**: ツール自体の利用にアカウント認証は不要。NVD APIやOSS Indexなどを利用する場合はAPIキーや認証情報を環境変数経由で設定できる（v13.1.0でMavenプラグインのOSS Indexパスワード環境変数読込に対応）。
* **データ管理**: スキャン対象のコードやバイナリはローカル（実行環境）で処理され、SaaSへアップロードされることはないため、ソースコード流出のリスクは極めて低い。ダウンローダーのTLS設定もJavaシステムプロパティ経由で制御できる。
* **準拠規格**: OWASP Top 10（特に脆弱で古いコンポーネントに関する項目）への対応を支援する目的で作られている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: コマンドラインツールおよびHTMLレポートのUIはシンプルで実用的。JSON・XML・CSV・SARIFなど機械可読な出力にも対応しており、外部ダッシュボードとの統合も容易。
* **学習コスト**: 基本的なコマンドやプラグインの実行方法は簡単だが、NVDキャッシュ運用や、誤検知を抑制するためのサプレッションファイル（XML）の記述・保守には一定の学習が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **NVDデータのキャッシュ・ミラーリング**: CI/CD環境で毎回NVDデータをダウンロードするのを防ぐため、ローカルミラーや共有DB（PostgreSQL等）・キャッシュジョブを構築してスキャン時間を短縮する。
  * **認証情報の環境変数管理**: NVD APIキーやOSS Indexのパスワードは設定ファイルにハードコードせず、CIのシークレット管理と環境変数から注入する。
  * **CI/CDパイプラインでのビルドゲートと定期監査**: CVSSスコアしきい値でビルドを失敗させる運用と併せて、v13.1.0の未使用サプレッションエントリ報告機能を活用し、不要になった除外ルールを定期的に整理する。
* **陥りやすい罠 (Antipatterns)**:
  * **誤検知の放置**: 誤検知（False Positives）による大量のアラートを放置すると、開発者がレポートを見なくなり形骸化する。サプレッションファイルと併用して継続的にチューニングする。
  * **NVD初回ダウンロードのタイムアウト**: CI環境で初回同期時にタイムアウトエラーになることが多いため、定期的なキャッシュ更新ジョブやNVD 2.0データフィードのミラーを別途用意する。
  * **旧設定・削除済みアナライザーの放置**: v13.xへのアップグレード時に、削除されたNexus V2 Search設定や`nvd.api.datafeed.startyear`、旧Yarn v1アナライザーに依存したまま放置すると想定通りの動作にならないため注意する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、GitHub Issues、技術ブログ
* **総合評価**: 無料のOSS SCAツールとしては長年のデファクトスタンダードであり、特にJava中心の現場や閉域環境で高い評価を得ている。
* **ポジティブな評価**:
  * 「無料でここまでの言語カバレッジとCI統合を提供してくれるツールは他にない。」
  * 「JenkinsなどのCIに簡単に組み込めて、CVSSスコアでビルドをブロックできるのが便利。」
  * 「ソースコードを外部サービスに送信せずにローカル完結で監査できるため、セキュリティ要件の厳しい案件でも導入しやすい。」
* **ネガティブな評価 / 改善要望**:
  * 「NVDのダウンロードがとにかく遅く、APIキーやキャッシュがないとレート制限やタイムアウトに引っかかりやすい。」
  * 「Java以外の言語やヒューリスティック照合では誤検知が多く、サプレッションの管理が大変。」
  * 「自動修正PRの作成機能がないため、検出後のトリアージとバージョン更新は別ツールや手作業が必要。」
* **特徴的なユースケース**:
  * 商用のSCAツールを全社導入する前のPoCや、予算・コード社外持ち出し制約が厳しい組織およびOSSプロジェクトでのセキュリティチェックとしての利用。

## **16. 直近半年のアップデート情報**

* **2026-12-13**: **バージョン 13.1.0 リリース**。Rust Cargo Auditアナライザー（#8905）およびv1 Golang Vulncheckアナライザー（#8678）を追加。サプレッションルール内の未使用エントリ報告機能（#8971）、JarAnalyzerの誤検知削減（#8939）、NVD API・データフィードの完了順ダウンロード確認・処理（#8855）、ダウンローダーTLS設定のJavaシステムプロパティ対応（#8825）、MavenプラグインでのOSS Indexパスワードの環境変数読込対応（#8837）、DBメンテナンス性能改善（#8736）などを実装。また、`Bundle Audit`でのGHSA/OSVDB識別子報告、Python（PipAnalyzer / PipfilelockAnalyzer）・pnpm・YarnAuditAnalyzer・Swift PURL・GrokAssemblyの各種改善、JSONレポートのPURLエンコーディング修正、および動作不良だった旧Yarn v1アナライザー（#8705）と`nvd.api.datafeed.startyear`（#8864）の削除を実施。
* **2026-08-03**: **バージョン 13.0.0 リリース**（メジャーアップデート）。破壊的変更としてMavenの最小要件（`maven-core`）を3.6.3から3.8.1へ引き上げ（#7612）、非推奨の設定・統合オプションおよびNexus V2 Searchサポートを削除（#8691）。機能・品質改善としてOpenSSLAnalyzerのOpenSSL 3.x検出対応（#8484）、JSON/XMLレポートでのCVSSv4 `baseScore = 0.0`出力修正（#8663）、`dependencycheck.properties`への`nvd.api.key`追加（#8549）、Windowsで`java`がPATHにない場合に`JAVA_HOME`を利用する修正（#8656）、更新失敗後のDB再オープン修正（#8679）、CPE 2.2 URIプレフィックスのサプレッション照合厳密化（#8548）、NVD 2.0データフィードのドキュメント整備（#8680）を実施。
* **2026-05-03**: バージョン 12.2.2 リリース（不具合の修正、DBスキーマ調整、OSS Indexキャッシュ処理およびパフォーマンス改善）
* **2026-04-11**: バージョン 12.2.1 リリース
* **2026-01-09**: バージョン 12.2.0 リリース
* **2025-11-11**: バージョン 12.1.9 リリース

(出典: [GitHub Releases](https://github.com/dependency-check/DependencyCheck/releases) / [CHANGELOG.md](https://github.com/dependency-check/DependencyCheck/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | Dependabot | Trivy | OSV-Scanner | Snyk Open Source |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 脆弱性スキャン | ◎<br><small>ローカルで完結・多様な言語対応</small> | ◯<br><small>GitHub上で完結</small> | ◎<br><small>高速・多機能</small> | ◎<br><small>OSV DBで高速・低誤検知</small> | ◎<br><small>商用DBで高精度</small> |
| **分析高度化** | 到達可能性分析等 | ×<br><small>機能なし</small> | ◯<br><small>CodeQL連携(プレビュー)</small> | △<br><small>VEX等で補足</small> | ◯<br><small>コールグラフ解析対応</small> | ◎<br><small>商用Reachability対応</small> |
| **自動化** | 自動修正PR作成 | ×<br><small>機能なし</small> | ◎<br><small>標準機能</small> | ×<br><small>機能なし</small> | ×<br><small>ガイド提示中心</small> | ◎<br><small>標準機能</small> |
| **対象** | コンテナ対応 | ×<br><small>対応なし</small> | ×<br><small>一部のみ</small> | ◎<br><small>コンテナ・IaC特化</small> | ◯<br><small>osv-scalibr経由で対応</small> | ◎<br><small>対応</small> |
| **コスト** | 無料利用 | ◎<br><small>完全無料(Apache 2.0)</small> | ◎<br><small>無料利用可</small> | ◎<br><small>OSS版あり</small> | ◎<br><small>完全無料(Apache 2.0)</small> | △<br><small>無料枠あり/基本有料</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Dependency-Check** | OWASPのOSS SCAツール（最新v13.1.0） | 完全無料、ローカル実行可能、Java/Maven/Gradleに強くRust・Goにも対応拡大 | 誤検知調整やNVD同期の運用が必要、コンテナ・自動修復非対応 | 予算をかけずに閉域/CI環境で脆弱性スキャンを行いたい場合、Java等の既存ビルドへ直接組み込みたい場合。 |
| **Dependabot** | GitHub組み込みの依存関係更新・アラートツール | 導入の手間がゼロ、自動修正PR、CodeQL連携の到達可能性分析（2026年10月プレビュー開始） | GitHubに依存、細かいカスタム制限 | GitHubを利用しており、依存関係の更新と脆弱性対策を手間なく自動化したい場合。 |
| **Trivy** | Aqua Securityが提供する総合スキャナ（v0.76.1時点） | 超高速、コンテナイメージやIaC・SBOMも統合スキャン可能 | 自動PR作成機能はない | コンテナを利用しており、インフラからアプリの依存関係まで統合して高速にスキャンしたい場合。 |
| **OSV-Scanner** | Google製のOSS脆弱性スキャナ（v2.7.1時点） | OSVデータベースベースで低誤検知・高速、HTMLレポートの修正可能フィルタやosv-scalibr対応 | Javaのバイトコード/JAR単体の従来型スキャンとは設計が異なる | 誤検知が少なく高速なロックファイル・SBOM中心の脆弱性スキャンを無料で導入したい場合。 |
| **Snyk Open Source** | セキュリティ特化の商用SCA SaaS | 独自DBで高精度、IDE連携・到達可能性分析・自動修復が強力 | フル機能の利用には有償プランが必要 | セキュリティを最重要視し、開発者体験を落とさずエンタープライズレベルの対策を行いたい場合。 |

## **18. 総評**

* **総合的な評価**:
  OWASP Dependency-Checkは、ソフトウェアコンポジション解析（SCA）を完全無料かつローカル完結で導入するための定番ツールである。NVDデータ同期の重さやヒューリスティック照合に伴う誤検知対策（キャッシュとサプレッション運用）は必要になるものの、2026年後半のv13.0.0〜v13.1.0ではMaven 3.8.1+/JDK 11+への整理、Rust Cargo AuditおよびGolang Vulncheck（v1）アナライザーの追加、未使用サプレッションルール報告機能、JarAnalyzer誤検知削減、NVDダウンロード処理改善など着実な進化を遂げている。
* **推奨されるチームやプロジェクト**:
  SaaS型セキュリティツールへのコード送信が難しいオンプレミス・閉域環境のプロジェクト、予算制約のあるチーム、特にJava（Maven/Gradle）を中心としたビルドパイプラインにSCAを組み込みたい組織に推奨される。
* **選択時のポイント**:
  自動でアップデートPRを作成したい場合はDependabot、コンテナイメージやIaCを含めて高速にスキャンしたい場合はTrivy、低誤検知かつ高速なOSVベースのスキャンを重視する場合はOSV-Scanner、商用サポートや開発者体験を重視する場合はSnyk Open Sourceと使い分ける、または併用するのが望ましい。
