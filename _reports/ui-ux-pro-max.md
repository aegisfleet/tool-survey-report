---
title: UI UX Pro Max 調査レポート
tool_name: UI UX Pro Max
tool_reading: ユーアイ・ユーエックス プロマックス
category: エージェントスキル集
developer: NextLevelBuilder
official_site: https://www.uupm.cc/
date: '2026-12-26'
last_updated: '2026-12-26'
tags:
  - AI
  - オープンソース
  - エージェント
  - 開発者ツール
  - コーディング支援
  - Python
description: 80種のUIスタイルや194の業種別推論ルール・カラーパレット、22技術スタック向け指針をローカルBM25検索でAIコーディングエージェントへ提供するオープンソースのデザインインテリジェンス・スキル
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - フロントエンド開発者
    - UI/UXデザイナー
    - AIコーディングエージェント利用者
  latest_highlight: 2026年8月にv2.15.0でBM25検索とカタログ来歴検証を大幅刷新し、12月まで短縮Hex色検索やCLI更新制御の改善を継続
  update_frequency: 高
evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 6
      reason: 80種のUIスタイル、194の業種別推論ルール・カラーパレット、141のUXガイドライン、22技術スタック対応という充実したデザイン知識ベース
    - point: 5
      reason: Claude Code、Cursor、Windsurf、GitHub Copilot、Antigravity、Codex CLIなど20種以上のAIコーディングアシスタントに統一CLIで導入可能
    - point: 4
      reason: Python 3標準ライブラリのみで動作するオフライン完結型BM25検索・推論エンジンと、W3C DTCG・CSS変数・MASTER.mdによる設計永続化
    - point: 4
      reason: 日本語を含む13言語のREADMEとIME入力安全ガイドライン、RTL対応など国際化への配慮が充実
  minus_points:
    - point: -3
      reason: スキルデータや推論出力の本文は英語主体であり、日本語UI向けフォントやデザイン文脈ではプロンプト側の調整が必要
    - point: -2
      reason: 有料のPremium版が全面刷新のため新規受付を一時停止中で、画像アセット生成やブランドデザイン機能の利用再開時期が未定
  summary: AIが生成するUIの画一化や品質ムラを、ローカル検索可能な体系的デザイン知識と決定論的推論ルールで解消する実用性の高いエージェントスキル基盤
links:
  github: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
videos:
  youtube: https://youtu.be/ZTmcRZuljRw
  youtube_shorts: https://youtu.be/3i918BjcXq8
relationships:
  related_tools:
    - Impeccable
    - Stitch Skills
    - design.md
    - Modern Web Guidance
    - Agent Skills
---

# **UI UX Pro Max 調査レポート**

## **1. 基本情報**

* **ツール名**: UI UX Pro Max (`nextlevelbuilder/ui-ux-pro-max-skill`)
* **ツールの読み方**: ユーアイ・ユーエックス プロマックス
* **開発元**: NextLevelBuilder
* **公式サイト**: [https://www.uupm.cc/](https://www.uupm.cc/)
* **関連リンク**:
  * GitHub: [https://github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
  * npm (CLI): [https://www.npmjs.com/package/ui-ux-pro-max-cli](https://www.npmjs.com/package/ui-ux-pro-max-cli)
  * 日本語README: [README.ja.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.ja.md)
* **カテゴリ**: エージェントスキル集
* **概要**: UI UX Pro Max は、複数のプラットフォーム・フレームワークでプロフェッショナルなUI/UXを構築するためのデザインインテリジェンスを提供するオープンソース（MITライセンス）のAIエージェントスキルである。80種の検索可能なUIスタイル、194の業種別カラーパレットと推論ルール、74組のフォントペアリング、141のUXガイドラインを内蔵し、Python 3標準ライブラリ製のローカルBM25検索エンジンを通じてClaude Code、Cursor、GitHub Copilot、AntigravityなどのAIコーディングアシスタントに構造化されたデザインシステムを供給する。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIコーディングエージェントにUI実装を依頼すると、紫やピンクのグラデーションを多用するような画一的デザイン、コントラスト不足、アクセシビリティ違反、フレームワーク世代の混在といった品質低下が起きやすい。本ツールは、業種・プロダクト特性に応じた設計ルールとアンチパターンをAIが自律検索できる形で提供することで、デザインの一貫性と実装品質を底上げする。
* **想定利用者**: フロントエンド開発者、フルスタックエンジニア、UI/UXデザイナー、デザインシステム担当者、AIコーディングエージェントを活用するプロダクト開発チーム。
* **利用シーン**:
  * SaaSやフィンテック、ヘルスケア、ECサイトなどのランディングページ・ダッシュボードをAIエージェントに一から設計・実装させる
  * 既存のReact・Next.js・Vue・SwiftUIアプリに対し、既存コンポーネント構造とビジネスロジックを保ったまま新しいテーマとセマンティックトークンを段階適用する
  * チーム全体で共通参照できる `design-system/<project>/MASTER.md` や W3C Design Tokens（`tokens.json`）、CSS変数（`tokens.css`）を自動生成・永続化する
  * RTL（アラビア語・ヘブライ語・ペルシャ語等）対応UIや、日本語などのIME変換中におけるEnter誤送信を防ぐアクセシブルなフォーム実装を検証する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["UI実装・リテーマ要件を指示"]
    F["生成UIとチェックリストを確認"]
  end
  subgraph Agent["AIコーディングエージェント"]
    B["ui-ux-pro-maxスキルを自動起動"]
    E["コード生成と配信前検証を実施"]
  end
  subgraph LocalEngine["ローカル検索・推論エンジン"]
    C["BM25並列検索 (5ドメイン)"]
    D["推論ルール適用と設計書出力"]
  end
  subgraph Project["ローカルプロジェクト"]
    G["MASTER.md・tokens・preview保存"]
  end
  A --> B
  B --> C
  C --> D
  D --> G
  D --> E
  G --> E
  E --> F
```

* **代表的な流れ**: ユーザーがAIコーディングエージェントに自然言語でUI要件を伝えると、エージェントが `ui-ux-pro-max` スキルを起動し、ローカルのPythonスクリプトで5ドメインの並列BM25検索と推論ルール評価を実行する。生成されたデザインシステム（必要に応じて `MASTER.md` や `tokens.json` / `tokens.css` / `preview.html` に永続化）をもとにコード実装と配信前チェックリスト検証を行い、ユーザーが最終確認する。

## **3. 主要機能**

* **インテリジェント・デザインシステム生成**: プロジェクト要件からランディングページ構成、UIスタイル、カラーパレット、タイポグラフィ、エフェクト、避けるべきアンチパターン、配信前チェックリストを一括生成する。
* **80種の検索可能なUIスタイル・カタログ**: アクティブ51種・補足29種（および非推奨リダイレクト9種）で構成され、Glassmorphism、Claymorphism、Minimalism、Bento Grid、Soft UI Evolution、AI-Native UIに加え、Fluent 2・Shopify Polaris・Adobe Spectrum・Apple Native Experienceなどの公式デザインシステムを収録する。
* **194の業種別推論ルールとカラーパレット**: Tech/SaaS、金融、医療、EC、クリエイティブ、ライフスタイル、新興技術など194のプロダクト種別に1対1で対応したカラーパレットと意思決定ルールを提供する。
* **タイポグラフィと承認済みGoogle Fontsカタログ**: 74組の厳選フォントペアリングに加え、ライセンス確認済みの1,934種のGoogle Fonts（レビュー除外8種を明示）と、105行のアイコン指針（1,512種のPhosphor Icons上流マニフェストで検証）を備える。
* **22技術スタック対応の世代識別検索**: HTML+Tailwind、React、Next.js、shadcn/ui、Vue、Nuxt.js、Nuxt UI、Angular、Laravel、Svelte、Astro、Three.js、SwiftUI、Jetpack Compose、React Native、Flutter、JavaFX、WPF、WinUI 3、Avalonia、Uno Platform、UWPに対応し、明示的に旧バージョンを指定しない限り現行世代の指針を返す。
* **141のUXガイドラインとレスポンシブ・耐障害性設計**: アクセシビリティ（コントラスト・フォーカス・ARIA）、見出しの自然な折り返し、長大トークンやチップ/バッジの溢れ対策、中断可能なマイクロインタラクション、Web地図、フォームエラー処理、IME安全なEnterショートカットを網羅する。
* **デザインシステム永続化（Master + Overrides）とトークン出力**: `--persist` で `design-system/<project>/MASTER.md` とページ別差分 `pages/<page>.md` を生成でき、`--preview` で静的HTMLプレビュー、`--tokens dtcg` でW3C Design Tokens JSON、`--tokens css` でCSS変数を出力する。
* **RTL互換性フィルタ（`--rtl`）**: スタイルおよびプロダクトの全レコードに `full`・`partial`・`caveats` のRTL互換レベルを付与し、アラビア語・ヘブライ語・ペルシャ語・ウルドゥー語向けUIの適切な設計抽出を支援する。
* **25種のチャート推奨と34種のランディングページパターン**: ダッシュボードや分析UIに適したチャート選定指針と、視覚スタイルとは分離されたランディングページ構成パターンを提供する。
* **統一CLI（`uipro`）によるマルチエージェント導入**: 単一コマンドでプロジェクト単位またはグローバル単位に20種以上のAIコーディングアシスタントへ導入・更新・ドライラン・アンインストールできる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 完全ローカルファースト・オフライン完結型のCLIおよびPython検索スクリプト群である。外部SaaSやクラウドAPIへ設計クエリを送信せず、リポジトリ／パッケージに同梱されたCSV・JSONデータセットに対してローカル環境でBM25検索とルール評価を実行する。
* **主要コンポーネントとデータフロー**:
  * **データ層 (`src/ui-ux-pro-max/data/`)**: `styles.csv`、`colors.csv`、`products.csv`、`landing.csv`、`typography.csv`、`ui-reasoning.csv`、`ux-guidelines.csv`、`charts.csv`、`icons.csv`、`motion.csv`、`app-interface.csv`、`react-performance.csv`、`stacks/` 配下の技術スタック別指針、さらに来歴検証用 `data-provenance.json` / `catalog-summary.json` を保持する。
  * **検索・推論層 (`src/ui-ux-pro-max/scripts/`)**: `search.py` をエントリーポイントに、`core.py`（BM25検索・クエリ書き換え・タイポ回復・世代判定）、`design_system.py`（5ドメイン並列検索と意思決定ルール適用）、`reasoning_contract.py`（推論契約）、`preview.py`（静的HTMLプレビュー生成）、`validate_data.py`（オフライン整合性検証）で構成される。
  * **配布・統合層 (`cli/`・`.claude-plugin/`・`.agents/`)**: npmパッケージ `ui-ux-pro-max-cli`（コマンド名 `uipro`）およびClaude Marketplace / `.agents/plugins/marketplace.json` を通じ、各AIアシスタント所定のスキルディレクトリ（`.claude/skills/`、`.cursor/skills/`、`.agents/skills/`、`.github/skills/` 等）にテンプレートと検索資産を配置する。

```mermaid
flowchart TD
  subgraph Input_Layer["入力・エージェント層"]
    U["ユーザープロンプト"]
    AI["AIコーディングアシスタント<br>(Claude Code・Cursor・Copilot等)"]
  end
  subgraph CLI_Layer["導入・配布層"]
    CLI["uipro CLI<br>(ui-ux-pro-max-cli)"]
  end
  subgraph Engine_Layer["ローカルPython検索・推論エンジン"]
    SP["search.py (エントリーポイント)"]
    BM25["core.py (BM25検索・世代判定・RTLフィルタ)"]
    DS["design_system.py (5ドメイン統合推論)"]
    PV["preview.py (プレビューHTML生成)"]
  end
  subgraph Data_Layer["構造化デザインデータ層 (CSV / JSON)"]
    CSV1["styles / colors / products / landing"]
    CSV2["typography / ux-guidelines / charts / icons"]
    CSV3["stacks (22技術スタック指針)"]
    PROV["data-provenance / catalog-summary"]
  end
  subgraph Output_Layer["出力・永続化層"]
    OUT["MASTER.md / pages/*.md"]
    TOK["tokens.json (DTCG) / tokens.css"]
    PREV["preview.html"]
  end
  CLI -->|"スキル資産を配置"| AI
  U --> AI
  AI -->|"検索クエリ実行"| SP
  SP --> BM25
  SP --> DS
  CSV1 --> BM25
  CSV2 --> BM25
  CSV3 --> BM25
  PROV --> DS
  BM25 --> DS
  DS --> PV
  DS --> OUT
  DS --> TOK
  PV --> PREV
  OUT -->|"設計トークン・規約を参照"| AI
```

* **特筆すべき要素技術**:
  * **ゼロ依存Python 3 BM25エンジン**: 外部pipパッケージのインストールもネットワーク通信も行わず、Python 3標準ライブラリのみで動作するため再現性と安全性が高い。
  * **Fail-Closed来歴検証と隔離リフレッシュ**: 通常のCI・PR検証はネットワーク非依存でスナップショットハッシュと件数検証を実行する。Google Fonts APIやPhosphorパッケージの最新取得は読み取り専用の定期ワークフロー（`refresh-catalogs.yml`）に隔離され、自動コミットや自動PR作成は行わずレビュー用アーティファクトとして出力される。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Python 3.x**（標準ライブラリのみ使用。追加のpipパッケージ不要）
  * **Node.js / npm**（CLI経由で導入する場合。Claude MarketplaceやGitHub CLIを使う場合は不要）
  * **対応AIコーディングアシスタント**（Claude Code、Cursor、Windsurf、GitHub Copilot、Antigravity、Codex CLIなど）
  * アカウント登録・クレジットカード登録は不要（オープンソースのBasic版）。
* **インストール/導入**:

  ```bash
  # 方法1: CLIで導入（推奨）
  npm install -g ui-ux-pro-max-cli
  cd /path/to/your/project
  uipro init --ai claude      # Claude Code
  uipro init --ai cursor      # Cursor
  uipro init --ai copilot     # GitHub Copilot
  uipro init --ai antigravity # Antigravity
  uipro init --ai codex       # Codex CLI

  # 全プロジェクトで使う場合（グローバル導入）
  uipro init --ai claude --global
  ```

  ```bash
  # 方法2: GitHub CLI で導入
  gh skill install nextlevelbuilder/ui-ux-pro-max-skill .claude/skills/ui-ux-pro-max
  ```

  Claude Codeのマーケットプレイスから直接導入する場合:

  ```text
  /plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
  /plugin install ui-ux-pro-max@ui-ux-pro-max-skill
  ```

* **初期設定**:
  * APIキーや環境変数の設定は不要。`uipro init --dry-run` で書き込み予定ファイルを確認でき、更新時は `uipro update`（または `--global`）を実行する。
  * 注意: 旧パッケージ名 `uipro-cli` は古いため使用せず、`ui-ux-pro-max-cli` を使用する。
* **クイックスタート**:
  * Skill Mode対応アシスタントでは「Build a landing page for my SaaS product」のように自然言語でUI実装を依頼すると自動発火する。
  * Workflow Mode（Kiro、Roo Code、KiloCode）では `/ui-ux-pro-max` スラッシュコマンドで明示的に呼び出す。
  * 検索スクリプトを直接試す場合:

  ```bash
  python3 .claude/skills/ui-ux-pro-max/scripts/search.py "fintech dashboard" --design-system --persist --preview --tokens dtcg -p "MyFintech"
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的な網羅性と構造化品質**: 80種のUIスタイル、194の業種別推論ルール・カラーパレット、74組のフォントペア、141のUXガイドライン、22技術スタック対応を単一リポジトリに集約しており、個人開発から業務ダッシュボード、モバイル／デスクトップアプリまで幅広く対応する。
* **幅広いマルチエージェント互換性**: Claude Code、Cursor、Windsurf、GitHub Copilot、Antigravity、Codex CLI、Gemini CLI、Kiro、Roo Code、Amazon Q Developerなど20種以上のAIツールに統一CLIで導入でき、特定ベンダーへのロックインがない。
* **完全オフライン・ゼロ依存の堅牢な設計**: Python 3標準ライブラリのみでBM25検索・推論が完結し、外部APIキー不要でデータ送信リスクが低い。`MASTER.md`・`tokens.json`（W3C DTCG）・`tokens.css` による設計の永続化と既存アプリへの安全なリテーマ手順も整備されている。
* **コミュニティの規模と極めて活発な保守**: GitHubスター約17.1万（2026年12月時点）・MITライセンスで、v2.15.0以降もほぼ連日コミットが続けられている。来歴管理や90ケースの評価コーパスを備えた品質ゲートにより、検索精度とデータの鮮度が継続的に改善されている。
* **国際化・アクセシビリティへのきめ細かい配慮**: 日本語を含む13言語のREADME、RTLレイアウトのフィルタリング（`--rtl`）、さらに日本語・中国語・韓国語入力で頻発するIME変換中Enter誤送信への対策ガイド（`docs/ime-composition.md`）を備えている。

## **7. 弱み・注意点 (Cons)**

* **データセット・出力本文の英語主体**: READMEは日本語（`README.ja.md`）を含む13言語で用意されているが、検索対象のCSVデータ、推論ルール、フォントペアリング（Google Fonts中心）、生成される `MASTER.md` やチェックリスト本文は英語主体である。日本語UIにおける可読性・和文フォント選定・文字組みはプロンプト側で補う必要がある。
* **ブラウザ上の自動ビジュアル検証・静的Lintエンジンは非同梱**: 配信前チェックリストや静的 `preview.html` 生成は提供されるが、実行中アプリのスクリーンショット監査やSARIF形式のCIゲートを行う機能は本体の標準機能に含まれない。
* **Premium版の一時停止**: 公式サイト（`uupm.cc`）によると、ブランドアイデンティティ・ロゴ・CIP・画像アセット生成などを含むPremium版は製品をゼロから再構築するため新規受付が一時停止されており、再開時期は未定（TBA）である。
* **Claude Code等で出力トークン上限に達する可能性**: 大規模なデザインシステム生成や一括リテーマを単一ターンで指示すると、モデル側の出力トークン上限エラーが発生する場合がある。公式トラブルシューティングでは作業の分割と段階的なファイル書き出しを推奨している。
* **AIエージェントによるソフトウェア自動インストールの抑止方針**: Python 3.x が未導入の環境では、エージェント側が自動インストールせずユーザー自身による導入を要求する設計となっているため、事前準備が必要。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Basic版（OSS）** | 無料 | MITライセンスの完全オープンソース。80種のUIスタイル、194の推論ルール・カラーパレット、BM25検索エンジン、22技術スタック対応、CLIおよび全設計データを利用可能 |
| **Premium版** | 新規受付一時停止中（再開時期TBA） | 公式サイト（`uupm.cc`）にて全面刷新のため新規サブスクリプション受付を一時停止中。既存契約者には未使用期間の日割り返金と期間終了までのAPI/MCPアクセス継続、再開時の優先アクセス・割引が案内されている。予定領域はマルチモーダル推論、リアルタイム設計差分、拡張MCP連携、ブランド・ロゴ・CIP・バナー・スライド等の生成 |

* **課金体系**: Basic版は完全無料（PayPalによる任意の寄付窓口あり）。Premium版はサブスクリプション型で提供されていたが、2026年12月時点では新規価格表は非公開となっている。
* **無料トライアル**: Basic版自体が無期限・制限なしの無料オープンソースとして利用可能。

## **9. 導入実績・事例**

* **導入企業**: 公式サイトやREADME上に特定企業の導入事例一覧は公開されていない。
* **導入事例**: 公開されているコミュニティ提供例として、社内運用ダッシュボードに対し `search.py "internal operations dashboard" --design-system --density 8 --motion 3 --variance 4` の出力のみを適用してリデザインしたBefore/After事例がREADMEに掲載されている。また、GitHubスター171,669件・フォーク17,859件（2026年12月時点）と、AIコーディングエージェント向けデザインスキルとして極めて広い採用・活用がうかがえる。
* **対象業界**: SaaS・Webアプリ開発、フィンテック、ヘルスケア、EC、クリエイティブ・ポートフォリオ、エンタープライズ向けデスクトップ業務アプリ開発まで幅広い領域で利用されている。

## **10. サポート体制**

* **ドキュメント**: GitHub上の詳細な [README.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md) および [README.ja.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.ja.md)（計13言語）、コントリビューター向けの `CLAUDE.md`・`CONTRIBUTING.md`、IME入力ガイド `docs/ime-composition.md`、セキュリティポリシー `SECURITY.md` が整備されている。
* **コミュニティ**: GitHub Issues / Pull Requests を中心に活発な開発・議論が行われている。また、RedditやZenn・Qiita等の技術コミュニティでも導入事例や活用ノウハウが多数共有されている。
* **公式サポート**: Basic版（OSS）はコミュニティベースのGitHubサポートが中心（SLA付きの専用窓口なし）。脆弱性報告はGitHubのPrivate Vulnerability Reporting（Security Advisories）で受け付けており、5営業日以内の確認と確認後14日以内の修正・緩和スケジュール提示を目標としている。Premium版には優先サポートが含まれる予定と案内されている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部REST APIではなく、ローカル実行のPython CLI（`search.py`）およびnpmパッケージ（`ui-ux-pro-max-cli` / `uipro`）としてインターフェースを提供する。W3C Design Tokens JSON（`tokens.json`）やCSSカスタムプロパティ（`tokens.css`）を出力することで外部のデザインパイプラインと接続できる。なお、再構築中のPremium版では改善されたMCPおよびエージェント連携契約が予定されている。
* **外部サービス・AIツール連携**: Claude Code（マーケットプレイス対応）、Cursor、Windsurf、GitHub Copilot、Antigravity、Codex CLI、Gemini CLI、Kiro、Roo Code、KiloCode、Qoder、Trae、OpenCode、Continue、CodeBuddy、Droid (Factory)、Warp、Augment、CodeWhale、ZCode、Kimi Code、MiniMax Code、Amazon Q Developer、OpenClaw、AutoClaw、Google Fonts（カタログ更新ワークフロー経由）、Phosphor Icons（マニフェスト検証）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **HTML + Tailwind / React / Next.js / shadcn/ui** | ◎ | デフォルト対象かつ世代識別検索に対応し、Reactパフォーマンス指針やRSCセキュリティ基準まで収録 | 大規模リテーマ時は一括ではなくコンポーネント単位の適用が必要 |
| **Vue / Nuxt.js / Nuxt UI / Svelte / Astro / Angular** | ◎ | いずれも公式の専用スタック指針を内蔵し、現行世代と旧世代（例: Svelte 4）を分離して検索可能 | プロジェクト固有のコンポーネント設計は別途指示が必要 |
| **SwiftUI / Jetpack Compose / React Native / Flutter** | ◎ | モバイル向け専用スタック指針とMaterial 3 Expressive・Apple Native Experience等のスタイル体系を収録 | プラットフォーム最新のOS固有ガイドラインとの差分確認は推奨 |
| **JavaFX / WPF / WinUI 3 / Avalonia / Uno Platform / UWP** | ◯ | デスクトップ業務アプリ向けにも密度・権限・TableView等の専用指針を提供 | Web系スタックに比べるとコミュニティ事例・レビュー数は相対的に少なめ |
| **Laravel (Blade/Livewire/Inertia.js) / Three.js** | ◯ | サーバーサイド中心Webや3Dキャンバス操作（ポインタ→NDC補正等）の指針もカバー | 複雑な3Dシーン制作全体には姉妹スキル等の併用が向く |

## **12. セキュリティとコンプライアンス**

* **認証**: Basic版（OSS）はローカル完結で動作するため、アカウント認証・SSO・2段階認証は不要であり、APIキーの保管も発生しない。
* **データ管理**: 検索スクリプト（`search.py`等）はPython 3標準ライブラリのみで動作し、外部ネットワーク通信やテレメトリ送信を行わない。生成される `MASTER.md`・`tokens.json`・`preview.html` はすべてローカルの指定ディレクトリに保存され、既存ファイルは `--force` を指定しない限り上書きしない安全設計となっている。また、カタログの外部API取得（Google Fonts API）は読み取り専用のCIワークフローに隔離されている。
* **準拠規格**: クラウドSaaSではなくOSSスクリプト／静的データセットのため、ISO27001・SOC2・ISMAP等の組織向け認証取得は該当しない。ただし、公開されている `SECURITY.md` にて脆弱性のスコープ（CLIインストーラーや検索スクリプトでの任意コード実行、パストラバーサル、サプライチェーン問題）とPrivate Vulnerability Reportingによる開示フローを明確に規定している。なお、2026年12月にはMCP事前承認スコープのバンドルサーバー限定化や、React RSCセキュリティ下限バージョンの引き上げも実施されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 専用のGUI管理画面を持たず、AIコーディングアシスタントとの自然言語チャット、`/ui-ux-pro-max` スラッシュコマンド、および `uipro` / `search.py` のCLI操作で完結する。`--design-system` 出力はASCII表・Markdown・JSON・CSS・静的HTMLプレビュー（`preview.html`）から選択でき、特に `preview.html` によりトークン適用結果をブラウザで即座に視認できる。
* **学習コスト**: 基本導入は `npm install -g ui-ux-pro-max-cli` と `uipro init --ai <platform>` の2コマンドのみで非常に低い。一方、`--rtl`、`--density`/`--motion`/`--variance`、`--tokens`、`--persist` といった高度なオプションや `MASTER.md` + `pages/*.md` の階層運用を使いこなすには、READMEやプロンプト例を一読しておくことが望ましい。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * まず `MASTER.md` と `tokens.json` / `tokens.css` を `--persist --preview` 付きでプロジェクトに保存し、セッションをまたいでデザイン方針を一貫させる（ページ固有の差分のみ `pages/<page>.md` に切り出す）。
  * 既存アプリのリテーマでは「コンポーネント構造とビジネスロジックを維持し、既存のセマンティックトークンを再利用・更新しながら1コンポーネントずつハードコードスタイルを置き換える」と明示して指示する。
  * 旧バージョンのフレームワークを扱う場合は、プロンプトや検索クエリにメジャーバージョン（例: `Next.js 15` や `Svelte 4`）を明示して現行指針との混在を防ぐ。
  * 日本語UIでは、和文フォント指定と `docs/ime-composition.md` のIME安全パターンを組み合わせて検証する。
* **陥りやすい罠 (Antipatterns)**:
  * 古いnpmパッケージ `uipro-cli` をインストールしてしまうこと（最新の資産は `ui-ux-pro-max-cli` から配布される）。
  * 大きなプロジェクト全体のリデザインを単一の巨大プロンプトで実行し、AIアシスタント側の出力トークン上限に達してしまうこと。
  * スキルが生成する色・コントラスト・アクセシビリティ指針を鵜呑みにし、実際のブラウザ幅・テキスト拡大・ライト／ダークモード切替・キーボード操作の確認を省略すること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、GitHubリポジトリ、技術ブログ・コミュニティ解説（open-design.ai、skillscursor.com等）。※G2・Capterra・ITreviewには専用製品ページとしてのレビュー登録は確認できなかった（2026年12月時点）。
* **総合評価**: BtoB SaaSレビューサイトのスコアはないが、GitHubスター **171,669件**・フォーク **17,859件**（2026年12月時点）と、AIエージェントスキル領域ではトップクラスの支持を獲得している。
* **ポジティブな評価**:
  * BM25並列検索で業種に応じたカラーパレット・フォントペア・アンチパターンを自動抽出し、「AIっぽさ（generic-looking AI output）」や「taste drift（デザインのブレ）」を抑えられる点が高く評価されている（Redditより要約）。
  * 自動生成だけでなく、コントラスト比（WCAG）・タップ領域（44×44px等）・レスポンシブ・パフォーマンスのQA/QCレビュー基準として使うワークフローが実用的と好評である（Reddit / 技術コミュニティより要約）。
  * npm CLIとGitHubからの手軽な導入、およびReact・Vue・Tailwind・SwiftUI・Flutterなど20以上のスタック網羅性が支持されている（Reddit / 技術解説より要約）。
* **ネガティブな評価 / 改善要望**:
  * 大規模UI生成や複数ファイル更新時にClaude Code側の出力トークン上限エラー（`response exceeded the ... output token maximum`）に遭遇しやすく、作業分割が必要になる（公式Troubleshootingより）。
  * スキルデータやプロンプト指示が英語中心であり、日本語や特定ローカル市場向けのデザイン文脈では追加のプロンプト調整が必要になる（ドキュメント調査および一般的な英語スキル利用上の制約より）。
  * Premium版の新規受付が一時停止中であり、ブランドデザインや画像アセット生成まで一貫して使いたいユーザーには再ローンチ待ちの状態が続いている（`uupm.cc` より）。
* **特徴的なユースケース**:
  * 単なる新規LP生成にとどまらず、既存の業務ダッシュボードを `MASTER.md` と `--density` / `--motion` / `--variance` パラメータで体系的にリデザインする使い方や、AI生成フロントエンドの実装後レビュー用チェックリストとして組み込む運用が報告されている。

## **16. 直近半年のアップデート情報**

* **2026-12-25**: 短縮Hexカラーをパレットロールへ照合できるよう検索精度を改善。また、`uipro update` 時にインストール済みアシスタントのみを更新するようCLI動作を修正し、ギャラリープレビューのコントラスト可読性や中国語スクリプト明示時のフォントデフォルト優先処理も改善。
* **2026-12-24**: Reactスタック指針のRSCセキュリティ下限バージョンを `19.2.9` / `19.3.1` へ引き上げ。あわせてMCP事前承認をバンドルサーバーに限定し、必須データファイル欠落時に明示的エラーで失敗させるよう検索の安全性を強化。
* **2026-12-23**: グローバル導入時にターゲットディレクトリ内のアシスタントを自動検出するようCLIを改善。Three.jsのポインタ→NDC座標変換スニペットでのキャンバスオフセット補正や、実装チェックリスト表示の改善を実施。
* **2026-08-13**: **v2.15.0** をリリース。BM25ルーティング・クエリ書き換え・タイポ回復・キャッシュ安全性を全面刷新し、90ケースの評価コーパスを導入。現行世代と旧世代のフレームワーク指針を厳密に分離するルーティング、79種のスタイル体系（当時）、119のUXガイドライン・22スタック計1,260件の指針、1,934種の承認済みGoogle Fontsおよび1,512種のPhosphor Icons検証、Fail-Closed来歴管理と読み取り専用の定期更新ワークフローを追加。（その後、`main` ブランチでは80スタイル・194プロダクト種別・141 UXガイドラインへ拡張）
* **2026-08-12**: **v2.14.2** をリリース（v2.14.1からのバグ修正・安定化アップデート）。
* **2026-08-06**: **v2.14.0 / v2.14.1** をリリース。
* **2026-08-03**: **v2.13.0** をリリース。
* **2026-08-01**: **v2.12.0** をリリース。

（出典: [GitHub Releases](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/releases) / [Commit History (main)](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commits/main)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | UI UX Pro Max | Impeccable | Stitch Skills | Modern Web Guidance |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 業種別デザインシステム推論 | ◎<br><small>194業種ルール・80スタイルをBM25検索</small> | ◯<br><small>24コマンドでデザイン方向性を洗練</small> | ◯<br><small>Stitch MCP連携で生成</small> | ×<br><small>Web標準・API指針に特化</small> |
| **品質・検証** | 決定論的アンチパターン検出 | ◯<br><small>配信前チェックリスト・アンチパターン集</small> | ◎<br><small>Rust製エンジンで63種のAI Slopを検出</small> | ◯<br><small>AST検証付きReact/RN変換</small> | ◎<br><small>legacy-scan・Playwright検証基盤</small> |
| **設計永続化** | トークン・設計書出力 | ◎<br><small>MASTER.md・DTCG JSON・CSS・HTMLプレビュー</small> | ◯<br><small>デザイン語彙・設定管理に対応</small> | ◎<br><small>DESIGN.md・SITE.mdを生成</small> | △<br><small>ガイド適用が中心</small> |
| **対応範囲** | 技術スタック網羅性 | ◎<br><small>Web/Mobile/Desktop計22スタック</small> | ◯<br><small>Webフロントエンド中心</small> | ◯<br><small>React/RN/Angular中心</small> | ◯<br><small>モダンWeb標準全般</small> |
| **導入・運用** | マルチエージェント対応 | ◎<br><small>20種以上のAIツールにCLI導入</small> | ◎<br><small>18種以上の主要AIハーネス対応</small> | ◯<br><small>主要Agent Skills準拠ツール</small> | ◎<br><small>主要エージェントへワンコマンド導入</small> |
| **非機能要件** | オフライン完結・認証不要 | ◎<br><small>Python標準ライブラリのみ・APIキー不要</small> | ◎<br><small>ローカルRustエンジンでオフライン動作</small> | △<br><small>Google Stitch MCP認証が必要</small> | ◎<br><small>ローカルBM25+ベクトル検索</small> |
| **非機能要件** | 国際化・日本語関連配慮 | ◯<br><small>13言語README・RTL・IME安全指針</small> | △<br><small>英語主体で日本語整備は限定的</small> | △<br><small>英語主体で日本語情報は限定的</small> | △<br><small>英語ドキュメント中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **UI UX Pro Max** | ローカルBM25検索と194業種ルールでUI設計を体系化するOSSスキル | 圧倒的なスタイル・業種・スタック網羅性、オフライン完結、トークン／プレビュー出力、IME/RTL対応 | 出力本文が英語主体、自動ビジュアル監査やSARIF CIゲートは非同梱 | 幅広いWeb・モバイル・デスクトップ技術で一貫したデザインシステムとトークンを素早く構築したい場合 |
| **Impeccable** | 24種のデザインコマンドとRust製AI Slop検出エンジンを備えたスキル＆CLI | 63種の決定的ルールによる高速Lint、SARIFによるCI統合、Liveモード・Chrome拡張での対話的改善 | 業種別カラーパレットや22スタック横断のテンプレート検索は本ツールほど広くない | 既存Web UIの「AIっぽさ」を自動検出し、ブラウザ検証・CIゲートまで含めて品質を引き上げたい場合 |
| **Stitch Skills** | Google Stitch MCPと直結したデザイン生成・コード変換スキル集 | Stitchの生成能力とAST検証付きReact/React Native変換、DESIGN.md/SITE.mdによる統制 | Google Stitch MCPサーバーと認証の事前構築が必須 | すでにGoogle Stitch / Google Cloudエコシステムを利用し、デザイン生成から実装まで一貫自動化したい場合 |
| **Modern Web Guidance** | Chrome・Edge・Firefox・MDN共同推進のWeb標準ガイドスキル | ブラウザベンダー公式品質の203ガイド、超高速ハイブリッド検索、legacy-scan検証 | ビジュアルデザインやカラーパレット・タイポグラフィ選定は対象外 | 見た目よりも最新Web標準API、アクセシビリティ、パフォーマンス、陳腐化コードのモダナイズを重視する場合 |

## **18. 総評**

* **総合的な評価**:
  * UI UX Pro Max は、AIコーディングエージェントが苦手とする「業種に合った視覚設計の選定」「一貫したデザインシステムの維持」「アクセシビリティとレスポンシブ品質の担保」を、外部API不要のローカルBM25検索エンジンと膨大な構造化データで解決する、完成度の高いオープンソース・スキル基盤である。MITライセンス・Python標準ライブラリのみで動作し、20種以上のAIコーディングツールと22の技術スタックに対応している点も実務導入のハードルを大きく下げている。データ本文が英語主体である点やPremium版の一時停止という制約はあるものの、総合スコア **84/100** と高く評価できる。
* **推奨されるチームやプロジェクト**:
  * 専任デザイナーが常駐していないスタートアップや受託開発チーム、複数のAIコーディングツール（Claude Code、Cursor、GitHub Copilot、Antigravity等）を併用するエンジニアリング組織。
  * WebだけでなくReact Native、Flutter、SwiftUI、Jetpack Compose、WPF/WinUI/JavaFXなど多様なプラットフォームでUIを横断開発するチーム。
  * 既存フロントエンドに対して `MASTER.md`・`tokens.json`（W3C DTCG）・`tokens.css` ベースで段階的にデザインシステムを導入・刷新したいプロジェクト。
* **選択時のポイント**:
  * 「どの業種・スタイル・色・フォント・スタック指針を使うべきか」を設計初期から素早く導き出したいなら **UI UX Pro Max** が第一候補となる。一方で、実装済みUIの「AI Slop」検出やブラウザ上のライブ修正・CI統合を重視するなら **Impeccable**、最新ブラウザ標準APIへの準拠やレガシーHTML/CSS/JSのモダナイズを重視するなら **Modern Web Guidance** との併用が極めて効果的である。
