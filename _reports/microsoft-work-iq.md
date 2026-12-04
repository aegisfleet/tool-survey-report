---
title: Microsoft Work IQ 調査レポート
tool_name: Microsoft Work IQ
tool_reading: マイクロソフト ワーク アイキュー
category: コラボレーション/生産性
developer: Microsoft
official_site: https://github.com/microsoft/work-iq
date: '2026-01-25'
last_updated: '2026-12-05'
tags:
  - AI
  - CLI
  - Microsoft 365
  - エージェント
  - 開発者ツール
description: Microsoft 365のデータ（メール、会議、ドキュメント、Teams、Plannerなど）に自然言語および構造化エンティティ操作でアクセスするための公式MCPサーバー、プラグインマーケットプレイス、およびCLIツール。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料
  target_users:
    - 開発者
    - Microsoft 365 ユーザー
  latest_highlight: 2026年11月にプラグイン3.0.0を安定版リリース（workiq-preview廃止）し、Claude/OpenAI向けパッケージにも対応
  update_frequency: 高
evaluation:
  score: 78
  base_score: 70
  plus_points:
    - point: 5
      reason: MCP（Model Context Protocol）のホスト型エンドポイントとローカルCLI双方を公式提供し、主要AIエージェントとの連携が容易
    - point: 3
      reason: プラグインマーケットプレイスやプログレッシブガイダンス（SKILL.md）が整備され、読み書き・ファイル転送を安全に制御可能
    - point: 3
      reason: 2026年6月のCLI GA以降もプラグイン3.0.0やClaude/Codex/OpenAI対応などアップデートが非常に活発
  minus_points:
    - point: -3
      reason: 利用にはMicrosoft 365テナント管理者の承認が必須であり、外部ハーネス経由の利用ではCopilot Creditsによる従量課金が発生する場合がある
  summary: Microsoft 365データをAIエージェントから安全に利活用するためのMicrosoft公式MCP基盤として実用段階に到達
links:
  documentation: https://github.com/microsoft/work-iq/blob/main/README.md
relationships:
  parent: Microsoft 365 Copilot
  related_tools:
    - GitHub Copilot
    - GitHub Copilot CLI
    - Model Context Protocol
    - Microsoft Scout
    - Microsoft Copilot Studio
---

# **Microsoft Work IQ 調査レポート**

## **1. 基本情報**

* **ツール名**: Microsoft Work IQ
* **ツールの読み方**: マイクロソフト ワーク アイキュー
* **開発元**: Microsoft
* **公式サイト**: [https://github.com/microsoft/work-iq](https://github.com/microsoft/work-iq)
* **関連リンク**:
  * ドキュメント: [README](https://github.com/microsoft/work-iq/blob/main/README.md) / [プラグインカタログ](https://github.com/microsoft/work-iq/blob/main/PLUGINS.md)
  * npmパッケージ: [@microsoft/workiq](https://www.npmjs.com/package/@microsoft/workiq)
  * アナウンス: [Ignite 2025 Book of News](https://news.microsoft.com/ignite-2025-book-of-news/)
* **カテゴリ**: コラボレーション/生産性
* **概要**: Microsoft Work IQは、AIエージェントがMicrosoft 365のデータ（メール、会議、ドキュメント、Teamsメッセージ、連絡先、Planner、業務アプリなど）に安全かつ自然言語および構造化API経由でアクセスするための公式MCP（Model Context Protocol）サーバー、プラグインマーケットプレイス、およびCLIツールです。旧リポジトリ `microsoft/work-iq-mcp` から `microsoft/work-iq` へ移行し、GitHub Copilot CLIやClaude、OpenAI/CodexなどのMCP対応クライアント向けにホスト型MCPエンドポイントとローカルCLIの両形態を提供しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIエージェントがユーザーの業務コンテキスト（メール、会議録、ファイル、チャット履歴など）を権限境界内で正確に理解し、根拠に基づく回答生成や承認付きのアクション実行を行うための標準化されたデータアクセス基盤の提供。
* **想定利用者**: AIエージェントを開発・利用するソフトウェア開発者、GitHub Copilot CLI・Claude・Codex等のユーザー、Microsoft 365 Copilotを導入している組織のIT管理者・ビジネスユーザー。
* **利用シーン**:
  * **根拠ベースの業務調査・要約**: 「今週のサラさんとの予算に関するメールやドキュメントを根拠付きで要約して」といった自然言語検索とローカル統合分析。
  * **会議準備・スケジュール管理**: 「明日の会議に関連する資料を探し、アジェンダの下書きを作成して」といったコンテキストに基づく情報取得と下書き作成。
  * **コーディング・エージェント開発支援**: GitHub Copilot CLIやIDEから「プロジェクトAlphaの最新仕様書を確認して」と指示し、実装のコンテキストとして直接参照。
  * **M365エージェント構築支援**: `microsoft-365-agents-toolkit` プラグインと連携し、Microsoft 365 Copilot向け宣言型エージェントのスキャフォールディングや評価を実行。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["自然言語で指示を入力"]
    E["確認プロンプト承認・結果確認"]
  end
  subgraph Host["AIホスト (Copilot CLI / Claude等)"]
    B["スキル読込・操作ルート判定"]
    D["根拠の統合分析・回答生成"]
  end
  subgraph WorkIQ["Microsoft Work IQ (MCP/CLI)"]
    C1["スキーマ探索・権限検証"]
    C2["クエリ実行・エンティティ操作"]
  end
  subgraph M365["Microsoft 365 (Graph / Copilot)"]
    M1["データ取得・更新実行"]
  end
  A --> B
  B --> C1
  C1 --> C2
  C2 --> M1
  M1 -->|"検索根拠・エンティティ返却"| D
  D --> E
```

* **代表的な流れ**: ユーザーがAIホストに指示を出すと、ホストはWork IQのスキル指示（`SKILL.md`）に従って検索（`retrieve`）・Copilot委任（`ask`）・厳密なエンティティ操作（`fetch`等）のいずれかを選択します。Work IQはEntra IDのユーザー権限とテナントポリシーを検証したうえでMicrosoft 365へアクセスし、返却された根拠データをもとにホスト側で最終回答や承認フローを提示します。

## **3. 主要機能**

* **ソースベースの検索とローカル統合（`retrieve`）**: プラグイン3.0.0で導入された中核機能。インデックス済みM365コンテンツ向けの `grounding` 戦略と接続済みエンタープライズデータ向けの `copilot` 戦略を使い分け、根拠データを取得してAIホスト側で統合回答を生成します。
* **明示的なCopilot/エージェント委任（`ask` / `list_agents`）**: ユーザーがMicrosoft 365 Copilotまたは特定の名前付きエージェントの回答を明示的に求めた場合に呼び出されます。CLI版（`workiq ask`）ではストリーミング応答とエージェントの進捗表示がデフォルトで有効です。
* **構造化エンティティ操作（CRUD・アクション）**: `fetch`、`create_entity`、`update_entity`、`delete_entity`、`do_action`、`call_function` などの汎用ツールを通じて、メール、予定表、Teams、SharePoint、Planner、Business Applicationsなどの正確な読み書きを実行します。
* **動的スキーマ探索（`get_schema` / `search_paths`）**: 膨大なAPI定義を事前にコンテキストウィンドウへ読み込むのではなく、実行時に必要なリソースパスとOpenAPIスキーマを動的に取得する設計（Introspection over Enumeration）を採用しています。
* **プラグインマーケットプレイスとマルチホスト対応**: GitHub Copilot CLI（`/plugin marketplace add microsoft/work-iq`）に加え、Claude（`.claude-plugin/plugin.json`）やCodex（`.codex-plugin/plugin.json`）、VS Code等のマニフェストを同梱しています。`workiq`（中核機能）、`microsoft-365-agents-toolkit`（エージェント開発）、`workiq-productivity`（読み取り専用の生産性分析スキル群）の3プラグインを提供しています。
* **WorkIQ Files CLI連携**: Node.js 20+環境向けに提供される別体CLIにより、WorkIQファイルオブジェクトの転送やダウンロードに対応します（明示的なEULA同意が必要）。
* **エンタープライズガバナンス・承認制御**: テナント管理者の事前承認（Admin Consent）に加え、書き込み・削除操作（Mutation）はデフォルトでブロックされ、テナントポリシーおよびMCPホスト側のフォーム確認（Elicitation）による明示的承認を経て実行されます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Microsoft Work IQは、Microsoftが運用する**クラウドホスト型MCPエンドポイント**（`https://workiq.svc.cloud.microsoft/mcp`）と、ローカル環境でstdio通信を行う**スタンドアロンCLI/MCPサーバー**（`@microsoft/workiq`）の2つの提供形態を持つクライアント・サーバー型アーキテクチャです。ホスト型プラグインを利用する場合、ローカルのNode.jsランタイムは不要で、OAuth公開クライアント（Entra ID）を介して直接クラウドエンドポイントへ接続します。
* **主要コンポーネントとデータフロー**:
  1. **スキル・ガイダンス層（`SKILL.md` / `references/`）**: MCPツール接続だけでは読み込まれないドメイン別の安全規約やルーティング規則（メール、予定表、Teams、ファイル、Planner等）を段階的にAIホストへ供給します。
  2. **MCPツールインターフェース層**: 「Fewer Tools, More Paths（ツール数を絞り、相対パスでリソースを扱う）」原則に基づき、汎用エンティティツール群・Copilotツール群・スキーマ探索ツール群の3系統を提供します。
  3. **バックエンド基盤（Microsoft Graph / M365 Copilot Chat API）**: ユーザーのEntra IDトークンとテナント単位のポリシー評価を通過したリクエストのみがMicrosoft 365データおよび接続済み外部データソース（GraphConnectors、Dynamics 365 / Power Platform等）へ到達します。

```mermaid
flowchart TB
  subgraph Client["AIクライアント・ホスト環境"]
    Host["Copilot CLI / Claude / Codex / VS Code"]
    Skill["プログレッシブガイダンス (SKILL.md)"]
    LocalCLI["ローカルCLI / MCP (@microsoft/workiq)"]
    Host --- Skill
    Host -->|stdio通信| LocalCLI
  end
  subgraph Auth["認証・ガバナンス層"]
    Entra["Microsoft Entra ID (OAuth / 管理者同意)"]
    Policy["テナントポリシー (Read / Act 制限制御)"]
    Entra --> Policy
  end
  subgraph Cloud["Microsoft Work IQ & M365基盤"]
    HostedMCP["ホスト型MCPエンドポイント (cloud.microsoft)"]
    Engine["ルーティング・スキーマ解決 (retrieve / ask / entity)"]
    M365API["Microsoft Graph / M365 Copilot Chat API"]
    HostedMCP --> Engine
    Engine --> M365API
  end
  Host -->|"HTTPS / OAuth"| HostedMCP
  LocalCLI -->|"HTTPS / Entra認証"| M365API
  Host --> Entra
  Policy --> Engine
```

* **特筆すべき要素技術**:
  * **Introspection over Enumeration**: 数百に及ぶM365 API定義を静的ツールとして列挙せず、`search_paths` と `get_schema` による実行時探索に委ねることで、LLMのコンテキストウィンドウ消費を最小化しています。
  * **Policy over Scopes**: 広範なOAuth委任パーミッションを基盤としつつ、実際の読み書き可否はM365管理センター側のテナントポリシーおよびホスト側の操作確認（Form Elicitation）で厳密に制御する二層構造を採用しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **ホスト型プラグイン利用時**: GitHub Copilot CLI、Claude、Codex、VS Codeなどの対応MCPホスト。ローカルのNode.jsは不要です。
  * **ローカルCLI / MCP利用時**: Node.js 18以上（WorkIQ Files CLI転送を利用する場合はNode.js 20以上）。
  * **アカウント・権限**: Microsoft 365アカウントおよびテナント管理者による事前承認（Admin Consent）。組織のテナント設定によってはMicrosoft 365 Copilotライセンスが必要です。
* **インストール/導入**:
  * **方法A: GitHub Copilot CLIプラグインとして導入（推奨）**

  ```bash
  # GitHub Copilot CLIを起動し、マーケットプレイスを追加してインストール
  copilot
  /plugin marketplace add microsoft/work-iq
  /plugin install workiq@work-iq

  # 必要に応じて追加プラグインも導入可能
  /plugin install microsoft-365-agents-toolkit@work-iq
  /plugin install workiq-productivity@work-iq
  ```

  > **旧プレビュー版からの移行**: `workiq-preview` パッケージは廃止されました。過去に導入していた場合は `copilot plugin uninstall workiq-preview` で削除した上で安定版をインストールし、セッションを再起動してください。

  * **方法B: スタンドアロンCLI / ローカルMCPサーバーとして導入**

  ```bash
  # グローバルインストールの場合
  npm install -g @microsoft/workiq

  # npxで直接MCPサーバーを起動する場合
  npx -y @microsoft/workiq mcp
  ```

* **初期設定**:
  * テナント管理者が事前に `ADMIN-INSTRUCTIONS.md` に記載の同意URLまたはPowerShellスクリプト（`Enable-WorkIQToolsForTenant.ps1`）でサービスプリンシパルとAPIパーミッションを承認します。
  * ユーザーは初回接続時にEntra IDのブラウザ認証またはデバイスコード認証を行います。CLI単体利用時はEULAへの同意が必要です。
* **クイックスタート**:
  * Copilot CLIまたは対応ホストを再起動後、自然言語で質問します（例: `"What are my upcoming meetings this week?"`）。
  * スタンドアロンCLIで直接質問する場合は以下を実行します。

  ```bash
  # 対話モードで起動
  workiq ask

  # 単発クエリを実行（デフォルトでストリーミング出力）
  workiq ask -q "明日の予定を教えて"
  ```

## **6. 特徴・強み (Pros)**

* **Microsoft公式の統合MCP基盤**: メール、予定表、Teams、SharePoint、OneDrive、Plannerなどを個別サーバーに分断せず単一エンドポイントに統合しており、Microsoft 365エコシステムとの整合性が極めて高い。
* **柔軟な2つの提供形態**: ランタイム不要のホスト型MCPプラグインと、ターミナルやCI/スクリプトからも叩けるローカルCLI（`@microsoft/workiq`）の双方を提供し、開発者のワークフローに合わせやすい。
* **マルチホスト対応と安全設計**: GitHub Copilot CLIだけでなくClaudeやCodex、VS Code向けのプラグイン定義を標準同梱し、読み取り・検索・書き込みを明確に分離したセーフガード（`SKILL.md`）を備えている。
* **クロスプラットフォーム対応**: ローカルCLIおよびMCPサーバーは `win_x64`、`win_arm64`、`linux_x64`、`linux_arm64`、`osx_x64`、`osx_arm64`（WSL含む）をサポートしています。

## **7. 弱み・注意点 (Cons)**

* **テナント管理者承認の高いハードル**: 初回利用時にテナント管理者によるEntra IDのAdmin Consent（または専用PowerShellスクリプトによるサービスプリンシパル作成）が必須であり、個人検証や大規模企業での即時導入にはIT部門との調整が必要です。
* **外部利用時の従量課金とコスト懸念**: Microsoft 365アプリ内での利用と異なり、外部のエージェントハーネス（Claude、カスタムエージェント等）からWork IQを多用するワークフローでは、Copilot Creditsによる従量課金が発生しコスト管理が必要になる点が指摘されています。
* **応答レイテンシと一部機能のプレビュー性**: 多層認証・権限検証・M365グラウンディング処理を伴うため、クエリによっては応答に30〜90秒程度かかるケースが報告されています。また、リポジトリ全体として一部機能はPublic Preview位置付けであり、ソースコード本体は非公開（プロプライエタリ）です。
* **日本語対応**: ツールおよびプラグインのドキュメント・スキル指示は英語が中心ですが、M365データに対する自然言語クエリおよび回答生成自体は日本語で問題なく動作します。

## **8. 料金プラン**

| プラン / 利用形態 | 料金 | 主な特徴 |
|---|---|---|
| **Work IQ プラグイン / CLI** | 無料 | GitHubマーケットプレイスおよびnpmパッケージ（`@microsoft/workiq`）のインストール・利用自体は無料。 |
| **Microsoft 365 Copilot** | 有料（$30/ユーザー/月 等） | 組織のM365環境におけるCopilot基盤・グラウンディング利用の前提となるシートライセンス。 |
| **Copilot Credits（従量課金）** | 従量制（PAYGO / パック） | 外部のカスタムエージェントやサードパーティ製MCPホスト経由でWork IQの高度なAPI・エージェント呼び出しを行う際に消費される場合がある。 |

* **課金体系**: Work IQツール自体のライセンス費用は無料ですが、バックエンドのMicrosoft 365サブスクリプション、Microsoft 365 Copilotライセンス、および利用経路に応じたCopilot Creditsの消費ルールが適用されます。
* **無料トライアル**: ツール単体としては無料のためトライアル区分なし（M365テナント環境が必要）。

## **9. 導入実績・事例**

* **導入企業**: 具体的な企業名の公開事例はまだ限定的ですが、GitHub Copilot CLIやClaude Code、Microsoft 365 Copilotを併用する先進的なソフトウェア開発チームやエンタープライズアーキテクトの間で急速に採用が進んでいます（GitHubスター数 1,070+、2026年12月時点）。
* **導入事例**:
  * **ターミナル起点の開発フロー効率化**: GitHub Copilot CLIやVS Codeから離れることなく、Teamsの議論や仕様書（SharePoint/OneDrive）を根拠データとして取得し、設計・実装に反映する開発ワークフロー。
  * **業務生産性インサイト**: `workiq-productivity` プラグインを用いたメールトリアージ、会議コスト分析、組織図・チャネル監査の自動化。
* **対象業界**: ソフトウェア開発、ITサービス、コンサルティングをはじめ、Microsoft 365を業務基盤として導入している全業界。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ（`microsoft/work-iq`）内の `README.md`、`PLUGINS.md`、`ADMIN-INSTRUCTIONS.md`、および各プラグイン配下の `SKILL.md` / `references/` が詳細に整備されています。Microsoft LearnにもWork IQ MCPの公式ドキュメントが公開されています。
* **コミュニティ**: GitHub Issuesでのバグ報告・機能要望のほか、Reddit（`r/copilotstudio`、`r/microsoft_365_copilot`）や開発者ブログで活発に情報交換が行われており、Microsoftのエンジニアが直接回答するケースも見られます。
* **公式サポート**: ツールおよびプラグインリポジトリに関してはGitHub Issuesが主な窓口です。Microsoft 365テナントおよびCopilotライセンス側の障害・権限設定についてはMicrosoft 365の法人サポート窓口の対象となります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**: Model Context Protocol（MCP）に準拠したリモートHTTPS（`https://workiq.svc.cloud.microsoft/mcp`）およびローカルstdioインターフェースを提供。内部的にはMicrosoft GraphおよびMicrosoft 365 Copilot Chat APIと連携します。
* **外部サービス連携**:
  * **GitHub Copilot CLI / VS Code**: 公式マーケットプレイスおよびワンクリックインストールバッジによりシームレスに統合。
  * **Claude / OpenAI (Codex)**: 2026年11月よりプラグイン定義（`.claude-plugin/plugin.json`、`.codex-plugin/plugin.json`）が同梱され、接続手順が整備されました。
  * **Microsoft 365 / Dynamics 365 / Power Platform**: メール、予定表、Teams、SharePoint、OneDrive、Plannerに加え、ビジネスアプリケーションやGraphConnectors経由の接続データにも対応。
  * **Microsoft IQスイート**: Foundry IQ、Fabric IQ、Web IQと並ぶエンタープライズコンテキスト基盤の一角として連携します。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **GitHub Copilot CLI / VS Code** | ◎ | 公式プラグインマーケットプレイスとワンクリック設定が用意されており導入が最も容易。 | 企業テナントでは事前承認が必要。 |
| **Claude / Codex (MCPホスト)** | ◎ | プラグイン定義ファイルが公式同梱されており、リモートMCP接続とスキル連携が可能。 | 接続設定だけではスキル指示が読まれない場合があるためプラグインローダー利用が推奨。 |
| **Node.js (CLI / stdio)** | ◎ | `@microsoft/workiq` がNode.js環境で動作し、`npx` で即座に起動可能。 | Files CLI転送はNode.js 20+が必須。 |
| **WSL (Windows Subsystem for Linux)** | ◯ | Windows開発環境でも標準サポートされており、CLIからの利用がスムーズ。 | ブラウザ認証時にホスト側ブラウザ連携の設定確認が必要な場合がある。 |

## **12. セキュリティとコンプライアンス**

* **認証**: Microsoft Entra ID（OAuth公開クライアント）によるユーザー単位の委任認証を採用しています。利用にはテナント管理者による事前同意（Admin Consent）および `Sites.Read.All`、`Mail.Read`、`Chat.Read`、`OnlineMeetingTranscript.Read.All` などのAPIパーミッション承認が必須です。
* **データ管理**: すべてのデータアクセスはサインイン中ユーザーのMicrosoft 365権限境界内で実行されます。読み取り（`WorkIQ.Read`）と変更操作（`WorkIQ.Act`）が明確に分離されており、変更操作（作成・更新・削除・送信）はデフォルトで無効化され、テナントポリシーとMCPホスト側のフォーム確認（Form Elicitation）による二重の制御を受けます。また、デバッグリンク生成時の厳格なHTTPS検証やテナント動的チェックも強化されています。
* **準拠規格**: Microsoft 365およびMicrosoft Entra IDのエンタープライズコンプライアンス基準（GDPR、ISO27001、SOC2等）の枠組み内で動作します（Work IQ CLI単体での個別認証取得表記はリポジトリ上に記載なし）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 独自のGUIは持たず、GitHub Copilot CLIやClaude、VS Codeなどの既存AIエージェントUI、またはターミナル（`workiq ask`）から自然言語で操作します。v1.0.1以降はストリーミング表示とエージェントの検索進捗通知に対応し、待ち時間の体感UXが改善されています。
* **学習コスト**: ユーザー視点では自然言語で指示を出すだけで済むため学習コストは極めて低い一方、管理者視点ではEntra IDのサービスプリンシパル構築やテナントポリシー（読み書き権限の上限設定）の理解が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **ホスト型プラグインの優先利用**: ローカル環境で `@microsoft/workiq` を手動管理するよりも、スキル指示（`SKILL.md`）が自動適用されるホスト型プラグイン（`workiq@work-iq`）を利用し、安全性と検索精度（`retrieve` ファースト）を確保する。
  * **操作ルートの使い分け**: 根拠調査には `retrieve`、正確なレコード取得やリスト抽出にはエンティティツール（`fetch` 等）、Copilot独自の回答が欲しい場合のみ `ask` を使い分ける。
  * **テナント管理者向けスクリプトの活用**: クイックスタートURLで `AADSTS650052` エラーが出る場合は、公式の `Verify-WorkIQTenant.ps1` および `Enable-WorkIQToolsForTenant.ps1` を用いて確実にプロビジョニングする。
* **陥りやすい罠 (Antipatterns)**:
  * **MCPツールのみの接続**: MCPエンドポイントだけを手動登録すると `SKILL.md` の安全規約が読み込まれず、意図しないツール選択や誤操作につながるリスクがある。
  * **旧プレビュー版（`workiq-preview`）の残存**: `workiq-preview` をアンインストールせずに安定版 `3.0.0` を入れると、旧スキルが優先されて競合するため必ず削除する。
  * **管理者承認前の検証開始**: 個人アカウントや未承認テナントで認証エラーを繰り返す前に、IT管理者へ `ADMIN-INSTRUCTIONS.md` を共有して同意を得る。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHubリポジトリ（Stars/Issues）、Reddit（`r/copilotstudio`, `r/microsoft_365_copilot`）、技術ブログ（Medium, Substack, Note等）
* **総合評価**: GitHub Star 1,074+（2026年12月時点）。レビューサイト（G2等）での単体スコアは未掲載（Microsoft 365 Copilotの一部として扱われるため）。
* **ポジティブな評価**:
  * 「単なるSemantic IndexやGraph APIの言い換えではなく、データ・メモリ・推論ツールを統合し、ターミナルからMCP経由でM365コンテキストをテストできるのは開発者体験として非常に大きい」（Reddit / 技術ブログより要約）
  * 「`WorkIQ.Read` と `WorkIQ.Act` の分離やテナント単位の上限設定により、自律型エージェントがSharePointやOutlookを勝手に書き換えるリスクを抑えられる点がセキュリティチームから好評」（Redditより要約）
  * 「`retrieve` ファーストの設計により、根拠に基づいた正確な回答をローカルのエージェント側で組み立てやすくなった」（開発者レビューより要約）
* **ネガティブな評価 / 改善要望**:
  * 「多層認証と権限付きグラウンディングのため、クエリによっては応答に30〜90秒かかることがあり、軽量な検索にはM365 Copilot Chatの方が速い」（Reddit `r/copilotstudio` より要約）
  * 「外部のカスタムエージェントやハーネスからWork IQを呼び出すとCopilot Creditsが従量課金されるため、自律ループによるコスト増の監視が課題」（MSP・アーキテクトの議論より要約）
  * 「クロスセッションのパーソナライズ用メモリ層がブラックボックス化しており、管理者やユーザーが特定メモリを確認・削除しにくい」（セキュリティレビューより要約）
* **特徴的なユースケース**:
  * GitHub Copilot CLIやClaude Codeのコーディングセッション中に、仕様書や顧客メールの最新変更点をその場で照会し、コード修正とドキュメント整合性を同時に担保する開発ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-11-17**: Claudeマーケットプレイス向けのリスティング文言、アイコン、および認証ガイダンスを更新。
* **2026-11-13**: ClaudeおよびOpenAI向けのWork IQプラグイン提出パッケージ（`.claude-plugin` / OpenAIプラグインパッケージング）を追加。
* **2026-11-06**: Work IQプラグイン安定版 **3.0.0** をリリースし、パブリックプレビュー版の `workiq-preview` を廃止。`retrieve` ファーストの根拠収集とローカル統合回答、明示的な `ask` 委任、プログレッシブガイダンスを正式導入。
* **2026-10-30**: WorkIQ Files CLIスキルおよびファイル転送ルーティングのガイダンスを更新（Node.js 20+対応）。
* **2026-09-24**: npmパッケージ `@microsoft/workiq` **v1.0.1** をリリース。`workiq ask` でストリーミング出力をデフォルト化（`--no-streaming` 追加）、エージェントの検索進捗表示（`AskChunk.Progress`）に対応、およびセキュリティ検証（テナント動的チェック、Form Elicitationによる確認フロー）を強化。
* **2026-06-16**: npmパッケージ `@microsoft/workiq` **v1.0.0**（CLIおよびMCPサーバーの初期GA版）をリリースし、基本エンティティツール（`fetch`、`create`、`update`、`delete`、`do-action`）を確立。
* **2026-05-25**: `workiq-preview` プラグインがリリース。自然言語検索に加え、メール送信・イベント作成・ファイルアップロード等の書き込み機能（エンティティツール）をプレビュー提供。
* **2025-11-18**: Microsoft Ignite 2025にてWork IQおよびMCPサーバーのPublic Previewを発表。

(出典: [Microsoft Work IQ Commits](https://github.com/microsoft/work-iq/commits/main) / [npm @microsoft/workiq](https://www.npmjs.com/package/@microsoft/workiq))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | Microsoft Copilot Studio | Glean | Microsoft Graph API |
|:---:|:---|:---:|:---:|:---:|:---:|
| **データアクセス** | 自然言語クエリ・根拠検索 | ◎<br><small>retrieve/askでM365を自然言語検索</small> | ◎<br><small>Work IQ連携・ナレッジ検索対応</small> | ◎<br><small>横断検索に特化</small> | ×<br><small>コード記述とAPI呼び出しが必要</small> |
| **データ書き込み** | M365データ更新 | ◯<br><small>エンティティツールと承認制御で対応</small> | ◎<br><small>Power Platformコネクタで豊富に対応</small> | ×<br><small>基本は検索・参照のみ</small> | ◎<br><small>REST APIで全て対応可能</small> |
| **統合・標準化** | MCP対応 | ◎<br><small>公式ホスト型・ローカルMCP提供</small> | ◎<br><small>MCP/A2Aプロトコルに対応</small> | △<br><small>独自コネクタ等が中心</small> | ×<br><small>非対応（REST API）</small> |
| **対象範囲** | マルチSaaS対応 | △<br><small>M365中心（GraphConnectors等で拡張）</small> | ◯<br><small>豊富なコネクタで外部連携可能</small> | ◎<br><small>Slack, Jira等100+ SaaS対応</small> | ×<br><small>Microsoft 365専用</small> |
| **導入** | 開発者向け手軽さ | ◎<br><small>プラグイン追加またはnpmで即利用</small> | △<br><small>管理画面・ライセンス構築が必要</small> | △<br><small>エンタープライズ契約が必要</small> | △<br><small>アプリ登録・実装が必要</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Microsoft Work IQ** | M365向けの公式MCPサーバー・プラグイン＆CLI。 | Microsoft公式、MCP準拠、Copilot CLI/Claude/Codex連携。単体導入が無料。 | M365中心の設計。管理者承認必須、外部利用時は従量課金の可能性。 | 開発者やAIエージェント（Copilot CLI, Claude等）からM365データを安全に参照・操作したい場合。 |
| **Microsoft Copilot Studio** | ローコード・自然言語で業務エージェントを構築する基盤。 | GUIでワークフロー・エージェントを統合構築でき、ガバナンスやCost Managementも充実。 | 月額$200〜等の有償基盤であり、高度な制御にはPower Platform知識が必要。 | ノーコード/ローコードで全社向けの自律型業務エージェントを構築・運用したい場合。 |
| **Glean** | 企業向け横断検索・AIナレッジプラットフォーム。 | M365以外にもSlack、Jira、GitHub、Salesforceなど多数のSaaSを横断検索可能。 | 高額なエンタープライズ契約が必要で、開発者個人のツールとしてはオーバースペック。 | M365以外の多様なSaaSを含む全社横断のナレッジ検索基盤を構築する場合。 |
| **Microsoft Graph API** | M365データにアクセスするための標準REST API。 | 柔軟性が極めて高く、あらゆるカスタムアプリケーションに緻密に組み込み可能。 | 実装・認証管理の工数が大きく、自然言語処理やLLM向けスキーマ圧縮は自前実装が必要。 | AIエージェントではなく、確定的なロジックのカスタム業務アプリを開発する場合。 |

## **18. 総評**

* **総合的な評価**:
  * Microsoft Work IQは、Microsoft 365の膨大な業務コンテキストをMCPというオープンな標準プロトコルを通じてAIエージェントエコシステムへ開放する中核基盤です。2026年後半のCLI GA（v1.0.0/1.0.1）およびプラグイン3.0.0のリリースにより、単なる「Copilotへの質問ラッパー」から、根拠に基づく検索（`retrieve`）・構造化エンティティ操作・多層セーフガードを備えた実用的なエージェント基盤へと進化しました。
* **推奨されるチームやプロジェクト**:
  * GitHub Copilot CLI、Claude、Codex、VS CodeなどのAIコーディング・エージェント環境を日常的に活用している開発チーム、およびMicrosoft 365上の業務データと連携するカスタムAIエージェントを構築しているエンジニアに最適です。
* **選択時のポイント**:
  * 導入にはMicrosoft 365テナント管理者の同意（Admin Consent）とポリシー設計が不可欠であるため、事前にIT部門と読み取り・書き込み権限（`WorkIQ.Read` / `WorkIQ.Act`）および外部ハーネス利用時のCopilot Credits課金方針を確認しておくことが成功の鍵となります。
