---
title: ZAP 調査レポート
tool_name: ZAP
tool_reading: ザップ
category: セキュリティ/脆弱性診断
developer: Checkmarx / ZAP Dev Team
official_site: https://www.zaproxy.org/
date: '2026-06-22'
last_updated: '2026-12-31'
tags:
  - 脆弱性診断
  - オープンソース
  - DAST
  - セキュリティ
  - 自動化
description: 世界で最も広く利用されているオープンソースのWebアプリケーションセキュリティスキャナー（DASTツール）。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - セキュリティエンジニア
    - 開発者
    - QAエンジニア
  latest_highlight: 2026年11月にZAP 2.17.1（公式署名・Microsoft Store/Homebrew対応・JRE修正）を公開し、12月にはOWASP PTK v0.12.0統合を強化
  update_frequency: 高
evaluation:
  score: 95
  base_score: 70
  plus_points:
    - point: 10
      reason: 世界トップクラスの利用実績を誇るOSSのDASTツールであり、無料で全機能が利用可能
    - point: 5
      reason: コミュニティによる豊富なアドオン（Marketplace）と強力な拡張性
    - point: 5
      reason: CI/CDや自動化（Automation Framework, GitHub Actions連携等）のサポートが非常に強力
    - point: 5
      reason: LLM Supportアドオン、AI支援認証、MCPサーバー連携、OWASP PTK統合など最新トレンドへの対応が迅速
  minus_points:
    - point: 0
      reason: 特になし
  summary: 無料かつオープンソースでありながら、強力な自動化機能・拡張性とAI/MCP連携・公式署名配布を備えた代表的なDASTツール
links:
  github: https://github.com/zaproxy/zaproxy
  deepwiki: https://deepwiki.com/zaproxy/zaproxy
  documentation: https://www.zaproxy.org/docs/
videos:
  youtube: https://youtu.be/WY89U4ovSmo
  youtube_shorts: https://youtu.be/FWn3HDKZbdo
relationships:
  related_tools:
    - Burp Suite
    - ARTEX
    - Tsunami Security Scanner
    - Keygraph
---

# **ZAP 調査レポート**

## **1. 基本情報**

* **ツール名**: ZAP (Zed Attack Proxy)
* **ツールの読み方**: ザップ
* **開発元**: Checkmarx / ZAP Dev Team
* **公式サイト**: [https://www.zaproxy.org/](https://www.zaproxy.org/)
* **関連リンク**:
  * GitHub: [https://github.com/zaproxy/zaproxy](https://github.com/zaproxy/zaproxy)
  * DeepWiki: [https://deepwiki.com/zaproxy/zaproxy](https://deepwiki.com/zaproxy/zaproxy)
  * ドキュメント: [https://www.zaproxy.org/docs/](https://www.zaproxy.org/docs/)
* **カテゴリ**: セキュリティ/脆弱性診断
* **概要**: ZAPは世界で最も広く利用されているオープンソースのWebアプリケーションセキュリティスキャナー（DASTツール）である。ペネトレーションテストの手動支援や、CI/CDパイプラインでの自動脆弱性テストに用いられ、初心者からプロフェッショナルまで幅広く利用されている。2026年現在はLLM SupportアドオンやMCPサーバー連携、OWASP PTK統合などによりAI支援型セキュリティテストの基盤としても進化している。

## **2. 目的と主な利用シーン**

* **解決する課題**: WebアプリケーションやAPI（さらにMCPサーバーなどのモダンなインターフェース）に潜むセキュリティ脆弱性（XSS、SQLインジェクション、設定不備など）の早期発見と修正。
* **想定利用者**: セキュリティエンジニア、開発者、QAエンジニア、ペネトレーションテスター
* **利用シーン**:
  * WebアプリケーションやAPIのリリース前における自動・手動での脆弱性診断
  * CI/CDパイプライン（DevSecOps）への組み込みによる自動セキュリティテスト（回帰テスト）
  * 開発中におけるリクエスト／レスポンスの傍受（ローカルプロキシとしての利用）とデバッグ
  * AIエージェント（MCPクライアント）やLLM Supportアドオンを用いた対話型・自律型の脆弱性調査や修正プロンプト生成

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者・セキュリティ担当者"]
    A["対象URL・認証・自動化計画を指定"]
    E["アラート精査・修正プロンプト活用"]
  end
  subgraph ZAP["ZAP (コア・アドオン)"]
    B["Client SpiderでSPA・APIを探索"]
    D["アラート重複排除・レポート生成"]
  end
  subgraph Target["対象Webアプリ・API"]
    C["パッシブ・アクティブスキャン実行"]
  end
  subgraph AI["LLM・MCPクライアント (任意)"]
    F["診断指示・アラート要約・修正提案"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  F --> B
  D --> F
```

* **代表的な流れ**: 利用者（またはMCP経由のAIクライアント）が対象URLとスキャン計画を指定すると、ZAPがClient Spider等を用いて対象アプリケーションやAPIを探索し、パッシブ・アクティブスキャンを実行する。検出結果は重複排除・Systemic Alerts分類を経てレポート化され、利用者は必要に応じてLLM Support機能でアラートの解釈や修正プロンプト生成を行える。

## **3. 主要機能**

* **インターセプトプロキシ (Intercepting Proxy)**: ブラウザとWebアプリケーション間のHTTP/HTTPS通信を傍受・検査・改ざんする。手動診断の基盤となる。
* **アクティブスキャン (Active Scan)**: 既知の攻撃ペイロードを送信し、システムを実際に攻撃して脆弱性を発見する動的テスト機能。
* **パッシブスキャン (Passive Scan)**: リクエストとレスポンスを安全に監視し、HTTPヘッダーの欠落や脆弱なサーバー／ミドルウェアバージョン（PHP2ShellやNGINX2Root等の既知脆弱性バージョン）を検査する。
* **スパイダー (Traditional / Client Spider)**: リンクやDOMをたどってサイト全体を探索する機能。現在はブラウザ拡張機能を介してDOMにアクセスするClient Spiderが推奨標準となっており、2026年9月には従来のAJAX Spiderがナイトリー／週次ビルドから削除されMarketplace提供へ移行した。
* **ファザー (Fuzzer)**: パラメータに対して大量の無効なデータや予期しないペイロードを送信し、予期せぬ動作を誘発させる。
* **オートメーションフレームワーク (Automation Framework)**: YAMLベースのプロファイルでスキャンの一連の流れをジョブ（`llm-config`等の拡張ジョブを含む）として定義・自動化し、CLIから実行できる機能。
* **LLM Support アドオン（オプトイン）**: 2026年8月に正式リリースされた拡張機能。Azure OpenAI、Claude、Google Gemini、Ollama（ローカルモデル）、OpenAI互換エンドポイントと連携し、LLM Chatパネルでのアラート解析、OpenAPI定義の解釈、修正プロンプト生成、MCP連携などを可能にする。`Trusted`プロバイダー設定によりデータ送信範囲を厳格に制御できる。
* **ZAP MCP Server / MCPスキャン対応**: Model Context Protocol（MCP）サーバーとしてZAPを外部AIアシスタントへ公開し、自然言語でのスキャン制御・アラート確認が可能。さらにMCPサーバー自体をファーストクラスの診断対象としてスキャンする機能も備える。
* **ZAP Browser Extension / OWASP PTK統合**: ブラウザ上でZestスクリプトの閲覧・編集・リプレイが可能な内蔵Script Viewer（v0.3.0）や、OWASP PTK（v0.12.0でPTK 10.0.0を同梱）によるChromiumオフスクリーンDAST・ランタイム証跡連携を提供する。
* **Marketplace (アドオン) & Authentication Helper**: コミュニティやコアチームが開発した拡張機能を柔軟に追加できる。Authentication HelperはOAuth 2.0（`client_credentials` / `password`）やAI支援認証フロー解析にも対応する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのJavaベース・デスクトップ／ヘッドレス（デーモン）アプリケーション。クライアント（ブラウザ、CLI、CI/CDランナー、MCPクライアント）と対象Webアプリケーション／APIの間にプロキシとして介在する構成を基本とする。
* **主要コンポーネントとデータフロー**:
  * **プロキシエンジン・通信履歴DB**: ブラウザやクライアントからの通信をローカルのインターセプトプロキシ（デフォルト `localhost:8080`）で終端・中継し、ローカルDB（HSQLDB）にセッション履歴とSite Treeを保存する。
  * **探索・スキャン層**: Traditional / Client Spider、OpenAPI / GraphQLインポーターがSite Treeを構築し、Passive Scan（非侵襲）およびActive Scan（攻撃ペイロード送信）ルールが実行される。設定はGlobal Scan Policy Manager（GSPM）で一元化する開発が進行中である。
  * **自動化・拡張・AI連携層**: Automation Framework、REST API、ZAP MCP Serverが外部からの制御口を提供する。LLM Supportアドオンは明示的にインストール・設定された場合のみ、信頼設定（Trusted / Untrusted）に従って外部またはローカルLLMへデータを送信する。
* **特筆すべき要素技術**:
  * Java 17以上（次期2.18.0ではJava 21必須を予定）のJVM実行環境、ルートCA証明書によるTLSインターセプト（DeepVioletによるTLS解析を含む）、Dockerコンテナ実行、ブラウザ拡張機能（Client Spider / OWASP PTK / Script Viewer）、Android向けVPNトンネリングアドオン（`zaptun`）。

```mermaid
flowchart TB
  subgraph Clients["クライアント・制御層"]
    Browser["ブラウザ / 拡張機能<br>(Client Spider / OWASP PTK)"]
    CLI["CI/CD・CLI<br>(Automation Framework / Docker)"]
    MCPClient["AIアシスタント<br>(MCPクライアント)"]
  end

  subgraph Core["ZAPコア (JVM / ローカル実行)"]
    Proxy["インターセプトプロキシ<br>(localhost:8080)"]
    API["REST API / MCP Server"]
    DB["ローカルセッションDB<br>(HSQLDB / Site Tree)"]
    Scanner["パッシブ・アクティブ<br>スキャンエンジン"]
    Alerts["アラート管理<br>(重複排除 / Systemic Alerts)"]
  end

  subgraph Target["診断対象"]
    App["Webアプリ / API /<br>MCPサーバー"]
  end

  subgraph LLM["LLMプロバイダー (オプトイン)"]
    LLMAPI["Claude / Gemini / OpenAI互換 /<br>Ollama (ローカル)"]
  end

  Browser -->|"HTTP / HTTPS"| Proxy
  CLI -->|"YAMLジョブ実行"| API
  MCPClient -->|"MCP"| API
  API --> Scanner
  Proxy --> DB
  Proxy -->|"中継・検査"| App
  DB --> Scanner
  Scanner -->|"攻撃ペイロード送信"| App
  Scanner --> Alerts
  Alerts -->|"レポート出力"| CLI
  Alerts -->|"Trusted設定時のみ送信"| LLMAPI
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Java 17以上の実行環境（デスクトップ版のZAP 2.16.0以降。次期ZAP 2.18.0ではJava 21が必須となる予定）
  * Docker環境（コンテナで実行する場合）
  * アカウント作成・クレジットカード登録は不要
* **インストール/導入**:
  * ZAP 2.17.1以降、Windows / macOSパッケージは公式にコード署名されており、SmartScreenやGatekeeperの警告なしで導入できる。
  * **Windows**: 公式サイトまたは **Microsoft Store** からインストール可能。
  * **macOS**: **Homebrew** でのインストールに対応（`brew install --cask zap`）。
  * **Docker（CLI / CI実行）**:

    ```bash
    # Dockerを利用した起動例（安定版のCLI実行）
    docker run -v $(pwd):/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://www.example.com -g gen.conf -r testreport.html
    ```

* **初期設定**:
  * デスクトップ版の場合、ブラウザのプロキシ設定をZAP（デフォルトは `localhost:8080`）に向け、ZAPのルートCA証明書をブラウザにインポートする。
  * LLM機能を利用する場合は、Marketplaceから「LLM Support」アドオンをインストールし、`Options → LLM` からプロバイダー（クラウドAPIまたはローカルのOllama）と信頼設定（Trusted）を構成する。
* **クイックスタート**:
  * デスクトップ版を起動し、「Quick Start」タブから対象のURLを入力して「Automated Scan」をクリックするだけで、Client Spider等による探索とアクティブスキャンが自動で開始される。

## **6. 特徴・強み (Pros)**

* **完全無料のオープンソース**: 商用ツールに見られるようなスキャン回数、スキャン対象、機能の制限がなく、すべて無料で利用できる。
* **強力な自動化とDevSecOpsへの親和性**: Automation Framework、GitHub Actions向け公式アクション（`zap-action`）、充実したREST API、公式Dockerイメージなど、CI/CDへの組み込みを前提とした機能が豊富。
* **高い拡張性と最新AIトレンドへの追従**: Marketplaceを通じたアドオン提供により常に進化している。LLM Supportアドオン、AI支援認証、MCPサーバー連携、OWASP PTK統合など、最新技術への対応が非常に早い。
* **導入障壁の低減（公式署名配布）**: ZAP 2.17.1からWindows/macOSパッケージが公式署名され、Microsoft StoreやHomebrew経由での安全な導入・更新が可能になった。
* **巨大なコミュニティ**: 多くのユーザーとコントリビューターによって支えられており、情報収集やトラブルシューティングが容易。

## **7. 弱み・注意点 (Cons)**

* **学習コストと設定の複雑さ**: 機能が多岐にわたるため、複雑な認証（SSOやトークン認証など）の突破や、Automation Frameworkの高度なカスタマイズには深い理解が必要。
* **誤検知（False Positives）**: アクティブスキャン・パッシブスキャンともに誤検知が発生しやすいため、スキャン結果を鵜呑みにせず、人間の専門家による精査・チューニングが必要。
* **Javaランタイム要件の変化**: デスクトップアプリケーションの動作にJava 17以上が必要であり、次期ZAP 2.18.0ではJava 21が必須となる予定（Dockerや同梱JRE付きインストーラーを使えば管理負荷は軽減可能）。
* **日本語対応状況**: デスクトップUIの一部メニューは多言語化（日本語を含む）されているものの、翻訳が不完全な箇所が多く、公式ドキュメント・ブログ・アドオンUIは英語中心である。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版** | 無料 | すべての機能（コア機能、Marketplaceの全アドオン）が制限なく利用可能。 |

* **課金体系**: 完全無料（Apache License 2.0）
* **無料トライアル**: なし（常に無料）
* **備考**: ツール自体は無料だが、ZAPコアチームによる有償のプロフェッショナルサービス・サポートを受けることも可能。なお、LLM Supportアドオンで外部クラウドLLMを利用する場合は、各プロバイダー側のAPI利用料が別途発生する（Ollama等のローカルモデル利用時は不要）。

## **9. 導入実績・事例**

* **導入企業**: 規模を問わず、世界中の企業、政府機関、オープンソースプロジェクトで広く利用されている。個別の企業名は公式サイト上でもケーススタディとして網羅的には列挙されていないが、オープンソースDASTの事実上の標準ツールとして認知されている。
* **導入事例**:
  * 開発のCI/CDパイプライン（GitHub Actions, GitLab CI, Jenkins等）に組み込まれ、毎日のビルドで脆弱性を自動チェックする用途で広く活用されている。
  * 2026年7月には「vibe coding」などのAI生成コードに対するセキュリティ検証需要の高まりを受け、月間起動数が1,300万回を突破（前月比約45%増）したことが公式ブログで報告されている。
* **対象業界**: ソフトウェア開発、金融、教育、Eコマース、政府機関など、Webアプリケーションを扱うあらゆる業界。

## **10. サポート体制**

* **ドキュメント**: [公式ドキュメント](https://www.zaproxy.org/docs/)、ZAP Desktop User Guide、動画チュートリアルなどが非常に充実している（英語中心）。
* **コミュニティ**: ZAP User Group (Google Groups) やGitHubのIssue/Discussionなどで活発なサポートが行われている。
* **公式サポート**: 基本的にコミュニティ主導だが、コアチームメンバーによる有償のプロフェッショナルサービスが提供されている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 強力なREST APIを備えており、外部プログラムからほぼすべての操作（スキャンの開始・停止、結果の取得、設定の変更等）が可能。
* **外部サービス連携**: Jenkins、GitHub Actions、GitLab CI/CD、DefectDojo（脆弱性管理）、OWASP PTK、MCP (Model Context Protocol) クライアント、各種LLMプロバイダー（Azure OpenAI, Claude, Google Gemini, Ollama, OpenAI互換エンドポイント）、CyberChef（Encode/Decode/Hashアドオン経由）、Android端末（`zaptun`アドオン経由）など、幅広いエコシステムと統合されている。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **CI/CD (GitHub Actions / GitLab CI等)** | ◎ | 公式アクションやDockerイメージが完備されており、パイプラインへの統合が標準的にサポートされている。 | 大規模なスキャンの場合はCIの実行時間が長くなるため、設定のチューニングが必要。 |
| **モダンWebフレームワーク (React / Vue 等)** | ◯ | Client SpiderやOWASP PTK統合により、JavaScriptを多用するSPAのクローリングに対応している。 | 従来のTraditional Spiderや非推奨化したAJAX Spiderでは探索漏れや環境差異が生じるため、Client Spiderの利用が推奨される。 |
| **AIアシスタント / エージェント (MCP / LLM)** | ◎ | LLM Supportアドオンの正式リリースとMCPサーバー連携により、Claude・Gemini・Ollama等と統合して対話的な診断や修正提案が可能。 | 外部LLMへHTTPトラフィックを送信する際は、`Trusted`設定と機密情報のマスキング方針を明確に定める必要がある。 |
| **API (OpenAPI / GraphQL / OAuth 2.0)** | ◎ | OpenAPI（LLM支援インポート対応）やGraphQL定義からの探索に加え、Authentication HelperがOAuth 2.0非対話型グラントに対応。 | 複雑な多段階認証や独自のトークン更新フローにはスクリプト調整が必要。 |

## **12. セキュリティとコンプライアンス**

* **認証**: アプリケーションの複雑な認証（Cookie, トークン, OAuth 2.0 `client_credentials`/`password`, スクリプトベースのブラウザ認証, AI支援認証フロー解析等）をサポートし、認証後のセッションを維持した状態でのスキャンが可能。
* **データ管理**: スキャンデータはローカルのデータベース（HSQLDB等）に保存され、ユーザーが意図しない限り外部サーバーにデータは送信されない。LLM Supportアドオンも完全オプトイン方式であり、`Trusted` / `Untrusted` の区分でプロバイダーへ送る情報量（生HTTPメッセージ送信可否など）を制御する。
* **準拠規格**: ツール自体がSaaSのSOC2やISO27001を取得している形態ではなく、ローカル／オンプレミス実行型のOSSである。スキャンルールはOWASP Top 10、API Security Top 10などの主要な脆弱性診断基準の項目をカバーしている。また、ZAP 2.17.1ではmacOS同梱JREの脆弱性（CVE-2026-114938）への修正やバイナリの公式コード署名など、ツール自身のサプライチェーンセキュリティも強化されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 非常に多機能であるため、初学者には情報量が多く複雑に感じられるインターフェースだが、ZAP HUDや「Quick Start」タブ、内蔵Script Viewerなど手軽に利用開始できる工夫がなされている。
* **学習コスト**: 基本的な自動スキャンを実行するだけであれば数分で習得可能だが、サイト固有の認証設定の自動化や、Zestスクリプトの作成、Automation Frameworkの詳細なカスタマイズを行うためには一定の学習コストがかかる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Automation Frameworkの活用**: 従来のような複雑なAPI呼び出しスクリプトを書くのではなく、Automation Frameworkを用いて設定をYAMLファイルで宣言的に管理し、CI/CDに組み込む方法が強く推奨されている。
  * **Client SpiderとOWASP PTKの活用**: モダンSPAに対しては、非推奨化したAJAX SpiderではなくClient Spider（およびオフスクリーンDAST対応のOWASP PTKアドオン）を利用して探索・検出精度を向上させる。
  * **APIスキーマからのスキャン**: OpenAPI（Swagger）やGraphQLのアドオンを利用して、APIの定義ファイルから直接正確にエンドポイントを読み込み、スキャンを行う。
  * **LLM連携のプライバシー制御**: 社内システムを診断する際にLLM Supportを使う場合は、Ollama等のローカルモデルを使うか、`Trusted`設定を厳格に管理する。
* **陥りやすい罠 (Antipatterns)**:
  * **未許可の本番環境へのスキャン**: アクティブスキャンは実際の攻撃ペイロードを送信するため、データの破壊やパフォーマンス低下を引き起こす危険がある。許可されていない環境には絶対に実行してはならない。
  * **認証設定の省略**: 認証を通過できないままスキャンを行い、「脆弱性なし」と判断してしまう（実際にはログイン画面しかスキャンできていない）ケース。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2（ZAP by Checkmarx名義）、Capterra（OWASP ZAP名義）、および技術系ブログやコミュニティ。
* **総合評価**: 約 **4.7 / 5.0 (G2)**、**5.0 / 5.0 (Capterra、レビュー件数は少数)**。「最も人気のあるOSSセキュリティツール」として広く支持されている。
* **ポジティブな評価**:
  * 「完全無料でフル機能が利用でき、商用ツールに劣らないコストパフォーマンスである。」（G2）
  * 「CI/CDパイプラインやDockerコンテナへの統合が容易で、DevSecOpsの自動化に最適。」（G2）
  * 「自動スキャン（スパイダー／アクティブ・パッシブスキャン）と手動診断（プロキシ／ファザー）の双方を1ツールでカバーできる。」（G2）
* **ネガティブな評価 / 改善要望**:
  * 「自動スキャン時の誤検知（False Positives）がそれなりに発生するため、人間による精査に手間がかかる。」（G2）
  * 「機能が多すぎてUIが複雑。初学者にはどこから手をつけていいか分かりにくい。」（G2 / コミュニティ）
  * 「モダンなSPAや複雑な認証フローを持つアプリでは、チューニングや設定に学習コストがかかる。」（コミュニティ）
* **特徴的なユースケース**:
  * LLM SupportアドオンやMCP連携を利用して、AIエージェントに自然言語で脆弱性スキャンやアラート分析を実行させたり、AI生成コード（vibe coding）のリリース前チェックに活用するワークフローが広がっている。

## **16. 直近半年のアップデート情報**

* **2026-12**: OWASP PTKアドオン v0.12.0をリリース（OWASP PTK 10.0.0を同梱）。ChromiumでのオフスクリーンDAST実行に対応し、バックグラウンドService Workerの停止によるスキャン中断を解消。認証・自動化の安定性改善およびJavaScript解析の誤検知削減を実施。
* **2026-11-29**: **ZAP 2.17.1**（セキュリティリリース）を公開。macOS同梱JREを17.0.21.1+2へ更新し、CVE-2026-114938（Java4Shell）へ対処。ZAP初の公式コード署名済みWindows / macOSパッケージ配布によりSmartScreen / Gatekeeper警告を解消し、**Microsoft Store**での公開および**Homebrew**への復帰を実現。また同月、Authentication HelperのAI支援認証フロー解析、Android向けワンクリックVPNプロキシアダプター `zaptun`、NGINX2Root等の脆弱サーバー検出パッシブスキャンルールも追加。
* **2026-10**: Authentication HelperアドオンにOAuth 2.0（`client_credentials`および`password`グラント）の初期サポートを追加。ZAP Browser Extension v0.3.0にZestスクリプトの閲覧・編集・リプレイが可能な内蔵Script Viewerを実装。パッシブスキャンにPHP2Shell等のバージョン検出ルールを追加。
* **2026-09**: ナイトリー／週次DockerビルドからのレガシーAJAX SpiderおよびDOM XSSアドオンの削除を完了し、QuickStartとAutomation FrameworkのデフォルトをClient Spiderへ完全移行。Active / Passive / Scriptスキャンルールの設定を一元化するGlobal Scan Policy Manager（GSPM）フェーズ1をdevモード向けに導入。
* **2026-08**: **LLM Supportアドオン**を正式リリース（Azure OpenAI, Claude, Google Gemini, Ollama, OpenAI互換エンドポイント対応、`Trusted`制御、LLM Chatパネル、`llm-config` Automation Frameworkジョブ等）。レガシーAJAX Spider / DOM XSSアドオンのMarketplace移行プロセスを開始。
* **2026-07**: AI支援による「vibe coding」等のセキュリティチェック需要を受け、月間起動数が1,300万回を突破（前月比約45%増）。Client SpiderをモダンWebアプリ探索の正式な推奨ツールとして位置付け。
* **2026-06**: OWASP PTKを用いた自動化機能がフェーズ2にアップデート。また、同月にZAPのアップデート情報まとめ（May 2026）が公開された。
* **2026-05**: ZAPがMCPサーバーのファーストクラスのターゲットとしてスキャン可能になったことを発表。また、OWASP PTKを用いた自動化機能がフェーズ1として導入された。
* **2026-04**: 「Generate Fix Prompt」機能が追加され、LLMを用いて脆弱性を修正するためのプロンプト（Vibe Coding Security Fixes）生成が容易になった。また、ZAP MCP Serverがリリースされ、AIアシスタントと自然言語でZAPを連携可能に。さらにOWASP PTKの検出結果をZAPのアラートとして統合できるようになった。Kubernetes環境でKROを用いてZAPを使用する方法も紹介された。
* **2026-03**: 静的解析を利用してZAPのActive Scanを効率化するGuided ZAP Scansの手法が紹介された。また、ZAPのTLS解析エンジンとしてDeepVioletが導入された。
* **2026-02**: カスタムブラウザおよびその環境設定のサポートが追加。また、GraphQLスキーマの循環参照（Circular Type References）の検出機能が強化され、ZAPのEncode/Decode/HashアドオンからCyberChefを利用可能になった。次期バージョンのZAP 2.18.0ではJava 21が必須になることも発表された。
* **2025-12**: ZAP 2.17.0 リリース。アラートの重複排除（De-duplication）、システム全体に関わるアラート（Systemic Alerts）の分類、インサイト機能、およびディスク・メモリ不足時のエラーハンドリング改善が導入された。
* **2025-01**: ZAP 2.16.0 リリース。Java 17が必須要件となり、ブラウザベースのDOM探索を行うClient Spiderの標準化、UIタブの分離機能、標準的なスキャンポリシー定義、Site Treeの出力とプルーニング機能などが追加された。

(出典: [ZAP GitHub Releases](https://github.com/zaproxy/zaproxy/releases), [The ZAP Blog](https://www.zaproxy.org/blog/), [ZAP Roadmap](https://www.zaproxy.org/docs/roadmap/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (ZAP) | Burp Suite | ARTEX | Keygraph | Tsunami Security Scanner |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | インターセプトプロキシ | ◎<br><small>多機能で拡張性が高い</small> | ◎<br><small>業界標準。直感的なUI</small> | ◯<br><small>録画型MITMプロキシ内蔵</small> | ×<br><small>自律実行型のため非搭載</small> | ×<br><small>ネットワークスキャナー型</small> |
| **自動化** | スキャンとCI/CD統合 | ◎<br><small>Automation Framework・公式アクションが強力</small> | ◯<br><small>Enterprise版で対応だが高コスト</small> | ◯<br><small>セルフホスト・自律ループ実行</small> | ◎<br><small>GitHub/GitLab連携と修正PR生成</small> | ◯<br><small>CI/自動化向けCLI・プラグイン</small> |
| **AI連携** | AIエージェント / LLM統合 | ◎<br><small>LLM Support・MCP・AI支援認証</small> | ◎<br><small>Burp AT (Pro版以上)</small> | ◎<br><small>デュアルグラフ型AI自律探索</small> | ◎<br><small>実エクスプロイト実証AI基盤</small> | ×<br><small>非対応（プラグイン主導）</small> |
| **精度** | 誤検知の少なさ | △<br><small>自動スキャンは精査が必要</small> | ◯<br><small>成熟した検出エンジン</small> | ◯<br><small>HTTP証跡(POE)の機械検証</small> | ◎<br><small>「No exploit, no report」方針</small> | ◎<br><small>深刻脆弱性に特化した高確度検出</small> |
| **拡張性** | コミュニティプラグイン | ◎<br><small>豊富な無料アドオン(Marketplace)</small> | ◎<br><small>BApp Storeが非常に充実</small> | ◯<br><small>OSS (AGPL-3.0)</small> | ◯<br><small>OSS版Shannon (AGPL-3.0)</small> | ◯<br><small>Templated Detector等のプラグイン</small> |
| **非機能要件** | コストパフォーマンス | ◎<br><small>完全無料のOSS</small> | △<br><small>Pro版は$499/年〜、無料版はスキャナー非搭載</small> | ◯<br><small>OSS無料だがLLM APIコスト要</small> | ◯<br><small>OSS版あり、商用は$50/月〜</small> | ◎<br><small>完全無料のOSS</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **ZAP** | オープンソースで無料のDASTツール。 | 完全無料で全機能が利用でき、CI/CD統合・API制御・LLM/MCP連携・公式署名配布とバランスが非常に優れている。 | 高度なカスタマイズには学習コストがかかり、自動スキャン時の誤検知精査が必要。 | CI/CDに自動DASTを組み込みたい場合や、コストを抑えて手動・自動双方のWeb脆弱性診断を行いたい場合。 |
| **Burp Suite** | 業界標準の商用ペネトレーションテストツール。 | 直感的なUIと手動診断ツール群（Repeater, Intruder等）に加え、2026年7月導入のAIエージェント「Burp AT」を備える。 | Community版はスキャナー非搭載で、Pro版は$499/年〜、CI/CD向けEnterprise版はさらに高コスト。 | 専門のセキュリティエンジニアが高度な手動ペネトレーションテストを主軸に行う場合。 |
| **ARTEX** | デュアルグラフ構造と録画型MITMプロキシを備えたセルフホスト型AI自律ペネトレーションテストシステム。 | 攻撃経路・資産グラフ管理と実HTTP証跡（POE）の機械検証により説明責任が高い。 | 英語UI中心で、LLMトークン消費コストと厳格な安全運用体制が求められる。 | AIエージェントによる自律的な探索と実トラフィック証跡の検証を重視するレッドチーム運用の場合。 |
| **Keygraph** | ソースコード解析とライブ環境での実エクスプロイト実行を行う継続的AIペネトレーションテスト基盤（OSS版Shannonを提供）。 | 「No exploit, no report」により誤検知を大幅に削減し、修正PRの自動生成まで一気通貫で自動化。 | 隔離環境が必須で、1回のフルスキャンに時間とLLM APIコストがかかる。 | 誤検知を極力減らし、実証済みの脆弱性修正PRまで自動化したい開発・DevSecOpsチームの場合。 |
| **Tsunami Security Scanner** | Google開発の汎用ネットワークセキュリティスキャナー。 | 高確度かつ深刻度の高いインフラ／ネットワーク脆弱性（RCE等）の検出に特化。 | Webアプリの詳細な手動診断やDOMベースのSPA探索は対象外。 | サーバー・コンテナ・ネットワーク層の重大な既知脆弱性を低誤検知で広く監視したい場合。 |

## **18. 総評**

* **総合的な評価**:
  ZAPは、完全無料のオープンソースでありながら、商用ツールに匹敵する機能と圧倒的な自動化親和性を持つWebアプリケーションセキュリティスキャナーである。2026年後半にはLLM Supportアドオンの正式リリース、Client Spiderへの完全移行、OWASP PTK v0.12.0統合、さらにはZAP 2.17.1での公式署名パッケージ配布（Microsoft Store / Homebrew対応）を達成し、使いやすさ・安全性・AI連携のすべてにおいて大きく前進した。
* **推奨されるチームやプロジェクト**:
  CI/CDパイプラインに自動DASTを組み込みたい開発チームやQAチーム、予算を抑えて本格的なWeb脆弱性診断を内製化したい組織、およびLLM／MCP連携を取り入れたモダンなDevSecOpsワークフローを構築したいチームに強く推奨される。
* **選択時のポイント**:
  専門テスターによる高度な手動診断UIを重視する場合はBurp Suite（商用）、誤検知ゼロに近い実エクスプロイト検証や自律探索を重視する場合はKeygraphやARTEX、ネットワーク／インフラ層の重大脆弱性監視にはTsunami Security Scannerとの使い分け・併用が有効である。総合的な導入コスト・拡張性・CI/CD自動化の観点では、ZAPが依然として最有力かつ定番の選択肢となる。
