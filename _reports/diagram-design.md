---
title: "Diagram Design 調査レポート"
tool_name: "Diagram Design"
tool_reading: "ダイアグラム・デザイン"
category: "UI/UX/作図"
developer: "Cathryn Lavery (LittleMight)"
official_site: "https://diagramdesign.dev"
date: "2026-12-03"
last_updated: "2026-12-03"
tags:
  - "オープンソース"
  - "AIエージェント"
  - "開発者ツール"
  - "作図ツール"
  - "SVG"
description: "Claude Code、Codex、Cursor、GitHub CopilotなどのAIエージェント向けに、ブランドカラーに適合した54種類のエディトリアル品質HTML+SVG図表を生成するオープンソースのエージェントスキル"

quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料"
  target_users:
    - "開発者"
    - "テクニカルライター"
    - "デザイナー"
  latest_highlight: "2026年12月にv2.6.192を公開（stdio MCPサーバー、パケット構造図・手順図追加、バグ報告支援スクリプトなど）"
  update_frequency: "高"

evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 5
      reason: "54種類の図表タイプと4pxグリッド・1アクセントカラーによる高いエディトリアル品質"
    - point: 4
      reason: "Claude Code、Codex、Cursor、GitHub Copilotなど主要AIエージェントへの幅広い対応とネイティブプラグイン提供"
    - point: 4
      reason: "MITライセンスのOSSで完全無料、ローカル完結（ゼロサーバー・ゼロテレメトリ）"
    - point: 3
      reason: "既存図（draw.io、Mermaid、Excalidraw、PlantUML）の再描画インポートとCI自動検証機能"
    - point: 3
      reason: "極めて活発な開発・更新（v2.6.x系で継続的な機能追加と幾何・コントラスト検証の強化）"
  minus_points:
    - point: -3
      reason: "生成物は自己完結型HTML/SVGであり、draw.io等のようなGUIでの手動ドラッグ編集には非対応"
    - point: -2
      reason: "UI・ドキュメントは英語中心（ただしCJKフォントフォールバックや日本語プロンプトには対応）"
    - point: -2
      reason: "PNG/PDFエクスポートやレンダリング確認にはPlaywrightとChromiumの追加セットアップが必要"
  summary: "AIエージェントに洗練されたエディトリアル品質のHTML/SVG図表を描かせるための強力なオープンソーススキル。GUI手動編集はできないものの、ブランド適合やCI検証、既存図の再描画まで備えた完成度の高いツール。"

links:
  github: "https://github.com/cathrynlavery/diagram-design"
  documentation: "https://cathrynlavery.github.io/diagram-design/"

relationships:
  related_tools:
    - "Agent Skills"
    - "draw.io (diagrams.net)"
    - "oh-my-mermaid"
    - "Flint"
    - "design.md"
---

# **Diagram Design 調査レポート**

## **1. 基本情報**

* **ツール名**: Diagram Design
* **ツールの読み方**: ダイアグラム・デザイン
* **開発元**: Cathryn Lavery (LittleMight)
* **公式サイト**: [https://diagramdesign.dev](https://diagramdesign.dev)
* **関連リンク**:
  * GitHub: [https://github.com/cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
  * ライブギャラリー: [https://cathrynlavery.github.io/diagram-design/](https://cathrynlavery.github.io/diagram-design/)
* **カテゴリ**: UI/UX/作図
* **概要**: Diagram Designは、Claude Code、Codex、Cursor、GitHub Copilot、Factory Droid、Qoder、PiなどのAIコーディングエージェント向けに設計されたオープンソースのエージェントスキル（Agent Skill）およびプラグインです。AIが生成しがちな画一的な図表（いわゆる「Mermaid slop」）を排し、4pxグリッド・1pxヘアライン・影なし・1アクセントカラーという一貫したエディトリアルデザインシステムに基づき、54種類の図表を単一の自己完結型HTML + インラインSVGファイルとして生成します。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIにシステム構成図やフローチャートを依頼した際に、汎用的な角丸ボックスや読みにくい自動レイアウトの図が出力され、結局Figma等で30分以上かけて手直ししなければならないという課題を解決します。また、既存のdraw.ioやMermaid等の図表を、公開記事やスライド向けの洗練されたブランドデザインへ統一・再描画する手間を削減します。
* **想定利用者**: 技術ブログやドキュメントを作成するソフトウェアエンジニア、テクニカルライター、プロダクトマネージャー、および複数クライアントのブランドに合わせた図表を作成するコンサルタントやデザイナー。
* **利用シーン**:
  * **技術ブログ・設計ドキュメントの図解作成**: 自然言語でシステム構成やシーケンスを指示し、Webサイトやブログ記事のカラー・フォントに一致したHTML/SVG図表を即座に生成する。
  * **既存図表のリデザイン**: リポジトリ内のMermaidブロックや`.drawio`、`.excalidraw`、PlantUMLファイルを読み込み、プレゼン資料（16:9）やエグゼクティブ向けに情報量を調整して再描画する。
  * **Gitリポジトリでの図表品質維持**: CI（GitHub Actions）やMCPサーバーを通じて、図表内のラベル重なり・クリッピング・WCAGコントラスト比の違反を自動検知する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["自然言語で図表やブランドURLを指示"]
    F["生成されたHTML・SVGを確認"]
  end
  subgraph Agent["AIエージェント"]
    B["SKILL.mdと該当タイプ参照を読込"]
    D["4pxグリッドでHTML+SVGを生成"]
  end
  subgraph Skill["検証・出力スクリプト"]
    C["オンボーディング/既存図IR抽出"]
    E["self_checkとverify_geometryで検証"]
  end
  subgraph External["対象サイト・ブラウザ"]
    G["Webサイトからトークン抽出/ブラウザ表示"]
  end
  A --> B
  B --> C
  C --> G
  G -->|"色・フォント情報"| D
  D --> E
  E -->|検証OK| F
```

* **代表的な流れ**: ユーザーがAIエージェントに図表作成またはブランドオンボーディングを指示すると、エージェントは段階的開示（Progressive Disclosure）により必要なタイプ定義のみを読み込み、対象サイトの色・フォントや既存図の構造（IR）を抽出します。その後、4pxグリッド準拠のHTML+SVGを生成し、`self_check.py` と `verify_geometry.py` による静的・幾何検証を通過したファイルをユーザーに提示します。

## **3. 主要機能**

* **54種類のエディトリアル図表タイプ**: アーキテクチャ図、アーキテクチャ差分（Architecture delta）、フローチャート、シーケンス図、状態遷移図、ER図・DBスキーマ、スイムレーン、ガントチャート、サンキーダイアグラム、ウォードリーマップ、展開図（Exploded axonometric）、アクソノメトリック平面図、SBGN、パケット構造図、手順図など54種類（および多数の派生バリアント）をサポートします。各タイプは「ライト」「ダーク」「フルエディトリアル」の3形態を持ちます。
* **ブランドオンボーディング機能**: `"Onboard diagram-design to https://yoursite.com"` と指示するだけで対象サイトから背景色（`paper`）、文字色（`ink`）、強調色（`accent`）、フォントファミリーを抽出し、WCAG AAコントラスト基準（テキスト4.5:1以上）を自動検証した上で `references/style-guide.md` に適用します。
* **マルチクライアント・プロファイル管理**: クライアントやプロジェクトごとに名前付きプロファイル（`~/.diagram-design/profiles/<slug>.md`）を保存でき、プロジェクトルートの `.diagram-design` マーカーファイルによって自動的にブランドを切り替えます。
* **既存図表のインポートと再描画**: `.drawio`（`.drawio.xml`, `.drawio.png`, `.drawio.svg`含む）、Mermaid（`.mmd`, Markdown内ブロック）、Excalidraw（`.excalidraw`）、PlantUML（シーケンス図・クラス図）を専用スクリプトで構造化IR（中間表現）に抽出し、出力先（HTML/SVG/PNG）、サイズ（`slide-16x9`, `doc-inline`等）、詳細度（`faithful`/`balanced`/`simplified`）、対象読者（`engineer`/`mixed`/`executive`）の4つの軸で再描画します。
* **自動品質・幾何検証（Self-Check & Geometry Verifier）**: `self_check.py` がHTML構造・SVGアクセシビリティ（`role="img"`, `<title>`, `<desc>`）・外部リソース制限を検査し、`verify_geometry.py` が要素の重なり、ゾーンからのはみ出し、ボックスを貫通する矢印などをpx単位の修正指示付きで検出します。
* **SVG / PNG / PDFエクスポートおよびレジストリ出力**: スタンドアロンSVG（Google Fonts埋め込みまたはシステムフォント指定）、Playwrightによる高解像度PNG（デフォルト2倍）、ベクターPDFを出力できます。さらにブロック分解図向けの `.registry.json` サイドカー出力にも対応しています。
* **セマンティックパターンとアクセシブルなモーション**: ファンインキューやポリシー評価トレースなど9つの意味的パターンをルーティングし、必要に応じて `prefers-reduced-motion` に完全対応した決定論的アニメーション（`reveal` / `step` / `loop`）を付与できます。
* **再利用可能GitHub Actionとstdio MCPサーバー**: リポジトリにコミットされた図表をPRごとに検証するGitHub Action（`cathrynlavery/diagram-design@main`）と、外部アプリから `check`・`render`・`export` を呼び出せるPython製stdio MCPサーバー（`mcp_server.py`）を同梱しています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカル完結型（クライアント・エージェント統合型）のエージェントスキル＋プラグイン構成。専用サーバーやクラウドバックエンドを持たず、Markdown形式の指示書（`SKILL.md` および `references/`）とPython製の抽出・検証・エクスポートスクリプト群で構成されています。
* **主要コンポーネントとデータフロー**:
  * **Progressive Disclosure（段階的コンテキスト読み込み）**: エージェント起動時はスキル名と概要のみを認識し、図表作成時に `SKILL.md` を読み込みます。さらに必要な場合のみ `semantic-patterns.md` や選択された1つの `type-*.md`、`animation.md` を動的に読み込むことで、LLMのコンテキスト消費を最小限に抑えます。
  * **抽出・検証パイプライン**: 既存図のインポート時は `*_extract.py` がテキストベースで安全にパース（ブラウザや外部ランタイムは起動せず）してIRを生成します。出力された単一HTMLファイルに対して `self_check.py` と `verify_geometry.py` がローカルで実行され、問題がゼロになるまでエージェントが自己修正を行います。

```mermaid
flowchart LR
  subgraph Input["入力・設定"]
    Prompt["自然言語プロンプト"]
    Legacy["既存図ファイル<br>(draw.io / Mermaid / Excalidraw / PlantUML)"]
    Profile["ブランドプロファイル<br>(style-guide.md / .diagram-design)"]
  end

  subgraph Core["Diagram Design コア"]
    Skill["SKILL.md<br>ルーティングと設計原則"]
    Refs["references/<br>54種のタイプ定義・意味パターン"]
    Extract["scripts/*_extract.py<br>静的テキストパーサー"]
  end

  subgraph Output["出力・検証"]
    HTML["自己完結型 HTML + インラインSVG"]
    Check["self_check.py / verify_geometry.py<br>静的・幾何チェック"]
    Export["export_*.py / mcp_server.py<br>SVG / PNG / PDF出力"]
  end

  Prompt --> Skill
  Profile --> Skill
  Legacy --> Extract --> Skill
  Skill --> Refs --> HTML
  HTML --> Check
  Check -->|修正指示| Skill
  HTML --> Export
```

* **特筆すべき要素技術**:
  * **4pxグリッド＆厳格なデザインシステム**: すべての座標・幅・間隔を4の倍数に強制し、フォントはInstrument Serif（タイトル・注釈）、Geist Sans（ノード名）、Geist Mono（技術サブラベル）の3種（またはオフライン用システムフォント）に統一しています。
  * **単一ファイル・ゼロランタイム依存出力**: 生成されるHTMLにはビルドステップや外部JavaScriptライブラリ（Mermaid.jsやD3.js等）が一切含まれず、ブラウザでダブルクリックするだけでそのまま表示できます（デフォルトでGoogle Fontsのみ参照し、`--system-fonts` 指定時は完全オフライン動作）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * 対応するAIエージェント環境（Claude Code、Cursor、Codex、GitHub Copilot、Factory Droid、Qoder、Pi、Windsurf、Clineなど）。
  * Python 3.9以上（検証スクリプト・MCPサーバー・インポートスクリプトの実行用）。
  * PNG / PDFエクスポートやChromiumレンダリング機能を使う場合のみ、Playwright（`pip install playwright && playwright install chromium`）が必要。
  * アカウント登録やクレジットカード登録は不要。

* **インストール/導入**:
  汎用Agent Skills CLI（`skills`）を用いる場合：

  ```bash
  npx skills add cathrynlavery/diagram-design
  ```

  Claude Codeのプラグインマーケットプレイスを用いる場合：

  ```text
  /plugin marketplace add cathrynlavery/diagram-design
  /plugin install diagram-design@diagram-design
  ```

  MCPサーバー（Claude Code等で `check` / `render` / `export` を直接利用する場合）：

  ```bash
  git clone https://github.com/cathrynlavery/diagram-design ~/diagram-design
  claude mcp add diagram-design -- python3 ~/diagram-design/skills/diagram-design/scripts/mcp_server.py
  ```

* **初期設定**:
  * プロジェクトで初めて図表を作成しようとすると、ファーストランゲートが作動し、デフォルト配色（ジェットブラック＋タンジェリン）のまま続行するか、WebサイトURL等からブランドオンボーディングを行うか確認されます。
  * オフライン環境で利用する場合は、スタイルガイドのフォントソースを `system` に設定します。

* **クイックスタート**:
  * エージェントのチャット欄で以下のように自然言語で指示するだけで `.html` ファイルが生成されます：
    * `"Make me an architecture diagram of my app: frontend, backend, database, Redis cache."`
    * `"Onboard diagram-design to https://yoursite.com"`
  * 生成されたファイルを手動で検証する場合：

  ```bash
  python3 skills/diagram-design/scripts/self_check.py my-diagram.html
  python3 skills/diagram-design/scripts/verify_geometry.py my-diagram.html
  ```

## **6. 特徴・強み (Pros)**

* **デザイナー品質の一貫したビジュアル**: 1アクセントカラー・1pxヘアライン・影なし・4pxグリッドという明確な制約により、AI生成特有のバラつきや野暮ったさを排除し、そのまま公開記事やスライドに使える高品質な図表を生成できます。
* **幅広いエージェントエコシステム対応**: `skills/diagram-design/` を共通コアとしつつ、Claude Code、Codex、Factory Droid、Qoder、GitHub Copilot、Pi向けのネイティブマニフェストやコマンドを提供しており、開発環境を問わず同じ体験で利用できます。
* **既存資産の高度なリデザイン**: 単なるフォーマット変換ではなく、4つの調整軸（Format / Size / Detail / Audience）と変換結果の「Fidelity Ledger（忠実度台帳：何が統合・省略されたかの明示）」により、既存図を目的地に合わせて最適化できます。
* **自動検証による信頼性**: LLMがSVG座標を直接計算する際によく起きる「文字の重なり」や「矢印のノード貫通」を `verify_geometry.py` が自動検出し、具体的なピクセル単位の修正指示をLLMにフィードバックするため、破綻のない図表が得られます。

## **7. 弱み・注意点 (Cons)**

* **GUIでの手動編集ができない**: 出力は自己完結型のHTML + インラインSVGであり、draw.ioやExcalidrawのようにブラウザ上でボックスをドラッグして微調整する編集ソース形式ではありません。修正したい場合はAIに再生成を指示するか、SVGコードを直接編集する必要があります。
* **スプリントごとに頻繁に更新される図には不向き**: Gitでテキスト差分（diff）をレビューしながら頻繁に書き換える設計ドキュメントには、公式READMEでも推奨されている通りMermaid等のテキストベース作図の方が適しています。
* **モデル性能への依存**: 同じプロンプトでも利用するLLMの推論能力によってレイアウトの出来栄えが変わることがあります。
* **日本語対応の状況**: スキル本体・ドキュメント・スラッシュコマンドの案内はすべて英語です。ただし、生成される図表自体は日本語テキストやCJKフォールバックフォントに対応しており、プロンプトで日本語の図表作成や日本語での指示を行うことは可能です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS (MIT License)** | 無料 | 全54種類の図表生成、オンボーディング、インポート/エクスポート、MCPサーバー、GitHub Actionを含む全機能を無制限に利用可能 |

* **課金体系**: 完全無料のオープンソースソフトウェア（MITライセンス）。ただし、スキルを実行するAIエージェント（Claude Code、Cursor、Codex等）自体の利用料金・APIトークン費用は各プロバイダーの契約に従って別途発生します。
* **無料トライアル**: 全機能が無料のため該当なし。

## **9. 導入実績・事例**

* **導入企業**: 公式リポジトリ上では特定の法人導入事例一覧は公開されていませんが、GitHub上で77,000以上のスターを獲得しており、個人開発者、スタートアップ、テクニカルライター、およびデザインシステムを重視する開発チームで広く利用されています。
* **導入事例**: 開発者であるCathryn Lavery氏の技術ブログ（littlemight.com）での記事用図解作成をはじめ、ブログ記事の挿絵、プレゼンテーション用スライドのアーキテクチャ図作成、クライアントごとのブランドプロファイルを切り替えた提案資料作成などの活用が報告されています。
* **対象業界**: ソフトウェア開発、SaaS、AIエンジニアリング、技術メディア・出版、ITコンサルティングなど。

## **10. サポート体制**

* **ドキュメント**: GitHubの [README.md](https://github.com/cathrynlavery/diagram-design/blob/main/README.md)、操作レシピ集（[docs/cookbook.md](https://github.com/cathrynlavery/diagram-design/blob/main/docs/cookbook.md)）、コントリビューションガイド（[CONTRIBUTING.md](https://github.com/cathrynlavery/diagram-design/blob/main/CONTRIBUTING.md)）、設計判断記録（`docs/adr/`）、およびインタラクティブな [ライブギャラリー](https://cathrynlavery.github.io/diagram-design/) が充実しています。
* **コミュニティ**: GitHub Issues / Pull Requests を中心に活発な開発・コミュニティ貢献が行われています。またスキル内にバグ報告や機能要望を自動整形・スクラブする `report_issue.py` も同梱されています。
* **公式サポート**: 商用SLA付きの公式サポート窓口はなく、GitHub Issuesを通じたコミュニティベースのサポート（英語）となります。セキュリティ脆弱性についてはGitHubのPrivate Vulnerability Reportingで受け付けています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**: 外部Web APIとしての提供はありませんが、ローカルで動作する **stdio MCPサーバー**（`mcp_server.py`）を提供しており、MCP対応クライアントから `check`・`render`・`export` の各アクションを呼び出せます。
* **外部サービス・ツール連携**:
  * **AIエージェント基盤**: Claude Code, Claude Desktop, OpenAI Codex, Cursor, GitHub Copilot, Factory Droid, Qoder, Pi, Kiro, Cline, Windsurf, Gemini CLI, OpenCode
  * **既存作図フォーマット**: draw.io (diagrams.net), Mermaid, Excalidraw, PlantUML
  * **デザイン・出力先**: Figma / Adobe Illustrator（スタンドアロンSVG経由）, GitHub Actions（CI自動チェック）, Google Fonts

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code / Codex / Cursor** | ◎ | ネイティブプラグインや `npx skills add` による公式サポートがあり、コマンドも統合される | モデルによってレイアウト精度に差が出る |
| **Markdown / 静的サイト (Jekyll, Hugo, Next.js等)** | ◎ | 生成されたHTML/SVGをそのまま埋め込み可能で、ビルド依存がない | 複数SVGを同一ページに埋め込む場合はID重複に注意（デフォルトでプレフィックス付与済み） |
| **GitHub Actions (CI/CD)** | ◎ | 再利用可能Action（`cathrynlavery/diagram-design@main`）でPRごとの図表検証を自動化できる | ランナーにPython 3.9以上が必要 |
| **Python / Playwright** | ◯ | PNG/PDFエクスポートやChromiumでのレンダリング検証に標準スクリプトが対応 | PNG/PDF出力時のみPlaywrightとChromiumの追加インストールが必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ツール自体のアカウントや認証機能は存在しません（ローカルファイルと各AIエージェントのセッション内で完結）。
* **データ管理**: `PRIVACY.md` にて「サーバーなし、アカウントなし、アナリティクスなし、テレメトリなし」と明記されています。入力データや生成ファイルはユーザーのローカル環境（または利用中のAIエージェントプロバイダーのワークスペース）のみに保存されます。なお、デフォルト設定では生成されたHTMLを開く際にGoogle Fontsへフォントリクエストが発生しますが、システムフォント設定により完全オフライン化も可能です。また、インポートパーサーはHTMLコメントインジェクション対策や文字数・ノード数上限、非有限幾何値の拒否などセキュリティ検証を実装しています。
* **準拠規格**: OSSローカルツールであるためSOC2やISO27001等のSaaS向け認証は該当なし。出力されるSVGはWCAG AAのコントラスト基準およびアクセシビリティ属性（`role="img"`, `aria-labelledby`）に準拠するようCIで検証されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 専用のGUIエディタを持たず、すべてAIエージェントとの自然言語対話およびスラッシュコマンド（`/export-diagram`, `/import-mermaid`, `/profile`, `/doctor` 等）で完結します。ライブギャラリー（`index.html`）は検索可能なナビゲーションとライト/ダーク/フルのタブ切り替えを備え、視認性に優れています。
* **学習コスト**: 基本的な図表生成は「自然言語で頼むだけ」のため極めて低く、数分で使い始められます。一方で、独自プロファイルの細かいカスタマイズや、4軸のインポートオプション（`--size`, `--detail`, `--audience`）を使いこなすにはドキュメントの参照が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **1図あたりの密度を抑える**: スキル哲学である「ターゲット密度 4/10」「9ノードを超える場合は2つの図に分割する」「アクセントカラーは最重要の1〜2ノードのみに使う」を守ることで、最も読みやすい図表になります。
  * **ブランドプロファイルの活用**: 複数案件を扱う場合は `style-guide.md` を直接書き換えるのではなく、`~/.diagram-design/profiles/` に保存し、各プロジェクトの `.diagram-design` マーカーで切り替える運用が推奨されます。
  * **CIでの継続的検証**: リポジトリに図表をコミットする場合は、GitHub Actionを導入してラベル変更等によるレイアウト崩れを自動検知します。
* **陥りやすい罠 (Antipatterns)**:
  * **頻繁に変わる仕様書の図に使う**: スプリントごとに手で細かく編集・差分レビューしたい図に使うと、毎回の再生成コストが高くなります（その場合はMermaidを併用する）。
  * **1つの図にすべてを詰め込む**: 要素を詰め込みすぎると4pxグリッドの余白美が失われ、幾何チェックでの調整回数が増えます。
  * **スタンドアロンCLIインストールとマーケットプレイスの混在**: Codex等のネイティブマーケットプレイスがある環境では、`npx skills add` による単独インストールと二重管理にならないよう片方に統一することが推奨されています。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、GitHub、技術ブログ・AIツールレビューサイト（top-agent-skills.com, explainx.ai 等）
* **総合評価**: 公開レビューサイト（G2/Capterra等）での数値スコアは未掲載。GitHubスター数 77,800超、フォーク数 5,400超と開発者コミュニティから極めて高い支持を獲得しています。
* **ポジティブな評価**:
  * 「ブログ記事やドキュメント用に『見栄えの良い図』が欲しいが、Figmaで30分かけて色選びをしたくないという開発者のニーズを完璧に満たしている」（Reddit / 技術ブログでの評価要約）
  * 「初期出力から雑誌の図解（エディトリアルデザイン）のように洗練されており、他の図表生成スキルと比べても静的な公開用図表の品質が頭抜けている」（コミュニティ比較レビュー要約）
  * 「自社のWebサイトURLを渡すだけでブランドカラーとフォントを吸い上げて図に反映してくれるオンボーディング体験が優れている」（開発者コミュニティでの反応要約）
* **ネガティブな評価 / 改善要望**:
  * 「出力がコンパイル済みのHTML/SVGなので、後からボックスをドラッグして手動で微調整したい場合には向かず、AIにプロンプトでやり直させる必要がある」（コミュニティレビュー要約）
  * 「ベースHTMLは依存ゼロで動くが、PNGへ直接エクスポートしようとすると別途ローカルにPythonとPlaywright/Chromiumをセットアップする必要がある点が少し手間」（技術ブログでの指摘要約）
  * 「リポジトリに置いて継続的に手動メンテする図としては、やはりMermaidのようなテキスト差分が追える形式の方が扱いやすい」（READMEおよびコミュニティでの議論要約）
* **特徴的なユースケース**:
  * 既存の乱雑なdraw.ioファイルやExcalidrawのホワイトボードスケッチを読み込ませ、経営層向けプレゼン資料（16:9）向けに要素を間引いたクリーンな図表へ一瞬で清書する用途。

## **16. 直近半年のアップデート情報**

* **2026-12-01 (v2.6.192)**: スキル内から個人情報等を自動スクラブしてGitHub Issue（バグ報告・機能要望）を作成・提出できる支援機能（`report_issue.py`）を追加。
* **2026-12-01 (v2.6.191)**: 人と書類の流れをAFMAN 38-102記号で表現する「手順図（Procedure chart）」タイプを追加し、対応図表が54種類に到達。
* **2026-12-01 (v2.6.188)**: ビット位置やフィールド幅を表現する「パケット構造図（Packet structure）」タイプを追加。
* **2026-12-01 (v2.6.184)**: 外部アプリから `check`・`render`・`export` を実行できるPython標準ライブラリベースのstdio MCPサーバー（`mcp_server.py`）を追加。
* **2026-11-30 (v2.6.183)**: 幾何検証（`verify_geometry.py`）のエラーメッセージを強化し、重なっている部品名と具体的な修正移動量（px）を明示するよう改善。
* **2026-08-20 〜 2026-10-09 (v2.6系)**: Excalidrawインポート、アクソノメトリック展開図・平面図、ウォーターフォール図、ヒートマップ、GitHub Copilot/Factory Droid/Qoder対応、オフライン用システムフォントオプション、再利用可能GitHub Actionなどを順次追加。

（出典: [CHANGELOG.md](https://github.com/cathrynlavery/diagram-design/blob/main/CHANGELOG.md) / [GitHub Commits](https://github.com/cathrynlavery/diagram-design/commits/main)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Diagram Design | draw.io (diagrams.net) | oh-my-mermaid | Flint |
|:---:|:---|:---:|:---:|:---:|:---:|
| **生成・作図** | AI自然言語からの図表生成 | ◎<br><small>54種の図表を自動設計</small> | ◯<br><small>公式MCP・AI生成対応</small> | ◎<br><small>コードベース自動解析</small> | ◎<br><small>中間言語から生成</small> |
| **デザイン性** | エディトリアル品質・ブランド適合 | ◎<br><small>Webサイトから自動抽出</small> | △<br><small>スタイル調整は手動中心</small> | △<br><small>Mermaid標準テーマ依存</small> | ◯<br><small>10種の内蔵テーマ</small> |
| **編集性** | GUIでの手動ドラッグ編集 | ×<br><small>HTML/SVG直接出力</small> | ◎<br><small>高機能なGUIキャンバス</small> | ×<br><small>Mermaidテキスト出力</small> | ×<br><small>仕様ファイル出力</small> |
| **互換・連携** | 既存図インポート・外部連携 | ◎<br><small>draw.io/Mermaid/Excalidraw/PlantUML</small> | ◎<br><small>豊富な形式・Confluence等</small> | △<br><small>Mermaid中心</small> | ◯<br><small>5種の描画バックエンド</small> |
| **品質保証** | 幾何・レイアウト自動検証 | ◎<br><small>CI Action / MCPで検査</small> | △<br><small>Tidy up機能あり</small> | ×<br><small>Mermaidエンジン任せ</small> | ◯<br><small>仕様検証あり</small> |
| **非機能要件** | 日本語UI・ドキュメント | △<br><small>英語のみ（日本語出力可）</small> | ◎<br><small>完全日本語対応</small> | ◯<br><small>多言語README対応</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Diagram Design** | AIエージェント向けのHTML+SVGエディトリアル作図スキル | 圧倒的なデザイン品質、ブランド自動適合、54種の図表と幾何検証 | GUIでボックスを動かして微調整できない | ブログ記事、技術資料、スライド用に高品質な公開用図表を素早く作りたい場合 |
| **draw.io (diagrams.net)** | 定番のオープンソースGUI作図ツール（公式MCP対応） | 自由自在なGUI編集、豊富な図形ライブラリ、完全日本語対応 | デフォルトの見た目ではデザイナー品質の統一感を出しにくい | 複雑な図を手動で微調整したい場合や、非エンジニアとGUIで共同編集したい場合 |
| **oh-my-mermaid** | AIでコードベースを解析しMermaid図とドキュメントを生成 | 既存リポジトリの自動ドキュメント化とコードリーディングに特化 | デザインの柔軟性や汎用的なプレゼン図表には不向き | 既存ソースコードのアーキテクチャ把握やGitHub上のドキュメント保守を自動化したい場合 |
| **Flint** | Microsoft Research製のデータ可視化中間言語・MCPサーバー | Vega-LiteやECharts等5つのバックエンドに出力可能な定量チャート特化 | システム構成図やシーケンス図などの作図には非対応 | AIエージェントからデータ分析用の棒・折れ線・散布図などを生成させたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Diagram Designは、LLMに図表を描かせる際の最大の課題であった「デザインの野暮ったさとレイアウト破綻」を、厳格な4pxグリッド規定・段階的コンテキスト読み込み・自動幾何検証スクリプトというエンジニアリング的アプローチで解決した画期的なツールです。完全無料のMITライセンスかつローカル完結で動作するため、導入障壁が極めて低い点も高く評価できます。
* **推奨されるチームやプロジェクト**:
  * 技術ブログやプロダクトドキュメントのビジュアル品質を高めたいエンジニア・テクニカルライター。
  * Claude Code、Cursor、Codexなどを日常的に活用しており、設計議論の結果をそのまま見栄えの良い図表として社内外に共有したい開発チーム。
  * クライアントごとにブランドカラーを切り替えて提案書や構成図を作成するフリーランスやコンサルティングチーム。
* **選択時のポイント**:
  * 「Git上でテキスト差分を追いながら頻繁に書き換える図」にはMermaid、「後から手動で細かく動かしたい図」にはdraw.ioを選び、「記事やプレゼンでそのまま読者に見せる完成品としての図」をAIに作らせたい場合にDiagram Designを選択するのが最も効果的です。
