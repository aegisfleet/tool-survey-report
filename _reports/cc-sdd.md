---
title: cc-sdd 調査レポート
tool_name: cc-sdd
tool_reading: シーシーエスディーディー
category: AI開発ワークフロー
developer: gotalab
official_site: https://github.com/gotalab/cc-sdd
date: '2026-03-09'
last_updated: '2026-12-31'
tags:
  - AI
  - エージェント
  - オープンソース
  - 自動化
  - 開発者ツール
description: AIコーディングエージェントに仕様書駆動開発（SDD）とAgent Skillsによる自律実装ワークフローを導入するCLIハーネス。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - 開発チーム
  latest_highlight: 2026年9月にv3.1.0をリリースし、Devin Local/CLIのベータ対応、Antigravityの.agents/skills移行、レビュー方式設定、ベトナム語対応を追加
  update_frequency: 中
evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 6
      reason: Claude Code、Codex、Cursor、Copilot、Devin Local/CLI、OpenCode、Gemini CLI、Antigravityの8プラットフォームにAgent Skills（17スキル）で対応
    - point: 5
      reason: 境界ファースト設計と独立サブエージェント（実装・レビュー・デバッグ）による自律実装ワークフローを提供
    - point: 4
      reason: MITライセンスの完全無料OSSで14言語に対応し、導入もnpxコマンド1つで容易
  minus_points:
    - point: -2
      reason: Devin・Antigravity・Cursor・Copilot・OpenCode・Gemini CLIはベータ扱いで、ホスト側の仕様変更やサブエージェント制約の影響を受けやすい
  summary: 既存のAIコーディングツールに境界ファーストの仕様書駆動開発と自律実装を後付けできる、実用的で拡張性の高いオープンソースのSDDハーネス。
links:
  github: https://github.com/gotalab/cc-sdd
  codewiki: https://codewiki.google/github.com/gotalab/cc-sdd
  deepwiki: https://deepwiki.com/gotalab/cc-sdd
relationships:
  related_tools:
    - Kiro
    - AI-DLC Workflows
    - Plannotator
    - icm-architect
    - Superpowers
    - OpenSpec
    - Spec Kit
---

# **cc-sdd 調査レポート**

## **1. 基本情報**

* **ツール名**: cc-sdd
* **ツールの読み方**: シーシーエスディーディー
* **開発元**: gotalab
* **公式サイト**: [https://github.com/gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)
* **関連リンク**:
  * GitHub: [https://github.com/gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)
  * CodeWiki: [https://codewiki.google/github.com/gotalab/cc-sdd](https://codewiki.google/github.com/gotalab/cc-sdd)
  * DeepWiki: [https://deepwiki.com/gotalab/cc-sdd](https://deepwiki.com/gotalab/cc-sdd)
  * npm: [https://www.npmjs.com/package/cc-sdd](https://www.npmjs.com/package/cc-sdd)
* **カテゴリ**: AI開発ワークフロー
* **概要**: cc-sddは、Claude CodeやCodex、Cursor、GitHub Copilot、Devin Local/CLIをはじめとする8つのAIコーディングエージェントに対して、構造化された「仕様書駆動開発（Spec-Driven Development）」と長時間の自律実装ワークフローを導入するオープンソースのCLIハーネスです。Kiro IDEにインスパイアされたアプローチを採用しており、17個のAgent Skillsを各エージェントにインストールすることで、発見（Discovery）から要件定義、設計、タスク分解、TDDベースの実装・レビューまでを一貫管理できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIエージェントに漠然とした指示を出すことで生じる手戻り、コンテキストの喪失、仕様とコードの乖離、ドキュメントの散在を削減します。コードを唯一の真実（Source of Truth）としつつ、仕様をモジュール間の「契約（Contract）」として明示することで、人間とエージェントが安全に並列作業できる基盤を提供します。
* **想定利用者**: AIコーディングツールを日常的に利用しているソフトウェアエンジニア、要件定義から実装・検証までを体系的に管理したい開発チーム。
* **利用シーン**:
  * 新規機能（グリーンフィールド）のスコープ整理（`/kiro-discovery`）から要件定義・設計・タスク分解・自律実装までの一貫推進
  * 大規模な構想を依存関係のウェーブ（wave）ごとに複数仕様へ分割するバッチ生成（`/kiro-spec-batch`）
  * 既存コードベース（ブラウンフィールド）のギャップ分析と機能強化
  * チーム内でのAIを活用した開発プロセス・承認ゲートの標準化とテンプレート化

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者"]
    A["アイデアや要望を入力"]
    D["仕様書・境界をレビューして承認"]
    G["最終結果と検証レポートを確認"]
  end
  subgraph Controller["AIエージェント (Skillsコントローラー)"]
    B["Discoveryで方針を振り分け"]
    C["要件・設計・タスク仕様を生成"]
    E["タスク単位で実装・レビューを統括"]
  end
  subgraph Workers["サブエージェント (実装・レビュー・デバッグ)"]
    F["TDD実装・独立レビュー・自己修正を実行"]
  end
  subgraph Repo["ローカルリポジトリ (.kiro / コード)"]
    H["仕様書とソースコード・テストを更新"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> H
  H --> G
```

* **代表的な流れ**: 開発者がアイデアを入力すると、AIエージェント上のcc-sddスキルが `/kiro-discovery` で方針を整理し、要件・設計・タスクの仕様書を生成します。開発者がフェーズゲートで仕様と境界を承認した後は、`/kiro-impl` がネイティブサブエージェント（非対応ホストではインラインフォールバック）を使ってTDD実装・独立レビュー・必要時のデバッグを反復実行し、結果をローカルリポジトリに反映します。

## **3. 主要機能**

* **Agent Skillsモード（17スキル構成）**: `v3.0.0`以降、プロンプトベースではなくオンデマンド読み込み（Progressive Disclosure）に対応した17個の再利用可能なAgent Skillsとしてワークフローを提供します。
* **Discoveryによるルーティング (`/kiro-discovery`)**: 新規依頼を「既存仕様の拡張」「仕様なしの直接実装」「単一の新規仕様作成」「複数仕様への分解」「複合分解」に振り分け、`brief.md` や `roadmap.md` を生成します。
* **境界ファースト設計（Boundary-first Spec Discipline）**: `design.md` にファイル構造計画（File Structure Plan）を含め、各タスクに `_Boundary:_` と `_Depends:_` アノテーションを付与することで、並列実装時の競合や責務重複を防ぎます。
* **複数仕様のバッチ生成 (`/kiro-spec-batch`)**: ロードマップに基づいて依存関係ウェーブごとに複数の仕様書を並列生成（ネイティブサブエージェント対応環境）し、仕様間の整合性レビュー（cross-spec review）を実施します。`v3.1.0`ではフェーズ承認とタスクレビューを保持したまま部分仕様を再開可能になりました。
* **長時間の自律実装 (`/kiro-impl`)**: 承認された `tasks.md` を制御プレーンとして、1イテレーション1タスクの単位でフィーチャーフラグ下のTDD（RED → GREEN）実装、独立レビュー、ブロック時の自動デバッグを実行します。`v3.1.0`で明示的なレビュー方式の指定にも対応しました。
* **補助プロトコルスキル (`kiro-review`, `kiro-debug`, `kiro-verify-completion`)**: 仕様準拠・境界適合を検証する敵対的レビュー手順、根本原因優先のデバッグ手順、完了宣言前のFresh Evidenceゲートを提供します。
* **プロジェクトメモリ（Steering）**: `/kiro-steering` および `/kiro-steering-custom` により、セッションをまたいでプロジェクトのアーキテクチャ、規約、標準をAIに共有します。
* **クロスエージェント対応（8プラットフォーム）**: Claude Code（安定版）、Codex（安定版）、Cursor（ベータ）、GitHub Copilot（ベータ）、Devin Local/CLI（ベータ）、OpenCode（ベータ）、Gemini CLI（ベータ）、Antigravity（ベータ）に対応します。従来のWindsurf/Cascade向けフラグは移行用として維持（非推奨）されています。
* **チーム共通テンプレート・多言語対応**: `.kiro/settings/templates/` と `rules/` をカスタマイズ可能。英語・日本語・繁體中文・ベトナム語（`v3.1.0`追加）など計14言語をサポートします。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのCLIインストーラー＆Markdown/Agent Skillsハーネス構成です。バックエンドサーバーや外部データベースは一切持たず、対象リポジトリ内にスキル定義・ルール・テンプレート・仕様書（`.kiro/`）を配置して、ホストとなるAIコーディングエージェント上で直接動作します。
* **主要コンポーネントとデータフロー**:
  * **CLIインストーラー (`npx cc-sdd@latest`)**: 指定されたエージェントと出力言語に応じて、17個のスキルファイル、共有ルール、テンプレート、および `AGENTS.md` クイックスタートを対象ディレクトリへ展開します。`v3.0.1`以降、パストラバーサル入力やシンボリックリンク経由の書き込みを拒否するパス安全性強化が施されています。
  * **仕様書ディレクトリ (`.kiro/`)**: `steering/`（プロジェクトメモリ）、`settings/`（テンプレートとルール）、`specs/`（`brief.md`, `roadmap.md`, `requirements.md`, `design.md`, `tasks.md`, `spec.json`）を格納し、すべてのフェーズ状態と学習メモ（`## Implementation Notes`）をローカルファイルで永続化します。
  * **動的ディスパッチ（コントローラー / ワーカー）**: レガシーの `--claude-agent` のように事前定義された静的サブエージェントファイル（`.claude/agents/kiro/`）に依存せず、`/kiro-impl` スキル自身がホストのサブエージェント起動ツールを用いて、タスクごとに新規の実装担当・レビュー担当・デバッグ担当コンテキストを動的に起動します。

```mermaid
flowchart TB
  subgraph CLI_Layer["CLIインストーラー (ローカル実行)"]
    Installer["npx cc-sdd@latest"]
  end
  subgraph Config_Layer["プロジェクト内設定 (.kiro / エージェント固有パス)"]
    Skills["Agent Skills 17種<br>(.claude / .agents / .devin 等)"]
    Settings[".kiro/settings/<br>(templates / rules)"]
    Specs[".kiro/specs/<br>(brief / roadmap / req / design / tasks)"]
    Steering[".kiro/steering/<br>(プロジェクトメモリ)"]
  end
  subgraph Runtime_Layer["AIコーディングエージェント実行環境"]
    Host["コントローラー<br>(/kiro-discovery / /kiro-spec-batch / /kiro-impl)"]
    Impl["実装ワーカー<br>(TDD: RED -> GREEN)"]
    Rev["レビューワーカー<br>(kiro-review)"]
    Dbg["デバッグワーカー<br>(kiro-debug)"]
    Gate["完了検証ゲート<br>(kiro-verify-completion)"]
  end
  Installer -->|"レンダリング展開"| Skills
  Installer -->|"初期配置"| Settings
  Skills --> Host
  Settings --> Host
  Steering --> Host
  Host -->|"契約・状態の読み書き"| Specs
  Host -->|"タスク委譲"| Impl
  Impl -->|"差分・テスト結果"| Rev
  Rev -->|"差戻し・ブロック"| Dbg
  Dbg -->|"原因分析・修正計画"| Impl
  Rev -->|"承認"| Gate
  Gate -->|"VERIFIED"| Specs
```

* **特筆すべき要素技術**:
  * **オンデマンド読み込み（Progressive Disclosure）**: 必要なスキルのみを段階的に読み込むことで、エージェントのコンテキストウィンドウ消費を抑えます。
  * **フォールバック機構**: 原生サブエージェントが利用できない、またはセッションポリシーで無効化されているホストでは、同一コンテキスト内でレビュー手順を適用するインラインフォールバックへ自動的に切り替わります。
  * **Kiro互換の仕様フォーマット**: Kiro IDEの仕様書フォーマットと互換性を保ち、ツール間でのポータビリティを確保しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js環境（`npx` コマンドが利用可能であること）
  * 対象とするAIコーディングエージェント（Claude Code, Codex, Cursor, GitHub Copilot, Devin Local/CLI, OpenCode, Gemini CLI, Antigravityのいずれか）
  * cc-sdd自体のアカウント登録やクレジットカード登録は不要
* **インストール/導入**:
  プロジェクトのルートディレクトリで以下のコマンドを実行します。

  ```bash
  # デフォルト（Claude Code Skills・英語）
  npx cc-sdd@latest

  # Codex Skills・日本語
  npx cc-sdd@latest --codex-skills --lang ja

  # Cursor IDE Skills（ベータ）・日本語
  npx cc-sdd@latest --cursor-skills --lang ja

  # GitHub Copilot Skills（ベータ）
  npx cc-sdd@latest --copilot-skills --lang ja

  # Devin Local / CLI Skills（ベータ）
  npx cc-sdd@latest --devin --lang ja

  # Antigravity Skills（ベータ）
  npx cc-sdd@latest --antigravity --lang ja

  # 変更内容の事前確認（ドライラン）とカスタムディレクトリ指定
  npx cc-sdd@latest --dry-run --kiro-dir docs
  ```

* **初期設定**:
  * 既存プロジェクトにカスタマイズ済みの `.kiro/settings/` や旧 `.agent/skills/`（Antigravity旧パス）・`.windsurf/skills/`（Cascade旧パス）がある場合は、空のステージングディレクトリで一度レンダリングして差分を確認・マージすることが推奨されています。
  * チーム固有のルールやドキュメント構造は `.kiro/settings/templates/` および `.kiro/settings/rules/` で編集します。
* **クイックスタート**:
  導入後、AIエージェントのチャットやCLIから以下のコマンドで開発を開始します（Codexでは `$kiro-*`、レガシーCascadeでは `@kiro-*` を使用）。

  ```text
  /kiro-discovery <作りたい機能や課題のアイデア>
  ```

  1つの新規仕様を作る場合は、`kiro-spec-init` → `kiro-spec-requirements` → `kiro-spec-design` → `kiro-spec-tasks` → `kiro-impl` → `kiro-validate-impl` の順に進めます。

## **6. 特徴・強み (Pros)**

* **既存開発環境の維持と高いポータビリティ**: 使い慣れたClaude CodeやCodex、Cursorなどの環境を維持したまま、境界ファーストの仕様書駆動開発を導入できます。Kiro IDEとも仕様書互換性があります。
* **独立サブエージェントによる品質保証**: 実装・レビュー・デバッグのコンテキストを分離し、さらに `kiro-verify-completion` ゲートで根拠付き検証を行ってからタスク完了とする規律が組み込まれています。
* **柔軟なカスタマイズ性**: PRDスタイルの要件定義、API/DBスキーマ、承認ゲート、JIRA連携など、プロジェクト固有のルールをテンプレートで自由に定義可能です。
* **多言語と完全無料のオープンソース**: MITライセンスの完全無料で利用でき、日本語を含む14言語のドキュメント出力をサポートしています。

## **7. 弱み・注意点 (Cons)**

* **ホストツールの仕様変更・互換性への依存**: 各AIエディタやCLIのスキル配置先やサブエージェントAPIに依存するため、ホスト側のアップデートで設定や移行作業（例: Antigravityの `.agent/skills` → `.agents/skills`）が発生することがあります。
* **ベータ統合の検証範囲**: 安定版はClaude CodeとCodexの2つで、Cursor・Copilot・Devin Local/CLI・OpenCode・Gemini CLI・Antigravityはベータ扱いです。公式リリースノートでも、認証後のDevinタスク実行や各ホストでの完全無人の独立レビューループは未検証であると明記されています。
* **初期導入とレビュー運用の学習コスト**: スキル体系やフェーズゲートの概念を理解し、人間が仕様書を適切にレビューする運用文化を定着させるまで一定の習熟が必要です。
* **サポート体制と日本語対応**: OSSのためSLA付きの公式サポートはありません。日本語ドキュメントや `--lang ja` のテンプレート出力は充実していますが、Issueや一部技術リファレンスは英語中心です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース** | 無料 | MITライセンス。すべてのスキル・テンプレート・CLI機能を無料で利用可能 |

* **課金体系**: cc-sdd自体は完全無料です。連携して使用するAIコーディングツール（Claude Code, Cursor, GitHub Copilot, Devin等）やLLM APIの利用料は別途発生します。
* **無料トライアル**: オープンソースのため該当なし（即時無料利用可能）。

## **9. 導入実績・事例**

* **導入企業**: オープンソースプロジェクトのため、公式な法人導入企業リストは公開されていません。
* **導入事例**: 個人開発者や小規模チームによる導入・運用ノウハウが、Zenn（「Kiroの仕様書駆動開発プロセスをClaude Codeで徹底的に再現した」）やSpeaker Deck（「Claude Codeは仕様駆動の夢を見ない」）などで共有されています。
* **対象業界**: Web/SaaS開発、受託開発、プロダクト開発チームなど、AIコーディングエージェントを活用するソフトウェア開発全般で利用されています。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内に詳細なガイド群（Skill Reference、Command Reference、Customization Guide、Spec-Driven Guide、Why cc-sdd?、Agent Compatibility、Migration Guide）が英語・日本語（一部ガイド）・繁體中文で整備されています。
* **コミュニティ**: GitHubのIssuesやPull Requestsを通じて、バグ報告・新エージェント追加・機能改善が活発に行われています。
* **公式サポート**: オープンソースプロジェクトのため、メール・チャット・電話によるSLA付き公式サポート窓口はありません。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: ツール自体はCLIとローカルMarkdownファイルで完結するため、Web APIは提供していません。
* **外部サービス連携**:
  * **対応AIコーディングエージェント（8種）**: Claude Code、Codex、Cursor、GitHub Copilot、Devin Local / Devin CLI、OpenCode、Gemini CLI、Antigravity
  * **レガシー移行対象**: Windsurf / Cascade（非推奨・移行用）、Qwen Code（レガシーコマンド）
  * **互換エコシステム**: Kiro IDEの仕様書フォーマットと互換性があり、`.kiro/specs/` の資産を相互に活用しやすい構成です。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code / Codex** | ◎ | 安定版（Stable）としてファーストクラス対応。ネイティブサブエージェントによる独立実装・レビューが利用しやすい | ホスト側のツール権限やセッション設定に依存 |
| **Cursor / Copilot / Devin Local・CLI / OpenCode / Gemini CLI / Antigravity** | ◯ | 17スキルを一括導入可能（ベータ対応） | サーフェス（IDE/CLI/Cloud）ごとにサブエージェント可否や配置先が異なる |
| **Node.js環境全般** | ◎ | `npx cc-sdd@latest` で即座に実行でき、言語・フレームワークを問わずプロジェクトへ適用可能 | Node.jsランタイムが必要 |
| **Windows / Linux / macOS** | ◯ | `v3.0.0`でCRLFフロントマターの解決に対応し、クロスプラットフォームで動作 | パス長やシンボリックリンク制限、旧配置パスとの重複に注意 |

## **12. セキュリティとコンプライアンス**

* **認証**: cc-sdd自体にアカウント・ログイン・APIキー管理機構はありません。利用するAIコーディングエージェント側の認証に依存します。
* **データ管理**: ソースコードや仕様書を外部サーバーへ送信するテレメトリ等は備えておらず、すべての成果物はローカルの `.kiro/` ディレクトリと各エージェントのローカル設定ディレクトリに保存されます。LLMへ送信されるコンテキストの取り扱いは、利用するAIエージェントやプロバイダーの規約に準じます。また `v3.0.1` で、マニフェスト・テンプレート由来のパス検証を強化し、パストラバーサル入力やシンボリックリンク経由の書き込みを拒否（fail-closed）するよう改善されています。
* **準拠規格**: オープンソースソフトウェアであり、ISO 27001・SOC 2・ISMAP等の第三者セキュリティ認証は取得していません。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: GUIを持たないCLI・チャット統合型のシンプルな体験です。`npx` で導入した後は、普段使っているAIエディタやCLI上で `/kiro-discovery` や `/kiro-impl` などのスキルを呼び出すだけで完結します。
* **学習コスト**: 「何から始めればよいか迷ったら `/kiro-discovery` を叩く」という導線が明確に設計されており、日本語ガイドも完備されているため導入のハードルは低めです。ただし、境界設計やタスク分解の質を高めるには仕様書駆動開発の基礎理解が役立ちます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **`/kiro-discovery` を起点にする**: いきなり仕様書やコードを書かせず、まず規模と既存仕様への影響を判定して「単一仕様」「複数仕様」「直接実装」を振り分ける。
  * **境界ファーストと段階的承認**: `design.md` のFile Structure Planと `tasks.md` の `_Boundary:_` / `_Depends:_` を人間がレビュー・承認した上で、`/kiro-impl` による自律実装へ進める。
  * **独立コンテキストの維持**: 並列で別機能やPRを進める場合は、同一作業ディレクトリでの競合を避けるためGit worktree等でファイル編集を分離する。
  * **アップグレード時のステージング検証**: AntigravityやDevinへの移行時は、空のディレクトリへ一度レンダリングして既存カスタマイズや重複スキル名を照合してから反映する。
* **陥りやすい罠 (Antipatterns)**:
  * **生成仕様書の無確認承認**: AIが生成した要件・設計を読まずに承認して実装に進むと、大規模な手戻りの原因になる。
  * **`--overwrite=force` の安易な使用**: 複数エージェントで `.agents/skills/` を共有している環境では、他エージェント向けの同名スキルを上書きしてしまう恐れがある。
  * **インラインレビューと独立レビューの混同**: サブエージェント非対応環境でインラインフォールバックが走った場合、独立したレビューコンテキストでの検証と同等と誤認しないよう注意する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHubリポジトリ（スター約3,824・フォーク287、2026年12月時点）、Zenn記事、Speaker Deck登壇資料（※G2、Capterra、ITreviewに単独製品のレビュー登録なし）
* **総合評価**: GitHubで3,800以上のスターを獲得し、前回調査時（約2,800スター）から着実に支持を拡大しています。
* **ポジティブな評価**:
  * 「Claude Codeのような優秀なCLIツールに、仕様書駆動という『欠けていたピース』を補完してくれる実用的なツール」
  * 「一度テンプレートを整えれば、どのAIエディタやCLIを使っても統一された品質の仕様書とコード出力を得やすい」
  * 「`v3.0`以降のAgent Skills化と `/kiro-discovery`・`/kiro-impl` により、設計から自律実装・レビューまでの流れが格段に整理された」
* **ネガティブな評価 / 改善要望**:
  * ホストとなるAIツール側のアップデートやサブエージェント機能の有無によって、動作や導入パス（`.agent/skills` と `.agents/skills` の違いなど）の調整が必要になる点。
  * 小さな修正タスクにも厳格な仕様書フローを適用すると、かえって手順やトークン消費が過剰になりやすい点（`/kiro-discovery` での適切な振り分けが前提）。
  * 出力品質は利用するLLMやエージェント本体の性能に依存する点。
* **特徴的なユースケース**:
  * 大規模リファクタリング前に既存実装とのギャップ分析（`validate-gap`）を行い、安全に設計・移行タスクを分解する運用。
  * 複数リポジトリ・複数エージェント（Claude CodeとCodexなど）間で `.kiro/specs/` を共有して開発プロセスを統一する運用。

## **16. 直近半年のアップデート情報**

* **2026-09-23**: `v3.1.0` リリース。Devin Local / CLI 向けのベータSkillsターゲット（`--devin` / `--devin-skills`）を追加し、従来の `--windsurf` / `--windsurf-skills` を移行用・非推奨化。Antigravityの新規導入先を `.agents/skills` に変更。Skillsモードの実装で明示的なレビュー方式の指定に対応し、`/kiro-spec-batch` でフェーズ承認・タスクレビューを保持した部分仕様の再開を改善。さらにベトナム語（`vi`）を追加し14言語対応を達成。
* **2026-04-14**: `v3.0.2` リリース。Codexエージェント向けの `spec-reviewer` テンプレートに不足していた `description` フィールドを追加し、cross-spec reviewが正常に機能するよう修正。また方針に合わなくなったREADMEの外部書籍参照を削除。
* **2026-04-11**: `v3.0.1` リリース。マニフェスト・テンプレート由来のパス検証を強化し、パストラバーサルやシンボリックリンク経由の書き込みを拒否（Path safety hardening）。Claude Code Skillsの `kiro-impl` テンプレートの文字化け（`→`）を修正。
* **2026-04-10**: `v3.0.0` メジャーアップデート。Agent Skillsモードを8つのサポート対象プラットフォームの主要ワークフローとして導入。新しいエントリーポイント（`/kiro-discovery`, `/kiro-spec-batch`, `/kiro-impl`）の追加と、外部Ralph Loop依存を廃止したネイティブサブエージェント主導の自律実装への刷新。
* **2026-02-02**: `v2.1.1` リリース。OpenCodeエージェントのスラッシュコマンド修正およびvitest v4へのセキュリティ更新。
* **2026-02-01**: `v2.1.0` リリース。OpenCodeサポートを追加し、推奨モデル定義を更新。
* **2026-01-08**: `v2.0.5` リリース。ギリシャ語（`el`）を追加し、13言語対応に拡大。

(出典: [GitHub Releases](https://github.com/gotalab/cc-sdd/releases) / [CHANGELOG.md](https://github.com/gotalab/cc-sdd/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | cc-sdd | Kiro | AI-DLC Workflows | OpenSpec | Spec Kit |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 仕様書駆動ワークフロー | ◎<br><small>17スキルで一貫管理</small> | ◎<br><small>IDE/CLIネイティブ統合</small> | ◎<br><small>5フェーズ・33ステージ</small> | ◯<br><small>軽量な仕様・変更管理</small> | ◎<br><small>仕様から実装まで統合</small> |
| **環境** | マルチエージェント対応 | ◎<br><small>8種に統一スキル展開</small> | △<br><small>専用IDE/CLI/Web中心</small> | ◎<br><small>主要6環境を単一コアで対応</small> | ◎<br><small>20以上のツールに対応</small> | ◯<br><small>主要エージェント対応</small> |
| **統制・品質** | 承認ゲート・監査性 | ◯<br><small>フェーズ承認と完了検証</small> | ◯<br><small>スペック承認フロー</small> | ◎<br><small>145イベント監査ログ</small> | △<br><small>軽量重視</small> | ◯<br><small>仕様ベースの検証</small> |
| **自律性** | サブエージェント自律実装 | ◎<br><small>実装/レビュー/デバッグ分離</small> | ◎<br><small>CLI V3・自律タスク実行</small> | ◯<br><small>ゲート・センサー付き自律</small> | △<br><small>仕様管理が主</small> | ◯<br><small>ワークフロー自動化</small> |
| **非機能要件** | 日本語対応 | ◎<br><small>14言語・日本語ガイド充実</small> | △<br><small>英語中心</small> | △<br><small>公式日本語プロンプト未提供</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |
| **コスト** | 利用料金 | ◎<br><small>完全無料 (MIT)</small> | △<br><small>無料枠あり/クレジット制</small> | ◎<br><small>完全無料 (MIT-0)</small> | ◎<br><small>完全無料 (OSS)</small> | ◎<br><small>完全無料 (OSS)</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **cc-sdd** | 既存AIツール用のSDDハーネス（Agent Skills） | 境界ファースト設計、自律実装・レビュー分離、14言語対応、Kiro互換、無料 | ホスト依存のベータ機能あり、公式サポートなし | 普段のAIエディタ・CLIを維持しつつ日本語対応のSDDと自律実装を導入したい場合 |
| **Kiro** | AWS発のSDD特化AIネイティブIDE/CLI/Web | 専用環境での一貫体験、CLI V3・クレジットプーリング、SOC2/HIPAA等のエンタープライズ基準 | 英語中心、クレジット制サブスクリプション | AWS基盤の信頼性や専用IDE・ブラウザ環境を含めて統合導入したい場合 |
| **AI-DLC Workflows** | AWS Labs発の承認ゲート付き開発ライフサイクル基盤 | 145イベントの監査ログ、マルチリポジトリ・Unit分割、厳格なHITL統制 | 日本語非対応、小規模タスクでは重厚になりやすい | 監査証跡やコンプライアンス統制が必須のエンタープライズ開発チーム |
| **OpenSpec** | 軽量な仕様・変更管理フレームワーク | 20以上のアシスタントに対応し導入負荷が非常に低い | 深い自律実装オーケストレーションや監査機能は限定的 | まずは最小限のルールで仕様とコードのズレを防ぎたい場合 |
| **Spec Kit** | GitHub発の仕様駆動開発ツールキット | GitHubエコシステムとの親和性、仕様からの直接生成アプローチ | 英語中心、独自スキルカスタマイズ性はcc-sddと方向性が異なる | GitHub CopilotやGitHub中心のワークフローでSDDを試したい場合 |

## **18. 総評**

* **総合的な評価**:
  * cc-sddは、AIコーディングにおける「場当たり的な実装」から脱却するための、非常に実用的なオープンソースSDDハーネスです。`v3.0`でのAgent Skills刷新と、`v3.1.0`でのDevin Local/CLI対応・レビュー方式設定・Antigravity移行対応により、マルチエージェント時代の開発制御プレーンとして着実に成熟しています。
* **推奨されるチームやプロジェクト**:
  * 既存のClaude CodeやCodex、Cursor、Copilotなどの環境を手放さずに仕様書駆動開発を導入したい個人開発者や開発チーム、日本語ドキュメントとテンプレートを活用して開発プロセスを標準化したい日本国内の組織。
* **選択時のポイント**:
  * 厳格な監査ログやエンタープライズ統制を求める場合は「AI-DLC Workflows」、専用IDEとAWS基準のセキュリティ基盤を一括採用したい場合は「Kiro」、より軽量に始めたい場合は「OpenSpec」が有力な比較対象となります。cc-sddを導入する場合は、まず安定版のClaude Code / Codex環境で `/kiro-discovery` から試し、人間が仕様書と境界をレビューする運用を定着させることが成功の鍵です。
