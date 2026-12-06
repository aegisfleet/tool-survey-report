---
title: GitHub Copilot SDK 調査レポート
tool_name: GitHub Copilot SDK
tool_reading: ギットハブ コパイロット エスディーケー
category: エージェント開発プラットフォーム
developer: GitHub (Microsoft)
official_site: https://github.com/microsoft/copilot-sdk
date: '2026-03-02'
last_updated: '2026-12-06'
tags:
  - AI
  - エージェント
  - オープンソース
  - 自律型
  - 開発者ツール
description: GitHub Copilotのエージェントランタイムを任意のアプリに組み込む公式SDK。TypeScript, Python, Go, .NET, Rust, Javaに対応し、v2.0（2026年11月）よりMicrosoft Copilot SDKへ移行中。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - ツール製作者
    - 企業内開発チーム
  latest_highlight: 2026年11月にv2.0.0をリリースしMicrosoft Copilot SDKへリブランド移行開始、C ABIインプロセスRustランタイム・マルチセッション対応を導入。12月4日にv2.0.8を公開。
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 6
      reason: Native RustランタイムのC ABIインプロセス実行（v2.0）とマルチセッション対応により高パフォーマンス・省リソースを実現
    - point: 5
      reason: GitHub Copilotの最新モデル（GPT-5等）やエンタープライズセキュリティ基盤、BYOKの両方に対応
    - point: 4
      reason: MCP標準対応、OpenTelemetryトレーシング、ライフサイクルフックなど高い拡張性と可観測性
    - point: 4
      reason: 主要6言語（TypeScript, Python, Go, .NET, Rust, Java）の公式SDKを提供
  minus_points:
    - point: -2
      reason: インプロセス実行時はプロセス隔離（サンドボックス）がなく、クラッシュ隔離には別プロセス構成が必要
    - point: -1
      reason: クレジット（トークン）消費型課金への移行やリブランドに伴うパッケージ名変更への対応が必要
  summary: Copilotの自律エージェント基盤を6言語から直接組み込める公式SDK。v2.0のインプロセスRustランタイムとマルチセッション化で実用性が大きく向上。
links:
  github: https://github.com/microsoft/copilot-sdk
  deepwiki: https://deepwiki.com/github/copilot-sdk
  documentation: https://github.com/microsoft/copilot-sdk/tree/main/docs
relationships:
  parent: GitHub Copilot
  related_tools:
    - LangChain
    - Dify
    - CopilotKit
    - Microsoft Agent Framework
---

# **GitHub Copilot SDK 調査レポート**

## **1. 基本情報**

* **ツール名**: GitHub Copilot SDK（v2.0より **Microsoft Copilot SDK** へ段階的にリブランド・移行中）
* **ツールの読み方**: ギットハブ コパイロット エスディーケー
* **開発元**: GitHub (Microsoft)
* **公式サイト**: [https://github.com/microsoft/copilot-sdk](https://github.com/microsoft/copilot-sdk)
* **関連リンク**:
  * GitHub: [https://github.com/microsoft/copilot-sdk](https://github.com/microsoft/copilot-sdk)
  * DeepWiki: [https://deepwiki.com/github/copilot-sdk](https://deepwiki.com/github/copilot-sdk)
  * ドキュメント: [https://github.com/microsoft/copilot-sdk/tree/main/docs](https://github.com/microsoft/copilot-sdk/tree/main/docs)
* **カテゴリ**: エージェント開発プラットフォーム
* **概要**: GitHub Copilot SDKは、GitHub CopilotおよびMicrosoft Copilotハーネスの自律エージェントランタイムを、任意のアプリケーションやサービスに組み込むための公式開発キットです。2026年11月のv2.0.0リリース以降、MicrosoftとGitHub製品群で共通利用されるエージェント基盤「Microsoft Copilot SDK」へとリブランドおよび `microsoft/copilot-sdk` へのリポジトリ移行が進められており、計画立案、ツール実行、ファイル操作、マルチターン会話などの自律ワークフローを6つのプログラミング言語から直接制御できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 独自のAIエージェントループ（計画・ツール呼び出し・コンテキスト管理）をゼロから実装・保守するコストの削減、企業のセキュリティ・コンプライアンス基準を満たしたAI機能の組み込み、および管理外のShadow AI利用の防止。
* **想定利用者**: アプリケーション開発者、ツール製作者、DevOpsエンジニア、企業内開発チーム。
* **利用シーン**:
  * **カスタムIDE/開発ツールへの統合**: 自社専用の開発環境やCLIツールに、Copilotのエージェント機能とマルチモデルアクセスを組み込む。
  * **CI/CD・運用自動化の高度化**: GitHub App認証等を用いたサーバー間連携により、ビルドエラーの自動修正やPRレビュー、障害トリアージを自律実行するバックグラウンドエージェントを構築する。
  * **社内業務アシスタント**: MCPサーバーやカスタムツールを介して社内ドキュメント・データベースと連携し、権限管理されたマルチテナント型QA/作業支援アプリを開発する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者 / 利用者"]
    A["目的・プロンプトを入力"]
    F["実行結果・変更を確認"]
  end
  subgraph App["ホストアプリケーション"]
    B["CopilotClientでセッション生成"]
    D["フック・権限チェックを実行"]
  end
  subgraph Runtime["Copilot ランタイム (v2)"]
    C["タスク分解・ツール呼び出し計画"]
    E["結果をストリーミング生成"]
  end
  subgraph External["外部ツール / LLM・MCP"]
    G["MCPサーバー・カスタムツール実行"]
  end
  A --> B
  B -->|"JSON-RPC (Protocol-4)"| C
  C -->|"onPreToolUse検証"| D
  D -->|"実行許可"| G
  G -->|"ツール実行結果"| C
  C --> E
  E --> F
```

* **代表的な流れ**: 利用者からの入力を受けたホストアプリケーションが `CopilotClient` を通じてセッションを作成し、インプロセスまたは別プロセスのCopilotランタイムへProtocol-4 JSON-RPCで指示を送信します。ランタイムが自律的にタスク分解とツール呼び出しを行い、ホスト側のライフサイクルフック（権限確認等）を経由してMCPサーバーやカスタムツールを実行したうえで、結果をアプリケーションへストリーミング返却します。

## **3. 主要機能**

* **主要6言語の公式SDK**: Node.js (TypeScript), Python, Go, .NET, Rust, Java向けのネイティブパッケージを提供。
* **インプロセスNative Rustランタイム（v2.0）**: デフォルトでC ABI経由のインメモリJSON-RPC通信によりNative Rustランタイムをアプリ内に直接ロードし、Node.jsインタプリタや別プロセス起動なしで高速に動作。
* **マルチセッションホスティング**: 単一プロセスまたはスタンドアロンサーバー上で複数の独立したセッション（状態・履歴・ツール・認証情報を個別管理）を安全に同時実行。
* **カスタムツールとMCP標準対応**: JSON Schemaによるカスタムツール登録、組み込みツール（`edit` や `apply_patch` 等）の条件付きオーバーライド、およびModel Context Protocol (MCP) サーバーとのネイティブ連携をサポート。
* **ライフサイクルフックと権限・ポリシー制御**: `onPreToolUse` / `onPostToolUse` 等のフックによるツール実行の事前承認・改変、およびPolicy Helperによる組織のマネージドポリシー検証に対応。
* **きめ細かいシステムプロンプト制御**: アイデンティティ、トーン、安全ルール、ツール指示などのセクション単位で `replace` / `append` / `prepend` や動的コールバックによる変換が可能。
* **BYOK (Bring Your Own Key) と多様な認証**: GitHub OAuth、GitHub Appトークン、環境変数に加え、OpenAI、Anthropic、Microsoft Foundry等のAPIキーを持ち込むBYOK構成に対応（BYOK時はGitHub認証不要）。
* **OpenTelemetryとマルチモーダル添付**: CLI/ランタイム起動からJSON-RPC・ツール実行までを一貫して追跡するW3Cトレースコンテキスト伝播（OpenTelemetry）や、画像・PDF・バイナリデータ等のBlob添付をサポート。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: v2.0以降、すべてのSDKは **Protocol-4 JSON-RPC** を介してCopilotエージェントランタイムを駆動します。デフォルトではアプリケーションの同一プロセス内にNative RustランタイムをC ABIで読み込み、メモリ内通信でオーケストレーションを実行します（従来の外部CLI子プロセス起動もオプションで選択可能）。
* **主要コンポーネントとデータフロー**:
  * **SDK Client (`CopilotClient`)**: 各言語（TS/Python/Go/.NET/Rust/Java）のAPI窓口。クライアント初期化時にモード（`coding-agent` またはマルチテナント用の `empty`）と接続方式を指定します。
  * **接続トランスポート (`RuntimeConnection`)**: 以下の3形態を用途に応じて切り替えられます。
    1. **インプロセス実行（デフォルト）**: C ABI経由のインメモリJSON-RPC通信。低レイテンシ・省リソースだがプロセス隔離は行わない。
    2. **子プロセス実行（`forSpawnedStdio` / `forSpawnedTcp`）**: ランタイムを子プロセスとして起動。クラッシュ隔離やクライアントごとの環境変数・作業ディレクトリ分離が必要な場合に利用。
    3. **スタンドアロンサーバー接続（`forTcp(host, port)`）**: `copilot-runtime --server` へTCP接続し、1つのマルチテナントランタイムで多数のクライアント・セッションを集約処理。
  * **セッション & イベントストリーム**: `createSession` / `resumeSession` により会話履歴・モデル設定・利用可能ツール・権限スコープを隔離管理し、処理中の割り込み指示（`immediate`）やキューイング（`enqueue`）を制御します。
* **特筆すべき要素技術**:
  * **仮想化レイヤー（v2.0）**: ホストOSの固定シェルやローカルディスク・ユーザー環境に依存しない抽象化レイヤーを備え、軽量なコンテナレス実行を実現しています。
  * **OpenTelemetry計装**: ランタイム境界を跨ぐ分散トレーシングに標準対応しています。

```mermaid
flowchart TD
  subgraph AppProc["アプリケーションプロセス"]
    Host["ホストアプリ / 業務ロジック"]
    Client["CopilotClient (6言語SDK)"]
    CABI["C ABI インメモリ JSON-RPC"]
    RustRT["Native Copilot ランタイム (Rust)"]
    Host --> Client
    Client -->|"デフォルト: インプロセス"| CABI
    CABI --> RustRT
  end

  subgraph IsolatedRT["外部ランタイム構成 (オプション)"]
    Spawned["子プロセスランタイム (stdio / TCP)"]
    Standalone["スタンドアロンサーバー (copilot-runtime --server)"]
  end

  subgraph ExtServices["外部リソース / AIプロバイダ"]
    LLM["GitHub Copilot / BYOK LLM (OpenAI・Anthropic・Foundry)"]
    MCP["MCPサーバー / 外部API・DB"]
    OTel["OpenTelemetry コレクター"]
  end

  Client -.->|"クラッシュ隔離 (forSpawnedStdio/Tcp)"| Spawned
  Client -.->|"マルチテナント集約 (forTcp)"| Standalone
  RustRT -->|"推論リクエスト"| LLM
  RustRT -->|"ツール実行"| MCP
  RustRT -->|"W3Cトレース"| OTel
  Spawned --> LLM
  Standalone --> LLM
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js / Python / Go / .NET / Rust / Java のいずれかの開発環境。
  * GitHub Copilotアカウント（Freeプラン含む）、GitHubトークン、またはBYOK用の各社LLM APIキー。
  * v2.0以降、Node.js・.NET・Rustはプラットフォーム向けネイティブランタイムを同梱（Pythonはコマンドで取得、Goは `go tool bundler` で埋め込み、Javaはランタイムclassifierを指定）するため、**別途Copilot CLIをインストールする必要はありません**。
* **インストール/導入（v2系パッケージ）**:

  ```bash
  # Node.js / TypeScript
  npm install @microsoft/copilot-sdk

  # Python
  pip install microsoft-copilot-sdk
  python -m copilot download-runtime --in-process

  # Go
  go get github.com/microsoft/copilot-sdk/go/v2
  go get -tool github.com/microsoft/copilot-sdk/go/v2/cmd/bundler
  go tool bundler

  # .NET
  dotnet add package Microsoft.Copilot.SDK

  # Rust
  cargo add copilot-sdk
  ```

  ※ 移行期間中は旧パッケージ（`@github/copilot-sdk`、`github-copilot-sdk` 等）も公開されていますが、新規導入では上記v2パッケージが推奨されます。

* **初期設定**:
  * `copilot login` によるOAuth資格情報、環境変数（`COPILOT_GITHUB_TOKEN` / `GH_TOKEN` / `GITHUB_TOKEN`）、またはBYOK設定で認証を行います。
* **クイックスタート（TypeScript例）**:

  ```typescript
  import { CopilotClient } from "@microsoft/copilot-sdk";

  const client = new CopilotClient({
    mode: "coding-agent",
    // 環境変数 process.env.COPILOT_GITHUB_TOKEN 等から自動認証
  });

  const session = await client.createSession();
  const response = await session.sendAndWait("現在のディレクトリの構成を要約して");
  console.log(response.text);
  ```

## **6. 特徴・強み (Pros)**

* **本番品質の自律エージェント基盤を即座に組み込める**: GitHub Copilot CLIの裏側で実戦投入されている計画・ツール実行・コンテキスト圧縮ループをそのまま利用できるため、自前でオーケストレーションを組む手間が省けます。
* **インプロセスRustランタイムによる高効率実行**: v2.0では別プロセスやNode.jsの起動が不要になり、メモリ消費やコールドスタート時間を抑えながら単一プロセス内でマルチセッションを捌けます。
* **エンタープライズガバナンスとBYOKの両立**: GitHubのSAML SSO・監査・データ保護・IP補償の枠組みをそのまま継承できる一方、BYOKにより任意のモデルプロバイダへ切り替える柔軟性も備えています。
* **言語に依存しない統一体験**: TypeScriptからRust・Java・Go・.NET・Pythonまで同一のProtocol-4 JSON-RPC仕様で統一されており、組織内の多様な技術スタックに展開できます。

## **7. 弱み・注意点 (Cons)**

* **インプロセス実行時のクラッシュ隔離の欠如**: デフォルトのインプロセスモードはサンドボックスではないため、万一ネイティブRustランタイム側でパニックが発生するとホストアプリごと終了します。高信頼性が求められる場合は `RuntimeConnection.forSpawnedStdio()` 等でプロセス分離する必要があります。
* **従量クレジット課金によるコスト変動**: GitHub Copilotの料金体系がAI Credits（トークン消費ベース）へ移行したため、自律ループが冗長に回ると想定以上にクレジットを消費するリスクがあります。
* **リブランド・破壊的変更への追従**: v1からv2への移行に伴い、パッケージ名・名前空間の変更やオプション構造の刷新（Protocol-4準拠）が行われており、既存v1利用者はマイグレーション作業が必要です。
* **日本語対応の状況**: 公式ドキュメント、CHANGELOG、SDKのAPIリファレンスは英語中心で提供されています。一方、エージェントが扱うプロンプトや生成結果の日本語対応は利用するLLMモデルに依存し、問題なく利用可能です。

## **8. 料金プラン**

SDK自体はOSS（オープンソース）として無料で公開されていますが、Copilotホストモデルを利用する場合はGitHub Copilotのサブスクリプション（**GitHub AI Credits** 方式: 1 AI credit = $0.01 USD）が必要です。BYOK（Bring Your Own Key）を利用する場合はGitHubの有料サブスクリプションは不要で、契約しているLLMプロバイダ側の利用料のみが発生します。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | $0/月 | 開発・検証向け。月間の限定的なコード補完およびエージェント/SDK利用枠を含む。 |
| **Pro** | $10/月 | 個人開発者向け。無制限の補完に加え、月間の基本/フレックスAIクレジット枠を付与。 |
| **Pro+** | $39/月 | 上位フロンティアモデルへのアクセスと拡張クレジット枠を提供。 |
| **Max** | $100/月 | 大規模・高頻度の自律エージェントワークフロー向けの大容量クレジット枠。 |
| **Business** | $19/ユーザー/月 | 組織向け。SAML SSO、ポリシー制御、IP補償、組織プールクレジットに対応。 |
| **Enterprise** | $39/ユーザー/月 | 大企業向け。高度なカスタマイズとエンタープライズ管理機能を提供。 |

* **課金体系**: SDK経由でAIモデルを呼び出すと、入力・出力・キャッシュトークン量に応じてAI Creditsを消費します（BYOK時は各プロバイダへ直接課金）。
* **無料トライアル**: Freeプランが恒常的に提供されているほか、Proプランの無料トライアルが利用可能です。

## **9. 導入実績・事例**

* **導入企業**: GitHubおよびMicrosoft社内（Copilot CLIや各種開発者・業務向けCopilotハーネス基盤として利用）、ならびに先行採用しているエンタープライズ開発組織。
* **導入事例**: 社内専用のCLIツールや開発ポータルへの自律エージェント組み込み、CI/CDパイプラインでの自動修正・コードレビューボット、既存社内システムへのドメイン特化型アシスタント統合など。
* **対象業界**: ソフトウェア開発、ITサービス、金融・エンタープライズなど、既存のGitHubライセンスやガバナンス基盤を活かして安全にAIエージェントを展開したい業界。

## **10. サポート体制**

* **ドキュメント**: 公式リポジトリ内の [`docs/`](https://github.com/microsoft/copilot-sdk/tree/main/docs) および [`github/awesome-copilot`](https://github.com/github/awesome-copilot) 内の言語別Cookbookが充実しており、Go・Rust・Javaには各言語標準のAPIリファレンスも整備されています。
* **コミュニティ**: GitHub Issues / Discussionsを通じた活発なフィードバックと開発チームとの直接やり取りが可能です。
* **公式サポート**: 詳細はリポジトリの `SUPPORT.md` に定義されており、OSSとしてのコミュニティサポートに加え、GitHub Copilot Business / Enterprise契約者はGitHubの公式サポート窓口を利用できます。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Protocol-4 JSON-RPCをベースとした双方向メッセージングおよびストリーミングAPI。6言語の公式SDKが型安全なラッパーと自動生成DTOを提供。
* **外部サービス連携**: MCP (Model Context Protocol) サーバーおよびLSP (Language Server Protocol) との連携により、GitHub、Slack、データベース、クラウド基盤、社内APIなど幅広い外部サービスと接続可能。またOpenTelemetryコレクター（Datadog, Grafana等）へ直接トレースを送信できます。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **TypeScript / Node.js** | ◎ | 更新が最も活発で、スキーマ保持やCookbook等の資料が充実。 | インプロセス利用時はOS/アーキテクチャ対応に留意 |
| **Python** | ◎ | AI/データパイプラインとの親和性が高く、非同期処理とも好相性。 | `download-runtime` 等でのランタイム取得が必要 |
| **Go** | ◎ | 単一バイナリCLIやマイクロサービスに最適。`go tool bundler` で統合容易。 | FFI不要ビルド時は `-tags copilot_no_inprocess` と別プロセス構成が必要 |
| **.NET** | ◎ | エンタープライズ業務アプリやAzure連携でファーストクラスサポート。 | v2でのキャンセル処理・生成DTO変更に留意 |
| **Rust** | ◎ | ランタイム自体がRust製であり、C ABI負荷なく最もシームレスに統合可能。 | 一部実験的DTOで構造体フィールド追加による破壊的変更あり |
| **Java** | ◯ | Maven/Gradle対応でエンタープライズ基盤に組み込みやすい。 | GraalVM native-imageではJNA制約により外部プロセス接続が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: GitHub OAuth、GitHub Appインストールトークン（サーバー間通信向け）、環境変数トークン、またはBYOK（キーベース認証）に対応。なお、BYOKではMicrosoft Entra IDやマネージドIDは非対応です。組織利用時はSAML SSOや組織のマネージドポリシーに従います。
* **データ管理**: 通信・保存データは暗号化され、GitHub Copilot Business / Enterprise契約下では入力コードやプロンプトがモデルの学習に利用されないことが保証されます。v2.0ではさらに、信頼済みリポジトリ内の設定ファイル読み込み時の安全性チェックやPolicy Helperによる組織ポリシー強制が強化されています。
* **準拠規格**: SOC 2 Type 2、ISO 27001など、GitHub Copilotが準拠するエンタープライズ規格に準拠しています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: SDK自体はバックエンド/ライブラリでありUIを持たないため、開発者が任意のTUI、Webチャット、IDE拡張、CIボットとしてUIを自由に設計できます。ストリーミングや割り込み制御（steering）、確認ダイアログ用のelicitationスキーマなどUI構築を助けるプリミティブが揃っています。
* **学習コスト**: エージェントのオーケストレーションをSDK側が吸収しているため、LangChain等で状態機械をゼロから組むより導入は容易です。ただし、v2.0のクライアントモード選択、権限フック設計、ライフサイクル管理の理解には一定の学習が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **用途に応じたランタイム配置の選択**: 通常のCLIや単一アプリには高速なインプロセス実行を使い、マルチユーザーWebサービスやクラッシュ隔離が必要な環境では `empty` モード＋`forSpawnedStdio()` またはスタンドアロンサーバー構成を採用する。
  * **MCPと条件付きオーバーライドの活用**: ツール連携はMCPで標準化し、モデル固有の組み込みツールを差し替えたい場合は `onlyOverridesBuiltInTool` フラグを活用する。
* **陥りやすい罠 (Antipatterns)**:
  * **無制限の権限許可**: `onPreToolUse` フックや `availableTools` による制限を設けずにシェル実行やファイル削除を許可すると、意図しない破壊的操作につながるリスクがある。
  * **冪等性・重複実行への無配慮**: クラッシュリカバリ等を想定する場合はカスタムツールに `idempotent` ヒントを適切に設定し、副作用の重複を防ぐ。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit (`r/GithubCopilot`, `r/webdev`), Hacker News, GitHub Discussions (2026年時点)
* **総合評価**: エンタープライズおよび既存GitHub/Azureユーザーからは高評価を得る一方、課金体系の変更やリブランドに対しては賛否が分かれている。
* **ポジティブな評価**:
  * 「v2.0のマルチセッション対応とインプロセス化により、セッションごとに重いコンテナを立てる必要がなくなり大幅に高速・省リソース化した」
  * 「GitHub Appの短命トークンを使ったサーバー間認証により、CI/CDバックグラウンドエージェントの構築が容易」
  * 「大企業ライセンスの枠内でCopilotのランタイムを使えるため、外部LLMのAPIを直接叩くよりコスト効率が良い」
* **ネガティブな評価 / 改善要望**:
  * 「2026年半ばのトークン/クレジット従量課金への移行により、自律ループで大量のトークンを消費した際のコスト読めなさに不満がある」
  * 「GitHub Copilot SDKからMicrosoft Copilot SDKへのリブランドにより、他のCopilot製品群との名称の紛らわしさが増した」
  * 「プラグインやフックからユーザーへ対話的な確認プロンプトを返す仕組みのドキュメントがまだ分かりにくい箇所がある」
* **特徴的なユースケース**:
  * 社内の既存CLIや運用スクリプトをMCPツールとして公開し、エンジニアのオンボーディング支援や障害一次切り分けを自動化する社内エージェント基盤としての活用。

## **16. 直近半年のアップデート情報**

* **2026-12-04**: `v2.0.8` をリリース。.NET SDKにおけるセッションイベントルーティング時のメモリ割り当て削減、`hooks.discover` への `managedDesiredEnabled` フィールド追加、`session.mcp.listTools` の標準MCPメタデータ（`title`, `inputSchema`, `outputSchema` 等）対応、PDF/RTF添付ファイルのトークン推定およびMIME処理の改善を実施。
* **2026-11-17**: メジャーアップデート **`v2.0.0`** をリリース。**Microsoft Copilot SDK** へのリブランドおよび `microsoft/copilot-sdk` への移行を開始。デフォルトの実行方式をC ABI経由のインプロセスNative Rustランタイム（Protocol-4 JSON-RPC）へ刷新し、単一プロセス内でのマルチセッションホスティング、仮想化レイヤー、PAC対応システムプロキシルーティングを導入。
* **2026-11-14**: `v1.0.34` をリリース（v1系の最終安定版として機能改善・不具合修正を実施）。
* **2026-10-21**: `v1.0.25` をリリース（セッション管理およびツール実行の安定性向上）。
* **2026-08-06**: `v1.0.9` をリリース（JavaおよびRust SDKを含むv1系の機能拡充と修正）。
* **2026-06-10**: `v1.0.1` をリリース。Java SDKに `@CopilotExperimental` コンパイル時ゲートを追加。
* **2026-06-02**: `v1.0.0` (GA) をリリース。RustおよびJava SDKを正式サポートし、エンタープライズ向けの安定性を向上。

(出典: [GitHub Releases](https://github.com/microsoft/copilot-sdk/releases) / [CHANGELOG.md](https://github.com/microsoft/copilot-sdk/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (Copilot SDK v2.0) | LangChain (v1.4) | Dify (v1.17.1) | CopilotKit (v1.90.0) | Microsoft Agent Framework (v1.0) |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **モデル統合** | マルチモデル・BYOK | ◎<br><small>Copilot枠＋BYOK対応</small> | ◎<br><small>全主要プロバイダ対応</small> | ◎<br><small>多数のモデルに対応</small> | ◯<br><small>バックエンド連携依存</small> | ◎<br><small>Azure/OpenAI等に対応</small> |
| **ランタイム** | 自律エージェント実行 | ◎<br><small>Native Rust内蔵・高速</small> | ◯<br><small>LangGraph等で構築</small> | ◎<br><small>ワークフロー内蔵</small> | △<br><small>UI/状態同期が主軸</small> | ◎<br><small>マルチエージェント協調</small> |
| **開発容易性** | ノーコード/GUI構築 | ×<br><small>コードベースSDK専用</small> | △<br><small>コード中心（Studioあり）</small> | ◎<br><small>GUIワークフロー完備</small> | △<br><small>React等のUI部品中心</small> | △<br><small>宣言的YAML＋コード</small> |
| **拡張性** | MCP・外部ツール連携 | ◎<br><small>MCP標準・フック完備</small> | ◎<br><small>豊富なTool・MCP対応</small> | ◎<br><small>プラグイン・MCP対応</small> | ◯<br><small>AG-UI/フロント連携強み</small> | ◎<br><small>A2A/MCP標準対応</small> |
| **セキュリティ** | エンタープライズ統制 | ◎<br><small>GitHub SSO・Policy制御</small> | △<br><small>実装・LangSmith依存</small> | ◯<br><small>セルフホスト可能</small> | ◯<br><small>アプリ側の認証に統合</small> | ◎<br><small>Azure/Entra・ガバナンス統合</small> |
| **非機能要件** | 対応言語 | ◎<br><small>6言語 (TS/Py/Go/.NET/Rust/Java)</small> | ◯<br><small>Python / TypeScript</small> | △<br><small>Web/API (Python/TS)</small> | △<br><small>TypeScript / React中心</small> | ◯<br><small>.NET / Python</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Copilot SDK** | Copilotの自律エージェントランタイムを6言語に組み込む公式SDK。 | インプロセスRustランタイムの高速性、6言語対応、GitHubのセキュリティ・ガバナンス基盤。 | GUI構築機能はなく、非BYOK時はCopilotクレジット契約が必要。 | 既存アプリやCLIへ安全・高速にエージェント機能を直接組み込みたい場合。 |
| **LangChain** | LLM・エージェント開発におけるデファクトスタンダードのフレームワーク。 | 圧倒的なエコシステム、HITL承認や柔軟なグラフ構成（LangGraph）。 | 抽象化レイヤーが厚く学習・保守コストが高くなりがち。 | 完全オープンな構成で複雑なカスタムグラフや実験的手法を試したい場合。 |
| **Dify** | ノーコード/ローコードでLLMアプリやワークフローを構築できるプラットフォーム。 | 視覚的なワークフロー設計、RAG内蔵、非エンジニアでも運用可能。 | 低レイヤーのC ABI組み込みや言語ネイティブSDKとしての利用には不向き。 | チームで迅速にAIアプリや業務ボットをプロトタイピング・公開したい場合。 |
| **CopilotKit** | Webアプリ向けのAIコパイロットUI・状態同期に特化したフレームワーク。 | Generative UIやフロントエンドとの双方向状態共有が極めて強力。 | バックエンドの自律実行ランタイム自体は外部フレームワークに委ねることが多い。 | React/Next.js等のWebフロントエンドにリッチな対話型UIを実装したい場合。 |
| **Microsoft Agent Framework** | エンタープライズ向けのマルチエージェントオーケストレーション基盤。 | A2Aプロトコルや複数エージェント間の高度な協調・ガバナンス。 | Python/.NET中心であり、軽量な単体アプリ組み込みにはオーバースペックな場合がある。 | 複数の専門エージェントを連携させる大規模エンタープライズ基盤を構築する場合。 |

## **18. 総評**

* **総合的な評価**:
  * GitHub Copilot SDK（Microsoft Copilot SDK）は、2026年11月のv2.0リリースによって「CLIのラッパー」から「C ABIでアプリに埋め込める軽量・マルチテナントな自律エージェントランタイム」へと大きな進化を遂げました。GitHubのセキュリティ基盤・既存ライセンスを活かしながら、6言語のネイティブ環境で安全にエージェントを動かせる点は他社フレームワークにない独自の強みです。
* **推奨されるチームやプロジェクト**:
  * すでにGitHub Copilot Business/Enterpriseを導入しており、ガバナンスを効かせた社内開発ツールやCI/CD自動化エージェントを構築したい開発チーム。
  * Go、Rust、Java、.NETなどPython/TypeScript以外の言語で本格的なAIエージェント機能を実装したいプロダクトチーム。
* **選択時のポイント**:
  * Web画面のUI構築が主目的であれば **CopilotKit** や **Dify**、複雑なマルチエージェント協調基盤であれば **Microsoft Agent Framework** や **LangChain** が適しています。一方、アプリケーション内部へ高速・低オーバーヘッドで実証済みのエージェントループを組み込みたい場合、Copilot SDK v2.0が有力な第一選択肢となります。
