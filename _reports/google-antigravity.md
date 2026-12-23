---
title: Google Antigravity 調査レポート
tool_name: Google Antigravity
tool_reading: グーグル アンチグラビティ
category: AIエディタ/IDE
developer: Google
official_site: https://antigravity.google/
date: '2026-02-28'
last_updated: '2026-12-14'
tags:
  - AI
  - 生成AI
  - エージェント
  - IDE
  - コーディング支援
  - テスト自動化
  - 開発者ツール
description: AIを単なるツールではなく自律的なアクターとして活用する、エージェントファーストな次世代開発プラットフォーム。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料
  target_users:
    - 開発者
    - ナレッジワーカー
  latest_highlight: 2026年12月にv2.40.0をリリース（会話のローカルフォークとGit worktree分岐、個人向けGemini APIキー連携、再設計されたサイドバーと設定検索、7つのパートナープラグイン追加など）
  update_frequency: 高
evaluation:
  score: 87
  base_score: 70
  plus_points:
    - point: 8
      reason: 複数のエージェントを非同期に並行動作させ、計画・実行・検証できる強力なAgent ManagerとOrchestrator機能
    - point: 5
      reason: VS CodeベースのEditor Viewに加え、SSHリモート接続やKnowledge Workレイアウトなど用途に応じた柔軟な作業環境を提供
    - point: 4
      reason: Artifacts（実装計画・HTML・ブラウザ録画等）を用いた直感的なレビューとワンクリックのロールバック機能
    - point: 3
      reason: OSレベルのターミナルサンドボックスやMCP Appsにより、安全な自律実行とインラインUI連携を実現
    - point: 2
      reason: Gemini 4ファミリー（Carbon / Neon / Hydrogen）の統合と非常に活発なアップデート
  minus_points:
    - point: -3
      reason: マルチエージェントの並行実行時に無料・Google AI Proプランの利用上限（クォータ）を急速に消費しやすい
    - point: -2
      reason: 自律的なターミナル・ブラウザ操作に伴うセキュリティポリシー管理（Allow/Deny設定等）や大規模構成時のファイル分割指示が必要
  summary: 強力な自律型マルチエージェントオーケストレーションとVS CodeベースのUI・非エンジニア向けレイアウトを融合させた、革新的な次世代AIプラットフォーム。
links:
  documentation: https://antigravity.google/docs
videos:
  youtube: https://youtu.be/o1duPM24zqY
  youtube_shorts: https://youtu.be/VA3X_dKKET4
relationships:
  related_tools:
    - Visual Studio Code
    - Cursor
    - Devin Desktop
    - Open VSX
  parent: Gemini
  children:
    - Antigravity CLI
---

# **Google Antigravity 調査レポート**

## **1. 基本情報**

* **ツール名**: Google Antigravity
* **ツールの読み方**: グーグル アンチグラビティ
* **開発元**: Google
* **公式サイト**: [https://antigravity.google/](https://antigravity.google/)
* **関連リンク**:
  * ドキュメント: [https://antigravity.google/docs](https://antigravity.google/docs)
  * ユースケース: [https://antigravity.google/use-cases](https://antigravity.google/use-cases)
  * ダウンロード: [https://antigravity.google/download](https://antigravity.google/download)
  * 更新履歴 (Changelog): [https://antigravity.google/changelog](https://antigravity.google/changelog)
  * 公式ブログ記事: [Build with Google Antigravity, our new agentic development platform](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)
* **カテゴリ**: AIエディタ/IDE
* **概要**: Google Antigravityは、AIを単なるコード補完ツールではなく「自律的なアクター」として前提としたエージェントファーストな開発・作業プラットフォームです。VS CodeフォークのEditor Viewや複数エージェントを統括するAgent Manager (Mission Control)に加え、非エンジニア向けのKnowledge WorkレイアウトやSSHリモート接続、Gemini 4モデル群の統合により、エディタ・ターミナル・ブラウザ・外部ツールを横断した複雑なタスクを並行処理できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 単一チャットUIでの同期的かつ限定的なAI対話の限界を超え、複数タスクの非同期・並行処理、リモート環境での継続実行、ブラウザ検証まで含めたエンドツーエンドのプロセスを自律化することで、コンテキストスイッチを大幅に削減する。
* **想定利用者**: ソフトウェアエンジニア、フルスタック開発者、AI活用を重視するナレッジワーカー（企画・データ分析・研究・デザイン等）。
* **利用シーン**:
  * バックグラウンドでの長時間かかるメンテナンスタスクや複数バグ修正の並行委任
  * 新機能のコード生成から、サンドボックス環境でのビルド・起動、ブラウザでのE2E検証までの自動化
  * 録画動画やインタラクティブHTMLなどのArtifactsを介した直感的なレビューとロールバック
  * SSH接続先のリモートLinuxマシン上での大規模開発やエージェントの継続稼働
  * Knowledge Workレイアウトを用いた調査・ドキュメント作成・データ統合（Google Workspace / MCP連携）

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者・利用者"]
    A["タスクや目的を入力"]
    F["Artifactsを確認・承認"]
  end
  subgraph Antigravity["Antigravity (Agent Manager)"]
    B["Orchestratorが計画を策定"]
    E["結果とArtifactsを生成"]
  end
  subgraph Execution["実行環境 (サンドボックス・ブラウザ)"]
    C["コード編集とコマンド実行"]
    D["ブラウザでUI検証を実行"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: 利用者がAgent Managerからタスクを依頼すると、Orchestratorが実行計画を立ててサブエージェントやローカル／SSH上のサンドボックス環境へ処理を委譲し、コード編集やブラウザ検証の結果をArtifacts（実装計画・差分・録画動画等）としてまとめて利用者へ返却します。

## **3. 主要機能**

* **Agent Manager (Mission Control) と Orchestrator**: 複数エージェントを同時にスポーンし、非同期のワークストリームを監視・操作するダッシュボード。Gemini 4 Neon等の高推論モデルをOrchestrator、Gemini 4 Hydrogen等をExecutorとして組み合わせる多層実行や、`/swarm` による協調動作に対応します。
* **Editor View と Knowledge Work レイアウト**: VS Codeベースの従来のエディタ画面（インライン補完や `Cmd + I` コマンド）に加え、v2.30.0で導入された「Knowledge Work」レイアウトへ設定から即座に切り替え可能。ターミナルやGit差分表示を隠し、ドキュメント作成や調査業務に最適化された画面を提供します。
* **Artifacts (成果物) と会話フォーク・ロールバック**: エージェントが作成する実装計画、タスクリスト、コード差分、フルページHTML（`Cmd+F` 検索対応）、ブラウザ録画・スクリーンショットなどの成果物。Google Docs風のコメントや会話履歴の任意地点へのワンクリック「Go Back」ロールバックに加え、v2.39.0からは完了ターンを現在のフォルダまたは新規Git worktreeへ分岐できるローカル会話フォーク機能を備えます。
* **Antigravity Browser と MCP Apps**: 専用のブラウザサブエージェントがWebアプリのクリック・入力・検証を自律実行し、タブのミュート切替やサイト別Cookie制御、画像保存にも対応します。また `io.modelcontextprotocol/ui` 準拠のMCP Appsに対応し、MCPサーバーから返されるダッシュボード等の対話型UIをアプリ内に直接レンダリングできます。
* **SSHリモート開発と Voice Mode**: ローカルの `~/.ssh/config` を用いて64-bit Linuxマシンへ直接接続し、リモートホスト上でGit worktreeやエージェントを稼働（切断後も継続実行、v2.40.0からはSSHリモートサーバーの自動アップグレードにも対応）。さらにVoice Modeによる音声指示と、通話終了後のテキストスレッドへのコンテキスト自動引き継ぎにも対応します。
* **Skills / Rules / Workflows と Marketplace**: プロジェクト固有の規約や手順を必要な時だけ読み込むプログレッシブ・ディスクロージャー型のSkills（`~/.agents/skills`）やRules/Workflows、Agent Plugins 1.1.0をサポート。Canva・Figma・Notion・Linear・Stripe・Supabase・Vercel等のパートナープラグインを提供するMarketplaceや、Claude Code・Cursor・Codexからの移行ツールも備えます。
* **セキュリティ・ポリシー制御**: OSレベルのターミナルサンドボックス、Allow List / Deny List、統合された権限プリセット（*Request Review* / *Auto* / *Turbo*）、画面共有時のアカウント情報非表示トグル、エンタープライズ向けMCPストア許可リストを提供します。
* **Antigravity CLI / Conversation Management API**: ターミナル向けの軽量TUI版「Antigravity CLI」と設定を同期するほか、外部スクリプトやエージェントから会話をプログラマティックに生成・管理できるAPIを提供します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのクライアント・クラウドLLMハイブリッド構成を採用しています。デスクトップアプリ（およびSSH接続時のリモートサーバー）上でエージェントハーネス（Agent Harness）とサンドボックス環境が動作し、推論リクエストのみをクラウド上のGemini 4やClaude等のモデルAPIへ送信します。
* **主要コンポーネントとデータフロー**:
  * **Orchestrator / Executor 多層システム**: 計画・設計を担う上位モデル（Gemini 4 Carbon / Neon等）と、コード検索・実装・検証を担う高速モデル（Gemini 4 Hydrogen等）が役割分担してタスクを遂行します。
  * **コンテキスト・履歴管理**: 会話履歴はローカルに無制限で保持され、`/fork` やローカル会話フォークによるGit worktreeへの高速な分岐、`/btw` による脇道スレッドの探索・メイン統合、同一スレッド内での継続的なスケジュール自動化（Automations）をサポートします。
  * **MCP・外部連携レイヤー**: Model Context Protocol (MCP) やAgent Plugins 1.1.0を介して外部ドキュメントやGoogle Workspace、パートナープラグイン、クラウドツールと標準化された形式でデータをやり取りし、OpenTelemetryによる可観測性データのエクスポートにも対応します。
* **特筆すべき要素技術**:
  * **OSレベル・ターミナルサンドボックス**: Linux namespaces、macOSの `sandbox-exec`、Windowsのプロセス隔離機能を用い、シェル実行を隔離。デフォルトでアウトバウンド通信を遮断し、`~/.ssh` や `.env` などの機密ファイルを保護します。
  * **SSHリモートサーバー自動展開・更新**: OpenSSH経由で64-bit Linuxホストへリモートサーバーを自動インストール・自動アップグレードし、クライアント切断後もバックグラウンドエージェントの実行を継続します。
  * **MCP Apps (`io.modelcontextprotocol/ui`)**: 外部MCPサーバーが返すカスタムUIをサンドボックス化されたインラインパネルとして安全に描画します。

```mermaid
flowchart TD
  subgraph Client["ローカル環境 (Antigravity App / CLI)"]
    UI["Agent Manager / Editor / Knowledge Work UI"]
    Harness["エージェントハーネス (計画・履歴管理)"]
    Sandbox["OSレベル サンドボックス (ターミナル・ファイル保護)"]
    Browser["Antigravity Browser (UI自動検証)"]
  end

  subgraph Remote["リモート環境 (SSH接続時)"]
    SSHServer["Antigravity リモートサーバー (64-bit Linux)"]
  end

  subgraph Cloud["クラウドモデル・外部サービス"]
    LLM["Gemini 4 (Carbon / Neon / Hydrogen) / Claude"]
    MCP["MCPサーバー / MCP Apps (GitHub, Workspace等)"]
  end

  UI --> Harness
  Harness -->|"推論リクエスト"| LLM
  LLM -->|"ツール呼び出し・計画"| Harness
  Harness --> Sandbox
  Harness --> Browser
  Harness -->|"OpenSSH"| SSHServer
  Harness -->|"MCP / OAuth"| MCP
  Browser -->|"録画・スクリーンショット"| UI
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * ローカルマシン（macOS、Windows、Linux）およびChromeブラウザ
  * Googleアカウント（個人Gmail、Google AI Pro/Ultra、またはGoogle Workspace / Cloudアカウント）
* **インストール/導入**:
  公式サイトのダウンロードページ（[https://antigravity.google/download](https://antigravity.google/download)）からOS向けのインストーラーを取得してインストールします。ターミナル中心で利用する場合はAntigravity CLIも併用可能です。
* **初期設定**:
  1. 初回サインイン時に、5つの職種ロール（Software Engineering、Knowledge Work、Data & Analytics、Science、Design）から作業スタイルを選択し、UIレイアウトを最適化します。
  2. 既存のVS Code、Cursor、Claude Code、Codexからの設定・MCP・スキルインポートを選択します。
  3. エージェントの自律性・権限プリセット（*Request Review* / *Auto* / *Turbo*）を設定します。必要に応じて `Models > API Keys` から個人のGemini APIキー（`<YOUR_API_KEY>`）やApplication Default Credentials (ADC) を構成します。
* **クイックスタート**:
  * Agent Managerの「Playground」またはローカル／SSHワークスペースを開き、利用モデル（Gemini 4 Hydrogen / Neon等）を選択してタスクを入力します。
  * 複雑なタスクはPlanningモードで計画Artifactを確認してから実行し、完了後に生成されたテスト結果やブラウザ検証動画を確認します。

## **6. 特徴・強み (Pros)**

* **強力なマルチエージェント管理とモデル連携**: Agent ManagerとOrchestratorにより複数タスクを並行処理でき、Gemini 4ファミリー（Carbon / Neon / Hydrogen）や外部モデルをターン途中でも切り替えて使い分けられます。
* **視覚的検証と安全なロールバック**: ブラウザ操作の録画やインタラクティブHTMLをArtifactsとして提示するため検証の信頼性が高く、万が一のエラー時も会話の過去地点へワンクリックでロールバックできます。
* **職種や環境を選ばない柔軟性**: VS Codeベースの開発者向け画面、非エンジニア向けのKnowledge Workレイアウト、64-bit LinuxへのネイティブSSH接続まで単一プラットフォームでシームレスにカバーします。
* **プログレッシブ・ディスクロージャー (Skills) と MCP Apps**: 必要な知識のみをロードするSkills機構と、対話型UIをインライン表示できるMCP Appsにより、トークン消費を抑えつつ高度な拡張性を実現します。

## **7. 弱み・注意点 (Cons)**

* **クォータ（利用上限）の消費速度**: 複数の自律エージェントを並行稼働させる特性上、無料プランやGoogle AI Proプランでは利用枠を急速に消費し、待機や上位プラン（Ultra）への移行が必要になるケースが報告されています。
* **大規模構成時のファイル管理**: 自律エージェントに大きな単位で実装を委任しすぎると、関心の分離が不十分な巨大ファイルが生成される傾向があるため、適切な粒度での指示分割やレビューが求められます。
* **セキュリティポリシーの運用負荷**: OSレベルのサンドボックスを備えるものの、Auto Modeの拡大や外部サイト閲覧時のPrompt Injection対策として、Allow List / Deny Listの継続的なメンテナンスが必要です。
* **日本語対応と動作負荷**: UIや公式ドキュメントは英語が中心であり、高頻度なアップデートの中で一部環境におけるCPU/GPU負荷やセッションエラーに関する指摘も見られます。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Individuals (無料プラン)** | 無料 ($0/月) | デスクトップ／Web／CLI利用可能。Tab補完無制限、週次リフレッシュの基本エージェントクォータ（Gemini Flash系モデル中心）。 |
| **Google AI Pro** | $19.99/月 | クォータが5時間ごとにリフレッシュ（週次ローリング上限あり）。Gemini 4シリーズ等の高度モデルやRemote Agentsを利用可能。 |
| **Google AI Ultra** | $99.99/月 〜 $199.99/月 | Pro比で約5倍〜20倍の大容量クォータを提供。ヘビーなバックグラウンド処理や並行マルチエージェント実行向け。 |
| **Enterprise / Google Cloud** | 要問い合わせ（従量・シート課金） | Gemini EnterpriseシートまたはGoogle Cloud経由の課金。Vertex AI統合、組織向けの管理者制御・支出ガードレールを提供。 |

* **課金体系**: 個人向けはGoogleのAIサブスクリプション（Google AI Pro / Ultra）に紐づくクォータ制、法人向けはGemini EnterpriseのシートライセンスまたはGoogle Cloudの従量課金。なおv2.39.0からは個人Googleアカウントでも `Models > API Keys` に個人のGemini APIキーを設定することで、ローカルセッションやコミット生成をGemini Developer API経由で実行できるようになりました（個人プラン向けのコンテキスト・クォータ残量インジケーターも利用可能）。
* **無料トライアル**: 上記Individualsプランが無料枠として常時利用可能。

## **9. 導入実績・事例**

* **導入企業**: 個別の民間企業による導入社名は公式に広く公開されていませんが、Google Cloud / Gemini Enterpriseの顧客基盤や個人開発者・スタートアップを中心に利用が広がっています。
* **導入事例**: Google Codelabsや公式ユースケース集において、Webアプリ・カンファレンスサイトの構築、GCP/Firebaseへのデプロイ、Androidアプリ開発、Life Sciencesデータベース横断調査などの活用例が公開されています。
* **対象業界**: ソフトウェア開発全般に加え、Knowledge Workレイアウトの追加によりリサーチ、データ分析、プロダクト企画、サイエンス分野へ拡大しています。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://antigravity.google/docs](https://antigravity.google/docs)）、ユースケース集、Google Codelabsのチュートリアルが整備されています。
* **コミュニティ**: YouTube公式チャンネル（`@googleantigravity`）、Redditや技術ブログでの活発な情報交換が行われています。
* **公式サポート**: アプリ内の「Report Issue」機能からのフィードバック送信に対応。Google AI Pro / UltraやEnterprise契約者向けにはGoogle公式のサポートチャネルが提供されます。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / SDK**: Conversation Management API（会話のプログラム制御）、Gemini API、Antigravity SDK、OpenTelemetryエクスポートを提供。
* **外部サービス連携**: Model Context Protocol (MCP) および MCP Apps（`io.modelcontextprotocol/ui`）、Agent Plugins 1.1.0 / Marketplace（Canva、Figma、Notion、Linear、Stripe、Supabase、Vercel等のパートナープラグイン）、GitHub（PRライブステータス表示・ホバーカード）、OpenSSH（64-bit Linuxリモートホスト）、Chromeブラウザ拡張、Google Cloud / Vertex AI、Firebase CLI、Google Workspace（Drive / Docs / Sheets / Calendar）、Android開発スキル、Life Sciencesバンドル（30以上の主要データベース連携）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (Flask/FastAPI/データ分析)** | ◎ | チュートリアルやデータ分析・科学計算向けスキルが充実し、サンドボックス実行との相性が良い。 | 大規模な仮想環境構築時はクォータ消費に注意が必要。 |
| **Webフロントエンド (HTML/JS/React等)** | ◎ | Antigravity Browserによる自動UI検証と、MCP Appsによるインライン描画が強力に機能する。 | 複雑なSPAではブラウザエージェントの待機時間調整が必要な場合がある。 |
| **Google Cloud / Firebase / Android** | ◎ | Google公式ツールとしてFirebase CLIやAndroidスキル、Vertex AI連携がネイティブに整備されている。 | 課金が発生するGCPリソース操作には手動承認ポリシーの維持を推奨。 |
| **リモートLinux開発 (C++/Rust/Go等)** | ◯ | v2.33.0以降のネイティブSSH接続により、リモート64-bit Linuxマシン上でビルド・検証を完結できる。 | Windowsリモートホストへの直接SSHホスト接続は対象外（64-bit Linux向け）。 |

## **12. セキュリティとコンプライアンス**

* **認証**: Googleアカウント（個人Gmail、Google Workspace）による認証に加え、`Models > API Keys` での個人Gemini APIキー登録やApplication Default Credentials (ADC) に対応。
* **データ管理**: OSレベルのターミナルサンドボックス（Linux namespaces、macOS `sandbox-exec`、Windowsプロセス隔離）によりコマンド実行を制限。デフォルトでアウトバウンドネットワーク通信を遮断し、`~/.ssh` や `.env` などの機密ファイルへのアクセスを保護します。権限プリセット（*Request Review* / *Auto* / *Turbo*）による承認制御のほか、画面共有時の名前・メールアドレス非表示トグル、内蔵ブラウザのサイト別Cookie制御、エンタープライズ向けMCPストア許可リストも備えます。
* **準拠規格**: 個人向けプランの単体準拠規格は公式サイト上で詳細が公開されていないため問い合わせが必要ですが、法人・エンタープライズ環境ではGoogle CloudおよびVertex AIのセキュリティ・コンプライアンス基盤上で一元管理が可能です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: VS CodeベースのEditor Viewにより既存開発者は違和感なく移行できます。さらに「Knowledge Work」レイアウトへの切り替え、ステータス別グループ化とピン留めに対応した左サイドバー、設定検索（`Option+Cmd+,` / `Ctrl+Alt+,`）、最大化パネル内のフローティングコンポーザー、長文チャット用のトップへスクロールボタン、ローカル会話のGit worktreeフォーク、ワンクリックの「Go Back」ロールバックなど、エージェント操作に特化した洗練されたUXを備えています。
* **学習コスト**: 基本的なチャットや補完は直感的ですが、Agent Managerでの非同期タスク分割、Orchestrator/Executorのモデル選定、Skills/Workflowsの設計、セキュリティポリシーのチューニングを使いこなすには一定の学習が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **タスク粒度とロール別レイアウトの活用**: 大規模な実装を一度に丸投げせず、小さな単位でタスクを分割して依頼する。調査や企画作業時はKnowledge Workレイアウトへ切り替えて視認性を高める。
  * **Orchestrator / Executor の使い分けと `/btw` 活用**: 複雑な設計はGemini 4 Carbon/Neonに任せ、日々の実装や検索はHydrogenで高速化する。作業中の疑問は `/btw` で別スレッド探索し、必要な結果のみメイン会話へ挿入する。
  * **Skills の共通化**: `~/.agents/skills` にプロジェクト共通の規約やチェックリストを配置し、コンテキストの肥大化を防ぐ。
* **陥りやすい罠 (Antipatterns)**:
  * **無制限なAuto Mode運用**: ワークスペース外への編集やコマンド自動実行を無条件に許可したまま、外部URLの調査と組み合わせること（Prompt Injectionリスクの増大）。
  * **設計なしの巨大ファイル生成**: ファイル分割やモジュール設計を指示せずにエージェントへ連続実装させ、保守困難なモノリシックファイルを作ってしまうこと。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（開発者コミュニティ）および技術メディア・ユーザーフォーラム（なお、専門的な開発プラットフォームであり、G2やCapterraなどの一般的なB2B SaaSレビューサイトには十分な評価データが蓄積されていない）
* **総合評価**: 外部レビューサイト上の総合スコアは集計対象外（データ不足）
* **ポジティブな評価**:
  * 「単なるコード補完ではなく、実装からターミナル実行・ブラウザ検証までを非同期のマルチステップで高速に完遂できる点が革新的」
  * 「会話の任意のポイントへ即座に戻れる『Go Back』ロールバック機能により、エージェントが迷走しても安全にやり直せる」
  * 「Antigravity 2.0の専用Manager画面により、エディタ作業と並行して複数のバックグラウンドエージェントを指揮できるのが快適」
* **ネガティブな評価 / 改善要望**:
  * 「無料枠やProプランのクォータ（利用上限）がマルチエージェント実行時にすぐ枯渇し、制限解除まで待たされることがある」
  * 「設計を指示せずに任せると、関心の分離を無視した巨大な単一ファイルにコードを詰め込んでしまうことがある」
  * 「大規模なスレッドや負荷の高い環境で、まれにエージェントのエラー終了やmacOS上でのレンダリング負荷が気になる」
* **特徴的なユースケース**:
  * バグの再現、修正コードの実装、ブラウザでの動作確認録画（Artifact生成）までをバックグラウンドで完遂させ、人間は録画と差分レビューのみを行う運用。

## **16. 直近半年のアップデート情報**

* **2026-12-11 (v2.40.0)**: 内蔵ブラウザのタブストリップにミュート切替ボタンを追加し、長文チャット向けのフローティング「トップへスクロール」ボタンを実装。Marketplaceに7つの新規パートナープラグイン（Canva、Figma、Notion、Linear、Stripe、Supabase、Vercel等）を追加し、エンタープライズ管理機能およびSSHリモートサーバーの自動アップグレードを拡充（10件の改善・24件の修正）。
* **2026-12-08 (v2.39.0)**: 完了ターンや分岐から現在のフォルダまたは新規Git worktreeへローカル会話をフォークする機能を追加。個人Googleアカウント向けのGemini APIキー設定（`Models > API Keys`）に対応し、ローカルセッションやコミット生成をGemini Developer API経由で実行可能に。左サイドバーの再設計（ステータス別グループ化・ピン留め）、設定検索（`Option+Cmd+,` / `Ctrl+Alt+,`）、権限プリセットの *Request Review* への統合、Agent Plugins 1.1.0、OpenTelemetryエクスポート、エンタープライズMCPストア許可リストを追加（23件の改善・21件の修正）。
* **2026-12-03 (v2.38.0)**: スケジュールされた自動化（Automations）を同一会話スレッド内で継続実行可能に。画面共有向けのプライバシー切替（名前とメールアドレスの非表示）、個人プラン向けのコンテキスト・クォータ表示インジケーター、内蔵ブラウザのサイト別Cookie制御を追加（12件の改善・22件の修正）。
* **2026-11-30 (v2.37.0)**: モデルセレクターのプラン別グループ化とアップグレード導線の統合、メッセージボックスへのリンクや会話のドラッグ＆ドロップ処理を改善、クォータ残量20%以下時の警告表示を追加（4件の改善・7件の修正）。
* **2026-11-27 (v2.36.0)**: 最大化サイドパネル下部にライブステータス付きのフローティングコンポーザーを追加。Auto Modeでプロジェクト外の安全なファイル編集・追加の自動承認を拡大。音声通話終了後のテキストスレッドへのコンテキスト自動引き継ぎ、`~/.agents/skills` によるクロスエージェントスキル検出に対応。
* **2026-11-25 (v2.35.2)**: ターン実行中でもモデルを切り替えられる機能を追加（適用タイミングのツールチップ表示付き）。`/btw` 実行前にモデル選択がロックされる不具合などを修正。
* **2026-11-24 (v2.35.1)**: アプリの再起動やアップデートで中断されたアクティブ会話を起動時に自動再開する機能を追加。ライブ応答内のプラグインパネルリンクの自動オープン、診断アップロードの圧縮・バッチ制限を実装。
* **2026-11-23 (v2.35.0)**: 会話をプログラムから作成・管理できるConversation Management APIを導入。フルページHTML Artifacts内の `Cmd+F` / `Ctrl+F` 検索に対応し、Gemini 4 Neon利用時のクォータ消費をタスクあたり約12%削減。
* **2026-11-20 (v2.34.0)**: Gemini 4 NeonおよびOrchestrator (Neon) を統合し、Gemini APIキーやADCをサポート。MCP Apps（`io.modelcontextprotocol/ui`）によるインライン対話型UI表示と、強化された `/btw` サブスレッド機能を追加。
* **2026-11-17 (v2.33.0)**: 64-bit LinuxマシンへのネイティブSSHリモート接続（切断後の継続稼働対応）、チャット内でのGitHub PRライブステータス表示、エンタープライズ向け `/swarm` 協調実行の許可を追加。
* **2026-11-09 (v2.30.0)**: 非エンジニア向けのKnowledge Workレイアウトと5職種別の初回オンボーディングを導入。Claude Code / Cursor / Codexからの移行ツール、Voice Mode、Remote Agentsを本格展開。
* **2026-06-03 (v2.0.11)**: Antivirus and Open IDE fixes（ウイルス対策ソフトの影響による起動時の黒画面問題、Open IDEボタン関連の修正）
* **2026-05-28 (v2.0.10)**: AGY 2.0 Bug fixes（G1クレジット適用バグの修正、安定性と操作性の向上）
* **2026-05-22 (v2.0.6)**: Antigravity IDE integration（Antigravity IDEが未インストールの場合はインストールボタンを、インストール済みの場合はIDEでプロジェクトを開くボタンを追加）
* **2026-05-19 (v2.0.1)**: AGY 2.0 Bug Fixes（CJK文字のプロジェクト名移行問題、v1.0からのインポート時の重複作成問題、Google Oneクレジット適用問題の修正）
* **2026-02-26 (v1.19.6)**: Account Remediation Pathway
* **2026-02-26 (v1.19.5)**: Browser Fix
* **2026-02-25 (v1.19.4)**: Stability and UI Improvements
* **2026-02-21 (v1.18.4)**: Fix for Windows Auto-updater
* **2026-02-19 (v1.18.3)**: Settings, Artifacts, and Stability
* **2026-02-03 (v1.16.5)**: Bug Fixes
* **2026-01-24 (v1.15.8)**: Performance Improvements
* **2026-01-23 (v1.15.6)**: Terminal Sandboxing
* **2026-01-13 (v1.14.2)**: Agent Skills
* **2025-12-19 (v1.13.3)**: Google Workspace Support
* **2025-12-17 (v1.12.4)**: Gemini 3 Flash
* **2025-12-08 (v1.11.17)**: Secure Mode and Security Fixes
* **2025-12-04 (v1.11.14)**: Google One Support
* **2025-11-26 (v1.11.9)**: Stability and Bug Fixes
* **2025-11-20 (v1.11.5)**: Nano Banana Pro
* **2025-11-18 (v1.11.3)**: Launch Day Feedback
* **2025-11-18 (v1.11.2)**: Google Antigravity

(出典: [公式Changelog](https://antigravity.google/changelog) / [公式ブログ](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (Antigravity) | Cursor | Devin Desktop (旧 Windsurf) | VS Code |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | エディタ統合・拡張性 | ◎<br><small>VS Codeベース＋Knowledge Work切替</small> | ◎<br><small>VS Codeフォーク＋独自マーケットプレイス</small> | ◎<br><small>独自IDE＋40以上のIDEプラグイン対応</small> | ◎<br><small>圧倒的な拡張機能エコシステム</small> |
| **カテゴリ特定** | エージェント自律性 | ◎<br><small>Orchestrator並行実行・SSH継続稼働</small> | ◎<br><small>Multi-Agent・Self-hosted対応</small> | ◎<br><small>Cascade・Devin Cloud/Local連携</small> | ◯<br><small>エージェントセッション管理搭載</small> |
| **検証・確認** | 検証の自動化 | ◎<br><small>ブラウザ自動操作＋録画Artifact生成</small> | △<br><small>ブラウザ自動化機能は限定的</small> | ◯<br><small>ライブプレビュー・自動検証搭載</small> | △<br><small>拡張機能依存</small> |
| **非機能要件** | セキュリティ・認証 | ◯<br><small>OSサンドボックス＋Vertex AI企業管理</small> | ◯<br><small>SOC 2対応</small> | ◎<br><small>SOC 2 / FedRAMP High対応</small> | ◎<br><small>サンドボックス＋企業向け標準管理</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Google Antigravity** | Agent Manager、ブラウザ操作、SSHリモート接続を備えたエージェントファースト環境。 | Gemini 4による多層オーケストレーション、録画Artifactsによる検証、会話のローカルフォークや個人APIキー連携、Knowledge Workレイアウト。 | 並行実行時のクォータ消費が速く、巨大ファイル化を防ぐ指示の工夫が必要。 | コーディングからブラウザテスト・リモート実行・ドキュメント作成まで、自律エージェントに並行委任したい場合。 |
| **Cursor** | VS CodeベースのAIネイティブエディタの先駆者（Anysphere社）。 | コードベース全体の深い理解、Origin App Marketplace、Self-hosted machines対応。 | 料金プランが細分化されており、大規模利用時のコスト管理がやや複雑。 | エディタ内での高速な複数ファイル横断リファクタリングや、洗練されたIDE体験を重視する場合。 |
| **Devin Desktop (旧 Windsurf)** | Cognition社が展開するCascadeエージェント搭載IDE（旧Windsurf）。 | 40以上のIDEプラグイン対応、ライブプレビュー、Devin Cloud/Localとの連携、高いコンプライアンス準拠（FedRAMP High）。 | ドキュメントや一部コミュニティ知見が発展途上との指摘がある。 | 高いセキュリティ基準（FedRAMP等）が求められる環境や、既存IDE（JetBrains等）を活かしたい場合。 |
| **VS Code** | Microsoft製のデファクトスタンダードなオープンソースエディタ。 | 圧倒的な安定性と拡張機能数、エージェントセッション管理やサンドボックス機能の標準搭載。 | 高度な自律マルチエージェント開発にはGitHub Copilot等の追加設定が必要。 | 特定ベンダーのAI環境にロックインされず、自由な構成で開発環境を構築したい場合。 |

## **18. 総評**

* **総合的な評価**:
  Google Antigravityは、「人間のコーディングをAIが補助する」段階から、「複数エージェントの自律作業を人間がオーケストレーションする」段階へと開発体験を押し上げた先進的なプラットフォームです。2026年11月〜12月のAntigravity 2.0（v2.30〜v2.40）にかけて、Gemini 4ファミリーの統合、OSレベルのサンドボックス強化、64-bit LinuxへのSSHリモート接続（自動アップグレード対応）、会話のローカルフォークと個人Gemini APIキー連携、MCP AppsやMarketplaceパートナープラグイン、さらには非エンジニア向けのKnowledge Workレイアウトまで急速に進化を遂げました。Artifactsによる検証プロセスとワンクリックのロールバック機能は、自律型AI特有の「信頼性の壁（Trust Gap）」を埋める強力な武器となっています。
* **推奨されるチームやプロジェクト**:
  複数のバグ修正・機能実装・テスト検証をバックグラウンドで並行処理したいフルスタック開発者、リモートLinuxサーバー上で自律エージェントを稼働させたいエンジニア、およびGoogle Workspaceと連携して調査や資料作成を行いたいナレッジワーカーに最適です。
* **選択時のポイント**:
  マルチエージェントの並行実行は生産性を大きく高める一方で、無料枠やProプランのクォータを急速に消費しやすい点には留意が必要です。Google Cloud / Vertex AIのエコシステムを活用しているチームや、ブラウザ検証を含めたエンドツーエンドの自律化を重視する場合に最有力候補となります。
