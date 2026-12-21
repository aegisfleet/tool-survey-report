---
title: AWS Blocks 調査レポート
tool_name: AWS Blocks
tool_reading: エーダブリューエス ブロックス
category: 構成管理
developer: Amazon Web Services (AWS)
official_site: https://aws.amazon.com/cdk/
date: '2026-06-20'
last_updated: '2026-12-21'
tags:
  - オープンソース
  - AI
  - 構成管理
  - IaC
  - TypeScript
description: 数秒でフルスタックアプリを構築し、AWSインフラをコードから自動生成するAWS CDK拡張フレームワーク（2026年11月に「AWS CDK Blocks」としてGAリリース）
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（AWSインフラ利用料のみ）
  target_users:
    - フルスタック開発者
    - スタートアップ
    - AWSユーザー
  latest_highlight: 2026年11月20日に「AWS CDK Blocks」として一般提供（GA / v1.0.0）を開始し、11月23日にCLIショートスクリプト対応のv1.0.1をリリース
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 6
      reason: Node.js条件付きエクスポートによりAWSアカウント不要で完全なローカル動作確認ができる
    - point: 5
      reason: インフラ管理を抽象化し、フロントからバックエンドまでコード生成なしで型安全性が貫通する
    - point: 5
      reason: AWS公式OSS（Apache-2.0）としてv1.0.0 GAに到達し、AWSのベストプラクティスが組み込まれている
    - point: 3
      reason: 17種類以上のBlock・カスタムBlock作成・AIコーディング支援（AGENTS.md）に標準対応
  minus_points:
    - point: -2
      reason: AWSエコシステムに特化しており、マルチクラウド対応を前提とするプロジェクトには不向き
    - point: -1
      reason: プレビュー版（@aws-blocks/*）からGA版（aws-cdk-blocks）への移行に伴うパッケージ名・構成変更が必要
  summary: AWS上のフルスタック開発において、ローカル開発体験と型安全性・本番ベストプラクティスを両立する強力な公式フレームワーク
links:
  github: https://github.com/aws/cdk-blocks
  documentation: https://docs.aws.amazon.com/cdk/blocks/devguide/what-is-blocks.html
relationships:
  related_tools:
    - AWS CloudFormation
    - AWS MCP Servers
    - AWS Amplify
    - AWS Emulator
---

# **AWS Blocks 調査レポート**

## **1. 基本情報**

* **ツール名**: AWS Blocks（GA後の正式名称: **AWS CDK Blocks**）
* **ツールの読み方**: エーダブリューエス ブロックス（エーダブリューエス シーディーケー ブロックス）
* **開発元**: Amazon Web Services (AWS)
* **公式サイト**: [https://aws.amazon.com/cdk/](https://aws.amazon.com/cdk/)
* **関連リンク**:
  * GitHub: [https://github.com/aws/cdk-blocks](https://github.com/aws/cdk-blocks)（旧 `aws-devtools-labs/aws-blocks` から移行）
  * ドキュメント: [https://docs.aws.amazon.com/cdk/blocks/devguide/what-is-blocks.html](https://docs.aws.amazon.com/cdk/blocks/devguide/what-is-blocks.html)
  * リリースノート: [https://github.com/aws/cdk-blocks/releases](https://github.com/aws/cdk-blocks/releases)
* **カテゴリ**: 構成管理
* **概要**: AWS Blocks（2026年11月20日のGAリリースに伴い **AWS CDK Blocks** へ改称・移行）は、AWS Cloud Development Kit (AWS CDK) を拡張するオープンソース（Apache-2.0）のTypeScriptフレームワークです。各「CDK Block」がインフラ定義（CDK Construct）・本番ランタイム実装・ローカルモック実装を1パッケージに統合しており、AWSアカウントなしでもローカルでフルスタック開発・テストを完結させ、同じコードから本番AWS環境へデプロイできます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 開発者がAWSインフラの細かな設定に時間を奪われることなく、型安全でベストプラクティスに沿ったAWSバックエンドとフロントエンドを一体で構築し、ローカル開発と本番環境のギャップを解消すること。
* **想定利用者**: フルスタックエンジニア、バックエンドエンジニア、スタートアップ企業、社内標準アーキテクチャを配布したいプラットフォームエンジニアリングチーム。
* **利用シーン**:
  * 新規SaaSアプリケーションやMVPの迅速な立ち上げと本番運用。
  * データベース（SQL/NoSQL）、認証、AIエージェント、RAGナレッジベース、非同期ジョブ、リアルタイム通信を含むフルスタックアプリの構築。
  * プラットフォームチームによる自社標準のカスタムCDK Block（npmパッケージ）の設計・社内配布。
  * AIコーディングエージェント（`AGENTS.md` および同梱ドキュメントを活用）と協調した設計・実装。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Dev["開発者・AIエージェント"]
    A["ブロック構成を定義<br>(cdk-blocks/index.ts)"]
    E["動作確認・コード修正"]
    F["本番デプロイを実行"]
  end
  subgraph Local["ローカル開発環境"]
    B["ローカルモックで起動<br>(npm run dev)"]
    C["型安全なAPI呼び出し<br>(コード生成不要)"]
  end
  subgraph CDK["AWS CDK / CloudFormation"]
    G["CDK構成を合成<br>(CloudFormation生成)"]
  end
  subgraph AWS["AWSクラウド環境"]
    D["ローカルDB・メモリ応答"]
    H["マネージドAWSサービスで稼働<br>(DynamoDB / Aurora / Bedrock)"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> G
  G --> H
```

* **代表的な流れ**: 開発者が `cdk-blocks/index.ts` にBlockを組み合わせて定義すると、ローカル開発時はモック実装が起動してAWSアカウントなしで即座に動作確認できます。同じコードをデプロイすると、AWS CDKがCloudFormationテンプレートを合成し、各Blockが本番のAWSマネージドサービスと連携して稼働します。

## **3. 主要機能**

* **17種類以上の組み込みCDK Block**: 用途ごとに以下のBlockが用意されており、組み合わせてフルスタック構成を定義できます。
  * **データ・ストレージ**: `KVStore`（DynamoDB）、`Database`（Aurora PostgreSQL / DSQL）、`FileBucket`（S3）
  * **認証**: `Auth`（メール/パスワード、ソーシャルサインイン、OIDC、SAML、TOTP MFAを1つのBlockに統合。旧 `AuthBasic` / `AuthCognito` / `AuthOIDC` を廃止・統合）
  * **コンピュート・ジョブ**: `Compute`（Lambda / コンテナ）、`AsyncJob`（SQS + Lambda/Fargate）、`CronJob`（EventBridge Scheduler）
  * **AI機能**: `Agent`（Amazon Bedrock / AgentCore Runtime、プロンプトキャッシュをデフォルト有効化）、`KnowledgeBase`（RAG / セマンティック検索）
  * **通信・設定**: `Realtime`（WebSocket）、`EmailClient`（Amazon SES）、`AppSetting`（Parameter Store）、`Secret`（Secrets Manager）
  * **オブザーバビリティ・ホスティング**: `Logger`、`Metrics`、`Tracer`、`Dashboard`、`Hosting`（`@aws-cdk-blocks/hosting`）
* **完全ローカル実行環境**: AWSアカウントやクレデンシャル不要で、インメモリやローカルファイル（`.cdk-blocks/local/data/`、ローカルSQLにはPGlite等）を用いてフルスタックアプリを実行・テスト可能です。
* **エンドツーエンドの型安全性**: TypeScriptソースからフロントエンドへ型が直接共有され、Webフレームワークでは追加のコード生成なしで型の不整合を防ぎます。
* **ネイティブクライアント生成**: `blocks.spec.json` から、Kotlin（Android/iOS/JVM Multiplatform）、Swift（iOS/macOS）、Dart（Flutter）向けの型安全なJSON-RPCクライアントコードを生成できます。
* **カスタムBlock作成・共有**: `@aws-cdk-blocks/create-block` を用い、組織固有のセキュリティ・運用標準を組み込んだカスタムBlockを作成しnpm経由で配布できます。
* **AIコーディング支援**: プロジェクト初期化時に `AGENTS.md` とパッケージローカルドキュメント（`node_modules/aws-cdk-blocks/docs/`）が同梱され、`npm run docs` でAIエージェントや開発者が最新仕様を参照できます。
* **CDK脱出ハッチと複数環境分離**: すべてのリソースは標準AWS CDKとして生成されるため監査・カスタマイズが可能であり、`defaults.appIdentity` により同一AWSアカウント内で複数アプリを安全に分離運用できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファースト × Infrastructure-from-Code（AWS CDK拡張）** モデルを採用しています。1つのBlockパッケージ内に「インフラ定義（CDK Construct）」「本番ランタイム実装（AWS SDK）」「ローカルモック実装」の3層を同梱し、実行コンテキストに応じて自動切り替えします。
* **主要コンポーネントとデータフロー**:
  * **Node.js 条件付きエクスポート（Conditional Exports）**: `new KVStore(scope, 'todos')` のような同一のTypeScriptコードに対し、ローカル実行時はインメモリ/ローカルファイル実装、CDK合成時はCloudFormationテンプレートを生成するConstruct、AWS本番実行時はDynamoDBへアクセスするAWS SDKクライアントを読み込みます。
  * **クライアント通信**: Webフロントエンドおよびネイティブクライアント（Kotlin/Swift/Dart）から、予約パス `/cdk-blocks/`（`/cdk-blocks/api`, `/cdk-blocks/auth/*` 等。旧 `/aws-blocks/` もエイリアス維持）経由でJSON-RPC通信を行います。
  * **ローカル状態管理**: v1.0.0以降は `.cdk-blocks/`（ローカルデータは `.cdk-blocks/local/data/`、デプロイごとの状態は `.cdk-blocks-sandbox/`）に分離・整理されます。
* **特筆すべき要素技術**: Node.js Conditional Exports、AWS CDK / CloudFormation、PGlite（ローカルAurora互換PostgreSQL検証）、JSON-RPC、Amazon Bedrockプロンプトキャッシュ、耐量子鍵交換（ALB/RESTフロントドア向け）。

```mermaid
flowchart TD
  App["アプリコード<br>(cdk-blocks/index.ts)"]
  Exports["Node.js 条件付きエクスポート<br>(実行コンテキスト自動切替)"]

  subgraph Local_Env["ローカル開発環境"]
    Mock["ローカル実装<br>(インメモリ / .cdk-blocks/local/data)"]
    PGlite["ローカルSQL実行<br>(PGlite 等)"]
  end

  subgraph Build_Env["デプロイ・合成フェーズ"]
    CDK["CDK Construct 合成<br>(CloudFormation テンプレート)"]
  end

  subgraph Prod_Env["AWS本番環境"]
    Runtime["AWS ランタイム実装<br>(AWS SDK / Lambda / Container)"]
    Services["マネージドAWSサービス<br>(DynamoDB / Aurora / S3 / Cognito / Bedrock)"]
  end

  Client["Web / ネイティブクライアント<br>(Next.js / Nuxt / Kotlin / Swift / Dart)"]

  App --> Exports
  Exports -->|"ローカル開発"| Mock
  Mock --> PGlite
  Exports -->|"cdk synth / deploy"| CDK
  Exports -->|"AWS実行時"| Runtime
  CDK -->|"リソース構築"| Services
  Runtime -->|"SDK呼び出し"| Services
  Client -->|"JSON-RPC (/cdk-blocks/*)"| Mock
  Client -->|"JSON-RPC (/cdk-blocks/*)"| Runtime
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js 22 以上
  * npm 10 以上
  * （AWSへのデプロイ時のみAWSアカウントが必要）
* **インストール/導入**:

  ```bash
  # 新規プロジェクトの作成（依存関係も自動インストール）
  npm create @aws-cdk-blocks/blocks-app@latest my-app
  cd my-app
  ```

  * 別テンプレートで始める場合は `-- --template <name>` を追加します（一覧は `npx @aws-cdk-blocks/create-blocks-app --help`）。
  * 既存プロジェクト（AWS Amplify Gen 2プロジェクトを含む）へ追加する場合は、対象ディレクトリで `npm create @aws-cdk-blocks/blocks-app@latest .` を実行します。
* **初期設定**:
  * バックエンドは `cdk-blocks/index.ts`（旧 `aws-blocks/` から変更）、フロントエンドは `src/` に配置されます。
  * v1.0.1以降はパッケージ同梱の `cdk-blocks` バイナリを利用し、`"dev": "cdk-blocks dev"` のような短いタスクスクリプトが自動設定されます。
* **クイックスタート**:

  ```bash
  # AWSアカウント不要でローカル開発サーバー (http://localhost:3000) を起動
  npm run dev

  # Block一覧やガイドをCLIで参照
  npm run docs
  npm run docs KVStore

  # 既存1.0.0スクリプトを短縮形へ移行する場合
  npm run migrate
  ```

## **6. 特徴・強み (Pros)**

* **ローカル・ファーストの開発体験**: インフラモックを標準内蔵しているため、AWSアカウントやクラウド待機時間なしで数秒でローカル起動・テストが可能です。
* **GA到達と公式ベストプラクティスの内蔵**: 2026年11月にv1.0.0として一般提供（GA）に到達。再試行、DLQ、バッチ部分失敗処理、署名付きアップロード、会話所有権チェックなどの本番品質の設計がデフォルトで組み込まれています。
* **コード生成不要のシームレスな型連携**: WebフロントエンドからバックエンドまでTypeScriptの型が直接貫通し、モバイル・デスクトップ（Swift/Kotlin/Dart）にも型安全なクライアントを生成できます。
* **完全な透明性とカスタマイズ性**: すべてのリソースが標準のAWS CDKとして合成されるため、監査や必要に応じた脱出ハッチ（CDKレイヤーの直接操作）が可能です。
* **プラットフォームチーム向けの拡張性**: カスタムCDK Blockをnpmパッケージとして社内標準化・再利用できます。

## **7. 弱み・注意点 (Cons)**

* **AWSエコシステムへの特化**: マルチクラウド構成やオンプレミス移行を前提とするプロジェクトには不向きです。
* **プレビュー版（0.x）からの破壊的変更**: パッケージ名が `@aws-blocks/blocks` から `aws-cdk-blocks` へ、フォルダ名が `aws-blocks/` から `cdk-blocks/` へ、`Auth` や `Database` Blockが統合されるなど、初期プレビュー利用者は移行作業が必要です。
* **Node.js 22+依存**: バックエンド開発はNode.js 22以上（TypeScript）に限定されます（クライアントSDKはKotlin/Swift/Dartにも対応）。
* **日本語対応状況**: 公式ドキュメント（Developer Guide）、GitHub README、CLIヘルプは英語中心で提供されています。AWS国内コミュニティによる解説記事は増えつつありますが、一次情報は英語の確認が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース利用** | 無料 | フレームワーク自体の利用は完全無料（Apache-2.0ライセンス）。全商用AWSリージョンで追加サービス料金なし。 |

* **課金体系**: AWS CDK Blocks自体のライセンス・利用料は発生しません。AWSにデプロイした際に消費されるAmazon DynamoDB、Amazon Aurora、Amazon S3、Amazon Cognito、Amazon BedrockなどのAWSリソース利用料のみが課金されます。
* **無料トライアル**: ローカル開発はAWSアカウント自体が不要で完全無料です。本番検証時も各AWSサービスの無料利用枠が適用されます。

## **9. 導入実績・事例**

* **導入企業**: 2026年11月20日にGA（v1.0.0）となった直後であるため、具体的な社名入りの大規模本番事例は限定的です。ただしAWS公式ブログや国内技術コミュニティ（クラスメソッド等）で、検証・プロトタイピングから本番移行までの活用事例が共有されています。
* **対象業界**: 迅速な立ち上げを重視するスタートアップ、AWSを標準基盤とするテクノロジー企業、社内プラットフォーム基盤をCDKで標準化したいエンタープライズ開発組織。

## **10. サポート体制**

* **ドキュメント**: AWS公式のDeveloper Guide（[docs.aws.amazon.com/cdk/blocks/devguide/](https://docs.aws.amazon.com/cdk/blocks/devguide/what-is-blocks.html)）に加え、npmパッケージ内に同梱されたMarkdownドキュメント（`npm run docs` で閲覧可能）が整備されています。
* **コミュニティ**: 公式GitHubリポジトリ（`aws/cdk-blocks`）にてIssue、Pull Request、Discussionsを通じた開発者コミュニティが活発に稼働しています。
* **公式サポート**: Apache-2.0ライセンスのOSSとしてAWSチームが直接メンテナンスしています。デプロイ先の各AWSマネージドサービスおよびAWS CDK基盤については通常のAWS商用サポート対象です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 各Blockが `/cdk-blocks/` 配下にJSON-RPC APIを公開し、HTTPエラーステータスのオプトインやクライアント言語識別ヘッダー（`x-blocks-user-agent`）にも対応します。
* **外部サービス連携**: `Auth` Blockを通じたGoogle/ソーシャル、OIDC、SAMLプロバイダー連携（Cognito User Pool共有も可能）、Amazon SES（独自ID指定）、Amazon Bedrock（Agent / KnowledgeBase）、GitHub OIDC等のCI/CD連携（`@aws-cdk-blocks/pipeline`）を標準サポートします。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Next.js / Nuxt / Astro** | ◎ | SSRフレームワークとして公式サポート。`npm run dev` がNuxt・Astro開発サーバー起動にも対応。 | 特になし |
| **React / Vue / Svelte / Angular** | ◎ | SPA開発でコード生成なしのエンドツーエンド型安全性を利用可能。 | 特になし |
| **Kotlin / Swift / Dart (Flutter)** | ◎ | 公式コードジェネレーターとJSON-RPCランタイムSDKを提供（Kotlin SDK 1.0.0等）。 | `blocks.spec.json` からのビルド時生成が必要 |
| **AWS Amplify Gen 2 既存アプリ** | ◯ | 初期化CLIが自動検出し、`cdk-blocks/` バックエンドの統合やCognitoプール共有が可能。 | Amplify Gen 3のPostgreSQL基盤とは設計思想が異なる |
| **Python (Django / FastAPI)** | × | バックエンドはNode.js 22+前提のため直接組み込み不可。 | API経由での連携が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: 統合された `Auth` Block（`@aws-cdk-blocks/bb-auth`）がメール/パスワード、ソーシャル、OIDC、SAML、TOTP MFA（ローカル環境でも検証可能）を提供し、認可に用いるユーザー属性のエンドユーザー書き込み禁止設定、Cognitoの `activityLog` エクスポート、検証済み独自IDでのセッション開始などに対応します。
* **データ管理**: 本番データはDynamoDB、Aurora、S3などのAWSマネージドサービスに保存され、暗号化やKMSキーポリシー（`KVStore.fromKmsKey()`）、保護設定（`protection: 'locked'`）、署名付きアップロードURL制約に対応します。AIチャット系API（`Agent`）では会話所有権チェックと `inferenceOnly` セッションのユーザー単位スコープがデフォルトで強制されます。
* **準拠規格**: 生成されるリソースはAWSのベストプラクティスに沿った標準CloudFormation/CDKリソースであり、基盤となる各AWSサービスのコンプライアンス要件（ISO 27001、SOC、PCI DSS等）を継承します。2026年12月にはALB・RESTフロントドアで耐量子鍵交換（Post-Quantum Key Exchange）を優先する機能も追加されました。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: インフラ構築用のYAMLを書く代わりにTypeScriptコード上でBlockを宣言するだけで完結し、`npm run dev` の数秒起動や `npm run docs` のCLI内ガイド、`--output json` による構造化タスク出力など、人間・AIエージェント双方にとって極めて高いDXを提供します。
* **学習コスト**: AWS各サービスの細かい設定やCDKの記述なしで始められるため初期学習コストは大幅に低減されます。一方、独自のカスタムBlock作成や脱出ハッチ利用時にはAWS CDKおよび対象AWSサービスの知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * ローカル環境でビジネスロジックとテストを十分に回してからAWSへデプロイするローカルファースト開発を徹底する。
  * プロジェクト同梱の `AGENTS.md` と `npm run docs` をAIコーディングアシスタントに参照させ、最新のBlock APIに準拠したコードを生成する。
  * 組織内で共通化する要件（ログ基盤、VPC、認証ルール等）は `@aws-cdk-blocks/create-block` でカスタムBlock化し、npmでバージョン管理・配布する。
* **陥りやすい罠 (Antipatterns)**:
  * 初期段階から脱出ハッチ（CDK直接操作）を多用すると、ローカル実行性やアップグレード容易性といったBlocksの利点が薄れる。
  * プレビュー版（`@aws-blocks/*`）時代の古いスニペットや `AuthBasic`/`AuthCognito`/`AuthOIDC` 参照を残したままv1.xへ移行しようとしてエラーになる。
  * `Agent` の `conversationId` や `userId` をリクエストパラメーターからそのまま受け取らず、必ず認証済みセッションから取得する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: X (Twitter)、GitHubコミュニティ（Issues / PR / Discussions）、国内外技術ブログ（DEV Community、クラスメソッド等）。
* **総合評価**: G2、Capterra、ITreviewにはレビューの登録なし（2026年GA直後のOSSフレームワークのため）。
* **ポジティブな評価**:
  * 「AWSアカウント不要でローカル実行でき、そのままAWS CDKの標準リソースとして本番展開できる体験が非常に快適」
  * 「フロントからバックエンドまで型安全性が自動で貫通し、コード生成の手間が激減する」
  * 「ブラックボックスになりすぎず、最終的に標準CDKとして監査・カスタマイズできるため、企業のプラットフォームチームでも採用しやすい」
* **ネガティブな評価 / 改善要望**:
  * 「0.xプレビューから1.0.0 GAにかけてパッケージ名やフォルダ構成、Auth/Database Blockの統合など破壊的変更が大きかった」
  * 「AWSエコシステムへの依存が強く、他クラウドへの移行パスは想定されていない」
  * 「公式ドキュメントや更新情報が英語中心のため、日本語での情報収集に手間がかかる」
* **特徴的なユースケース**:
  * 新規サービスのMVPやハッカソンでの超高速プロトタイピングに加え、企業のプラットフォームチームが自社セキュリティ基準を満たすカスタムBlockを配布する社内標準基盤としての活用。

## **16. 直近半年のアップデート情報**

* **2026-12-16〜2026-12-18**: `main` ブランチにて機能強化を継続。`bb-agent` のAmazon Bedrockプロンプトキャッシュのデフォルト有効化、`hosting`（ALB/RESTフロントドア）での耐量子鍵交換の優先、`bb-auth` での検証済み独自IDセッション発行と招待再送（`messageAction`）、`bb-auth` のCognito `activityLog` エクスポート、ローカル `bb-tracer` のX-Ray整合性改善などを実装。
* **2026-11-23**: `aws-cdk-blocks@1.0.1`、`@aws-cdk-blocks/core@1.0.1`、`@aws-cdk-blocks/create-blocks-app@1.0.1` をリリース。`cdk-blocks` バイナリを導入し、`"dev": "cdk-blocks dev"` のような短いタスクスクリプトに対応（既存プロジェクトは `npm run migrate` で移行可能）。
* **2026-11-20**: **「AWS CDK Blocks」として一般提供（GA / v1.0.0）を開始**。パッケージを `@aws-blocks/blocks` から `aws-cdk-blocks` へ、GitHubリポジトリを `aws/cdk-blocks` へ正式移行。`Auth` Blockの統合（`AuthBasic`/`AuthCognito`/`AuthOIDC` 廃止）、`Database` Blockの一本化、`.cdk-blocks/`・`cdk-blocks/`・`/cdk-blocks/` へのパス刷新、`Agent` 会話所有権チェックや `inferenceOnly` のユーザー単位スコープ化、Nuxt/Astroの `npm run dev` 対応、Kotlin SDK 1.0.0リリースなどを実施。
* **2026-06-16**: AWS Blocks パブリックプレビュー版の発表。オープンソースフレームワークとして公開開始。

(出典: [AWS CDK Blocks GitHub Releases](https://github.com/aws/cdk-blocks/releases) / [AWS What's New (GA発表)](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-cdk-blocks-ga/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (CDK Blocks) | AWS Amplify (Gen 3) | SST | Vercel |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | インフラ定義・透明性 | ◎<br><small>標準CDK合成・監査可能</small> | ◯<br><small>定額マネージド抽象化</small> | ◎<br><small>AWSネイティブ/Pulumi基盤</small> | △<br><small>フロント主導の抽象化</small> |
| **開発体験** | ローカル完結実行 | ◎<br><small>AWSアカウント不要</small> | ◯<br><small>Docker/Finchローカル対応</small> | ◯<br><small>Live Lambda開発</small> | ◯<br><small>エミュレータ提供</small> |
| **連携** | エンドツーエンド型安全 | ◎<br><small>Webはコード生成不要</small> | ◯<br><small>PostgREST自動生成API</small> | ◯<br><small>型連携をサポート</small> | △<br><small>別途構成が必要</small> |
| **AI対応** | AI機能・エージェント支援 | ◎<br><small>Agent/KB Block + AGENTS.md</small> | ◎<br><small>AI Kit・エージェント連携</small> | △<br><small>別途構築が必要</small> | ◎<br><small>v0・AI SDK・AI Gateway</small> |
| **ホスティング** | オールインワン定額運用 | △<br><small>AWS従量課金ベース</small> | ◎<br><small>定額プラン ($0/$20/$45)</small> | △<br><small>AWS従量課金ベース</small> | ◎<br><small>Edge基盤・統合UI</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール (AWS CDK Blocks)** | AWS CDKを拡張するOSSフルスタックフレームワーク（2026年11月GA）。 | AWSアカウント不要のローカル実行、標準CDKの透明性・監査性、カスタムBlock配布、AI機能内蔵。 | AWS特化、Node.js 22+前提、英語ドキュメント中心。 | AWS上でCDKの透明性とローカル完結DXを両立し、型安全・カスタム標準化して開発したい場合。 |
| **AWS Amplify** | 2026年12月にGen 3として刷新されたAWSの統合フルスタックPaaS。 | PostgreSQL 17・Better Auth・PostgREST互換APIと定額プラン（Basic無料/Pro $20/Pro Plus $45）を統合。 | 標準パスから外れた低レイヤー制御では制約が出やすい。 | 予測可能な定額料金でホスティングからDB・認証までオールインワン運用したい場合。 |
| **SST** | Pulumi基盤を活用したサーバーレスアプリ構築フレームワーク。 | AWSの幅広いリソースへの柔軟なアクセスとLive Lambdaによる高速フィードバック。 | クラウド接続・アカウント準備が前提になりやすい。 | 既存AWSインフラと密結合させた細かいサーバーレス制御を重視する場合。 |
| **Vercel** | フロントエンドとAI開発に強みを持つFrontend Cloudプラットフォーム。 | Next.jsとの圧倒的な親和性、v0/AI SDK/AI Gateway、Edge Network。 | 本格的なDB・非同期ジョブは外部サービス組み合わせが必要。 | フロントエンド・AI UIを中心に高速なグローバル配信を行いたい場合。 |

## **18. 総評**

* **総合的な評価**:
  * AWS Blocksは2026年11月のGAリリースにより **AWS CDK Blocks** へと進化し、「ローカルファーストの開発体験」「コード生成不要の型安全性」「標準AWS CDKとしての監査性・脱出ハッチ」を高水準で両立した公式OSSフレームワークになりました。`Agent` / `KnowledgeBase` Blockや `AGENTS.md` によるAIエージェント協調設計、カスタムBlockによる社内標準化など、現代のフルスタック・プラットフォーム開発に強く適合しています。
* **推奨されるチームやプロジェクト**:
  * TypeScriptを主軸にAWS上で新規プロダクトを素早く立ち上げたいスタートアップやフルスタックチーム。
  * セキュリティやガバナンス要件から「生成されるインフラを標準CDKとして監査・管理したい」「自社標準Blockを配布したい」プラットフォームエンジニアリングチーム。
* **選択時のポイント**:
  * 予測可能な定額プランとマネージドホスティング・PostgreSQL中心のオールインワン体験を最優先する場合は **AWS Amplify（Gen 3）** が有力です。一方、AWSアカウント不要のローカル開発、DynamoDB/Aurora/Bedrock等の柔軟な選択、そして標準CDKへの透明性と拡張性を重視するなら **AWS CDK Blocks** が最も適した選択肢になります。
