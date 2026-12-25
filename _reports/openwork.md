---
title: OpenWork 調査レポート
tool_name: OpenWork
tool_reading: オープンワーク
category: 自律型AIエージェント
developer: OpenWork Labs (Different AI, Inc.)
official_site: https://openworklabs.com/
date: '2026-12-25'
last_updated: '2026-12-25'
tags:
  - AI
  - エージェント
  - オープンソース
  - 自律型
  - 自動化
description: Claude CoworkやCodexのオープンソース代替となる、ローカルファーストのデスクトップ・クラウドAIエージェントプラットフォーム。OpenCodeを基盤に50以上のLLMプロバイダーとMCP連携に対応。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（Teamは$10/ユーザー/月）
  target_users:
    - 開発者
    - ナレッジワーカー
    - エンタープライズ企業
  latest_highlight: 2026年12月にv0.18.80〜v0.18.83をリリースし、Word/PowerPointのビジュアルプレビューや切断後のツール自動再接続、Enterpriseプランのセルフサーブ購入に対応
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 5
      reason: コア部分（デスクトップアプリおよび基盤）がMITライセンスで無料公開されており、BYOKで50以上のLLMプロバイダーを利用できる
    - point: 4
      reason: SOC 2 Type II監査を完了し、SSO/SAML・SCIM・監査ログ・セルフホスト（Docker Compose/Helm）を備えエンタープライズ要件に対応
    - point: 4
      reason: OpenWork MCPにより、Codex・Claude Code・Cursor・OpenCodeなど既存エージェントとスキルや接続を横断共有できる
    - point: 3
      reason: 週複数回ペースの極めて活発なリリースと、GitHubスター24,000超の急成長コミュニティを持つ
  minus_points:
    - point: -2
      reason: 組織コントロールプレーン（OpenWork Den）はソースアベイラブル（OpenWork EE License）であり、6名以上の本番利用には有料サブスクリプションが必要
    - point: -2
      reason: 公式サポートや最新ドキュメントは英語中心で、v0.x系の開発段階のため頻繁なアップデートに伴う仕様変更・初期設定の学習コストがある
  summary: ベンダーロックインを避けつつ、個人利用のローカルファースト環境からエンタープライズ統制まで一貫して構築できる強力なオープンソースAIエージェントワークスペース。
links:
  github: https://github.com/different-ai/openwork
  documentation: https://openworklabs.com/docs
videos:
  youtube: https://youtu.be/RhS-yMgJgR8
  youtube_shorts: https://youtu.be/iG5g99mVHdo
relationships:
  related_tools:
    - Claude Cowork
    - OpenCode
    - Copilot Cowork
    - Codex app
    - OpenClaw
---

# **OpenWork 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenWork
* **ツールの読み方**: オープンワーク
* **開発元**: OpenWork Labs（Different AI, Inc. / Y Combinator支援）
* **公式サイト**: [https://openworklabs.com/](https://openworklabs.com/)
* **関連リンク**:
  * GitHub: [https://github.com/different-ai/openwork](https://github.com/different-ai/openwork)
  * ドキュメント: [https://openworklabs.com/docs](https://openworklabs.com/docs)
  * ダウンロード: [https://openworklabs.com/download](https://openworklabs.com/download)
  * 変更履歴: [https://openworklabs.com/docs/changelog](https://openworklabs.com/docs/changelog)
* **カテゴリ**: 自律型AIエージェント
* **概要**: OpenWorkは、AnthropicのWork Suite（Claude Cowork等）やCodexデスクトップアプリのオープンソース代替として開発されている、ローカルファーストのAIエージェントプラットフォームです。オープンソースのAIコーディングエージェント「OpenCode」を基盤に構築されており、macOS・Windows・Linux向けのデスクトップアプリに加え、クラウドワークスペースやチーム管理基盤「OpenWork Den」、他エージェントと連携するリモートMCPサーバーを提供します。

## **2. 目的と主な利用シーン**

* **解決する課題**: 特定のAIベンダーや高額な月額サブスクリプションへのロックインを回避しつつ、ローカルファイル操作や外部SaaS連携を伴う自律的な業務タスクを安全かつ再現可能な形でチームに展開すること。
* **想定利用者**: 開発者、ナレッジワーカー、AI導入を推進するスタートアップおよびエンタープライズ企業のIT・セキュリティ管理者。
* **利用シーン**:
  * **ローカルファイル・Office資料の作業自動化**: デスクトップ上のドキュメント（Word `.docx` / PowerPoint `.pptx` / Excel 等）やフォルダをAIエージェントが直接読み書きし、サイドパネルでレイアウトを確認しながら資料作成・整理を行う。
  * **スキルとMCP接続のチーム共有**: 一度作成したエージェントスキルや外部サービス（Google Workspace、Microsoft 365、Slack 等）のMCP接続を、OpenWork DenやOpenWork MCP経由でチーム全体・他ツール（Claude Code、Cursor、Codex 等）に配布する。
  * **定期タスク・バックグラウンド自動化**: WorkbotやCloud Computer（クラウド上の専用仮想環境）を利用し、ローカルPCを閉じている間も定期的な業務ワークフローを自律実行する。
  * **エンタープライズAIガバナンス**: セルフホストやAI Gatewayを通じて、許可するLLMプロバイダー、アプリバージョン、利用予算、監査ログを組織単位で一元管理する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["自然言語でタスク・指示を入力"]
    E["成果物・プレビューを確認"]
  end
  subgraph OpenWork["OpenWork (Desktop / OpenCode基盤)"]
    B["指示を解析しスキル・ツールを選択"]
    D["ファイル更新・サイドパネル表示"]
  end
  subgraph Gateway["AI Gateway / LLMプロバイダー"]
    C1["推論リクエストを実行"]
  end
  subgraph External["MCP / 外部サービス"]
    C2["外部SaaSやサンドボックスを操作"]
  end
  A --> B
  B --> C1
  B --> C2
  C1 --> D
  C2 --> D
  D --> E
```

* **代表的な流れ**: ユーザーがデスクトップアプリ上で指示を入力すると、OpenWork（OpenCode基盤）が割り当てられたスキルやMCPツールを選定し、AI Gateway経由のLLMおよび外部サービス（またはローカルファイル）と連携してタスクを実行した結果をサイドパネルに提示します。

## **3. 主要機能**

* **クロスプラットフォーム・デスクトップアプリ**: macOS・Windows・Linuxに対応したElectronベースのネイティブアプリで、ローカルファイルに対するAIエージェント操作とビジュアルプレビュー（`.docx` / `.pptx` / HTML 等）を提供する。
* **マルチモデル対応（BYOK・50以上のプロバイダー）**: Anthropic Claude、OpenAI、Google Gemini、Amazon Bedrock、OllamaなどのローカルLLM、および任意のOpenAI互換サーバーを自分のAPIキーで利用できる。
* **OpenWork MCP（リモートMCPサーバー）**: `https://api.openworklabs.com/mcp/agent` を通じて `search_capabilities`・`execute_capability`・`list_skills`・`get_skill` の4ツールを公開し、Codex・Claude Code・Cursor・OpenCodeなどから同一のスキルやMCP接続を再利用できる。
* **スキル・プラグインの共有と移行**: ZIP・GitHub・Claude形式のスキルおよびAnthropic互換プラグインのインポート/同期に対応し、補助ファイル（スクリプト・テンプレート・画像）を含めた共有が可能。
* **OpenWork Den（組織コントロールプレーン）**: チーム招待・ロール管理、デスクトップポリシー・許可バージョン制御、社内マーケットプレイスへのスキル公開、利用分析、監査ログを一元提供する。
* **AI Gateway・予算管理**: Smart Routers、Claudeプロンプトキャッシュ、組織共通のAPIキー配布、メンバーごとの利用上限設定・支出可観測性を標準提供する。
* **Cloud Computer / Workbot（自動化）**: ブラウザからアクセスできるメンバー専用クラウドコンピューターや、Slack等と連携したバックグラウンド自動化・スケジュール実行に対応する。
* **ヘッドレス運用（OpenWork Server / CLI）**: デスクトップGUIなしでサーバーを起動し、リモートワークスペースとして接続したり、CLI経由で組織設定を宣言的に管理できる。
* **組み込みブラウザとファイル隔離プレビュー**: アプリ内ブラウザでWeb確認を行えるほか、HTMLファイルプレビューをOpenWork本体から隔離して安全に表示する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのクライアント・サーバー構成に加え、クラウド管理プレーン（OpenWork Cloud / Den）およびセルフホスト（Docker Compose / Helm）を組み合わせたハイブリッド構成。

```mermaid
flowchart TB
  subgraph Client["クライアント層"]
    Desktop["OpenWork Desktop (Electron)"]
    CLI["OpenWork CLI / Server"]
    OtherAgent["外部エージェント (Claude Code / Cursor / Codex)"]
  end
  subgraph Core["実行エンジン層 (MIT)"]
    OpenCode["OpenCodeエンジン (v2対応)"]
    Sandbox["サンドボックス (Daytona / Differently / Freestyle等)"]
  end
  subgraph ControlPlane["管理・ゲートウェイ層 (OpenWork Den / EE)"]
    Den["OpenWork Den (ポリシー・SSO・マーケットプレイス)"]
    MCP["OpenWork MCP (リモートAPI)"]
    AIGW["AI Gateway (Smart Routers / 予算制御)"]
  end
  subgraph Providers["モデル・外部連携層"]
    LLM["LLMプロバイダー (50+ / Bedrock / Ollama)"]
    SaaS["外部SaaS (Google Workspace / M365 / Slack)"]
  end

  Desktop --> OpenCode
  CLI --> OpenCode
  Desktop --> Den
  OtherAgent -->|"OAuth / HTTP"| MCP
  MCP --> Den
  OpenCode --> Sandbox
  OpenCode --> AIGW
  OpenCode --> SaaS
  AIGW --> LLM
```

* **主要コンポーネントとデータフロー**:
  * リポジトリはTypeScript / pnpmワークスペースのモノレポ構成で、`apps/`（`app`, `desktop`, `review`, `server`）と多数の機能パッケージ（`cli`, `computer-use`, `mcp-apps`, `opencode-plugin`, `sandbox-*`, `sdk` 等）に分かれている。
  * **ライセンス分割モデル**: `ee/` 配下（OpenWork Den）はソースアベイラブルな OpenWork EE License、`ee/` 以外のデスクトップアプリおよびコア基盤は MIT ライセンスで提供される。
  * ローカル実行時はデスクトップアプリからOpenCodeエンジン経由でユーザー自身のローカルファイルや設定済みLLMプロバイダーへ直接通信し、リモート連携や組織管理時のみOpenWork Den / AI Gateway / リモートMCPを経由する。
* **特筆すべき要素技術**:
  * **OpenCode統合**: エージェント実行コアとしてOpenCode（v2対応）を内包しており、UIなしでOpenCode互換の設定やプラグインをそのまま利用できる（エジェクタブル設計）。
  * **マルチプロバイダー・サンドボックス**: `sandbox-daytona`, `sandbox-differently`, `sandbox-freestyle`, `sandbox-microsandbox` など、用途やセルフホスト要件に応じて実行隔離基盤を差し替え可能。
  * **Model Context Protocol (MCP)**: OAuth対応のリモートMCPサーバーと、複数プロジェクト間でMCP接続を共有する仕組みにより、外部SaaS連携とプロセス効率化を両立している。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * macOS、Windows、またはLinux（デスクトップアプリ利用時）。ソースビルド時は **Node.js 24** および **pnpm 11** が必要。
  * ローカル単体利用（MIT版デスクトップアプリ）ではOpenWorkアカウント登録は不要。利用するLLMプロバイダーのAPIキー（またはOllama等のローカルLLM環境）を用意する。
* **インストール/導入**:
  * 公式サイト（[https://openworklabs.com/download](https://openworklabs.com/download)）または [GitHub Releases](https://github.com/different-ai/openwork/releases) からインストーラーを入手する。
  * 既に他のAIエージェント（Claude Code / Cursor / Codex 等）を利用している場合は、以下のプロンプトで自動セットアップすることもできる。

  ```text
  Install OpenWork on my computer, set up my first workspace, and open it ready to use. Follow the steps in https://openworklabs.com/start.md?v=hero
  ```

  * GUIなしのサーバー（CLIホスト）を導入する場合:

  ```bash
  npm install -g openwork-server
  openwork-server
  ```

  * ソースから開発起動する場合:

  ```bash
  git clone https://github.com/different-ai/openwork.git
  cd openwork
  corepack enable
  pnpm install
  pnpm dev
  ```

* **初期設定**:
  * 初回起動時にワークスペース（対象フォルダ）を選択し、モデルピッカーから利用するLLMプロバイダーのAPIキー（例: 環境変数 `<YOUR_API_KEY>` に相当するキーをUIから登録）またはChatGPTサインイン・ローカルLLM（Ollama等）を設定する。
  * 既存エージェントからOpenWork MCPを接続する場合（例: Claude Code / Codex）:

  ```bash
  # Claude Code の場合
  claude mcp add --transport http openwork https://api.openworklabs.com/mcp/agent

  # Codex の場合
  codex mcp add openwork --url https://api.openworklabs.com/mcp/agent
  ```

* **クイックスタート**:
  * Claude CoworkやClaude Codeの設定を移行したい場合は、エージェントに `openworklabs.com/migrate.md` の手順を実行させることで、既存のプラグインやスキルを重複なくインポートできる。

## **6. 特徴・強み (Pros)**

* **ベンダーロックインのないオープンソース設計**: コアのデスクトップアプリと実行基盤がMITライセンスであり、OpenCode互換のため将来的な移行性（エジェクタビリティ）が高い。
* **圧倒的なモデル選択の自由度とコスト最適化**: 50以上のプロバイダー（BYOK）、ローカルLLM（Ollama）、Amazon Bedrock、無料枠のAutoモデルなどを柔軟に使い分けられる。
* **エージェント横断のケイパビリティ共有**: OpenWork MCPを介して、OpenWork以外のツール（Claude Code / Cursor / Codex）ともスキル・プラグイン・外部サービス接続を一元共有できる。
* **個人から大企業までシームレスに拡張可能**: ソロ利用は完全無料でローカル完結させつつ、組織拡大に応じてセルフホスト（Docker Compose / Helm）、SSO/SAML、SCIM、監査ログを備えたOpenWork Denへ移行できる。
* **極めて高い開発スピード**: GitHub上で24,800スター超を集め、ほぼ毎週〜数日おきに機能改善・バグ修正のリリースが継続されている。

## **7. 弱み・注意点 (Cons)**

* **ディレクトリ分割ライセンスへの留意**: `ee/` 配下の組織管理機能（OpenWork Den）はOpenWork EE License（ソースアベイラブル）であり、6ユーザー以上の本番利用には有料契約が必要（各リリースは公開2年後にMITへ自動変換、旧バージョンはFSL-1.1-MIT）。
* **v0.x系の変化の速さと初期設定の手間**: 開発が非常に活発なため、仕様変更やアップデート追従が頻繁に発生する。APIキー管理やMCP設定など、完全マネージド型SaaSに比べると導入時の設定項目が多い。
* **日本語対応の状況**: リポジトリには日本語README（`translated_readmes/README_JA.md`）およびi18nロケール（`ja`）が含まれており、日本語Excelセルの読み取り改善も行われている。一方で、公式ドキュメントの大部分や公式サポート窓口は英語中心であり、一部UI翻訳はコミュニティ更新に依存する部分がある。
* **公開事例の少なさ**: 2026年1月にGitHub公開となった比較的新しいプロジェクトのため、エンタープライズ向けの公開導入事例（ロゴやケーススタディ）は公式サイト上でほとんど掲載されていない。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | 無料（5ユーザーまで） | MITライセンスのデスクトップアプリ、BYOK（50+ LLM）、macOS/Windows/Linux対応、5ユーザー以下でのDenセルフホスト無料、コミュニティサポート |
| **Team** | $10/ユーザー/月 | ユーザー数無制限、SSO/SAML認証、拡張マーケットプレイス、クラウド自動化、チームへのBYOK一括配布、基本利用分析、標準サポート |
| **Enterprise** | $25/ユーザー/月 | SCIMプロビジョニング、高度な利用・導入分析、デスクトップポリシー・許可バージョン制御、監査ログ・支出可観測性、社内ホワイトラベル、プライベート/セルフホスト推論対応、標準SLAサポート |

* **オプションアドオン（Team / Enterprise）**:
  * **OpenWork Cloud Computer**: $50/メンバー/月（ブラウザからアクセス可能な専用クラウドコンピューターでバックグラウンド自動化を実行）
  * **OpenWork Models**: $10/ユーザー/月（自前のAPIキー不要で利用できるマネージド推論アドオン）
* **課金体系**: ユーザー単位の月額サブスクリプション（年額契約も対応）。BYOK利用時のLLM推論トークン費用は各プロバイダーへの直接支払い。
* **無料トライアル**: OpenWork Den（EE）は組織規模を問わず**30日間の無料評価**が可能。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト上での個別企業名・導入ロゴの公開事例なし（2026年時点）。
* **導入事例**: 個別企業のケーススタディは未公開であるものの、GitHubリポジトリ（`different-ai/openwork`）は24,800スター・2,500フォーク超を記録しており、個人開発者、スタートアップ、AI導入を進める企業の内部テスト環境での採用が活発に報告されている。
* **対象業界**: IT・ソフトウェア開発、スタートアップを中心に、セキュリティ要件（ローカルファースト、セルフホスト、SOC 2 Type II）を重視する一般企業のナレッジワーク部門でも検討が進んでいる。

## **10. サポート体制**

* **ドキュメント**: [OpenWork Docs](https://openworklabs.com/docs) が整備されており、クイックスタート、カスタムLLM接続、Claude Coworkからの移行、セルフホスト（Docker Compose / Helm）、CLI、変更履歴（`llms.txt` インデックス対応）まで網羅されている。
* **コミュニティ**: GitHub Issues / Discussions（`different-ai/openwork`）およびコミュニティチャンネルを中心に活発に議論・不具合報告が行われている。
* **公式サポート**: Freeプランはコミュニティサポート。Teamプランは標準サポート、Enterpriseプランは標準SLAサポートとカスタム連携相談に対応。対応言語は英語が基本。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: リモートMCPサーバー（`https://api.openworklabs.com/mcp/agent`、OAuth対応）のほか、OpenWork Server / CLI、およびTypeScript SDK（`@openwork`系パッケージ）を提供。AI Gatewayから他ツール向けのAPIキーを発行することも可能。
* **外部サービス連携**: Google Workspace、Microsoft 365、Slack、WhatsApp、Telegram、Notion、GitHub、Amazon Bedrock、Vertex AI、TrueFoundry、LiteLLM（プレビュー）、各種カスタムMCPサーバー。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **OpenCode / TypeScript** | ◎ | 実行エンジンがOpenCodeでモノレポ自体もTypeScript。プラグイン・スキルをそのまま共有可能 | v0.x系のためSDKや内部構成の更新が早い |
| **Claude Code / Cursor / Codex** | ◎ | OpenWork MCP（HTTP/OAuth）を1つ追加するだけでスキル・接続を横断利用できる | クラウド組織へのサインイン設定が必要 |
| **Ollama / ローカルLLM** | ◎ | BYOKおよびOpenAI互換エンドポイント経由でローカル推論・プライバシー重視構成が可能 | モデル性能に応じてタスク完遂率が変動する |
| **Docker / Kubernetes (Helm)** | ◯ | セルフホスト用のDocker ComposeおよびAWS/Azure/GKE向けHelmチャートを提供 | 本番6名以上でのDen運用はEEライセンスが必要 |
| **AWS Bedrock / Google Vertex AI** | ◯ | AI Gatewayからクラウド基盤の推論エンドポイントを組織全体へ配布可能 | IAM/認証情報の初期設定が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: Teamプラン以上でSSO（SAML / OIDC）、EnterpriseプランでSCIMプロビジョニングに対応。AI GatewayのAuth & Security機能では30日セッション上限および管理者の機密操作時15分再認証を標準化している。
* **データ管理**: コアのデスクトップアプリはローカルファーストで動作し、ユーザーファイルとプロンプトは組織が指定したLLMプロバイダー（Anthropic / OpenAI / AWS Bedrock / ローカルOllama等）へ直接ルーティングされる。WindowsインストーラーはMicrosoft Artifact Signingで署名済み。
* **準拠規格**: **SOC 2 Type II** 監査を完了しており、エンタープライズ顧客向けのTrust Centerでセキュリティ・コンプライアンス文書を提供している。脆弱性報告は公開Issueではなく専用の非公開窓口（`SECURITY.md` 記載のセキュリティ連絡先）で受け付ける。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: CLI中心になりがちなOpenCodeの強力なエージェント機能を、非エンジニアにも扱いやすいチャットUI・モデルピッカー・ビジュアルOfficeプレビュー・インライン選択式質問カード・キーボードショートカット（Fastモード切替等）を備えたデスクトップアプリとして提供している。
* **学習コスト**: 単体のデスクトップ利用（インストール〜APIキー設定〜チャット実行）は直感的で低い。一方、OpenWork Denのセルフホスト運用、宣言的な組織設定、カスタムMCPサーバーやスキル配布まで使いこなす場合は一定のインフラ・エージェント知識が必要となる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **移行・導入の自動化**: 既存のClaude Cowork / Claude Code環境から移行する際は、`openworklabs.com/migrate.md` を活用してプラグインとスキルを重複なく取り込む。
  * **OpenWork MCPで資産を一元化**: スキルや外部SaaSのOAuth接続を個別のツールごとに設定するのではなく、OpenWork Den / MCPに集約してCodex・Claude Code・Cursorから参照する。
  * **AI Gatewayでのコスト制御**: プロンプトキャッシュや支出上限・Smart Routersを有効化し、長期セッションのコスト高騰と無制限リトライを防止する。
* **陥りやすい罠 (Antipatterns)**:
  * **EEライセンス条件の見落とし**: 5ユーザー以下での無料セルフホスト環境を、ライセンス確認なしに6ユーザー以上の本番運用へそのまま拡大してしまうケース。
  * **共有キーの無制限配布**: メンバー個別キーに対応している外部コネクターで、全社共通のAPIキーを共有してしまい監査・権限分離が効かなくなる構成。
  * **デスクトップアプリバージョンの未制御**: 組織運用においてAllowed desktop versionsを設定せず、メンバー間で動作差異や互換性問題が発生する運用。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/LocalLLaMA`, `r/opencodeCLI`, `r/Openwork`）、Hacker News（Show HN）、GitHub（`different-ai/openwork`）。※2026年12月時点でG2・Capterra・ITreviewへの登録・平均スコア公開は確認できず。
* **総合評価**: 外部レビューサイトの数値スコアは未登録。GitHubスター数 **24,881**（2026-12-25時点）、Show HNで1位獲得などコミュニティ上の注目度・支持は非常に高い。
* **ポジティブな評価**:
  * クローズドなサブスクリプションに縛られず、ローカルファースト・BYOKでプライバシーとコストを自己管理できる点が高く評価されている（Reddit / Hacker News）。
  * Claude Coworkの代替として動作し、SkillsHubやOpenCode互換のエコシステムを通じてワークフローを再利用できる点に開発者からの支持が集まっている（Reddit）。
  * Y Combinator支援のもとで開発速度が極めて速く、機能追加やフィードバック反映の早さが好評を得ている（Reddit / GitHub）。
* **ネガティブな評価 / 改善要望**:
  * Anthropic純正のClaude Coworkと比べると、ネイティブ統合による動作速度や初期セットアップの洗練度で差があるという指摘がある（Reddit）。
  * 初期の完全MITから、`ee/` 部分へのソースアベイラブルライセンス（FSL-1.1-MIT→OpenWork EE License）導入に対して、OSSコミュニティ内で議論・懸念が交わされた経緯がある（Reddit `r/LocalLLaMA`）。
  * 急速なイテレーションに伴い、APIキー設定の煩雑さや細かな不具合に遭遇することがある（Reddit）。
* **特徴的なユースケース**:
  * プライバシー要件が厳しい環境で、OllamaやAmazon Bedrockと組み合わせてローカルファイルの整理・Office資料レビューを自動化する用途。
  * エンジニアが作成したエージェントスキルをOpenWork MCP経由で非エンジニアのチームメンバーや他のAIツールへ展開する「社内AI基盤」としての利用。

## **16. 直近半年のアップデート情報**

* **2026-12-23**: `v0.18.83` デスクトップリリースを公開。Public / Cloud / Enterprise各Electronビルドの配布体系を整理。
* **2026-12-22**: `v0.18.82` デスクトップリリースを公開。
* **2026-12-15**: `v0.18.81` をリリース。サーバー再起動・切断後のツール自動再接続、支出上限到達時のリトライ停止と使用状況誘導、単一組織デプロイ向け招待フロー改善、カード決済によるEnterpriseプラン（$25/人/月）のセルフサーブ購入対応、AWSロードバランサーでのアイドル502エラー低減を実施。
* **2026-12-14**: `v0.18.80` をリリース。サイドパネルでのWord（`.docx`）・PowerPoint（`.pptx`）のビジュアルプレビュー表示（レイアウト・表・グラフ・画像対応）、大規模会話スクロールの高速化、インライン選択式質問UI、GitHub連携スキルの補助ファイル同期強化に対応。
* **2026-11-23**: `v0.18.72` をリリース。ClaudeやGitHubからのカスタムスキル取り込みおよびZIPアップロード/ダウンロード（スクリプト・テンプレート等の補助ファイル対応）、チャットからの提案コマンド直接実行、AI Gatewayの再サインイン案内・利用上限検知を強化。
* **2026-11-13**: `v0.18.67` をリリース。Auth & Security、設定インポート/エクスポート、他ツール向けAI Gateway APIキー、カスタムOpenAI互換プロバイダー、Smart Routersをセルフホストを含む全組織へ標準開放。ClaudeプロンプトキャッシュやTrueFoundry対応も追加。
* **2026-10-07**: `v0.18.57` をリリース。`openworklabs.com/migrate.md` を用いたClaude Cowork / Claude Code設定のワンプロンプト移行、外部コネクターの個別キー対応、Google Cloud Runセルフホストスターターを追加。
* **2026-09-25**: `v0.18.54` をリリース。Enterpriseサインインと許可バージョン固定の復元、AI GatewayでのAmazon Bedrock対応、モデル切替・Fastモードのキーボードショートカットを追加。

（出典: [GitHub Releases](https://github.com/different-ai/openwork/releases) / [OpenWork Changelog](https://openworklabs.com/docs/changelog)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenWork | Claude Cowork | Copilot Cowork | Codex app | OpenCode |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | ローカルファイル・タスク自律実行 | ◎<br><small>Desktop/Server両対応</small> | ◎<br><small>承認フロー付き</small> | ◯<br><small>M365データ横断中心</small> | ◎<br><small>Git worktree統合</small> | ◎<br><small>コーディング特化</small> |
| **基本機能** | マルチモデル対応 (BYOK/ローカル) | ◎<br><small>50+プロバイダー/Ollama</small> | ×<br><small>Claude専用</small> | ◯<br><small>マルチモデル自動選択</small> | ×<br><small>OpenAIモデル中心</small> | ◎<br><small>75+プロバイダー/Ollama</small> |
| **拡張性** | MCP / スキル共有 | ◎<br><small>OpenWork MCPで横断共有</small> | ◎<br><small>Connectors/Plugins</small> | ◯<br><small>M365プラグイン</small> | ◯<br><small>MCP/Skills対応</small> | ◎<br><small>MCP/プラグイン対応</small> |
| **提供形態** | オープンソース・セルフホスト | ◎<br><small>コアMIT/EEソース公開</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ</small> | ◎<br><small>完全OSS</small> |
| **エンタープライズ** | SSO / SCIM / 監査ログ | ◎<br><small>SOC 2 Type II取得</small> | ◯<br><small>Team/Enterprise対応</small> | ◎<br><small>M365管理基盤統合</small> | ◯<br><small>ChatGPT法人枠依存</small> | △<br><small>単体CLI/GUI中心</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>i18n(ja)/日本語READMEあり</small> | ◯<br><small>UI/出力とも高品質</small> | ◎<br><small>M365完全日本語対応</small> | ◯<br><small>日本語プロンプト対応</small> | △<br><small>英語ドキュメント中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenWork** | OpenCode基盤のOSSデスクトップ・クラウドAIワークスペース | MITコア、50+ LLM対応、OpenWork MCP、セルフホストとSOC 2 Type II | v0.x系の変化が早い、Den 6名以上は有料、日本語公式サポートなし | - |
| **Claude Cowork** | Anthropic純正のナレッジワーク向けAIエージェント | 高い完成度、承認ファーストの安全性、ネイティブ統合の快適さ | Claude専用（ロックイン）、レート制限の消費が早い、非OSS | 追加設定なしで最高品質のClaudeベース体験をすぐ使いたい場合 |
| **Copilot Cowork** | Microsoft 365統合のバックグラウンド自律エージェント | Work IQによる組織文脈理解、Outlook/Teams/Excelとの深い統合 | M365 Copilotライセンス＋従量課金が必要で導入コストが高い | すでにMicrosoft 365を全社導入しており既存統制を活かしたい場合 |
| **Codex app** | OpenAI提供の並列コーディング・エージェントデスクトップ環境 | Git worktree隔離、組み込みDiff/Git、Browser/Computer Use | 非OSSでOpenAIモデル依存、非コーディング組織展開は限定的 | ソフトウェア開発タスクの並列実行・レビューに特化したい場合 |
| **OpenCode** | TUI/IDE/Desktop対応のオープンソースAIコーディングエージェント | 完全OSSで無料、75+ LLM対応、LSP統合、プライバシー重視 | 開発者向けUI中心で、組織管理・非エンジニア配布基盤は薄い | 個人開発者・エンジニアがターミナル中心で軽快にコーディングしたい場合 |

## **18. 総評**

* **総合的な評価**:
  * OpenWorkは、プロプライエタリなデスクワーク向けAIエージェント（Claude CoworkやCopilot Cowork）に対する、現時点で最も完成度の高いオープンソース代替の一つです。MITライセンスのデスクトップアプリとOpenCode基盤による高い自由度・移植性を備えつつ、SOC 2 Type II、SSO/SCIM、AI Gateway、セルフホストを備えたOpenWork Denによって、個人利用からエンタープライズ統制まで一貫してカバーしている点が高く評価できます。
* **推奨されるチームやプロジェクト**:
  * 特定のLLMベンダーへのロックインを避け、APIキー（BYOK）やローカルLLM・AWS Bedrock等を柔軟に使い分けたい組織。
  * Claude Code・Cursor・Codexなど複数のAIエージェントを併用しており、スキルや外部SaaSのMCP接続を1箇所で管理・配布したい開発・業務チーム。
  * データプライバシーや監査ログの要件から、セルフホスト環境（Docker Compose / Kubernetes）での運用を検討している企業。
* **選択時のポイント**:
  * **手間をかけずに純正体験を優先するか、自由度・統制を優先するか**: すぐに使える完成度やM365/Claudeとのネイティブ統合を最優先するならClaude CoworkやCopilot Coworkが有力です。一方、マルチモデル・セルフホスト・オープンソースの透明性を求めるならOpenWorkが第一候補となります。
  * **規模に応じたライセンス確認**: 5ユーザー以下であればOpenWork Denを含めて無料で開始できますが、6ユーザー以上の本番運用ではTeam（$10/ユーザー/月）またはEnterprise（$25/ユーザー/月）の予算見積もりを含めて導入を検討することが重要です。
