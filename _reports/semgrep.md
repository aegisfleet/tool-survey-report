---
title: Semgrep 調査レポート
tool_name: Semgrep
tool_reading: セムグレップ
category: セキュリティ/静的解析
developer: Semgrep, Inc.
official_site: https://semgrep.dev/
date: '2026-06-08'
last_updated: '2026-12-28'
tags:
  - SAST
  - SCA
  - シークレットスキャン
  - オープンソース
  - AI
description: AI推論と高速な静的解析、エージェント向け保護機能を備えた開発者フレンドリーなAgentic AppSecプラットフォーム
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: $30/月
  target_users:
    - 開発者
    - セキュリティチーム
  latest_highlight: 2026年12月のv1.190.0でCLI非推奨通知を強化したほか、Semgrep Agentic AppSec Platform（Guardian / Mandoline）、Preflight（パブリックベータ）、SPDX 2.3 SBOM出力、MCP一括AIトリアージに対応。
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 5
      reason: 静的解析・到達可能性分析とAI推論（Multimodal / Mandoline）を組み合わせた高精度な検知・自動修正
    - point: 5
      reason: 高速なスキャンと軽量な動作環境、AIコーディングエージェント連携（Guardian / MCP）
    - point: 4
      reason: 開発者のワークフロー（PR / Preflight / IDE）へのシームレスな統合
    - point: 3
      reason: コミュニティが提供する豊富なオープンソースルール
  minus_points:
    - point: -2
      reason: 日本語UIやドキュメントが公式には提供されていない
  summary: 高速な静的解析とAIによる強力な誤検知削減に加え、AIコーディングエージェント時代のセキュリティ保護（Guardian）を備えた次世代AppSecプラットフォーム
links:
  github: https://github.com/semgrep/semgrep
  deepwiki: https://deepwiki.com/semgrep/semgrep
  documentation: https://docs.semgrep.dev/
relationships:
  related_tools:
    - SonarQube
    - Trivy
    - Socket
    - CodeQL
    - Snyk Code
---

# **Semgrep 調査レポート**

## **1. 基本情報**

* **ツール名**: Semgrep
* **ツールの読み方**: セムグレップ
* **開発元**: Semgrep, Inc.
* **公式サイト**: [https://semgrep.dev/](https://semgrep.dev/)
* **関連リンク**:
  * GitHub: [https://github.com/semgrep/semgrep](https://github.com/semgrep/semgrep)
  * DeepWiki: [https://deepwiki.com/semgrep/semgrep](https://deepwiki.com/semgrep/semgrep)
  * ドキュメント: [https://docs.semgrep.dev/](https://docs.semgrep.dev/)
* **カテゴリ**: セキュリティ/静的解析
* **概要**: Semgrepは、高速でオープンソースの静的解析エンジンを核とするコードセキュリティプラットフォームであり、SAST（静的アプリケーションセキュリティテスト）、SCA（ソフトウェアコンポジション解析）、シークレットスキャンを提供します。2026年11月にはAIコーディングエージェント時代に向けた「Semgrep Agentic AppSec Platform」および「Semgrep Guardian」「Mandoline」を展開し、パターンマッチングとAI推論の組み合わせによって誤検知を削減しつつ、コード生成時点からの脆弱性防止と修正ガイダンスを実現しています（CLI最新安定版: v1.190.0、2026年12月時点）。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のSASTツールが抱える「スキャン速度の遅さ」と「膨大な誤検知」、さらにAIコーディングエージェントによる大量のコード生成でレビューが追いつかない課題を解消し、開発スピードを落とさずにセキュリティ品質を確保する。
* **想定利用者**: ソフトウェアエンジニア、AppSec（アプリケーションセキュリティ）エンジニア、CISO、AIコーディングエージェントを運用する開発チーム
* **利用シーン**:
  * CI/CDパイプライン（プルリクエスト等）やPreflightレビューにおけるマージ前の自動コードスキャン
  * 開発者のIDE内およびAIコーディングエージェント（Cursor、Claude Code、Codex等）実行時のリアルタイムな脆弱性チェック
  * OSSの依存関係における脆弱性・到達可能性（Reachability）の分析とSBOM（CycloneDX / SPDX 2.3）出力

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Dev["開発者・AIエージェント"]
    A["コード作成・PR作成"]
    E["修正パッチを確認・適用"]
  end
  subgraph Local["Semgrep CLI・Guardian"]
    B["生成コード・差分を即時解析"]
  end
  subgraph Platform["Semgrep AppSec Platform"]
    C["ルール評価・到達可能性分析"]
    D["AIトリアージ・修正案生成"]
  end
  subgraph SCM["SCM・チケット基盤"]
    F["PRコメント・Preflight通知"]
  end
  A --> B
  B --> C
  C --> D
  D --> F
  F --> E
```

* **代表的な流れ**: 開発者またはAIコーディングエージェントがコードを作成・PR化すると、ローカルのCLI・Semgrep GuardianやCI上のスキャナが差分を即時解析します。解析メタデータを受け取ったAppSec Platformがルール評価・到達可能性分析とAIトリアージを実行し、修正提案をPRコメント（Preflight含む）やJiraチケット経由で開発者へ返却します。

## **3. 主要機能**

* **Semgrep Code (SAST)**: 独自のルールやAI推論を用いて、ソースコード内の脆弱性、バグ、論理的な欠陥を高速に検出します。クロスファイル（Pro）テイント解析により誤検知を抑えつつ真陽性率を高めています。
* **Semgrep Supply Chain (SCA)**: 依存関係の脆弱性を検出するだけでなく、脆弱なコードが実際にアプリケーションから呼び出されているか（到達可能性）を分析し、対応優先度を明確にします。CycloneDXおよびSPDX 2.3 JSON形式でのSBOMエクスポートにも対応しています。
* **Semgrep Secrets**: セマンティック解析やエントロピー解析を用いて、ソースコード内にハードコードされたAPIキーやシークレット情報を高精度に検出・検証します。履歴スキャンや`--compute-secret-hash`によるバージョン付きハッシュ出力も備えます。
* **Semgrep Multimodal**: 決定論的な静的解析とAI推論（LLM）を組み合わせ、IDORやビジネスロジックの欠陥など、従来の静的解析では困難だった複雑な脆弱性を検出し、誤検知を大幅に削減します。
* **Semgrep Assistant**: AIを活用して検出結果の自動トリアージを行い、開発者向けにプルリクエスト上で具体的な修正コード（Autofix）やガイダンスを提供します。
* **Semgrep Guardian**: 開発者環境やAIコーディングエージェント（Claude Code、Codex、Cursor等）のフック・MCP経由で動作し、生成されたコードの脆弱性・シークレット・サプライチェーンリスクをPR提出前に即時検知・抑止します。2026年11月にSupply Chain保護が一般提供（GA）されました。
* **Semgrep Preflight (パブリックベータ)**: GitHubおよびGitLabのプルリクエスト／マージリクエストに対してマージ前にセキュリティレビューを実施し、変更に潜むリスクを早期にフィードバックします。
* **Semgrep MCP Server**: Model Context Protocol（MCP）サーバーを通じて、Cursor・Claude Code・ChatGPT/Codex等からスキャン実行、タグ・ユーザー管理、最大1,000件の一括AIオートトリアージを実行できます。
* **Semgrep AppSec Platform / Unified Policies**: 組織全体のセキュリティポリシー（Code / Secrets / Supply Chainを統合したUnified Policies）やスキャン結果の一元管理、レポーティング、CI/CD統合を提供するクラウドプラットフォームです。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの静的解析エンジン（CLI / CI / Guardian）とクラウド管理プレーン（Semgrep AppSec Platform）を組み合わせたハイブリッド構成です。デフォルトではソースコード自体はローカルまたはCI環境内で解析され、検出メタデータのみがクラウドへ送信されます。
* **主要コンポーネントとデータフロー**:

```mermaid
flowchart TB
  subgraph Client["開発環境・CIランナー"]
    Code["ソースコード・ロックファイル"]
    CLI["Semgrep CLI・マルチコア解析エンジン"]
    Guardian["Semgrep Guardian (IDE・エージェントフック)"]
  end
  subgraph Analysis["解析・エージェント基盤"]
    Parser["Tree-sitter・PCRE2パーサー"]
    Mandoline["Mandoline (エージェント向けプログラム解析)"]
    Context["Context Layer (入口点・認可構造マップ)"]
  end
  subgraph Cloud["Semgrep AppSec Platform"]
    Policies["Unified Policies・ルールレジストリ"]
    AI["AI推論 (Multimodal・Assistant)"]
    MCP["Hosted MCP Server"]
    Dash["ダッシュボード・レポーティング"]
  end
  subgraph Ext["外部連携先"]
    SCM["GitHub・GitLab・Cursor Origin"]
    Ticket["Jira・Slack"]
  end
  Code --> CLI
  Code --> Guardian
  CLI --> Parser
  Guardian --> MCP
  Parser -->|"メタデータ・検出結果"| Policies
  Mandoline -->|"データフロー・到達可能性証跡"| AI
  Context --> AI
  Policies --> AI
  MCP --> AI
  AI --> Dash
  Dash -->|"PRコメント・Preflight"| SCM
  Dash -->|"起票・通知"| Ticket
```

* **特筆すべき要素技術**:
  * **OCaml製マルチコア解析エンジン & Tree-sitter**: 多言語構文解析にTree-sitter（バンドル版Cランタイム v0.26.3）およびPCRE2を採用し、OCamlマルチコア並列処理（バッチ割り当て最適化）とファイルプレフィルタにより大規模コードベースを高速にスキャンします。
  * **Mandoline**: AIコーディングエージェント向けに設計された専用プログラム解析エンジンです。データフロー、コールグラフ、到達可能性の質問にミリ秒単位で根拠を返すことで、AIモデルが誤ったコードパスを探索するループやトークン消費を平均約65%削減します。
  * **Context Layer**: リポジトリのエントリーポイント、認可チェック、コンポーネント構成、組織固有ドキュメントを継続的にマッピングし、AIエージェントによる論理欠陥・設計上の脆弱性検出の精度を高めます。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * macOS（Apple Silicon推奨。Intel Mac向けHomebrewバイナリはv1.176.0以降サポート終了）、Linux、またはWindows（CLI / IDEともにGA）、もしくはDocker
  * Python環境（Python 3.15まで対応）
  * GitHub、GitLabなどのSCMアカウント（クラウドプラットフォーム利用時）
* **インストール/導入**:

  ```bash
  # Homebrewを使用する場合 (macOS Apple Silicon)
  brew install semgrep

  # pipを使用する場合
  python3 -m pip install semgrep

  # Dockerを使用する場合 (Intel Macでも利用可能)
  docker run -it -v "${PWD}:/src" semgrep/semgrep semgrep login
  ```

* **初期設定**:
  * コマンドラインで `semgrep login` を実行し、Semgrep AppSec Platformのアカウントと連携します。
* **クイックスタート**:
  * プロジェクトのルートディレクトリで `semgrep ci` または `semgrep scan` を実行すると、コードと依存関係のスキャンが開始されます。`SEMGREP_LOG_JSON_FILE` 環境変数を設定すると、構造化された実行イベントログも取得可能です。

## **6. 特徴・強み (Pros)**

* **圧倒的なスキャン速度と軽量さ**: 独自のマルチコア静的解析エンジンとプレフィルタ最適化により、大規模なコードベースでもCI/CDパイプライン内で数秒〜数分でスキャンを完了できます。
* **独自の到達可能性（Reachability）分析とSBOM対応**: SCAにおいて脆弱な関数が実際に呼び出されているかを判定しノイズを大幅に削減します。SPDX 2.3 JSON / CycloneDXでのSBOM出力にも対応しています。
* **AIによる高精度なトリアージとエージェント保護**: Semgrep Multimodal、Assistant、Guardian、Mandolineにより、誤検知削減・自動修正提案・コード生成時点の保護を一貫して実現しています。
* **直感的で記述しやすいカスタムルール**: AST（抽象構文木）を直接操作することなく、通常のソースコードに近い構文（YAML）でカスタムルールを簡単に作成できます。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の遅れ**: 現時点では公式のUI、ドキュメント、サポートにおいて日本語への完全なローカライズは行われていません。
* **一部機能の有償化**: 高度なデータフロー解析やAI機能（Pro Engine、Multimodal、大規模なGuardian運用など）は有償プランでのみ提供されています。
* **言語・環境によるサポート差**: 30以上の言語をサポートしていますが、言語によって解析深度にばらつきがある場合があります。また、QL（CodeQL）ファイル解析の廃止やIntel Mac向けHomebrewバイナリ提供終了などの変更にも留意が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free Edition** | 無料 | 最大10リポジトリ、10コントリビューターまで。コアSASTエンジン、コミュニティルール、制限付きAIトリアージ・修正、GitHub/GitLab認証。 |
| **Teams** | $30/月〜（1コントリビューターあたり） | Code、Supply Chain、Secretsをモジュール別に選択可能（目安: $30〜$40/月前後）。Proルール、クロスファイル解析、AIクレジット付与、SSO、ワンクリックCI/CD統合。 |
| **Enterprise** | カスタム | 全モジュール包括提供、オンプレミスSCMサポート、専用インフラ、無制限のリポジトリ・コントリビューター、高度なポリシー管理・監査ログ、専任アカウントマネージャー。 |

* **課金体系**: アクティブなコントリビューター（過去90日間にスキャン対象のプライベートリポジトリへ1回以上コミットしたユーザー。Bot等は除外）単位での課金です。初期スタートアップ向けの割引プログラムも提供されています。
* **無料トライアル**: Teams/Enterpriseプランの個別相談が可能であるほか、Semgrep Guardianではセルフサーブ形式の30日間無料トライアルが提供されています。

## **9. 導入実績・事例**

* **導入企業**: Lyft, Dropbox, Figma, Slack, Snowflake, GitLab, HashiCorp など。
* **導入事例**:
  * **Vanta**: Semgrep Assistantを導入し、開発者に対して誤検知の迅速な特定と正当な検出の修正に役立つコンテキストと推奨事項を提供しています。
  * **Figma**: ルールアナリティクスを用いてセキュリティチームがルールの有効性をフィードバックし、シンプルな構文によりアイデアから1時間以内で新しいパターンをキャッチするルールを展開しています。
* **対象業界**: クラウドサービス、SaaS、フィンテックをはじめとするモダンなソフトウェア開発を行うIT企業全般。

## **10. サポート体制**

* **ドキュメント**: [公式ドキュメントサイト](https://docs.semgrep.dev/)にて、豊富なチュートリアル、ルール記述ガイド、リリースノート、APIリファレンスが提供されています。
* **コミュニティ**: 活発なCommunity Slackがあり、ユーザー同士やSemgrep開発者と直接質問やフィードバックの共有が可能です。
* **公式サポート**: Teamsプラン以上でサポートが提供され、Enterpriseプランでは専任のアカウントマネージャーやテーラーメイドのオンボーディングが付属します。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST APIおよびHosted MCP Serverが提供されており、スキャン結果の取得、AI検出結果のフィルタリング、タグ・ユーザー管理、一括AIトリアージが可能です。
* **外部サービス連携**: GitHub, GitLab, Bitbucket, Azure DevOps等のSCM/CIプロバイダーとの統合。Jira（AI検出結果との連携対応）へのチケット起票、SlackやEmailへの通知。WizやPalo Alto Networks Cortex等のセキュリティプラットフォーム、Cursor Origin（パブリックベータ）、ChatGPT/Codexプラグインとの連携。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **GitHub Actions / GitLab CI** | ◎ | 公式インテグレーションおよびPreflightにより、PR/MR上で直接フィードバック可能。 | ドラフトPR/MRはノイズ削減のためスキップ設定を推奨 |
| **VS Code / JetBrains** | ◎ | 公式拡張機能・プラグインがあり、コード記述中にリアルタイムで脆弱性を検知可能。 | Windows環境もGA済み |
| **AI コーディングエージェント** | ◎ | Cursor、Claude Code、Codex向けにSemgrep GuardianおよびMCPサーバーを提供。 | AIプロバイダー設定（独自キー利用等）の管理が必要 |
| **Python / JS・TS / Go / Dart** | ◎ | Dartは2026年10月にGA化。Bun `bun.lock`、Bazel `maven_install.json`、Python 3.15等にも対応。 | 特殊ビルド構成ではローカルビルド許可オプションが必要 |
| **レガシーなオンプレミスSCM** | ◯ | EnterpriseプランでNetwork Broker等を用いた連携をサポート。 | Free/Teamsプランでは制限あり |

## **12. セキュリティとコンプライアンス**

* **認証**: GitHub/GitLabを用いた認証。Teamsプラン以上でOIDCおよびSAMLを用いたSSO（シングルサインオン）に対応。RBAC（ロールベースアクセス制御）も提供。
* **データ管理**: デフォルトではソースコードはローカルまたはCI環境内で解析され、Semgrepのサーバーにはアップロードされずメタデータのみが送信されます。AI機能では利用するAIプロバイダー（自動、手動、Cloudflare Workers AI、Anthropic直接連携等）を選択できます。
* **準拠規格**: Semgrep, Inc.は**SOC 2 Type II**認証を取得しており、第三者機関によるホワイトボックスのペネトレーションテストを定期実施しています。セキュリティ文書、CAIQ Lite、DPA、構成図等はSafeBase基盤のTrust Portal（NDA下）で提供されます。また、ユーザー企業のSOC 2 Type IIやISO 27001（A.8.8、A.8.25〜A.8.32、A.5.19〜A.5.23）監査証跡の自動生成にも活用できます。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Semgrep AppSec Platformのダッシュボードは洗練されており、Unified Policiesによる一元管理、誤検知率ソート、AI検出／ルール検出のフィルタリングが直感的に行えます。
* **学習コスト**: カスタムルールの記述は、独自のDSLや正規表現を深く学ぶ必要がなく、対象のプログラミング言語の構文に近い形で記述できるため、他の静的解析ツールと比較して非常に学習コストが低いです。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **PRにおけるガードレールとPreflightの活用**: CI/CD（GitHub Actions等）に組み込み、新規変更箇所への差分（diff-aware）スキャンやドラフトPRのスキップ設定を用いてノイズを抑えつつ、致命的な脆弱性のみブロックする運用が推奨されます。
  * **Semgrep Guardian & Assistantの併用**: AIコーディングエージェントの実行時にGuardianでリスクを即時検出し、検出された問題にはAssistantやMCP一括オートトリアージを活用して修正までのリードタイムを短縮します。
  * **Unified Policiesへの移行**: Code / Secrets / Supply ChainのポリシーをUnified Policiesで統一管理し、誤検知率の低いルールから段階的にブロッキング運用へ引き上げます。
* **陥りやすい罠 (Antipatterns)**:
  * 既存のコードベースに対して初期導入時にすべてのルールを有効化し、過去の膨大な警告（技術的負債）で開発者を疲弊させること。
  * ミニファイされたJavaScriptファイルや生成コードをスキャン対象から除外せず、解析時間が肥大化すること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2などのソフトウェアレビュープラットフォーム、公式導入事例。
* **総合評価**: 4.5/5.0 (G2)
* **ポジティブな評価**:
  * 「ルールの記述が非常に簡単で、社内固有のコーディング規約をすぐに静的解析に落とし込むことができる。」
  * 「CI/CDでのスキャン速度が圧倒的に速く、開発者の待ち時間を最小限に抑えられる。」
  * 「Semgrep AssistantのAI推論は、誤検知の排除と具体的な修正コードの提示において非常に効果的。」
* **ネガティブな評価 / 改善要望**:
  * 「言語によっては、高度なデータフロー解析がC/C++などのレガシー言語で不十分に感じることがある。」
  * 「一部の複雑なプロジェクト構成（モノレポなど）において、正しい依存関係の特定に追加の設定が必要になるケースがある。」
* **特徴的なユースケース**:
  * CursorやClaude CodeなどのAIコーディングエージェントにおいて、Semgrep GuardianやMCPサーバーを利用し、AIが生成したコードをリアルタイムにセキュリティチェックしてAI自身に修正させる運用。

## **16. 直近半年のアップデート情報**

* **2026-12-17**: v1.190.0 リリース。Semgrep AppSec PlatformがCLIバージョンの非推奨時期接近を報告した際、`semgrep ci`がアップグレード手順を表示するようになりました。
* **2026-12-09**: v1.189.0 リリース。Python 3.15をサポートしたほか、Supply Chainでロックファイルを持たない`Pipfile`や`requirements.in`の単独スキャンに対応しました。
* **2026-12-02**: v1.188.0 リリース。JavaScript文法をv0.25.0へ更新し、配列・リスト・タプルリテラル内の`$...X`バインディングに対応しました。また、`--x-parmap`フラグを非推奨化しました。
* **2026-11-24**: v1.187.0 リリース。多数の小ファイルに対するバッチ割り当て最適化（chunk-target-dispatch）、テイント解析ルールの高速化、ファイルプレフィルタの改善を実施しました。
* **2026-11-18**: v1.186.0 リリース。Secrets検出結果にバージョン付きハッシュを含められる`--compute-secret-hash`オプションを追加しました。
* **2026-11-10**: v1.185.0 リリース。PHPのトレイト経由の仮想呼び出し解決を改善し、カスタムバリデータHTTPリクエストのプライバシー保護テレメトリや`SEMGREP_LOG_JSON_FILE`による構造化ログ出力に対応しました。
* **2026-11**: プラットフォーム更新。「Semgrep Agentic AppSec Platform」を正式展開し、AIコーディングエージェント向け保護機能「Semgrep Guardian Supply Chain」をGA化。Hosted MCP Serverのツール拡張やChatGPT/Codexプラグイン、AIプロバイダー選択（Cloudflare Workers AI、Anthropic直接連携等）も追加されました。
* **2026-12**: プラットフォーム更新。PR/MRのマージ前レビュー機能「Preflight」（パブリックベータ）、Supply ChainのSPDX 2.3 JSON形式SBOMエクスポート、MCP経由での最大1,000件一括AIオートトリアージ、ドラフトPR/MRスキャンのスキップ設定が追加されました。
* **2026-10-29**: v1.183.0 リリース。Pro版のSupply ChainでGoモジュールの推移的依存関係パス記録に対応しました。
* **2026-10-20**: v1.182.0 リリース。Objective-C（`objc`）のアルファ版サポートを追加しました。
* **2026-10-07**: v1.180.0 リリース。Dart言語のサポートをGA（一般提供）へ昇格しました。
* **2026-10-02**: v1.179.0 リリース。Supply ChainでBunの`bun.lock`（lockfileVersion 1）のパースに対応しました。
* **2026-09-23**: v1.178.0 リリース。バンドルされるTree-sitter Cランタイムを0.26.3へ更新しました。
* **2026-09-10**: v1.177.0 リリース。Bazel（`rules_jvm_external`の`maven_install.json`）のSupply Chainネイティブ対応および正規表現専用ルールの高速化を実施しました。
* **2026-09-01**: v1.176.0 リリース。Intel MacにおけるHomebrewでのSemgrepインストールサポートを終了しました。
* **2026-06-17**: v1.167.0 リリース。コンスタントフォールディングの演算子サポートが追加され、バイナリファイルのスキャンがデフォルトでスキップされるようになりました。
* **2026-06-11**: v1.166.0 リリース。Pro版でGosu言語のクロスファイル解析が実験的にサポートされました。
* **2026-06-03**: v1.165.0 リリース。`--max-match-context-size` オプションが追加され、ミニファイされたファイルでの巨大な出力表示を防ぐ機能が強化されました。
* **2026-05-26**: v1.164.0 リリース。Dart言語での型付きメタ変数や文字列補間内のメタ変数バインディングのサポートが追加されました。また、Pro版のメモリ制限設定がコンテナ環境に適応するよう改善されました。
* **2026-05-13**: v1.163.0 リリース。ルールのパースおよびバリデーションの並列化が行われ、大規模ルールセットでのスキャン起動時間が大幅に改善（JSONルールのパース速度が約5倍向上など）されました。
* **2026-04-09**: v1.158.0 リリース。ProエンジンのTaint（汚染）解析機能が再設計され、パフォーマンスが20〜40%向上し、誤検知の削減と真陽性の検知率が向上しました。
* **2026-03-01以降**: AI推論とルールベース解析を組み合わせた「Semgrep Multimodal」がリリースされ、IDORやビジネスロジックの脆弱性検出能力が大幅に向上しました。

(出典: [Semgrep Releases (GitHub)](https://github.com/semgrep/semgrep/releases) / [Semgrep Release Notes](https://semgrep.dev/docs/release-notes))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Semgrep | CodeQL | Snyk Code | SonarQube | Trivy |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | SAST (静的解析) | ◎<br><small>ルール記述が容易・高速</small> | ◎<br><small>高精度なデータフロー解析</small> | ◎<br><small>AI支援・リアルタイム検知</small> | ◯<br><small>品質管理機能が豊富</small> | △<br><small>簡易的な設定ミス検知</small> |
| **基本機能** | SCA (依存関係解析) | ◎<br><small>到達可能性分析・SPDX 2.3</small> | △<br><small>Dependabot等と併用</small> | △<br><small>別製品(Snyk Open Source)</small> | △<br><small>プラグインや別ツール連携</small> | ◎<br><small>コンテナイメージ等広範対応</small> |
| **AI・エージェント** | AIトリアージ・自動修正 | ◎<br><small>Multimodal・Guardian・MCP</small> | ◯<br><small>GitHub Copilot Autofix連携</small> | ◎<br><small>DeepCode AI Fix</small> | △<br><small>一部AI機能は限定的</small> | ×<br><small>非対応</small> |
| **運用・拡張性** | ルールのカスタマイズ性 | ◎<br><small>コードライクなYAML構文</small> | ◯<br><small>専用クエリ言語(QL)</small> | △<br><small>カスタムルールに制約</small> | △<br><small>AST/Java/XPathの知識が必要</small> | ◯<br><small>Rego言語による記述</small> |
| **非機能要件** | 日本語対応 | △<br><small>UI/ドキュメントは英語</small> | ◯<br><small>GitHubドキュメントは日本語有</small> | ◯<br><small>一部ドキュメント日本語有</small> | ◯<br><small>日本語プラグインが存在</small> | ◯<br><small>日本語ドキュメント・情報有</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Semgrep** | 高速かつ開発者フレンドリーなAgentic AppSecプラットフォーム。 | スキャン速度、YAMLでのルール作成容易性、到達可能性分析、Guardian/MandolineによるAIエージェント保護。 | C/C++等のレガシー言語に対する深い解析は発展途上。完全な日本語対応なし。 | 開発スピードを落とさずCI/CDおよびAIコーディングエージェントへ高度なガードレールを組み込みたい場合。 |
| **CodeQL** | GitHubが提供するセマンティックコード解析エンジン。 | データベース化による極めて高精度なテイント・データフロー解析、GitHubとの深い統合。 | 解析データベースのビルドに時間がかかる場合があり、QL言語の学習コストが高い。 | GitHub環境を中心に、複雑なデータフロー脆弱性を徹底的に掘り下げたい場合。 |
| **Snyk Code** | Snykプラットフォーム内のAI活用型リアルタイムSAST。 | DeepCode AIによる高速なIDE内解析と自動修正提案、Snykエコシステムとの統合。 | カスタムルールの柔軟性やオープンソース性はSemgrepに比べ制限がある。 | すでにSnyk Open SourceやContainerを利用しており、SASTも同一プラットフォームで統一したい場合。 |
| **SonarQube** | コード品質とセキュリティを総合管理する老舗プラットフォーム。 | テストカバレッジや技術的負債の可視化に優れ、エンタープライズ導入実績が豊富。 | スキャン時間やカスタムルールの作成難易度が高め。 | セキュリティだけでなく、コード品質メトリクス全般を厳格に管理したい場合。 |
| **Trivy** | コンテナ、IaC、依存関係、OSパッケージを幅広くスキャンする万能スキャナー。 | コンテナイメージの脆弱性スキャンで業界標準。導入が非常に容易。 | ソースコード自体の深いデータフロー解析（SAST）は専門ではない。 | インフラからコンテナ、依存パッケージまでの脆弱性を手軽に一括スキャンしたい場合。 |

## **18. 総評**

* **総合的な評価**:
  * Semgrepは、従来の静的解析ツールの課題であった「遅さ」と「誤検知の多さ」を克服しただけでなく、2026年後半の「Semgrep Agentic AppSec Platform」「Semgrep Guardian」「Mandoline」の展開によってAIコーディングエージェント時代のセキュリティ基盤へと大きく進化しました。ソースコードに近い構文でルールを定義できる低学習コストと、到達可能性分析・SPDX 2.3 SBOM出力・SOC 2 Type II取得といったエンタープライズ要件の両立が高く評価できます。
* **推奨されるチームやプロジェクト**:
  * CI/CDを用いたアジャイルな開発チーム、スタートアップからエンタープライズまで幅広く推奨できます。特にCursor、Claude Code、CodexなどのAIコーディングエージェントを積極的に活用し、生成コードの脆弱性やサプライチェーンリスクを即座に制御したい組織に適しています。
* **選択時のポイント**:
  * ソースコード自体の脆弱性検知、カスタムルール運用、AIエージェント統合を重視する場合はSemgrepが有力な選択肢です。コンテナイメージの脆弱性スキャンが主目的であればTrivy、コード品質メトリクス全般の管理にはSonarQube、GitHubネイティブな深いクエリ解析にはCodeQLと、目的に応じて補完・使い分ける構成が効果的です。
