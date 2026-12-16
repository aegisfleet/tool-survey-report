---
title: Keygraph 調査レポート
tool_name: Keygraph
tool_reading: キーグラフ
category: AIペネトレーションテスト
developer: Keygraph Inc.
official_site: https://keygraph.io/
date: '2026-12-16'
last_updated: '2026-12-16'
tags:
  - AI
  - AIエージェント
  - オープンソース
  - CI/CD
  - セキュリティ
description: 「No exploit, no report」を掲げ、ソースコード解析とライブ環境への実エクスプロイト実行で脆弱性を実証する継続的AIペネトレーションテストプラットフォーム（OSSエンジンShannonを開発）。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: $50/月
  target_users:
    - セキュリティチーム
    - 開発者
    - DevSecOpsエンジニア
  latest_highlight: 2026年12月にShannon v3.7.0をリリースし、Claude・OpenAIプラグインディレクトリ対応を追加
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 8
      reason: 「No exploit, no report」方針による実PoC検証で、従来型SAST/DASTの誤検知を大幅に削減
    - point: 5
      reason: OSS版Shannon（AGPL-3.0）からEnterprise（エアギャップ対応）まで段階的な導入が可能
    - point: 5
      reason: GitHub・GitLab等のCI/CD統合と、修正PRの自動生成・再検証ループを標準装備
    - point: 4
      reason: BYOK対応により自社LLMキーやローカルモデル（Ollama/vLLM）でコード秘匿性を維持
  minus_points:
    - point: -3
      reason: UIおよび公式ドキュメントは英語のみで日本語非対応
    - point: -2
      reason: 実エクスプロイトを実行するため本番環境では利用不可（ステージング等の隔離環境が必須）
    - point: -2
      reason: 1回のフルスキャンに1〜1.5時間程度とLLM API利用コストが発生する
  summary: 実エクスプロイトによる検証と修正PR生成までを一気通貫で自動化する革新的なAIペネトレーションテスト基盤だが、隔離環境と英語UIへの対応が必要。
links:
  github: https://github.com/KeygraphHQ/shannon
  deepwiki: https://deepwiki.com/KeygraphHQ/shannon
  documentation: https://keygraph.io/docs/
videos:
  youtube: https://youtu.be/XCyvB9Eunnw
  youtube_shorts: https://youtu.be/g7CqP_UuX7I
relationships:
  related_tools:
    - Strix
    - ARTEX
    - Semgrep
    - Burp Suite
    - ZAP
---

# **Keygraph 調査レポート**

## **1. 基本情報**

* **ツール名**: Keygraph（OSSエンジン: Shannon）
* **ツールの読み方**: キーグラフ（シャノン）
* **開発元**: Keygraph Inc.（米国カリフォルニア州サンフランシスコ）
* **公式サイト**: [https://keygraph.io/](https://keygraph.io/)
* **関連リンク**:
  * GitHub: [https://github.com/KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon)
  * DeepWiki: [https://deepwiki.com/KeygraphHQ/shannon](https://deepwiki.com/KeygraphHQ/shannon)
  * ドキュメント: [https://keygraph.io/docs/](https://keygraph.io/docs/)
* **カテゴリ**: AIペネトレーションテスト
* **概要**: Keygraphは、WebアプリケーションおよびAPI向けに「継続的エージェンティック・ペネトレーションテスト（Continuous Agentic Pentesting）」を提供するセキュリティプラットフォームである。オープンソースの自律型AIペンテスター「Shannon」（AGPL-3.0）を中核エンジンとし、ソースコード解析（ホワイトボックステスト）と稼働中アプリへの実攻撃（エクスプロイト実行）を組み合わせ、「動作するPoC（概念実証）で証明できた脆弱性のみを報告する（No exploit, no report）」設計により誤検知を極小化する。商用版のKeygraph Pro / Enterpriseでは、ブラックボックステスト、ビジネスロジック検証、到達可能性を考慮したSCA、シークレットスキャン、修正プルリクエスト（PR）の自動生成まで統合的に提供する。

## **2. 目的と主な利用シーン**

* **解決する課題**: 年1回程度の外部ペネトレーションテストではコードの頻繁なリリース（AIコーディング支援ツール等による高速開発）に追いつかず「年間364日のセキュリティ空白」が生まれる課題、および従来のSAST/DASTツールが大量の誤検知（ノイズ）を発生させトリアージ工数を圧迫する課題を解決する。
* **想定利用者**: アプリケーションセキュリティ（AppSec）チーム、DevSecOpsエンジニア、Webアプリケーション・API開発チーム、CISO・コンプライアンス担当者
* **利用シーン**:
  * **CI/CDパイプラインでの継続的ペンテスト**: プルリクエストやリリース前にステージング環境へ自律型ホワイトボックステストを実行し、`status: exploited` な脆弱性を検出してリリースをゲート制御する。
  * **認証・ビジネスロジック脆弱性の検証**: 通常のSASTやパターンベースDASTでは検知困難な、マルチロール間の権限昇格・IDOR（安全でない直接オブジェクト参照）・ワークフロー不備を実ブラウザおよびAPIリクエストで検証する。
  * **脆弱性修正と再検証の自動化（Pro / Enterprise）**: 検出した脆弱性に対して修正パッチのPRを自動作成し、修正後に元のエクスプロイトを再実行して修正完了を検証する。
  * **SOC 2 / ISO 27001 監査対応**: 署名付きペネトレーションテストレポート（Attestation）やSARIF・PDF証跡を出力し、監査要件を満たす。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者 / セキュリティ担当"]
    A["対象URLとリポジトリを指定"]
    F["PoC付きレポート・修正PRを確認"]
  end
  subgraph CI["CI/CD・ローカル実行環境"]
    B["エフェメラルWorkerコンテナを起動"]
  end
  subgraph Keygraph["Keygraph / Shannon エンジン"]
    C["コード解析と攻撃経路のマッピング"]
    E["PoC生成・レポート出力 (SARIF/PR)"]
  end
  subgraph Target["検証用ステージング環境"]
    D["実エクスプロイトを受信・応答"]
  end
  A --> B
  B --> C
  C -->|"ブラウザ・API経由で攻撃検証"| D
  D -->|"エクスプロイト成功/失敗を返却"| E
  E --> F
```

* **代表的な流れ**: 開発者またはCI/CDが検証用URLとソースコードリポジトリを指定して起動すると、Keygraph/Shannonがコード構造を解析して攻撃経路を特定し、隔離されたステージング環境に対して実際のエクスプロイトを実行する。再現可能なPoCが確認された脆弱性のみをSARIF・PDFレポートや修正PRとしてユーザーに返却する。

## **3. 主要機能**

* **ホワイトボックスペネトレーションテスト（Agentic Whitebox Pentester）**: ソースコードを読み取り、データフロー・信頼境界・APIルートを把握した上で、稼働中のターゲットに実攻撃（SQLインジェクション、XSS、SSRF、認証・認可不備など）を仕掛け、PoC付きで脆弱性を実証する。
* **ブラックボックスペネトレーションテスト（Pro / Enterprise）**: ソースコードにアクセスせずに外部からWebアプリ・APIを攻撃する機能。Google OAuth、GitHub、カスタム認証を含む最大4種類のログイン認証情報を用いて、ロール間の権限昇格やIDORを検証する。
* **ビジネスロジックセキュリティテスト（Pro / Enterprise）**: テナント分離、承認フローの順序、残高整合性、状態遷移などのアプリケーション固有の不変条件（インバリアント）をコードから推論し、実環境で違反をテストする。
* **エージェンティックSAST（Agentic SAST）**: Pro / Enterpriseでは永続的なコードプロパティグラフ（CPG）を構築し、関数・ファイル・サービス間を跨ぐテイント解析（Taint Tracking）とサニタイザーのモデリング、複数回のレビューパスにより裏付けのある欠陥のみを抽出する。
* **到達可能性解析付きSCA ＆ シークレットスキャン（Pro / Enterprise）**: OSS依存関係の脆弱性（CVE）をアプリケーションコードから実際に到達可能か（Reachability）で優先順位付けし、さらに現在のコードとGit履歴全体から漏洩したAPIキーやトークンをLLMによる文脈判定付きで検出する。
* **修正PR自動生成とターゲット再検証（Code Remediation）**: 確定した脆弱性に対して修正パッチを生成し、保護ブランチに直接コミットせずレビュー可能なPRとして提出する。マージや変更後にはフルスキャンをやり直さず、変更コードの再解析と元エクスプロイトのリプレイで修正を検証する。
* **統合Findings管理と双方向Jira連携**: 複数回のスキャンや異なるスキャナーの結果を重複排除し、リポジトリ単位で一元管理する。SLA管理、担当者割り当て、再発時の自動リオープン、Jiraとの双方向同期を備える。
* **無料フロントエンドスキャナー（Security Scanner Beta）**: ログイン不要で稼働中のReact / Next.jsアプリを読み取り専用でスキャンし、クライアントバンドルに含まれるAPI・GraphQL・Supabase・公開認証情報やドメイン設定（DNS/TLS）を即座に診断する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**:
  * **Shannon OSS**: ローカルCLI（`npx @keygraph/shannon@latest`）またはCI/CDランナー上で動作するローカルファースト／エフェメラルコンテナ型アーキテクチャ。ソースコードは一時的なWorkerコンテナ内に読み取り専用でマウントされ、Keygraph社のサーバーへソースコードやモデル通信が送信されることはない。
  * **Keygraph Pro / Enterprise**: Proは米国またはEUリージョンのマネージドクラウド型SaaSとして提供され、ソースコード解析ジョブはジョブ単位で隔離された短命（エフェメラル）コンテナ上で実行される。Enterpriseは顧客のプライベートクラウドやデータセンター内でのセルフホスト（完全エアギャップ環境含む）に対応する。
* **主要コンポーネントとデータフロー**:
  1. **コード解析・攻撃面マッピング**: OSS版ではAIエージェントがリポジトリを走査してエントリポイントとデータフローを抽出し、商用版では永続的なコードプロパティグラフ（CPG）を構築してクロスリポジトリ解析を行う。
  2. **認証・状態管理エンジン**: 設定ファイルに基づき、多段階ログイン、セッション維持、TOTP（ワンタイムパスワード）、メール認証などを自動処理して認証済み状態を確立する。
  3. **自律型エクスプロイト実行層**: インジェクション、XSS、SSRF、IDOR等の専門エージェントが、ブラウザ自動化（Playwright CLI）およびHTTP/コマンドラインツールを用いて実際の攻撃ペイロードを送信し、再現可能な`curl`コマンド等のPoCを生成する。
  4. **オーケストレーションとBYOK推論**: 全てのエディションでBYOK（Bring Your Own Key）を採用し、設定されたLLMプロバイダー（Anthropic、OpenAI、AWS Bedrock、またはOllama/vLLM等のローカルモデル）へ直接リクエストを送信する。ワークスペースの再開機能により、中断したスキャンを途中から再開できる。

```mermaid
flowchart TD
  subgraph Input["入力・設定"]
    Repo["ソースコード (Read-Onlyマウント)"]
    TargetURL["検証用ステージングURL・認証設定"]
    BYOK["BYOK LLMキー / ローカルモデル"]
  end

  subgraph Engine["Keygraph / Shannon オーケストレーション"]
    SAST["Phase 1: コード解析・攻撃面マッピング"]
    Recon["Phase 2: 偵察・認証セッション確立"]
    Exploit["Phase 3: 自律エージェントによる実エクスプロイト"]
    Filter{"PoCで実証できたか？"}
    Discard["未実証の仮説を破棄"]
  end

  subgraph Output["出力・アクション"]
    Report["レポート出力 (PDF / Markdown / JSON / SARIF)"]
    Remediation["修正PR作成・リプレイ再検証 (Pro/Enterprise)"]
  end

  Repo --> SAST
  TargetURL --> Recon
  SAST --> Recon
  Recon --> Exploit
  BYOK <-->|"推論リクエスト / 応答"| SAST
  BYOK <-->|"推論リクエスト / 応答"| Exploit
  Exploit --> Filter
  Filter -->|"成功 (No exploit, no report)"| Report
  Filter -->|"失敗"| Discard
  Report --> Remediation
```

* **特筆すべき要素技術**:
  * **Temporal ワークフローオーケストレーション**: モノレポ構成（`apps/cli/`・`apps/worker/`）のバックエンドで **Temporal** を採用し、多段階ペンテストパイプラインの耐障害性（クラッシュリカバリ）、並列エージェント実行、アクティビティのハートビート管理を実現している。
  * **エージェント基盤・ブラウザ操作**: エージェントハーネスに [Pi](https://github.com/earendil-works/pi)、ブラウザ自動操作に [Playwright CLI](https://github.com/microsoft/playwright-cli)、周辺技術に [Mantis](https://github.com/google/mantis) を活用している（Shannon READMEの謝辞より）。
  * **コードプロパティグラフ（CPG）**: 商用版では単なる正規表現やAST（抽象構文木）にとどまらず、データフローと制御フローを統合したグラフ上で関数間・サービス間のテイント解析を実施する。
  * **セキュリティ設計（KG-14）**: クラウド版（Keygraph Pro）では解析完了後に顧客ソースコードのフルコピーを保持せず、指摘表示・重複排除・修正提案に必要な最小限のコード断片のみを暗号化して保存する。LLMゲートウェイのログも45日後に自動削除される。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Docker**: Workerコンテナの実行に必須
  * **Node.js 22以上**: 推奨される `npx` ワークフローの実行に必須
  * **LLMプロバイダー認証情報（BYOK）**: Anthropic、OpenAI、AWS Bedrock等のAPIキー、またはClaude Code / OpenAI Codexのサブスクリプション認証、もしくはOllama/vLLM等のローカルモデルエンドポイント（Anthropic・OpenAI利用時はプロバイダー側のサイバーセキュリティセーフガード事前申請が推奨される）
  * **隔離された検証環境**: 本番環境ではなく、ステージング環境やローカル開発環境を用意すること
* **インストール / 導入（Shannon OSS）**:

  ```bash
  # 対話型ウィザードでLLM認証情報などを初期設定
  npx @keygraph/shannon@latest setup
  ```

* **初期設定**:
  * `npx @keygraph/shannon setup` を実行すると `~/.shannon/config.toml` が作成される（環境変数 `ANTHROPIC_API_KEY=<YOUR_API_KEY>` 等が優先される）。
  * 認証付きテストや攻撃ルール（Rules of Engagement）を指定する場合は、`configs/example-config.yaml` を参考にYAML設定ファイルを作成する。
* **クイックスタート**:

  ```bash
  # ソースコードとターゲットURLを指定してホワイトボックスペンテスを開始
  npx @keygraph/shannon@latest start \
    -u https://staging.example.com \
    -r /path/to/your/repo \
    -c ./my-app-config.yaml
  ```

  * 実行が完了するとローカルワークスペースにPDF、Markdown、JSON、およびSARIF 2.1.0形式のレポートが出力される。

## **6. 特徴・強み (Pros)**

* **「No exploit, no report」による圧倒的な低誤検知**: 理論上の警告や推測を出力せず、実際に動作するPoC（再現手順や`curl`コマンド等）を生成できた脆弱性のみを報告するため、セキュリティチームや開発者のトリアージ負担を劇的に減らせる。
* **OSSからEnterpriseまでの柔軟な導入パス**: コアエンジンであるShannonがAGPL-3.0のOSSとして公開されており、まずローカルやCIで無償検証した上で、大規模組織向けのPro・エアギャップ対応Enterpriseへスムーズに移行できる。
* **脆弱性の発見から修正PR・再検証までの閉ループ**: 指摘を出すだけでなく、修正PRの自動作成と元エクスプロイトのリプレイによる修正確認まで自動化し、DevSecOpsのサイクルを完結させる。
* **全エディションBYOKによるデータコントロール**: ユーザーが自身のLLMキーやローカルモデルを持ち込む方式のため、AI推論コストの透明性が高く、モデルへのデータ送信先を自社で制御できる。

## **7. 弱み・注意点 (Cons)**

* **日本語非対応**: 管理画面、CLI出力、公式ドキュメント、サポート窓口はいずれも英語のみで提供されている。
* **本番環境での実行禁止**: 実際にユーザー作成やフォーム送信、データ変更を伴うエクスプロイトを実行するため、本番環境へ直接向けるとデータ破損や障害を引き起こすリスクがある。必ずステージングや使い捨て可能なテスト環境が必要となる。
* **スキャン時間とLLMコスト**: Shannon OSSのフルスキャンは1回あたり約1〜1.5時間を要し、アプリケーション規模や選択モデルに応じたLLM APIコスト（BYOK）が別途発生する。
* **外部コード貢献の非受付とAGPL-3.0の制約**: Shannon OSSはコード公開されているものの外部からのPR貢献は現在受け付けておらず、またライセンスがAGPL-3.0であるため、商用サービスへの組み込み等を行う場合は商用ライセンス（Pro/Enterprise）の契約が必要となる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **Shannon (OSS)** | 無料（AGPL-3.0） | ローカル・CIランナーで自己ホスト実行。ホワイトボックステスト、PDF/MD/JSON/SARIF出力、BYOK対応（LLM利用料は自己負担）。 |
| **Community Program** | $0（クラウド利用料無料） | 米国501(c)(3)非営利団体（開発者数上限なし）およびPre-Series Aスタートアップ（アクティブ開発者20名以下）向け。Keygraph Proの全機能を利用可能。 |
| **Keygraph Pro** | $50 / アクティブ開発者 / 月 | クラウドホスト（米国/EUリージョン選択可）。ホワイト/ブラックボックステスト、ビジネスロジック検証、Agentic SAST、SCA、シークレットスキャン、修正PR、SSO/RBAC、Jira双方向連携、リポジトリ・スキャン数無制限。 |
| **Keygraph Enterprise** | 個別見積（年額契約） | Proの全機能に加え、自社クラウド・データセンター・完全エアギャップ環境へのセルフホスト、専任エンジニア、カスタムSLA、セキュリティパッチSLA、カスタムDPAを提供。 |
| **Attestation（単発監査支援）** | $5,000 / アプリケーション | 約3週間のワンタイムホワイトボックステスト＋修正ガイダンス＋修正確認＋SOC 2 / ISO 27001監査向けの署名付きレポート発行（モデル費用込み）。 |

* **課金体系**: アクティブ開発者数（直近90日間のソース管理IDベース）による課金であり、BYOKのためスキャン回数やトークン量による従量課金は発生しない。
* **無料トライアル**: OSS版（Shannon）の無償利用および無料のWebセキュリティスキャナー（`scanner.keygraph.io`）のほか、Pro/Enterpriseはテクニカルデモ経由での導入相談が可能。

## **9. 導入実績・事例**

* **導入企業**: Keygraphの公式サイト上では個別の有料導入企業名は公開されていない（2026年12月時点）。ただし、オープンソース版のShannonはGitHub上で54,000スター以上を獲得しており、世界中の開発者・セキュリティエンジニアに広く利用されている。また、Photoview 2.4.0を用いたDoyensecベンチマーク比較（vs Aikido / XBOW）など公開検証実績を持つ。
* **導入事例**: 公開企業事例なし。ただし、Webアプリケーション・API開発チームによるCI/CDでの継続的ペネトレーションテスト、およびスタートアップのSOC 2 / ISO 27001監査前検証（Attestation）での活用が想定・報告されている。
* **対象業界**: SaaS・Webサービス開発企業、フィンテック、医療・ヘルスケア、政府・防衛関連（Enterpriseのエアギャップ／FedRAMP・ITAR適合環境向け）

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[keygraph.io/docs/](https://keygraph.io/docs/)）およびGitHubリポジトリ内の詳細なマークダウンガイド群、さらにAIエージェント向けの `llms.txt` / `llms-full.txt` が整備されている。
* **コミュニティ**: 公式Discordサーバーおよび隔週・毎週開催のコミュニティオフィスアワー（US/EU向け・アジア時間帯向けの両方を用意）が運営されており、GitHub Issues / Discussionsでのバグ報告や質問も活発に行われている。
* **公式サポート**: 商用版ではメール（`support@keygraph.io`）およびWebフォームによるサポートを提供し、Enterpriseプランでは専任ソリューションエンジニア（SE）とカスタムSLA・セキュリティパッチSLAが付帯する。対応言語は英語のみ。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / CLI**: Keygraph CLIによるCI/CD統合および標準出力フォーマット（SARIF 2.1.0、JSON、Markdown、PDF）により、既存のセキュリティダッシュボードやGitHub Code Scanning等とシームレスに連携する。
* **外部サービス連携**:
  * **ソース管理・CI/CD**: GitHub（公式GitHub Action提供）、GitLab（公式GitLab CI/CDコンポーネント提供）、Bitbucket、Azure DevOps、Jenkins
  * **ID管理・SSO**: Okta、Microsoft Entra ID、Auth0、OneLogin（SAML SSO / SCIM）
  * **チケット管理**: Jira Cloud（双方向同期）
  * **AIモデル / ゲートウェイ（BYOK）**: Anthropic（Claude API / Claude Codeサブスク）、OpenAI（API / ChatGPT Plus・Pro Codexサブスク）、AWS Bedrock、LiteLLM、OpenRouter、Ollama、vLLM、LM Studio

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Webアプリ / REST・GraphQL API (Node.js / Next.js / React等)** | ◎ | Playwrightブラウザ操作とAPIリクエストの両面で得意。無料のReact/Next.js向けWebスキャナーも提供 | ステージング環境の用意が必要 |
| **主要バックエンド言語 (Python / Go / Java / Ruby等)** | ◎ | 言語非依存のホワイトボックス解析とCPG（Pro/Enterprise）によりデータフロー・認証不備を深く解析可能 | 複雑なビルド依存があるモノレポでは設定調整が必要 |
| **クラウドネイティブ / コンテナ環境 (Docker / Kubernetes)** | ◎ | Shannon自体がDockerコンテナで動作し、エフェメラルなステージング環境と親和性が高い | ローカルホスト宛て通信時はDockerネットワーク設定に注意が必要 |
| **モバイルネイティブアプリ (iOS / Android単体)** | × | Webブラウザ・HTTP APIを対象としており、ネイティブバイナリ解析は対象外 | バックエンドAPI部分のテストに限定される |

## **12. セキュリティとコンプライアンス**

* **認証**: Keygraph Pro / Enterpriseでは、SAML SSO（Okta、Microsoft Entra ID、Auth0、OneLogin）、SCIMによるプロビジョニング、ロールベースアクセス制御（RBAC）、および詳細な監査ログ（Audit Logs）に対応している。
* **データ管理**:
  * **データレジデンシー**: Keygraph Proは米国（US）またはEUリージョンでのデータ保管を選択可能。Enterpriseは自社クラウド・オンプレミス・完全エアギャップ環境へのデプロイに対応。
  * **コード保持ポリシー（KG-14）**: クラウド版はエフェメラル（短命・単発）コンテナでリポジトリをクローン・解析し、完了後にフルコピーを削除する。指摘表示や重複排除に必要なコード断片のみ暗号化して保存し、LLMゲートウェイの通信ログは45日後に自動削除される。
  * **OSS版の機密保持**: Shannon OSSは完全ローカル／自社CI上で実行され、Keygraph社がソースコードやモデル通信を受け取ることはない。
* **準拠規格**: Keygraph Inc.として **SOC 2 Type II** 認証を取得済み（NDA下で監査レポートを開示）。またGDPRおよびCCPAに準拠したDPA（データ処理契約）を提供しており、Enterpriseのエアギャップ構成はFedRAMPやITAR等の厳格な規制環境にも対応する設計となっている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: CLI版（Shannon）は対話型のセットアップウィザード（`npx @keygraph/shannon setup`）とオーケストレーションログを隠蔽した見やすいライブターミナル表示を採用しており、初心者でも直感的に実行できる。Keygraph ProのWebダッシュボードは、重複排除されたCanonical Findings一覧、重大度・検証ステータス別フィルタ、Jira連携、ワンクリックでの修正PR生成などモダンで整理されたUIを備える。
* **学習コスト**: 基本的なスキャン開始は1コマンドで完了するため導入障壁は低い。ただし、認証フロー（TOTPや多段階ログイン）のYAML定義、Rules of Engagement（攻撃の制約条件）の設計、およびローカルモデルやカスタムゲートウェイ（LiteLLM等）のモデル構成を行う場合は、一定のAppSecおよびDocker知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **CI/CDでのPR・リリースゲート運用**: 公式GitHub ActionまたはGitLab CIコンポーネントを用い、使い捨てのエフェメラル環境（Preview環境等）に対してスキャンを実行し、`status: exploited` が検出された場合のみビルドをブロックする。
  * **プロバイダーのサイバーセーフガード事前承認**: AnthropicやOpenAIのAPIを使用する場合、スキャン中の誤遮断を防ぐため、公式ドキュメントの案内に従い正規のセキュリティテスト用途としての許可手続き（Daybreak確認等）を事前に済ませておく。
  * **ハイブリッド運用**: 日常のコード変更は高速なShannon OSSやAgentic SASTでテストし、リリース節目や権限周りにはBlackbox Pentesterのマルチロールテスト（最大4認証情報）を組み合わせる。
* **陥りやすい罠 (Antipatterns)**:
  * **本番環境への直接実行**: テストデータの破壊や意図しないメール送信・課金処理が発生する恐れがあるため、本番環境に対してShannonを実行しないこと。
  * **非力なローカルモデルの無検証利用**: 手元の小型LLMを接続するとツール呼び出し制約（Tool Use）を遵守できず、エクスプロイト成功率が大幅に低下する。精度が必要な場合はフロンティアモデル（Claude / GPT系）を推奨する。
  * **信頼できない外部リポジトリのスキャン**: 悪意あるコードベースをAIエージェントに読み込ませると、ソースコード内のコメント等を通じたプロンプトインジェクションを受けるリスクがある。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/cybersecurity`）、GitHub Discussions / Trendshift、技術検証ブログ（GitTested / Medium等） ※2026年12月時点でG2やCapterraにおける独立した企業レビューページの蓄積は限定的であるため、開発者コミュニティおよび技術ブログの評判を調査。
* **総合評価**: 4.5 / 5.0 相当（GitHub 54,500+スターのコミュニティ支持とベンチマーク検証に基づく定性評価。G2/Capterraの公式スコアは未掲載）
* **ポジティブな評価**:
  * 「従来のSASTのように何百件もの偽陽性アラートを吐き出すのではなく、実際にステージング環境で動作するPoCを提示してくれるため、開発者がすぐ修正に動ける」（技術検証ブログおよびReddit評の要約）
  * 「DVNA（意図的に脆弱なアプリ）などの検証で、複雑な多段階のSQLインジェクション経路を自律的に突き止めてエクスプロイトを成功させた」（Medium技術レビューより）
  * 「BYOKで自社APIキーを使い、Dockerコンテナ内で完結させられる設計はセキュリティ要件の厳しい現場でも試しやすい」（GitHubコミュニティ評の要約）
* **ネガティブな評価 / 改善要望**:
  * 「高度なLLMラッパーとして機能する側面もあり、すでに手元にコードがあるならCursor等のIDE統合AIで補える部分もあるのではないかという議論がある」（Reddit `r/cybersecurity` より）
  * 「ソースコードと内部ルーティング情報を外部LLMプロバイダーに送信する構成（BYOK含む）については、機密保持の観点から社内承認のハードルが高い」（セキュリティアナリストの指摘要約）
  * 「1回の実行に時間がかかり、APIトークン消費量も大きくなるため、全PRごとに無制限に回す場合はコスト管理が必要」（コミュニティ検証記事より）
* **特徴的なユースケース**:
  * Claude CodeやCursorなどのAIコーディングツールで高速に開発したアプリケーション（いわゆるVibe-coded app）を、デプロイ直前に「Hey Claude, run Shannon」の感覚で自律テストし、認証漏れやIDORを洗い出す用途で急速に普及している。

## **16. 直近半年のアップデート情報**

* **2026-12-02**: Shannon `v3.7.0` リリース。ClaudeおよびOpenAIのプラグインディレクトリ掲載に向けたプラグイン対応を実装。
* **2026-11-20**: Shannon `v3.6.1` / `v3.6.0` リリース。スキャン開始前にDaybreak経由でOpenAIのサイバーアクセス権限を事前検証する機能を追加。また、部分スキャン再開時に失敗したエージェントを自動リトライする機能や失敗メッセージ表示を改善。
* **2026-11-11**: Shannon `v3.5.1` リリース。マルチバイト文字（日本語等を含むサブプロセス・Git出力）の文字化けを防ぐデコード修正と、ワークスペース名・HTTP/HTTPSターゲットURLの厳格なバリデーションを導入。
* **2026-10-27**: Shannon `v3.5.0` リリース。`shannon stop` コマンドの修復および孤立コンテナ・空ワークスペース停止の高速化を実施。
* **2026-09-21**: Shannon `v3.3.0` リリース。スキャン開始時にネットワーク経由で最新のLLMモデルカタログを動的に更新する機能を追加。
* **2026-09-08**: Shannon `v3.2.0` リリース。Piベースのカスタムモデル設定（`--models-config`）およびモデル別エラーコードの明確化に対応。
* **2026-09-02**: Shannon `v3.0.0` リリース。アーキテクチャを刷新し、公式ベンチマーク（vs Aikido / XBOW）を公開。

（出典: [KeygraphHQ/shannon Releases](https://github.com/KeygraphHQ/shannon/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Keygraph (Shannon) | Strix | Semgrep | Burp Suite | ZAP |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **ペンテスト** | 自律AIエクスプロイト・PoC実証 | ◎<br><small>No exploit, no report方針</small> | ◎<br><small>PoC自動検証に対応</small> | ×<br><small>静的解析(SAST)特化</small> | ◯<br><small>Burp AT(AIエージェント)有</small> | △<br><small>Active Scan/MCP対応</small> |
| **コード解析** | ソースコード連携・SAST | ◎<br><small>ホワイトボックス＋CPG(Pro)</small> | ◎<br><small>コード＋動的テスト連携</small> | ◎<br><small>高速ルール＋AI誤検知削減</small> | ×<br><small>DAST特化(コード不要)</small> | ×<br><small>DAST特化(コード不要)</small> |
| **修正支援** | 修正PR自動生成・再検証 | ◎<br><small>Pro/Enterpriseでリプレイ検証付</small> | ◎<br><small>修正PR自動生成あり</small> | ◯<br><small>AI Assistant修正提案</small> | ×<br><small>修正ガイダンスのみ</small> | ×<br><small>修正ガイダンスのみ</small> |
| **CI/CD・運用** | CI統合・重複排除管理 | ◎<br><small>GitHub/GitLab・Jira双方向</small> | ◯<br><small>CI/CD・PR統合</small> | ◎<br><small>PR/IDE統合が非常に高速</small> | ◯<br><small>Enterprise版でCI連携</small> | ◎<br><small>Automation Framework強力</small> |
| **OSS/価格** | 無料・OSSでの利用範囲 | ◎<br><small>AGPL-3.0でコア機能無料</small> | ◎<br><small>OSSローカル無料実行可</small> | ◯<br><small>OSS版あり(高度機能は有料)</small> | △<br><small>無料版は自動スキャナー非搭載</small> | ◎<br><small>完全無料・Apache 2.0</small> |
| **非機能要件** | 日本語対応 | ×<br><small>英語UI・英語ドキュメント</small> | ×<br><small>英語中心</small> | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | △<br><small>一部UI・情報あり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **Keygraph (Shannon)** | コード解析とライブ攻撃を組み合わせた継続的AIペンテストプラットフォーム | 実PoCによる誤検知ゼロ志向、OSS〜エアギャップEnterpriseの拡張性、ビジネスロジック検証 | スキャンに1〜1.5時間要する、本番環境不可、日本語非対応 | CI/CDで確実な脆弱性だけを検出したい、またはSOC 2等の監査証跡まで統合管理したい場合 |
| **Strix** | マルチエージェント（Graph of Agents）で動作する自律AIペンテストツール | OSSでローカル実行でき、Caidoプロキシ連携や修正PR生成・ローカルWebビューアが充実 | 全社規模のガバナンス・SCA・Jira双方向連携・エアギャップ管理機能は限定的 | 開発チームが軽量かつ迅速に自律AIペンテストと修正PR生成を試したい場合 |
| **Semgrep** | ルールベース＋AI推論による高速SAST / SCA / シークレットスキャン | 数秒〜数分で完了する圧倒的なスキャン速度とIDE/PRでの開発者体験 | 稼働中アプリへの実エクスプロイト（動的検証）は行わない | 全PRに対して秒単位の高速な静的チェックを標準導入したい場合 |
| **Burp Suite** | セキュリティ専門家向けの業界標準Web診断プロキシ・DASTスイート | 手動診断プロキシ・Intruder・Repeater・BApp拡張の圧倒的な完成度 | 無料版に自動スキャナーがなく、プロ向けの学習コストが高い | 熟練ペンテスターが手動で細部まで掘り下げる精密診断を行う場合 |
| **ZAP** | 世界で最も普及している完全無料のOSS DASTスキャナー | 完全無料でライセンス制約が緩く、CI自動化やアドオンエコシステムが成熟 | 自律型AIによるコード横断的なビジネスロジック攻撃には非対応 | コストをかけずに標準的なDASTスキャンをCIパイプラインへ組み込みたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Keygraph（およびOSSエンジンShannon）は、「SASTの大量の誤検知」と「年1回の手動ペンテストによるカバレッジ不足」というAppSec領域の長年の課題を、LLMと実エクスプロイトの組み合わせ（No exploit, no report）によって正面から解決する完成度の高いプラットフォームである。OSS版の急速な普及（54,000+スター）に裏打ちされた技術基盤に加え、商用版ではコードプロパティグラフによる深い静的解析、ビジネスロジック検査、修正PR自動生成・リプレイ検証、SOC 2 Type IIやエアギャップ対応まで備えており、エンタープライズ要件への適合度も非常に高い。一方で、1回あたりのスキャン時間・LLMコストや英語オンリーの点、隔離環境が必須である点は運用上の前提として押さえておく必要がある。
* **推奨されるチームやプロジェクト**:
  * AIコーディング支援ツールを活用して高速にWebアプリ・APIを開発しており、リリース前のステージング環境で確実性の高いセキュリティ検証を自動化したい開発・DevSecOpsチーム。
  * 大規模組織で複数リポジトリの脆弱性トリアージやSOC 2 / ISO 27001等の監査証跡管理を効率化したいセキュリティチーム（および資格要件を満たす非営利団体・Pre-Series Aスタートアップ）。
* **選択時のポイント**:
  * 秒単位の高速なコードチェックを全コミットに回したい場合は**Semgrep**、熟練エンジニアの手動精密診断には**Burp Suite**、完全無料の汎用DASTには**ZAP**が適している。これに対し、「実際に悪用可能な脆弱性だけをコードと実環境の双方から証明し、修正PRまで繋げたい」というニーズには**Keygraph**が有力な選択肢となる。
