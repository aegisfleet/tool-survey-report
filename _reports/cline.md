---
title: Cline 調査レポート
tool_name: Cline
tool_reading: クライン
category: AIエディタ/IDE拡張
developer: Cline Bot Inc. (Replit)
official_site: https://cline.bot/
date: '2025-10-23'
last_updated: '2026-12-18'
tags:
  - AI
  - エージェント
  - 自律型
  - オープンソース
  - コーディング支援
  - 開発者ツール
  - IDE
  - ローカルAI
description: VS Code・JetBrains・CLI・Cline Desktopで動作する協調型オープンソースAIコーディングエージェント。共通SDKセッション層とローカルファースト構成により、コードベース全体を理解して人間と計画・実行を進める。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - シニアエンジニア
    - セキュリティ意識の高い企業
  latest_highlight: 2026年12月にReplitによる買収を発表。v4.1.29〜30でOllama/LM Studioローカルモデル管理機能や信頼済みフォルダ確認を追加
  update_frequency: 高
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 8
      reason: コードベース全体を理解する高いコンテキスト能力と、v4系共通SDK・Cline Desktop・CLI等のマルチサーフェス対応
    - point: 5
      reason: コードがローカル環境で完結する高いセキュリティと、ローカルLLM（Ollama/LM Studio）管理機能
    - point: 5
      reason: Apache 2.0オープンソースによる透明性とカスタマイズ性（Hooks・Skills・MCP・Plugins）
    - point: 3
      reason: 7,000以上のモデル・200以上のプロバイダーに対応する柔軟なモデル選択（BYOK）
  minus_points:
    - point: -5
      reason: BYOKモデルのため、タスクによってはAPI料金が高額になる可能性がある
    - point: -3
      reason: エージェントの能力を最大限に引き出すには習熟が必要で、承認操作（Approval Fatigue）や学習コストが高い
    - point: -2
      reason: 公式ドキュメントやコミュニティが英語中心で、日本語の情報が少ない
  summary: 高いカスタマイズ性とセキュリティを誇り、IDE拡張・CLI・デスクトップ・SDKへ進化した上級者向けオープンソースAIエージェント。
links:
  github: https://github.com/cline/cline
  codewiki: https://codewiki.google/github.com/cline/cline
  deepwiki: https://deepwiki.com/cline/cline
  documentation: https://docs.cline.bot/
relationships:
  related_tools:
    - Devin
    - Cursor
    - GitHub Copilot
    - Pi
    - Roo Code
    - Visual Studio Code
    - Model Context Protocol
---
# **Cline 調査レポート**

## **1. 基本情報**

* **ツール名**: Cline
* **ツールの読み方**: クライン
* **開発元**: Cline Bot Inc.（2026年12月16日に Replit による買収・合流を発表）
* **公式サイト**: [https://cline.bot/](https://cline.bot/)
* **関連リンク**:
  * GitHub: [https://github.com/cline/cline](https://github.com/cline/cline)
  * CodeWiki: [https://codewiki.google/github.com/cline/cline](https://codewiki.google/github.com/cline/cline)
  * DeepWiki: [https://deepwiki.com/cline/cline](https://deepwiki.com/cline/cline)
  * ドキュメント: [https://docs.cline.bot/](https://docs.cline.bot/)
  * レビューサイト: [Product Hunt](https://www.producthunt.com/products/cline) | [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev) （G2・Capterra・ITreview等にはまとまった登録なし）
* **カテゴリ**: AIエディタ/IDE拡張
* **概要**: Clineは、IDE（VS Code、JetBrainsなど）、CLI、スタンドアロンデスクトップアプリ（Cline Desktop）、およびSDKとして動作するApache 2.0ライセンスのオープンソースAIコーディングエージェント。単なるコード補完にとどまらず、コードベース全体を理解して開発者と対話しながら計画（Plan）と実行（Act）のループを回し、複数ファイル編集・コマンド実行・ブラウザ検証までを自律的に遂行する。2026年12月にReplitの傘下に入った後も、コアのオープンソース開発とBYOK/ローカルモデル対応は継続されている。

## **2. 目的と主な利用シーン**

* **解決する課題**: 大規模なリファクタリング、新機能の追加、複雑なバグ修正など、単一ファイルの補完では完結しないマルチステップの開発タスクの自動化と効率化。
* **想定利用者**: ソフトウェア開発者、アーキテクト・シニアエンジニア、およびコードの外部送信を制限したいセキュリティ重視の企業開発チーム。
* **利用シーン**:
  * 既存のコードベースへの新機能の設計・実装
  * プロジェクト全体にわたる大規模なリファクタリング
  * 複雑なバグの根本原因の特定・修正とテストコード生成
  * ローカルLLM（Ollama / LM Studio）を活用した完全オフライン・閉域環境でのコーディング支援
  * Cline DesktopやCLIを用いた並列バックグラウンドセッション・定期タスク・CI/CD連携

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["タスク・目的を入力"]
    D["計画をレビュー・承認"]
    G["差分確認・最終承認"]
  end
  subgraph Cline_UI["Cline UI (IDE・Desktop・CLI)"]
    B["ワークスペース信頼確認"]
    F["変更差分・承認UIを表示"]
  end
  subgraph Cline_SDK["Cline SDK・エージェントループ"]
    C["コードベース解析・Plan作成"]
    E["ツール実行・Gitチェックポイント保存"]
  end
  subgraph External["LLM・ローカルモデル・MCP"]
    M["推論実行・外部ツール連携"]
  end
  A --> B
  B --> C
  C --> M
  M --> D
  D --> E
  E --> F
  F --> G
```

* **代表的な流れ**: ユーザーがタスクを入力すると、Clineはまずワークスペースの信頼状態を確認した上で、共通SDKのエージェントループがLLMやMCPサーバーと連携して実行計画（Plan）を生成する。ユーザーの承認後にActモードへ移行し、Gitチェックポイントを保持しながらファイル編集やコマンド実行を進め、最終的に差分を提示して完了する。

## **3. 主要機能**

* **Plan / Act Mode**: 変更を加える前にコードベースを調査して包括的な実行計画を作成（Plan）し、開発者の承認を得てからファイル編集・コマンド実行（Act）へ移る協調型ループ。
* **共通SDKセッション層（Cline v4系）**: `@cline/core` などのSDKセッション層を中核に据え、VS Code拡張・CLI・Cline Desktop・クラウド間でタスク状態やチェックポイント、MCP連携を一貫して管理する。
* **Cline Desktop**: macOS / Windows / Linux向けのスタンドアロンアプリ。並列セッション管理、スケジュール（Cron）実行、統合ターミナル、プロジェクトファイルツリー表示を備える。
* **Local Models管理（Ollama / LM Studio）**: ハードウェアスペック検出、コンテキスト長スライダー、Hugging Face URLからのモデル取得、サーバーURL/APIキー設定をUI・CLI（`cline local`）双方から行える。
* **Model Freedom（7,000+モデル対応）**: Anthropic Claude、OpenAI GPT/Codex、Google Gemini、DeepSeek、Moonshot Kimi、Grok、NVIDIA Nemotronなど200以上のプロバイダーと7,000以上のモデルに対応。推論強度（Reasoning Effort）の細かな調整も可能。
* **Client-side Architecture & 信頼済みフォルダ確認**: ソースコードはローカルで処理され、選択したLLMプロバイダー以外に送信されない。v4.1.29からは未信頼フォルダでのルール・スキル・フック自動読込を防ぐ確認機構も搭載。
* **`.clinerules` & `AGENTS.md`**: プロジェクト固有のコーディング規約やワークフロー指示をリポジトリ単位で定義し、エージェントの振る舞いを制御できる。
* **Hooks & Customize Marketplace**: `TaskStart`、`TaskComplete`、`UserPromptSubmit` などのフックによるコンテキスト注入に加え、拡張内のCustomizeタブからSkills・MCPサーバー・プラグイン（`plugin.json`）を導入可能。
* **Cloud Tasks（クラウドサンドボックス）**: 設定のLocal / Cloudトグルにより、GitHubリポジトリとブランチを指定したホスト型サンドボックス上でのタスク実行や別クライアントからのセッション再接続に対応。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのモジュラー型クライアント・サーバー構成（UIサーフェスと共通SDKセッション層の分離）。各クライアント（IDE拡張・Desktop・CLI）はローカルのCline HubデーモンおよびCline SDKセッション層を介して動作する。
* **主要コンポーネントとデータフロー**:
  * **UIサーフェス（`@cline/vscode`, JetBrains, `@cline/cli`, Cline Desktop）**: `@cline/ui` を含むフロントエンド層。ユーザーの指示受付、承認ダイアログ、差分ビュー、ターミナル表示を担う。
  * **Cline SDK / Hubデーモン（`@cline/core`, `@cline/shared`, `@cline/llms`）**: エージェントループ、Plan/Act状態遷移、ツール呼び出し、会話コンテキスト圧縮（Compaction）、プロンプトキャッシュ制御、別クライアントからの実行中セッションへの再アタッチを統括する。
  * **推論・外部連携層**: BYOK経由で外部LLM API、ローカルランタイム（Ollama / LM Studio）、またはMCPサーバー（stdio / HTTP / SSE）へ接続し、構造化されたツール結果を返却する。
* **特筆すべき要素技術**:
  * **Gitベースのチェックポイント隔離**: 各ステップ実行前にワークスペースのスナップショットを軽量なGitオブジェクトとして保存し、任意の時点へのロールバックを可能にする。
  * **ワークスペース信頼境界とサンドボックス**: 未信頼フォルダでの設定自動読込ブロック（`isWorkspaceTrusted`）や、Cloud Tasksにおける隔離されたホスト型サンドボックス実行を備える。
  * **テレメトリ・プロンプトキャッシュ最適化**: OpenTelemetry / Langfuse連携によるトレース出力、およびAnthropic / AWS Bedrockにおけるツールループ横断のプロンプトキャッシュ自動前進をサポートする。

```mermaid
flowchart TB
  subgraph Client["クライアント層 (UIサーフェス)"]
    IDE["IDE拡張 (VS Code・JetBrains)"]
    Desktop["Cline Desktop"]
    CLI["Cline CLI (One-shot・TUI)"]
  end
  subgraph Core["共通SDK・ローカル実行基盤"]
    Hub["Cline Hubデーモン (セッション管理)"]
    SDK["Cline SDK (@cline/core・@cline/llms)"]
    Tools["ローカルツール (ファイル編集・ターミナル・ブラウザ)"]
    GitCP["Gitチェックポイント・信頼フォルダ管理"]
  end
  subgraph Ext["推論・外部連携"]
    CloudLLM["クラウドLLM API (BYOK)"]
    LocalLLM["ローカルLLM (Ollama・LM Studio)"]
    MCP["MCPサーバー (stdio・HTTP・SSE)"]
  end
  IDE -->|"セッション接続"| Hub
  Desktop -->|"セッション接続"| Hub
  CLI -->|"セッション接続"| Hub
  Hub --> SDK
  SDK --> Tools
  SDK --> GitCP
  SDK -->|"プロンプト・キャッシュ制御"| CloudLLM
  SDK -->|"ローカル推論"| LocalLLM
  SDK -->|"ツール・リソース取得"| MCP
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * VS Code（推奨1.85以上）、JetBrains IDE、Node.js環境（CLI利用時）、またはCline Desktop対応OS（macOS / Windows / Linux）
  * 利用するLLMプロバイダーのAPIキー（BYOK）、またはローカルLLMランタイム（Ollama / LM Studio）
* **インストール/導入**:
  * **VS Code / JetBrains**: 各IDEの拡張機能マーケットプレイスで「Cline」を検索しインストール。
  * **CLI**: 以下のコマンドでグローバルインストールを実行。

  ```bash
  # Cline CLI のインストール
  npm install -g cline
  ```

* **初期設定**:
  1. 拡張機能パネル（またはDesktop/CLIの `/settings`）を開く。
  2. API Provider（Anthropic、OpenAI、Google Gemini、OpenRouterなど）を選択し、環境変数または設定画面からAPIキー（`<YOUR_API_KEY>`）を登録する。
  3. ローカルモデルを使う場合は「Local Models」タブまたは `cline local` コマンドからOllama / LM Studioを選択し、モデルをダウンロードする。
* **クイックスタート**:
  1. 作業フォルダを開き、ワークスペースの信頼確認を承認する。
  2. チャット欄に「Hello Worldを出力するPythonスクリプトを作成して」と入力し、Planの確認後に承認して実行結果を確認する。

## **6. 特徴・強み (Pros)**

* **完全オープンソース（Apache 2.0）**: エージェントの挙動・プロンプト・ツール実装が公開されており、企業のセキュリティ監査や独自カスタマイズが容易。
* **マルチサーフェスと共通SDKの安定性**: v4系以降、VS Code・JetBrains・CLI・Cline Desktopが共通のCline SDK上で動作し、実行中セッションへの別クライアントからの再接続も可能。
* **柔軟なモデル選択とローカルLLM対応**: 7,000以上のモデルに中間マージンなしのBYOKで利用でき、Ollama / LM Studio向けのハードウェア診断やコンテキスト長設定も標準装備。
* **高いセキュリティとガバナンス**: クライアントサイド完結の設計に加え、エンタープライズ向けのSSO / OIDC / SCIM、RBAC、MCPポリシー制御、未信頼ワークスペース保護を備える。
* **豊富な拡張機構**: `.clinerules`、`AGENTS.md`、Hooks、Skills、MCPサーバー、Hub管理プラグインを組み合わせた高度なワークフロー自動化が可能。

## **7. 弱み・注意点 (Cons)**

* **トークン消費量とコスト変動**: コードベース全体のコンテキスト収集や自律ループの反復により、タスクによってはBYOKのAPI利用料が高額になる場合がある。
* **承認疲れ（Approval Fatigue）と学習コスト**: 安全性を重視した人間による承認ステップが多いため、熟練するまでは操作が煩雑に感じられることがある（CLIでは `--yolo` 等の自動化オプションも存在）。
* **日本語情報の少なさ**: UIの一部や開発コミュニティ・公式ドキュメントは英語が中心であり、最新機能のキャッチアップには英語資料の参照が必要。
* **ClinePass・ネイティブクレジットの終了**: 2026年12月16日のReplitによる買収に伴い、Clineプロバイダーアカウントの新規登録が終了し、既存のClinePassおよびクレジット機能は2027年1月15日をもって終了予定となっている（BYOKやローカルモデル、OSS版の利用は継続）。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **オープンソース (BYOK / ローカル)** | 無料 | IDE拡張・CLI・Cline Desktop・SDK本体は無料。各LLMプロバイダーのAPIキーを直接設定するか、ローカルLLMを使用。 |
| **ClinePass** | $9.99/月（新規受付終了） | 定額モデルアクセス枠。Replit合流に伴い2026年12月16日で新規受付・自動更新を終了し、既存ユーザーは2027年1月15日まで利用可能。 |
| **Enterprise** | 問い合わせ | JetBrains対応、SSO/OIDC/SCIM、RBAC、監査ログ、VPC/オンプレミス構成、OpenTelemetry連携、SLA・専任サポート。 |

* **課金体系**: オープンソース版はツール利用料無料（LLMのAPI利用料を各プロバイダーへ直接支払うBYOK方式）。Enterpriseは組織単位のカスタム契約。
* **無料トライアル**: ツール本体が無料のため不要。

## **9. 導入実績・事例**

* **導入企業**: Replitによる買収発表および公式サイトにおいて、**Samsung**、**SAP**、**Oracle** などの大手エンタープライズやFortune 500企業での採用が言及されている。
* **導入事例**: ソースコードを外部クラウドに保管しないクライアントサイドアーキテクチャと、Apache 2.0の監査可能性が、金融・製造・エンタープライズ開発部門における採用の決め手となっている。GitHubスター数は72,000件を超え、個人から大規模組織まで広く普及している。
* **対象業界**: 金融サービス、エンタープライズソフトウェア、製造、ヘルスケアなど、コードの機密性とガバナンスが重視される業界全般。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://docs.cline.bot/](https://docs.cline.bot/)）にインストール、機能解説、SDK、MCP設定ガイドが整備されている。
* **コミュニティ**: Discord、Reddit（r/cline）、GitHub Discussionsでのユーザー・コントリビューター間の議論が非常に活発。
* **公式サポート**: GitHub Issuesでのバグ報告・機能要望に対応。Enterprise契約ユーザー向けにはSLA付きの専任サポートが提供される。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / SDK**: `@cline/sdk`（`sdk/sdk/v0.2.x`）および `@cline/core` により、カスタムアプリケーションやCI/CDパイプラインへClineのエージェントセッションを組み込むことが可能。
* **外部サービス連携**:
  * **IDE / 実行環境**: VS Code、JetBrains、Cursor、Windsurf、Cline Desktop、Cline CLI
  * **モデルプロバイダー**: Anthropic、OpenAI、Google Gemini、AWS Bedrock、Google Vertex AI、Azure OpenAI、SAP AI Core、OpenRouter、DeepSeek、Moonshot、Fireworks AI、Ollama、LM Studio等（200以上）
  * **MCP・拡張**: Model Context Protocol（stdio / HTTP / SSE）、Hub管理プラグイン（`plugin.json`）、OpenTelemetry、Langfuse

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **TypeScript / JavaScript** | ◎ | Cline自身がTypeScriptで構築されており、型解析やモノレポ構造の理解が非常に高精度。 | 大規模モノレポではコンテキスト圧縮の設定調整が推奨される。 |
| **Python** | ◯ | 一般的なスクリプト・Webフレームワーク・テスト生成で高い精度を発揮。 | 仮想環境（uv / venv）のパス指定を `.clinerules` で明記すると安定する。 |
| **Docker / コンテナ** | ◯ | ターミナル操作によりコンテナのビルド・起動・ログ確認を一貫して実行可能。 | コンテナ内部ファイルの直接編集には環境に合わせた構成が必要。 |
| **React / Next.js** | ◎ | コンポーネント分割、UI実装、ブラウザ操作を組み合わせたE2E確認まで相性が良い。 | 依存関係が多い場合は明示的なファイル指定でトークン消費を抑えるべき。 |

## **12. セキュリティとコンプライアンス**

* **認証**: EnterpriseプランにてSSO、OIDC、SCIMプロビジョニング、RBAC（ロールベースアクセス制御）に対応。
* **データ管理**: クライアントサイドアーキテクチャにより、ユーザーのコードはCline側のサーバーに保持されず、ローカル環境またはユーザーが選択したLLMプロバイダー間で直接通信する。また、v4.1.29以降は未信頼フォルダに対するルール・スキル・フック読込前の確認機能を備える。
* **準拠規格**: SOC 2 Type I、GDPR に準拠。Enterprise向けにはVPC / オンプレミス展開や監査ログも提供。
* **監査可能性**: Apache 2.0のオープンソースであるため、セキュリティチームが全ソースコードを検証可能。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: PlanとActのモード切替が明確で、エージェントの思考過程、読み込んだファイル、提案されたコマンドがリアルタイムに可視化される。v4系およびCline Desktopでは、変更ファイル一覧（Changes）やプロジェクトツリー、統合ターミナル、ローカルモデル管理画面が統合され、視認性が向上している。
* **学習コスト**: 自動補完型ツールと比較すると、`.clinerules` / `AGENTS.md` の設計、Planの適切なレビュー、コンテキスト量のコントロール、BYOKのコスト管理といったエージェント運用ノウハウの習得が必要となる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **`.clinerules` と `AGENTS.md` の整備**: 命名規則、テスト実行コマンド、禁止事項をリポジトリに配置し、毎回同じ指示を繰り返さないようにする。
  * **Plan Modeでの事前合意**: 変更範囲が広いタスクでは、いきなりActを実行せずPlan Modeで設計と対象ファイルを確認・修正してから実行に移す。
  * **プロンプトキャッシュと適切なモデル使い分け**: 調査・単純作業は軽量モデルやローカルLLM（Ollama等）、複雑な設計は推論モデルといった使い分けを行い、コストと精度を最適化する。
* **陥りやすい罠 (Antipatterns)**:
  * **過剰なコンテキスト添付**: 不要なディレクトリを `@` で大量に渡すと、トークン消費が急増するだけでなくモデルの推論精度も低下する。
  * **無条件のAuto-approve多用**: 信頼していないリポジトリや破壊的コマンドを含み得る作業で自動承認を全面許可すると、意図しない変更やセキュリティリスクにつながる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Product Hunt、VS Code Marketplace、Reddit、技術ブログ（dev.to、corymaki.com等）。主要B2Bレビューサイト（G2、Capterra）にはまとまった掲載なし。
* **総合評価**: **4.7 / 5.0**（Product Huntにおけるコミュニティ評価）
* **ポジティブな評価**:
  * 「数時間詰まっていた複雑な問題をPlan/Actループで自律的に解決する能力が高く、アーキテクトやシニアエンジニアの相棒として強力」
  * 「ベンダーロックインがなく、ClaudeやDeepSeek、ローカルのOllamaまで自由に切り替えられる点が高く評価されている」
  * 「クライアントサイド完結でコードが外部サーバーに蓄積されないため、セキュリティチームの承認を得やすい」
* **ネガティブな評価 / 改善要望**:
  * 「長いデバッグループに入るとBYOKのAPIコストが急速に膨らむことがある」
  * 「ファイル編集やコマンド実行ごとの承認要求が頻繁で、長時間の反復作業では承認疲れ（Approval Fatigue）を感じやすい」
  * 「初心者にとってはCursorやGitHub Copilotの方が導入・UI面で親しみやすい」
* **特徴的なユースケース**:
  * レガシーコードベースの大規模リファクタリングや、新フレームワークへの移行作業において、人間が数日かける調査・実装を数時間へ短縮する事例が多数報告されている。

## **16. 直近半年のアップデート情報**

(出典: [Cline GitHub Releases](https://github.com/cline/cline/releases))

* **2026-12-16**: ReplitによるClineの買収・合流を発表（Apache 2.0オープンソース継続、ClinePass/クレジットの新規受付終了と2027年1月15日までの移行期間を案内）。
* **2026-12-16**: (v4.1.29〜v4.1.30 / Desktop v0.0.52 / CLI v3.0.77 / SDK v0.2.3) SettingsにOllama・LM Studio向けの「Local Models」タブとCLI `cline local` コマンドを追加。ハードウェア検出、コンテキスト長スライダー、Hugging Faceからのモデル取得、未信頼フォルダでの起動前確認（`isWorkspaceTrusted`）、Anthropic/Bedrockにおけるツールループ横断のプロンプトキャッシュ制御を実装。
* **2026-11-26**: (v4.1.28 / Desktop v0.0.51 / CLI v3.0.76) モデルカタログを更新し、`concentrate`・`primalabs` プロバイダーを追加。非推奨OpenAIモデルIDの整理とサードパーティライセンス表記を拡充。
* **2026-11-21**: (v4.1.27 / CLI v3.0.75) LM StudioのAPIキー認証対応、MCPタブへのread-onlyバッジ表示、CLIワンショット実行時のyoloモード既定化と `--timeout` / Ctrl+C中断改善を実施。
* **2026-10-26**: (v4.1.26 / Desktop v0.0.49 / CLI v3.0.74 / SDK v0.2.0) クラウドタスクのLocal/Cloudトグルと進捗カード、Desktop版のChangesペイン・ファイルツリー・統合ターミナル・キーバインド設定、別クライアントから実行中セッションへ再アタッチする機能を追加。
* **2026-10-16**: (v4.1.25) Cline Cloudセッション（ホスト型サンドボックス上でのGitHubリポジトリ・ブランチ実行）の段階的ロールアウトを開始。
* **2026-09-22**: (v4.1.20) 同一ステップ内で生成されたサブエージェントのツール呼び出し並列実行に対応し、モデルカタログを209プロバイダー・6,237モデルへ拡充。
* **2026-07-26**: (v4.0.0) VS Code拡張のランタイムを共通のCline SDKセッション層へ移行するメジャーアップデートを実施。
* **2026-06-17**: (CLI v3.0.27) `cline skill` コマンドを追加し、スキルのインストールと管理が可能に。事前入力済みのMCPインストールウィザードを追加。
* **2026-06-11**: (v3.89.2) Node 24ランタイムで発生していたVS Code 1.123以降でのAnthropicプロバイダーの不具合を修正。
* **2026-06-09**: (v3.89.0) Claude Fable 5モデルのサポートを追加。
* **2026-06-05**: (v3.88.0) 最新のFireworks AIサーバーレスモデルを追加し、デフォルトのFireworksモデルをKimi K2.6に更新。
* **2026-06-03**: (v3.87.0) MiniMax M3モデルのサポートを追加。
* **2026-05-28**: (v3.86.0) Claude Opus 4.8プロバイダーのサポートと、Moonshot Kimi K2.6モデルのサポートを追加。
* **2026-05-25**: (v3.85.0) SAP AI CoreでのGPT-5.5サポート、DeepSeek V4 FlashおよびProモデル、Gemini 3.5 Flashを追加。
* **2026-03-03**: (v3.69.0) Clineバックエンドへのリクエストに `User-Agent` ヘッダーを追加。
* **2026-02-27**: (v3.68.0) エンドポイントからの動的なClineプロバイダーモデル取得を追加し、CLIでのMarkdownフォーマットを追加。
* **2026-02-24**: (v3.67.1) Cline SDK APIインターフェースを追加し、カスタムアプリケーションへの統合を可能に。Codex 5.3モデルをサポート。
* **2026-02-24**: (v3.67.0) サブエージェント設定でのスキルとオプションのmodelIdをサポート。ファイルベースのエージェント設定ローダーを追加。
* **2026-02-19**: (v3.66.0) Gemini 3.1 Pro Preview をサポート。
* **2026-01-08**: (v3.41.0) 新しいモデルプロバイダーとしてMistralをサポート。
* **2025-12-15**: (v3.40.1) `apply_patch`コマンドの不具合を修正、安定性を向上。
* **2025-12-04**: (v3.40.0) Gemini 3 Proモデルのデフォルト思考レベルを設定。破損したタスク履歴を自動回復する機能を追加。
* **2025-12-02**: (v3.39.0) コードレビューのための変更点を説明する`Explain Changes`機能を追加。Grok 4.1 と Grok Code モデルをサポート。
* **2025-11-27**: (v3.38.3) `TaskComplete`フックを実装。Claude Opus 4.5をサポート。
* **2025-11-18**: (v3.38.0) Gemini 3.0 Proをサポート。
* **2025-11-13**: (v3.37.0) OpenAI GPT 5.1をサポート。AGENTS.mdのサポートを追加。
* **2025-10-23**: (v3.34.0) Hooks機能の追加 (TaskStart, TaskResume, TaskCancel)。

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Cline (本ツール) | Cursor | GitHub Copilot | Roo Code |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | モデル選択・BYOK | ◎<br><small>7,000+モデル・BYOK</small> | △<br><small>プラン内モデル中心</small> | ◯<br><small>Copilot Fusion動的選択</small> | ◎<br><small>BYOK対応</small> |
| **環境** | 動作サーフェス | ◎<br><small>IDE拡張・Desktop・CLI・SDK</small> | ◎<br><small>独自IDE・Marketplace</small> | ◎<br><small>多IDE・App・CLI</small> | ◯<br><small>VS Code拡張</small> |
| **エージェント** | 自律タスク実行 | ◎<br><small>Plan/Act・並列・Cloud</small> | ◎<br><small>Agent・Self-hosted</small> | ◎<br><small>Copilot Agents・Computer Use</small> | ◯<br><small>マルチモード</small> |
| **ローカルAI** | ローカルLLM管理 | ◎<br><small>Ollama/LM Studio専用UI</small> | △<br><small>一部カスタム設定</small> | ×<br><small>クラウド中心</small> | ◯<br><small>Ollama対応</small> |
| **非機能要件** | オープンソース・継続性 | ◎<br><small>Apache 2.0 (開発活発)</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ</small> | △<br><small>Apache 2.0 (2026年5月開発終了)</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **Cline** | IDE・Desktop・CLI・SDKで動作する協調型OSSエージェント。 | Apache 2.0、ローカルファースト、BYOK・ローカルLLM管理、Replit合流後もOSS開発継続。 | API従量課金のコスト変動と承認操作・学習コスト。 | セキュリティ要件が厳しい、またはベンダーロックインを避けたい場合。 |
| **Cursor** | AI機能を統合した独自IDE。Origin App MarketplaceやSelf-hosted machinesを提供。 | 統一されたUXと高速な補完・エージェント連携。 | サブスクリプション型（$8/月〜）。IDE移行が必要。 | 定額制でシームレスなAIネイティブIDE体験を求める場合。 |
| **GitHub Copilot** | GitHub公式のAI開発基盤。Copilot FusionやスタンドアロンApp、Projectsを展開。 | 無料枠あり、GitHubエコシステムとの深い統合。 | BYOK主体ではなく、透明性やローカル制御はClineに劣る。 | GitHub中心のチーム開発で標準的なAI支援を導入したい場合。 |
| **Roo Code** | ClineからフォークされたVS Code向けマルチモードAIエージェント。 | 役割別モード切替とBYOK対応。 | 2026年5月にv3.54.0で公式開発終了（アーカイブ）。 | 既存の軽量なスタンドアロンVS Code拡張を維持したい場合。 |

## **18. 総評**

* **総合的な評価**:
  Clineは、単なるIDE拡張の枠を超え、共通SDKセッション層・Cline Desktop・CLI・クラウドタスクを統合した「オープンソース協調型AIエージェント基盤」へと進化している。2026年12月のReplitによる買収後もApache 2.0ライセンスでの開発継続が明言されており、ローカルLLM管理や信頼済みワークスペース制御などの実用機能も急速に強化されている。一方で、BYOK特有のコスト変動とエージェント運用の学習曲線は引き続き考慮すべき点である。
* **推奨されるチームやプロジェクト**:
  * **セキュリティ・ガバナンス要件が厳しい組織**: ソースコードをローカルに保持し、監査可能なOSSとSSO/RBAC/ローカルLLMを組み合わせて運用したい場合。
  * **大規模リファクタリングや複雑な機能開発**: コードベース全体を把握したPlan/ActループとGitチェックポイントを活用したい場合。
  * **マルチモデル・最新モデル志向のチーム**: 特定のLLMベンダーに依存せず、用途ごとに最適なクラウドモデルやローカルモデルを柔軟に切り替えたい場合。
* **選択時のポイント**:
  * **透明性・モデル自由度・ローカル完結を重視する場合**: Apache 2.0でUI/CLI/Desktopまで揃うClineが最適。
  * **定額課金と導入の手軽さを重視する場合**: CursorやGitHub Copilotのようなサブスクリプション型ツールが適している。
