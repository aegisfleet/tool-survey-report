---
title: AI-DLC Workflows 調査レポート
tool_name: AI-DLC Workflows
tool_reading: エーアイディーエルシー ワークフローズ
category: AI開発ワークフロー
developer: AWS Labs
official_site: https://github.com/awslabs/aidlc-workflows
date: '2026-06-18'
last_updated: '2026-12-18'
tags:
  - AIエージェント
  - オープンソース
  - 開発者ツール
  - 自動化
  - 大規模言語モデル
description: AIコーディングエージェントを5フェーズ・承認ゲート付きの検証可能な開発ライフサイクルに組み込むハーネス中立のオープンソースワークフローエンジン
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - 開発チーム
    - エンタープライズ開発チーム
  latest_highlight: 2026年12月にv2.12.0をリリースし、マルチリポジトリ間のチーム開発・Unit分割実行に対応
  update_frequency: 高
evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 6
      reason: Claude Code、Kiro（IDE/CLI）、Codex CLI、Cursor、OpenCode、GitHub Copilotに単一コアでネイティブ対応
    - point: 5
      reason: 5フェーズ・33ステージと11種類のワークフロープロファイル、145イベントの監査ログによる高い品質保証・統制機能
    - point: 4
      reason: 人間の承認ゲート（HITL）と自動検証ゲート・センサーによる安全な自律開発と自己修正
    - point: 3
      reason: ネイティブインストーラーによる導入の容易さと活発な開発・更新（MIT-0ライセンスのOSS）
  minus_points:
    - point: -3
      reason: 日本語UIおよび公式の日本語プロンプトが標準で提供されていない
    - point: -2
      reason: 厳格なゲート管理やドキュメント生成により、小規模タスクでは手続きやトークン消費が増えやすい
  summary: 複数の主要AIコーディングツールに対応し、承認ゲートと監査ログによってエンタープライズ品質の開発プロセスを実現する堅牢なワークフローエンジン
links:
  github: https://github.com/awslabs/aidlc-workflows
  deepwiki: https://deepwiki.com/awslabs/aidlc-workflows
  documentation: https://awslabs.github.io/aidlc-workflows/
relationships:
  related_tools:
    - cc-sdd
    - TAKT
    - Spec Kit
    - OpenSpec
    - Kiro
    - Claude Code
    - Cursor
    - GitHub Copilot
---

# **AI-DLC Workflows 調査レポート**

## **1. 基本情報**

* **ツール名**: AI-DLC Workflows
* **ツールの読み方**: エーアイディーエルシー ワークフローズ
* **開発元**: AWS Labs
* **公式サイト**: [https://github.com/awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows)
* **関連リンク**:
  * GitHub: [https://github.com/awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows)
  * DeepWiki: [https://deepwiki.com/awslabs/aidlc-workflows](https://deepwiki.com/awslabs/aidlc-workflows)
  * ドキュメント: [https://awslabs.github.io/aidlc-workflows/](https://awslabs.github.io/aidlc-workflows/)
* **カテゴリ**: AI開発ワークフロー
* **概要**: AIコーディングアシスタントを、構造化された検証可能かつ自己修正機能を持つソフトウェア開発ライフサイクル（AI-Driven Development Life Cycle）に組み込むオープンソースのワークフローエンジンおよびルールセット。ハーネス中立の単一コアを採用し、Claude Code、Kiro（IDE/CLI）、Codex CLI、Cursor、OpenCode、GitHub Copilot などの主要AI開発環境上で一貫した開発プロセスと人間による承認ゲートを提供する。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のアドホックなAIコーディング（いわゆる Vibe Coding）では、プロジェクト規模の拡大に伴ってコンテキストの喪失、要件と実装の乖離、ハルシネーションによる品質低下や手戻りが発生しやすい。AI-DLC Workflows は、仕様策定から設計・実装・テスト・運用までを段階的なゲートとトレーサビリティで統制し、この課題を解決する。
* **想定利用者**: AIコーディングアシスタントを実務に導入しているソフトウェアエンジニア、複数チームで協調開発を行う開発組織、品質・コンプライアンス要件の厳しいエンタープライズ開発チーム。
* **利用シーン**:
  * 新規機能開発（Inception段階の要件定義・設計からConstruction段階のUnit分割実装・テストまで）
  * バグ修正や小規模改修（Express / Bugfix プロファイルによる軽量・迅速な修正と回帰テスト）
  * 複数リポジトリ・複数チームにまたがる大規模開発（Unit単位の分散実装と統合ビルド）
  * セキュリティパッチ適用やインフラ（IaC）構築などの統制が求められる運用作業

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー（開発者）"]
    A["要望とプロファイルを入力"]
    D["質問への回答と承認ゲート確認"]
    G["最終成果物と監査ログを確認"]
  end
  subgraph Harness["AIコーディングハーネス"]
    B["スラッシュコマンドで起動"]
    E["計画やコード・テストを生成"]
  end
  subgraph Engine["AI-DLC エンジン"]
    C["ステージ経路と計画を提示"]
    F["センサー検証と状態・監査記録"]
  end
  subgraph Repo["リポジトリと成果物"]
    H["設計書とソースコードをコミット"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F -->|"承認・完了"| G
  G --> H
```

* **代表的な流れ**: 開発者が Claude Code や Cursor などのハーネス上で `/aidlc`（Codex CLI では `$aidlc`）を実行すると、AI-DLC エンジンが作業内容に適したプロファイルとステージ経路を提示します。各フェーズの境界では承認ゲートが設けられており、開発者の確認・承認を経てハーネスがコード生成やテストを実行し、すべての状態遷移と成果物がリポジトリ内に記録されます。

## **3. 主要機能**

* **5フェーズ・33ステージの統合ライフサイクル**: Initialization（初期化）、Ideation（構想）、Inception（要件・設計）、Construction（構築・テスト）、Operation（CI/CD・運用・監視）の5フェーズ・最大33ステージで開発工程を一貫して管理する。
* **11種類のワークフロープロファイル**: タスクの規模とリスクに応じて、`classic`、`express`、`feature`、`enterprise`、`mvp`、`poc`、`bugfix`、`refactor`、`infra`、`security-patch`、`workshop` の11プロファイルと適応型コンポーザーを提供し、過剰な手続き（Over-ceremony）を防ぐ。
* **マルチハーネスネイティブ対応**: 1つのハーネス中立コアから各環境向けのランタイムを生成し、Claude Code、Kiro IDE / Kiro CLI（v3 / V2）、Codex CLI、Cursor、OpenCode、GitHub Copilot（CLI / VS Code）で同一の動作モデルを提供する。
* **14エージェントの協調アーキテクチャ**: 11名のドメイン専門家エージェント、2名のレビュアーエージェント、1名の適応型コンポーザーが役割を分担し、ステージごとに適切な専門知識とレビューを実行する。
* **人間による承認ゲート（HITL）と質問駆動型設計**: チャットでの曖昧なやり取りを避け、構造化された多肢選択式の質問ファイルや承認ゲートを通じて人間の意思決定を確実に反映する。
* **センサー・ガードポリシーと145イベント監査ログ**: 各ゲートで自動検証センサー（必須セクションチェック、トレーサビリティ確認など）を実行し、145種類のイベント分類に基づく監査証跡（Audit Trail）とコミット来歴（Commit Provenance）を記録する。
* **マルチリポジトリ・チーム分散開発（v2.12.0〜）**: 計画を複数の Unit に分割し、複数リポジトリにまたがって異なるメンバーやチームが各自のワークスペースで並行実装・マージし、リード側で統合テストを実行できる。
* **プラグイン機構**: `plugins/` 仕組みにより、組織固有のルール、テンプレート（`memory/templates/`）、追加ステージなどを既存ワークフローへ安全に組み込める。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのステートマシン駆動型オーケストレーションエンジン。クラウド上の独自SaaSサーバーを持たず、開発者のローカル環境（およびプロジェクトのGitリポジトリ）内で `aidlc` ネイティブバイナリ（または手動コピー構成）がAIコーディングハーネスのフック・スキル機構と連携して動作する。
* **主要コンポーネントとデータフロー**:
  * **ハーネス中立コア（`core/`）**: ステージ定義、エージェント定義、ルール、プロファイル、オーケストレーションロジック（`aidlc-*.ts`）を単一のソースとして管理する。
  * **ハーネス別ランタイム投影**: `aidlc config --harness <name>` により、各ハーネス固有の設定ディレクトリ（`.claude/`、`.kiro/`、`.codex/` 等）へスキル・フック・エージェント設定を配置する。
  * **3プレーン分離設計**: 制御プレーン（SKILL.md コンダクターと状態機械）、データプレーン（コンパイル済みステージグラフ `runtime-graph.json`、`aidlc-state.md`、`aidlc-docs/` 配下の成果物）、管理プレーン（プラグイン、ナレッジ、ルール、センサー）を分離している。
* **特筆すべき要素技術**:
  * コンパイル済みランタイムグラフ（`runtime-graph.json`）による決定論的なステージ遷移制御
  * プレツールフック（Pre-tool hooks）を用いたレビューフリーズ・承認ゲート強制
  * 145イベント監査ログとコミット来歴（`aidlc attest resolve`）によるトレーサビリティ担保

```mermaid
flowchart TB
  subgraph HarnessLayer["AIコーディングハーネス層"]
    H1["Claude Code / Cursor / Kiro / Codex CLI / Copilot / OpenCode"]
  end
  subgraph ControlPlane["制御プレーン (Orchestrator & Hooks)"]
    C1["スキルコンダクターとフック"]
    C2["状態機械とガードポリシー"]
    C3["自動検証センサー"]
  end
  subgraph DataPlane["データプレーン (Project Workspace)"]
    D1["runtime-graph.json (コンパイル済み経路)"]
    D2["aidlc-state.md と 145イベント監査ログ"]
    D3["aidlc-docs/ 設計書・質問ファイル"]
  end
  subgraph MgmtPlane["管理プレーン (Core & Plugins)"]
    M1["14エージェントと11プロファイル"]
    M2["プラグイン・ナレッジ・カスタムルール"]
  end
  H1 -->|"コマンド起動 (/aidlc)"| C1
  C1 -->|"状態遷移・制御"| C2
  C2 -->|"ゲート検証"| C3
  C2 -->|"参照・更新"| D1
  C2 -->|"記録"| D2
  C1 -->|"成果物生成・質問"| D3
  M1 -->|"定義読込"| C2
  M2 -->|"ルール・テンプレート適用"| C3
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: macOS、Linux、WSL、または Windows
  * AIハーネス: Claude Code、Kiro IDE / Kiro CLI、Codex CLI、Cursor、OpenCode、GitHub Copilot のいずれかが利用可能であること
  * ネイティブインストーラーを使用する場合、Node.js や Bun の事前インストールは不要（手動コピー導入時のみ Bun が必要）
* **インストール/導入**:

  macOS / Linux / WSL:
  ```bash
  curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh | sh
  ```

  Windows (PowerShell):
  ```powershell
  irm https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.ps1 | iex
  ```

* **初期設定**:
  対象プロジェクトのルートディレクトリでハーネスを指定して初期化し、`aidlc doctor` で環境を診断する。

  ```bash
  cd /path/to/your-project
  aidlc config --harness claude
  aidlc doctor
  ```
  ※ `--harness` には `claude` のほか `kiro`、`kiro-v2`、`codex`、`cursor`、`opencode`、`copilot` を指定可能。

* **クイックスタート**:
  設定したAIハーネスを起動し、チャット欄でワークフローを呼び出す（Codex CLI のみ `$aidlc` を使用）。

  ```text
  /aidlc Build a REST API for inventory management
  ```

## **6. 特徴・強み (Pros)**

* **ベンダーロックインのないマルチハーネス対応**: 単一のコアエンジンで Claude Code、Kiro、Cursor、Codex CLI、OpenCode、GitHub Copilot を横断的にサポートしており、チーム内で異なるエディタやCLIを使っていても統一された開発プロセスを維持できる。
* **タスク規模に応じた適応型プロファイル**: 30ステージのフルライフサイクル（`feature` / `enterprise`）だけでなく、5ステージの `poc` や6ステージの `bugfix`、7ステージの `express` など11種類のプロファイルを備え、状況に応じた最適なガバナンス強度を選択できる。
* **ネイティブCLIと高い再現性**: `install.sh` / `install.ps1` によるワンライン導入、決定論的なコンパイル済みステージグラフ、および `aidlc doctor` による自己診断機能により、初期構築やチーム展開のハードルが大幅に低減されている。
* **エンタープライズ水準の監査性と拡張性**: 145種類のイベント監査ログ、コミット来歴管理、カスタムルール・テンプレートを配布できるプラグイン機構を備え、コンプライアンス要件の厳しい組織でも導入しやすい。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の不足**: 公式ドキュメント、CLIメッセージ、および組み込みプロンプト・ルールは英語が基本であり、日本語の標準ローカライズは提供されていない。
* **小規模・探索的タスクでの手続きコスト**: 厳格なドキュメント生成と承認ゲートを前提としているため、プロトタイピングや試行錯誤の段階では `express` や `poc` を使わないとオーバーヘッドを感じやすい。
* **LLMトークン消費量の増加**: マルチエージェントによるレビュー・計画・ドキュメント生成ループを回すため、単純なチャット補完に比べてLLMのAPIコストやトークン消費量が増大する傾向がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース** | 無料 | MIT-0 ライセンスで提供され、すべての機能・プロファイル・プラグイン機構を利用可能 |

* **課金体系**: ツール自体は完全無料（ただし、連携して動作させるAIコーディングハーネスや基盤LLMのAPI利用料は別途発生する）
* **無料トライアル**: オープンソースのため該当なし

## **9. 導入実績・事例**

* **導入企業**: 特定の個別企業名による公式の導入事例一覧は公開されていない。ただし、AWS公式ブログでのAI-DLC手法の提唱を背景に、GitHub上でスター数6,600以上・フォーク数1,200以上（2026年12月時点）を獲得しており、国内外のソフトウェア開発チームやSIer、エンタープライズ企業での検証・導入が進んでいる。
* **対象業界**: ソフトウェア開発全般、特に金融・エンタープライズシステム・クラウドネイティブ開発など品質とトレーサビリティが重視される領域。

## **10. サポート体制**

* **ドキュメント**: [GitHub Pages 公式ドキュメントサイト](https://awslabs.github.io/aidlc-workflows/) およびリポジトリ内 `docs/` に、User Guide、Harness Engineer Guide、Developer Reference が体系的に整備されている。
* **コミュニティ**: GitHub Issues や Discussions、Pull Requests によるオープンソースコミュニティでの活発な議論とフィードバック。
* **公式サポート**: AWS Labs によるオープンソースプロジェクトとしてのメンテナンス（プレビュー版の毎日ビルドと定期的な安定版リリースを実施。有償の個別エンタープライズSLAサポートは提供されていない）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部公開用のREST/GraphQL APIは持たず、ローカルCLI（`aidlc`）および各AIハーネスのスキル・フック・設定ファイルを介して連携する。
* **外部サービス連携**: Claude Code、Kiro IDE、Kiro CLI、Codex CLI、Cursor、OpenCode、GitHub Copilot、Amazon Bedrock（プロバイダー設定支援）、Git / GitHub（ブランチ連携・AIDA Issueレビュー自動化・マルチリポジトリ同期）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code / Cursor / Kiro** | ◎ | ネイティブハーネスとしてファーストクラスでサポートされており、`aidlc config` 1コマンドで全機能が動作する | ハーネス側のアップデートに追従するため定期的な `aidlc update` が推奨される |
| **Codex CLI / OpenCode / GitHub Copilot** | ◎ | 公式ハーネス統合が提供されており、統一されたワークフローと承認ゲートを利用可能 | ハーネス固有の起動コマンド（Codex CLI は `$aidlc`）や信頼設定の違いに注意が必要 |
| **マルチリポジトリ構成 (Microservices / IaC)** | ◎ | v2.12.0 以降の `repos.json` と Unit 分割機能により、複数リポジトリにまたがる計画とチーム並行実装に対応 | チーム全員が v2.12 以降の互換バージョンを利用する必要がある |
| **レガシー / 既存コードベース** | ◯ | Reverse Engineering ステージにより既存コードを解析してから設計・実装へ進めることが可能 | 大規模リポジトリでは初期解析に時間とトークンを要する |

## **12. セキュリティとコンプライアンス**

* **認証**: AI-DLC 自体はクラウドアカウントや認証を持たず、各AIコーディングハーネスおよびLLMプロバイダー（Amazon Bedrock、Anthropic、OpenAI 等）の認証機構に依存する。
* **データ管理**: 状態ファイル（`aidlc-state.md`）、設計書（`aidlc-docs/`）、監査ログはすべてローカルのワークスペースおよびGitリポジトリ内で管理される。また、リリースバイナリには SLSA 来歴証明（Provenance）やチェックサム検証などのサプライチェーンセキュリティ対策が施されている。
* **準拠規格**: ツール自体に対する SOC2 や ISO27001 などの第三者認証の記載は公式サイトにない（MIT-0 のローカル実行ツールであるため、利用するLLMプロバイダーやハーネスのコンプライアンス準拠状況に依存する）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 専用GUIを持たず、普段使い慣れたIDEやCLI（Claude Code、Cursor、Kiro等）のチャット画面上で `/aidlc` コマンドから操作できる。質問駆動型のインタラクションと明確な承認ゲートにより、次に何を決定すべきかが直感的に把握しやすい。
* **学習コスト**: `express` や `bugfix` プロファイルから始めれば導入初日から利用でき、学習コストは低い。一方で、カスタムルール・センサー・独自プラグインを設計するハーネスエンジニアリング領域をフル活用するには一定の学習が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 作業の規模や不確実性に応じてプロファイルを使い分ける（小規模修正は `/aidlc express` や `/aidlc bugfix`、本番機能開発は `/aidlc feature`）。
  * `aidlc config` で生成される設定やカスタムルール・ナレッジ（`memory/`）をGitで共有し、チーム全体の品質基準を統一する。
  * 環境トラブル時はまず `aidlc doctor` を実行してハーネスやフックの整合性を確認する。
* **陥りやすい罠 (Antipatterns)**:
  * 小さな変更に対してもデフォルトのまま重いプロファイル（30ステージ等）を適用し、開発速度を落としてしまうこと。
  * 承認ゲートの内容を精査せずに機械的に承認（Rubber-stamping）し、AIの誤った設計判断を見逃すこと。
  * `dist/` やプロジェクト内の生成済みランタイムファイルを直接手動編集すること（再設定時に上書きされるため、必ず `core/` やプラグイン・ルール層で管理する）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/softwaredevelopment`, `r/ClaudeCode`, `r/AIProductManagers` 等）、GitHub、技術ブログ
* **総合評価**: 主要BtoBレビューサイト（G2、Capterra等）への登録はないが、GitHub上では6,600以上のスターを獲得しており、開発者コミュニティで高い注目を集めている。
* **ポジティブな評価**:
  * 「無秩序な Vibe Coding を脱却し、コード生成前に要件定義と設計を固める仕様駆動開発（SDD）を自然に強制できる点が優れている」
  * 「特定のAIエディタに縛られず、Claude Code や Cursor、Copilot などを横断して同じルールエンジンを使えるのが実用的」
  * 「ワークフロープロファイル（`express` や `poc` 等）の導入により、小規模タスクでの過剰な手続きを回避できるようになった」
* **ネガティブな評価 / 改善要望**:
  * 「厳格な事前計画と承認ゲートが、探索的なプロトタイピングや小規模な個人開発では官僚的（重厚）に感じられることがある」
  * 「マルチエージェントのレビューループと詳細なドキュメント生成を多用すると、LLMのトークン消費量とコストが急速に膨らむ」
  * 「AIの生成スピードに対して、人間が承認ゲートの出力を正しくレビューし続ける運用負荷への懸念がある」
* **特徴的なユースケース**:
  * シニアエンジニアやテックリードが、AIエージェントを複数人の開発チームのように統率し、設計書と監査ログを残しながら大規模機能の実装を高速化する用途で活用されている。

## **16. 直近半年のアップデート情報**

* **2026-12-09 (v2.12.0)**: マルチリポジトリ間のチーム開発に対応し、Inception完了後に複数チーム・メンバーがUnit単位で独立実装・マージし、リード側で統合ビルドを実行可能になった。プラグインのテンプレート配布や各ハーネス（Kiro CLI v3、OpenCode 2.3等）の互換性も強化。
* **2026-11-25 (v2.11.5)**: 自然言語での計画承認応答の柔軟化、複数ステージにまたがる未解決レビュー指摘の一括表示、バージョン間のプロジェクト保護機能を改善。
* **2026-11-13 (v2.11.4)**: Kiro IDE と Kiro CLI (v3) を `--harness kiro` へ統合（従来の Kiro CLI V2 は `--harness kiro-v2` へ整理）。Kiro環境での承認プロンプト削減を実施。
* **2026-10-08 (v2.11.0)**: エンジン主導の計画承認、計画変更時の完了済みUnit作業の保持、軽量なスコープデフォルト、権限プロンプトの大幅削減を導入。
* **2026-09-24 (v2.10.0)**: 会話認識型の AIDA（Issueレビュー自動化）ワークフロー、Constructionフェーズでの人間による復旧・制御強化、単一プロジェクト内でのマルチハーネス共存に対応。
* **2026-09-15 (v2.9.0)**: Classic スコープの儀式モデル、コミット来歴（Commit Provenance）、Intent のアーカイブ機能、ネイティブプレビューリリースチャンネルを導入。
* **2026-04-20**: AI-DLC Workflows 2.0 (Preview) のリリース。自己修正機能と検証プロセスが強化された。

(出典: [GitHub Releases](https://github.com/awslabs/aidlc-workflows/releases) / [CHANGELOG.md](https://github.com/awslabs/aidlc-workflows/blob/main/CHANGELOG.md) )

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | AI-DLC Workflows | cc-sdd | Spec Kit | OpenSpec | TAKT |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | ライフサイクル管理 | ◎<br><small>5フェーズ・33ステージ</small> | ◯<br><small>仕様駆動フェーズ</small> | ◯<br><small>仕様・計画・タスク</small> | ◯<br><small>仕様と変更提案管理</small> | ◯<br><small>マルチエージェント協調</small> |
| **適応性** | プロファイル切替 | ◎<br><small>11プロファイル・適応型</small> | △<br><small>固定テンプレート中心</small> | △<br><small>標準フロー中心</small> | △<br><small>変更規模に応じた運用</small> | ◯<br><small>ワークフロー定義可</small> |
| **品質保証** | 承認ゲート・監査ログ | ◎<br><small>HITLゲート・145イベント</small> | ◯<br><small>各工程での確認</small> | ◯<br><small>チェックリスト検証</small> | ◯<br><small>仕様差分レビュー</small> | ◯<br><small>エージェント間レビュー</small> |
| **汎用性** | マルチハーネス対応 | ◎<br><small>7系統にネイティブ対応</small> | ◎<br><small>主要AIツールに対応</small> | ◯<br><small>主要エージェント対応</small> | ◯<br><small>主要エージェント対応</small> | ◯<br><small>主要CLI/IDE対応</small> |
| **チーム開発** | 複数リポジトリ協調 | ◎<br><small>Unit分割・分散実装</small> | △<br><small>単一リポジトリ想定</small> | △<br><small>単一リポジトリ想定</small> | ◯<br><small>仕様共有で協調可能</small> | △<br><small>単一環境での協調中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **AI-DLC Workflows** | AWS Labs製の構造化・適応型ライフサイクルエンジン | 5フェーズ33ステージ、11プロファイル、145イベント監査ログ、マルチリポジトリ協調 | 英語ベースで小規模タスクには重厚になりやすい | エンタープライズ品質の統制やチーム分散開発を求める場合 |
| **cc-sdd** | Kiro風の仕様駆動開発を他エージェントへ展開するツール | 導入がシンプルで仕様駆動開発の概念を取り入れやすい | 大規模な監査機構やマルチリポジトリ協調機能は限定的 | 手軽に仕様駆動開発（SDD）のワークフローを始めたい場合 |
| **Spec Kit** | GitHub製の仕様駆動開発（SDD）ツールキット | GitHubエコシステムとの親和性が高く、構造化された仕様作成が容易 | 複雑なライフサイクル制御や細かなプロファイル切替は少ない | GitHub Copilot等を中心にシンプルな仕様駆動開発を行う場合 |
| **OpenSpec** | 軽量な仕様管理と変更提案に特化したSDDツール | 既存コードへの変更提案（Delta管理）が直感的で導入障壁が低い | 運用フェーズや高度なガードポリシー機能は持たない | 既存プロジェクトで仕様と実装のズレを手軽に防ぎたい場合 |
| **TAKT** | 複数のAIエージェントをオーケストレーションする基盤 | エージェント同士の役割分担や並列実行の柔軟性が高い | ライフサイクル全体の監査証跡や固定プロファイル体系は異なる | 複数エージェントの協調・並列タスク実行を重視する場合 |

## **18. 総評**

* **総合的な評価**:
  * AI-DLC Workflows は、単なるプロンプトテンプレート集から、ネイティブCLIエンジン・コンパイル済みステージグラフ・自動検証センサー・145イベント監査ログを備えた本格的な「ハーネス中立のAI開発ライフサイクル基盤」へと進化している。特に v2.12.0 におけるマルチリポジトリ間のチーム開発対応や11種類のプロファイル設計は、現場の実用性とエンタープライズ水準のガバナンスを高い次元で両立している。
* **推奨されるチームやプロジェクト**:
  * Claude Code、Cursor、Kiro、GitHub Copilot などの異なるAIツールが混在する開発組織、設計のトレーサビリティや品質ゲートを重視する中〜大規模プロジェクト、複数チームで協調開発を行うエンタープライズ開発チーム。
* **選択時のポイント**:
  * 個人で素早く試作を行いたい場合は `express` や `poc` プロファイル、あるいはより軽量な OpenSpec 等が適しているが、要件定義から設計・実装・テスト・運用までを一貫した統制下で自動化したい場合、AI-DLC Workflows は最有力な選択肢となる。
