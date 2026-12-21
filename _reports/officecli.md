---
title: OfficeCLI 調査レポート
tool_name: OfficeCLI
tool_reading: オフィスクライ
category: MCPサーバー
developer: iOfficeAI
official_site: https://officecli.ai
date: '2026-06-20'
last_updated: '2026-12-22'
tags:
  - オープンソース
  - CLI
  - AI
  - エージェント
  - 自動化
description: AIエージェントがWord、Excel、PowerPointファイルを読み取り、編集、自動化するために作られた単一バイナリのOfficeスイートCLI
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AIエージェント開発者
    - 開発者
  latest_highlight: v1.0.165リリース（PPTXプレビュー高速化・ヘッダー画像削除修正・Excel空文字キャッシュ対応等）とGitHubスター34,000超到達
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 10
      reason: Office不要の単一バイナリでWord・Excel・PowerPointの読み書き、内蔵HTML/PNGレンダリング、350種超のExcel数式評価まで完結
    - point: 5
      reason: Apache 2.0ライセンスで完全無料、GitHubスター34,000超と極めて活発に更新（v1.0.165）
    - point: 3
      reason: MCPサーバー内蔵に加え、Python/Node.js公式SDK・11種のエージェントスキル・テンプレートマージを提供
  minus_points:
    - point: -3
      reason: CLIベースで非エンジニアには学習コストがあるほか、極めて複雑なレイアウトの完全再現には限界がある
  summary: AIエージェントがOfficeドキュメントを直接操作・視覚検証するための定番OSSツール。単一バイナリでクロスプラットフォーム対応し、開発も非常に活発。
links:
  github: https://github.com/iOfficeAI/OfficeCLI
  documentation: https://github.com/iOfficeAI/OfficeCLI/wiki
relationships:
  related_tools:
    - python-pptx
    - ONLYOFFICE
    - MarkItDown
---
# **OfficeCLI 調査レポート**

## **1. 基本情報**

* **ツール名**: OfficeCLI
* **ツールの読み方**: オフィスクライ
* **開発元**: iOfficeAI
* **公式サイト**: [https://officecli.ai](https://officecli.ai)
* **最新バージョン**: v1.0.165（2026-12-14リリース）
* **関連リンク**:
  * GitHub: [https://github.com/iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI)
  * ドキュメント: [https://github.com/iOfficeAI/OfficeCLI/wiki](https://github.com/iOfficeAI/OfficeCLI/wiki)
* **カテゴリ**: MCPサーバー
* **概要**: AIエージェントがWord（.docx）、Excel（.xlsx）、PowerPoint（.pptx）ドキュメントを直接作成、読み取り、編集、検証するためのコマンドラインインターフェース（CLI）ツール。Microsoft Officeのインストールが不要なC# / .NET 10製の単一バイナリで動作し、内蔵HTML/PNGレンダリングエンジンやMCPサーバー機能、350種以上のExcel数式評価エンジンを備える。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIエージェントやスクリプトがOfficeファイル（.docx, .xlsx, .pptx）を操作する際、Officeアプリケーションの導入やフォーマットごとに異なる複数のライブラリ学習・XML操作が必要になり、さらに生成結果の視覚的な確認（レイアウト崩れや要素重なりの検知）が困難であるという課題を解決する。
* **想定利用者**:
  * AIエージェント開発者・MCP連携構築エンジニア
  * ドキュメント生成や検証を自動化したいソフトウェアエンジニア
  * CI/CD環境やDockerコンテナ上でヘッドレスな帳票・資料生成を行うチーム
* **利用シーン**:
  * AIエージェント（Claude Code、Cursor、VS Code / GitHub Copilot、OpenCode、LM Studio等）にOfficeファイルを操作・生成させ、レンダリング画像を見て自己修正させる
  * CI/CDパイプラインでのヘッドレスなドキュメント生成・品質検証（`validate` / `view issues`）
  * `merge` によるテンプレート差し込みや、`dump` / `batch` を用いた既存ドキュメントの学習・大量バリエーション生成

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["ドキュメント作成・編集を指示"]
    F["完成ファイル・プレビューを確認"]
  end
  subgraph Agent["AIエージェント"]
    B["指示を解釈しツール呼び出しを計画"]
    E["画像・JSON検証結果を見て自己修正"]
  end
  subgraph CLI["OfficeCLI (単一バイナリ・MCP)"]
    C["L2 DOM・L3 XML操作と数式評価を実行"]
    D["HTML・PNGレンダリングと検証結果を出力"]
  end
  subgraph Storage["ローカルファイル・ブラウザ"]
    G["OOXML (.docx / .xlsx / .pptx) を保存"]
  end
  A --> B
  B -->|"MCP (JSON-RPC) / CLI"| C
  C --> G
  C --> D
  D -->|"PNG / 構造化JSON"| E
  E -->|"修正指示"| C
  G --> F
```

* **代表的な流れ**: ユーザーがAIエージェントに資料作成・編集を指示すると、エージェントはMCPまたはCLI経由でOfficeCLIのDOM/XML操作や数式評価を呼び出し、ローカルのOOXMLファイルを更新する。OfficeCLIは内蔵レンダリングエンジンでHTML/PNGおよび検証結果を返し、エージェントが「生成 → 視覚確認 → 修正」のフィードバックループを自律的に回したうえで最終成果物をユーザーへ提示する。

## **3. 主要機能**

* **Officeファイルの読み書き・編集（3層アーキテクチャ）**: `.docx`、`.xlsx`、`.pptx` に対し、L1（意味的ビュー：`view`）、L2（構造化DOM操作：`get`/`query`/`set`/`add`/`remove`/`move`/`swap`）、L3（直接XPath操作：`raw`/`raw-set`/`add-part`/`validate`）の3段階で操作可能。
* **内蔵HTML / PNG / SVGレンダリングエンジン**: Office不要でチャート（トレンドライン、エラーバー、ウォーターフォール、スパークライン等）、数式（OMML → LaTeX / KaTeX）、3D `.glb` モデル（Three.js）、モーフ遷移、図形効果を再現。`view html`、`view screenshot`、`watch` の3モードを提供。
* **Excel数式・ピボットテーブル内蔵エンジン**: 350種以上の組み込み関数（動的配列スピル、`XLOOKUP`、`LET`/`LAMBDA`/`MAP`、財務・統計関数等）を書き込み時に自動評価し、ネイティブOOXMLピボットテーブルも1コマンドで生成可能。
* **CSSライクなクエリとパス指定**: 1ベースのパス指定（例: `/slide[1]/shape[2]`）とCSSセレクタライクな構文（例: `row[Salary>5000 and Region=EMEA]`、`run:contains(TODO)`）で要素を検索・操作可能。
* **ライブプレビュー (Watchモード)**: ローカルHTTPサーバー（`http://localhost:26315`）上でHTMLプレビューを自動更新。Excelのwatchモードではインラインセル編集やチャートのドラッグ移動にも対応。
* **常駐モード（Resident Mode）とバッチ処理**: `open` / `close` によりドキュメントをメモリに常駐させて名前付きパイプで低レイテンシ操作が可能。`batch` はデフォルトでアトミック（1件失敗時に全体ロールバック）であり、`--best-effort` や `--stop-on-error` オプションも備える。
* **テンプレートマージ (`merge`)**: 段落、表セル、図形、ヘッダー/フッター、グラフタイトル内の `{% raw %}{{key}}{% endraw %}` プレースホルダーをJSONデータで置換し、レイアウトを保ったまま大量生成可能。
* **ラウンドトリップ `dump`**: 既存ドキュメント全体または任意サブツリーを再生可能なバッチJSONへシリアライズし、`batch` で再構築・複製可能。
* **MCPサーバー内蔵とスキル自動導入**: `officecli mcp <agent>` でClaude Code、Cursor、VS Code、LM Studio、OpenCodeへJSON-RPC MCPサーバーをワンコマンド登録。`officecli install` でエージェント向けスキルを自動配布。
* **国際化（i18n）・RTL・CJK対応**: スクリプト別フォントスロットやBCP-47言語タグ、`direction=rtl` カスケード、Excelふりがな、Word変更履歴（tracked changes）やフォームフィールド/SDTに対応。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの単一自己完結型バイナリ（C# / .NET 10ランタイム内包）。外部のOfficeアプリケーションやJava、LibreOfficeサブプロセスに依存せず、ローカルディスク上で直接OOXMLパッケージ（ZIP内XMLパート）を読み書きする。
* **主要コンポーネントとデータフロー**:

```mermaid
flowchart TB
  subgraph Clients["クライアント層"]
    Agent["AIエージェント (Claude Code / Cursor / VS Code)"]
    Script["Python SDK / Node.js SDK / Shell"]
    Human["開発者 (CLI / ブラウザ)"]
  end
  subgraph Core["OfficeCLI コア (単一バイナリ)"]
    MCP["MCPサーバー (JSON-RPC)"]
    CLI["CLIフロントエンド (JSONエンベロープ)"]
    Resident["常駐プロセス (Resident Mode)"]
    Layers["3層操作エンジン (L1 View / L2 DOM / L3 Raw XML)"]
    Formula["Excel数式・ピボットエンジン (350+関数)"]
    Renderer["内蔵HTMLレンダラー (KaTeX / Three.js / CSP付き)"]
  end
  subgraph Local["ローカル環境"]
    Files["OOXMLファイル (.docx / .xlsx / .pptx)"]
    Preview["Watchサーバー / ヘッドレスPNG出力"]
  end
  Agent -->|"JSON-RPC"| MCP
  Script -->|"名前付きパイプ"| Resident
  Human -->|"コマンド実行"| CLI
  MCP --> Layers
  CLI --> Layers
  Resident --> Layers
  Layers --> Formula
  Layers --> Files
  Layers --> Renderer
  Renderer --> Preview
```

* **特筆すべき要素技術**:
  * **自己完結型ネイティブバイナリ**: .NET 10 SDKはビルド時のみ必要で、配布バイナリにはランタイムが内包される（macOS arm64/x64、Linux x64/arm64、Windows x64/arm64）。
  * **統一JSONエンベロープと終了コード**: 全コマンドが `--json` 出力に対応し、終了コード `0`（成功）、`1`（失敗）、`2`（警告付き成功または全プロパティ拒否）と構造化エラーコード（`not_found`, `invalid_value`, `unsupported_property` 等）および修正サジェストを返す。
  * **適応型ディスクフラッシュモデル**: 常駐モードでは書き込みをメモリ上に遅延し、アイドル時（saveコストに応じて2〜10秒で適応）に自動フラッシュする。外部ツールが直後にファイルを読む場合は `officecli save` / `close` または `OFFICECLI_RESIDENT_FLUSH=each` を指定する。
  * **プレビューのセキュリティ分離**: `v1.0.162` 以降、プレビューHTMLにはレンダラー自身のスクリプトのみ実行を許可するContent-Security-Policy（CSP）が付与され、`watch` のOrigin検証も同一ポート一致を要求する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: Windows（x64/ARM64）、macOS（Apple Silicon/Intel）、Linux（x64/ARM64）
  * Officeアプリケーションおよび.NETランタイムのインストールは**不要**（ソースからのビルド時のみ .NET 10 SDK が必要）。
  * アカウント登録・クレジットカード登録は**不要**。
* **インストール/導入**:

  ```bash
  # macOS / Linux (ワンラインインストール)
  curl -fsSL https://raw.githubusercontent.com/iOfficeAI/OfficeCLI/main/install.sh | bash

  # Windows (PowerShell)
  irm https://raw.githubusercontent.com/iOfficeAI/OfficeCLI/main/install.ps1 | iex

  # パッケージマネージャー経由
  brew install officecli              # Homebrew (macOS / Linux)
  scoop install officecli             # Scoop (Windows)
  npm install -g @officecli/officecli # npm (全プラットフォーム)
  ```

  インストール確認: `officecli --version`

* **初期設定**:
  * AIエージェントにスキルファイルを読み込ませる場合: `curl -fsSL https://officecli.ai/SKILL.md`
  * 検出したエージェント（Claude Code、Cursor、Windsurf、GitHub Copilot等）へバイナリとスキルを自動導入: `officecli install`
  * MCPサーバーとして個別登録する場合:

    ```bash
    officecli mcp claude    # Claude Code
    officecli mcp cursor    # Cursor
    officecli mcp vscode    # VS Code / Copilot
    officecli mcp lmstudio  # LM Studio
    officecli mcp opencode  # OpenCode
    officecli mcp list      # 登録状況を確認
    ```

  * 自動更新の無効化: `officecli config autoUpdate false`（または環境変数 `OFFICECLI_SKIP_UPDATE=1`）。設定ファイルは `~/.officecli/config.json`。

* **クイックスタート**:

  ```bash
  # 空のPowerPointを作成してスライドとテキストを追加
  officecli create deck.pptx
  officecli add deck.pptx / --type slide --prop title="Q4 Report" --prop background=1A1A2E
  officecli add deck.pptx '/slide[1]' --type shape --prop text="Revenue grew 25%" --prop x=2cm --prop y=5cm

  # アウトライン表示・HTMLプレビュー・構造化JSON取得
  officecli view deck.pptx outline
  officecli view deck.pptx html
  officecli get deck.pptx '/slide[1]/shape[1]' --json

  # ライブプレビュー（http://localhost:26315）と常駐セッション終了
  officecli watch deck.pptx
  officecli close deck.pptx
  ```

## **6. 特徴・強み (Pros)**

* **「生成 → 視覚確認 → 修正」ループの内蔵**: 内蔵HTML/PNGレンダリングエンジンにより、Office未導入のCI/Docker環境でもAIエージェント自身がレイアウト崩れや要素重なりを確認・修正できる。
* **Office不要・単一バイナリの圧倒的な軽量性**: Python環境やLibreOffice等の重い依存関係が不要で、クロスプラットフォームですぐに導入できる。
* **AIエージェント最適化されたインターフェース**: 統一JSONエンベロープ、構造化エラーコードと修正サジェスト、`officecli help` スキーマ駆動ヘルプ、自動スキルインストールを備え、トークン消費とパース失敗を抑える。
* **強力なExcel数式・ピボット・テンプレート機能**: 350種以上の数式自動評価、ネイティブピボットテーブル、`merge` 差し込み、`dump`/`batch` のラウンドトリップにより定型業務の自動化にも強い。
* **極めて活発なOSS開発**: 2026年3月の公開から約9ヶ月でGitHubスター34,000超を獲得し、`v1.0.165` まで週次〜数日ペースで継続改善されている。

## **7. 弱み・注意点 (Cons)**

* **CLIベースの操作体系**: 単体ではGUIを持たないため、非エンジニアにはハードルが高い（自然言語GUIが必要な場合はiOfficeAIのデスクトップアプリ「AionUi」の利用が推奨される）。
* **複雑レイアウトの再現精度の限界**: 独自のHTMLレンダリングエンジンであるため、高度なPowerPointアニメーションや特殊なフォント、複雑なWordレイアウト、マクロ等ではネイティブOfficeと表示差が生じる場合がある。
* **日本語対応の状況**: ドキュメント本文の日本語・CJKフォント描画（`v1.0.164` でWordのEast Asianフォント描画と厳密な行間を修正）やExcelふりがなに対応しているが、CLIのヘルプやエラーメッセージは英語中心である。
* **シングルユーザー前提の設計**: 同時マルチユーザー編集やエンタープライズ向けのRBAC/監査基盤ではなく、ローカルの単一ユーザーおよびエージェント実行環境に特化している。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **無料プラン（OSS）** | 無料 | オープンソースソフトウェア（Apache License 2.0）。全機能を商用・非商用問わず無制限に利用可能 |

* **課金体系**: 完全無料のオープンソースツール。サブスクリプションや従量課金プランはない。
* **無料トライアル**: -

## **9. 導入実績・事例**

* **導入企業**: 具体的な企業導入事例は公式サイト上で公開されていない。一方、GitHubでは34,000超のスター・2,300超のフォークを獲得しており、AIエージェント開発コミュニティで広く利用されている。
* **導入事例**: iOfficeAIのデスクトップアプリ「AionUi」の内部エンジンとして採用されており、自然言語プロンプトからWordの事業計画書・年次レポート、Excelの予算管理表・売上ダッシュボード、PowerPointのプレゼンテーションをテンプレートなしで自動生成するデモ・実行例がGitHubリポジトリ（`examples/`）で公開されている。
* **対象業界**: ソフトウェア開発、AIエージェント開発、ドキュメント自動化・データレポーティング領域。

## **10. サポート体制**

* **ドキュメント**: GitHub WikiにWord / Excel / PowerPoint別の詳細リファレンス、エンドツーエンドワークフロー、トラブルシューティング、AIエージェント向けナビゲーションガイド（`agent-guide`）が整備されている。またリポジトリ内に `examples/`（`.sh` / `.py`）や `SKILL.md` を同梱。
* **コミュニティ**: 公式Discordコミュニティ（[https://discord.gg/2QAwJn7Egx](https://discord.gg/2QAwJn7Egx)）およびGitHub Issuesで質問・バグ報告・コントリビューションを受け付けている。
* **公式サポート**: オープンソースプロジェクトのため、SLA付きの有償エンタープライズサポート窓口は公式サイト上で公開されていない。セキュリティ脆弱性はGitHubのプライベート脆弱性報告（`SECURITY.md`）で受け付けている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / SDK**: Python向け公式SDK（`officecli-sdk` / `pip install officecli-sdk`）およびNode.js向け公式SDK（`@officecli/sdk` / `npm install @officecli/sdk`）が提供されており、どちらも常駐パイプ通信によりプロセス起動オーバーヘッドなしで操作できる（ネイティブCLI未導入時は自動プロビジョニング機能あり）。
* **外部サービス・エージェント連携**: 内蔵MCPサーバー（JSON-RPC）により、Claude Code、Cursor、VS Code / GitHub Copilot、LM Studio、OpenCode等のMCPクライアントと直接連携。またリポジトリの `skills/` 配下には、用途別の11種のスキル（`officecli`, `officecli-docx`, `officecli-xlsx`, `officecli-pptx`, `morph-ppt`, `morph-ppt-3d`, `officecli-academic-paper`, `officecli-data-dashboard`, `officecli-financial-model`, `officecli-pitch-deck`, `officecli-word-form`）が同梱されている。GUI連携先として同開発元の「AionUi」が存在する。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python** | ◎ | 公式 `officecli-sdk` が常駐パイプ通信とCLI自動導入に対応 | 外部ツールでファイルを読む前に `save`/`close` が必要 |
| **Node.js / TypeScript** | ◎ | 公式 `@officecli/sdk` が提供され、`npm install -g @officecli/officecli` も利用可能 | 外部リーダー連携時はフラッシュ制御に注意 |
| **AIエージェント (Claude Code, Cursor, VS Code等)** | ◎ | `officecli mcp <agent>` と `officecli install` でMCP・スキルを自動統合可能 | CLIエラー文言は英語のためプロンプト設計で補足 |
| **CI/CD・Docker（ヘッドレス環境）** | ◯ | Office不要の単一バイナリで `validate`・`view html`・`merge` を組み込める | PNGスクリーンショット出力にはヘッドレスブラウザ環境が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカルで動作するCLIツールのため、ユーザー認証・SSO機能はない。`SECURITY.md` および2026年11月の脅威モデル文書化にて、単一ユーザー向けツールとして位置づけられている。
* **データ管理**: ドキュメント処理はすべてローカル環境内で完結し、外部サーバーへファイル内容を送信しない。プレビューHTMLには `v1.0.162` 以降Content-Security-Policy（CSP）が適用され、レンダラー自身のスクリプトのみ実行を許可している。また `watch` サーバーのOrigin検証は同一ポート一致を要求するよう強化された。
* **準拠規格**: Apache License 2.0のOSSとして提供されており、SOC2やISO27001などの第三者認証は取得していない。脆弱性報告はGitHubのPrivate Vulnerability Reportingを通じて受け付けている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: コマンド動詞（`create`, `open`, `view`, `get`, `query`, `set`, `add`, `remove`, `move`, `swap`, `merge`, `dump`, `batch`, `validate`）が一貫しており、`--json` 出力とプロパティ名の自動修正サジェストによりスクリプト・エージェント双方で扱いやすい。`watch` モードによりブラウザ上でリアルタイムに結果を確認できる。
* **学習コスト**: パス指定構文やCSSライクセレクタ、各フォーマット固有プロパティを人間が直接習得するには公式Wikiや `officecli help <format> <verb>` の参照が必要。一方、AIエージェント経由で使う場合は `SKILL.md` とスキーマ駆動ヘルプによりエージェント側が学習コストを吸収する。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 多段階の編集では `officecli open`（常駐モード）またはPython/Node.js SDKを使い、プロセス起動オーバーヘッドを削減する。
  * レイアウト作成はAIエージェントに一度だけ行わせ、量産は `officecli merge`（`{% raw %}{{key}}{% endraw %}` 差し込み）または `dump` + `batch` で決定論的・低コストに実行する。
  * 納品・アップロード前に `officecli validate <file> && officecli view <file> issues --json` で品質検証を組み込む。
* **陥りやすい罠 (Antipatterns)**:
  * 常駐モードで編集中に `officecli save` / `close`（または `OFFICECLI_RESIDENT_FLUSH=each`）を行わないまま、別ツール（`python-docx`、Word、アップローダー等）でファイルを読み込むこと。
  * `batch` のデフォルト（アトミック・全ロールバック）を把握せず、一部エラーでも成功分だけ残したい処理に `--best-effort` を付け忘れること。
  * CLI終了コード `2` を単なる成功/失敗で判定すること（`warnings[]` 付きの成功と全拒否の失敗の両方があり得るため、JSONエンベロープの `success` を確認する）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHubリポジトリ（スター数・フォーク数・Issues）、Reddit、技術メディア（G2、Capterra、ITreviewにレビューの登録なし）
* **総合評価**: GitHubで34,196スター・2,357フォーク（2026-12-22時点）を獲得しており、OSSのAIエージェント向けツールとして非常に高い評価と注目度を得ている。
* **ポジティブな評価**:
  * 「Office不要・単一バイナリでWord/Excel/PowerPointを統一的に操作できるのが実用的」（GitHub / コミュニティ）
  * 「内蔵レンダリングでHTMLやPNGを出せるため、エージェントがレイアウト崩れを自分で見て直せる」（技術系ブログ / Reddit）
  * 「MCPサーバー・Python/Node.js SDK・テンプレートマージが揃っており、自動化パイプラインに組み込みやすい」（開発者コミュニティ）
* **ネガティブな評価 / 改善要望**:
  * 「非常に複雑なレイアウトや既存テンプレートの細かな表現ではネイティブOfficeとプレビュー差が出ることがある」（GitHub Issues等）
  * 「プロパティ名やセレクタ構文が多岐にわたり、手動操作時はヘルプやWikiの参照が必須」（開発者コミュニティ）
  * 「CLIエラーメッセージやヘルプは英語中心で、日本語ドキュメントの微細なフォント/行間再現に関する調整が続いている」（GitHub Issues / コミット履歴）
* **特徴的なユースケース**:
  * 既存レポートを `dump` でJSON化してAIエージェントに構造を学習させ、新データで大量のバリエーション資料を自動生成する運用。

## **16. 直近半年のアップデート情報**

* **2026-12-14**: `v1.0.165` リリース。PowerPointプレビューのスライド拡大縮小レイアウト計算を1回に最適化して高速化したほか、テキスト自動リサイズ時の垂直アンカー保持、Excelの空文字キャッシュ数式が未評価扱いになる問題、Wordヘッダー画像削除/置換時に本文パートへ影響する不具合を修正。
* **2026-12-07**: `v1.0.164` リリース。Word HTMLプレビューにおけるCJKテキストのEast Asianフォント描画と厳密な行間維持、ページ下端での段落内改行処理を修正（直後のコミットでPowerPointのブラウザ描画不能OLEオブジェクトのフォールバック表示も改善）。
* **2026-11-30**: MCP設定ファイルがパース不能な場合に上書きせず保持する修正、VS Code向けMCP登録先の適正化、コネクタ接続サイト指定の事前検証、Wordの `b`/`i`/`cs` 真偽値バリデーション強化を実施。
* **2026-11-20**: `v1.0.163` リリース。`financial-model` スキル記述の整合化や各種安定性改善を実施。
* **2026-11-16**: `v1.0.162` リリース。`validate` でオーバーライド済みパッケージパート欠落を検出可能に。同日、プレビューHTMLへのContent-Security-Policy（CSP）追加、`watch` サーバーのOriginチェックでの同一ポート検証必須化、単一ユーザー前提の脅威モデル文書化も実施。
* **2026-11-12**: `v1.0.161` リリース。Excelの `dxfs` 要素配置順修正、PowerPointの具象化プレースホルダーへの一意ID付与、Excelでの英単語途中改行防止に対応。
* **2026-10-30**: `v1.0.160` リリース。Wordの `view issues` で厳密な行間によりクリップされるインライン画像を検出可能に。またMCP起動時のエージェントCLI解決をPATH経由に修正し、CLIフロントエンドと常駐モード間で `set`/`view`/`batch`/`query` の実装を共通化。
* **2026-10-12**: `v1.0.157` リリース。PowerPointの `ctrTitle` プレースホルダー継承、非表示図形の描画スキップ、マスター装飾のレイヤー順（レイアウトの下）を修正。
* **2026-10-09**: `v1.0.156` リリース。Wordの `sectPr` 要素順序修正や行グリッドでの `w:line` 倍率保持、PowerPointのレイアウト画像プレースホルダーのHTMLプレビュー描画改善を実施。
* **2026-09-30**: `v1.0.153` リリース。Excelシートのヘルプスキーマ整合化、Wordスタイル子要素の順序修正、Excel共有文字列の具象化インデックス解決に対応。
* **2026-09-22**: `v1.0.152` リリース。クエリ機能で `>` コンビネータが親述語を子へ再適用してしまう不具合を修正。
* **2026-07-22**: `v1.0.140` リリース。Excelのセル内画像を `dump` 経由でラウンドトリップ可能に修正。
* **2026-03-15**: OfficeCLIが公開され、AIエージェント向けOfficeスイートとしての地位を確立。`.docx`, `.xlsx`, `.pptx` の作成・読み取り・編集、ヘッドレスHTML/PNGレンダリング、ライブプレビュー（Watch機能）、MCPサーバー機能、Python SDK、テンプレートマージ機能を提供。

(出典: [iOfficeAI/OfficeCLI GitHub Releases](https://github.com/iOfficeAI/OfficeCLI/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (OfficeCLI) | python-pptx / python-docx / openpyxl | LibreOffice (headless) | ONLYOFFICE | MarkItDown |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | Word / Excel / PPT 作成・編集 | ◎<br><small>単一バイナリで3形式に対応</small> | ◯<br><small>形式ごとに別ライブラリが必要</small> | ◯<br><small>包括的に対応</small> | ◎<br><small>フル機能のOffice互換スイート</small> | ×<br><small>読み取り・Markdown変換専用</small> |
| **連携・拡張** | AIエージェント / MCP連携 | ◎<br><small>MCP内蔵・スキル11種同梱</small> | ×<br><small>独自実装が必要</small> | ×<br><small>GUI主体の設計</small> | △<br><small>プラグイン中心</small> | ◯<br><small>LLM向けテキスト抽出に特化</small> |
| **プレビュー** | ライブプレビュー / PNG出力 | ◎<br><small>内蔵HTML・PNG・Watch対応</small> | ×<br><small>非対応</small> | ◯<br><small>PDF/画像エクスポート対応</small> | ◎<br><small>ネイティブGUIエディタ</small> | ×<br><small>非対応</small> |
| **数式・データ** | Excel数式自動評価 | ◎<br><small>350種超を書き込み時評価</small> | ×<br><small>数式評価は非対応</small> | ◎<br><small>Calcエンジンで完全評価</small> | ◎<br><small>表計算エンジン内蔵</small> | ×<br><small>非対応</small> |
| **操作性** | クエリ / テンプレート差し込み | ◎<br><small>CSSライク検索・merge対応</small> | △<br><small>Pythonコード走査が必要</small> | ×<br><small>UNO API操作が複雑</small> | ◯<br><small>GUI・JSマクロ対応</small> | ×<br><small>Markdown出力のみ</small> |
| **環境** | 依存関係の軽量さ | ◎<br><small>単一バイナリ・依存なし</small> | ◯<br><small>Python環境が必要</small> | △<br><small>本体インストールが大規模</small> | △<br><small>サーバー/デスクトップ導入が必要</small> | ◯<br><small>軽量Pythonパッケージ</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール (OfficeCLI)** | AIエージェント向けの単一バイナリCLI / MCPサーバー | AI連携、軽量、3形式統合、HTML/PNGレンダリングと350+数式評価を内蔵 | 複雑なレイアウトの完全再現やマクロには限界、GUIは別アプリ依存 | AIエージェントにOfficeファイルを自律作成・編集・視覚検証させたい場合や、軽量なCI/CD自動化を行いたい場合 |
| **python-pptx / python-docx / openpyxl** | Python言語特化のOOXML操作ライブラリ群 | 既存Pythonアプリへの直接組み込みと細やかなコード制御 | 形式ごとに別ライブラリが必要で、レンダリングや数式評価を別途要する | 既存のPythonバックエンド内で決定論的にドキュメントを組み立てたい場合 |
| **LibreOffice (headless)** | フル機能のOSSオフィススイート | 互換エンジンとしての成熟度と高精度PDF変換 | インストール容量が大きく起動が重い、AIエージェント連携は非ネイティブ | 完全なOffice互換レンダリングや高精度PDF変換が必要な場合 |
| **ONLYOFFICE** | コラボレーション対応のOSSオフィススイート | ブラウザでの共同編集とMS Office互換のGUI操作性 | AIエージェント向けCLI/MCP自動化には不向き | 人間同士でのオンライン共同編集やドキュメント管理基盤が必要な場合 |
| **MarkItDown** | Microsoft製のLLM向けドキュメント→Markdown変換ツール | PDF・Office・HTML・EPub等を簡潔にMarkdown化できる | 書き込み・編集・新規作成・レイアウト保持には非対応 | RAGやLLM入力向けに既存Officeファイルからテキストを高速抽出したい場合 |

## **18. 総評**

* **総合的な評価**:
  * OfficeCLIは、「AIエージェントがMicrosoft Officeファイルを安全・軽量・高精度に操作し、自らレンダリング結果を見て修正する」という要件に対して、単一バイナリ・MCPサーバー・内蔵HTML/PNGレンダラー・350種以上のExcel数式エンジン・公式SDKをすべて統合した決定版OSSツールである。2026年12月時点でGitHubスター34,000超・`v1.0.165` に達しており、CSP導入やOrigin検証強化などのセキュリティ改善、CJKフォント描画修正も含めて成熟度が急速に高まっている。
* **推奨されるチームやプロジェクト**:
  * Claude Code、Cursor、VS Code等のAIエージェントを活用して資料作成・データ分析レポート生成を自動化したい開発チーム。
  * DockerやCI/CD環境でOfficeライセンスや重い依存パッケージを入れずに、`.docx` / `.xlsx` / `.pptx` の生成・差し込み（`merge`）・品質検証（`validate`）を行いたいプロジェクト。
* **選択時のポイント**:
  * AIエージェント連携の容易さ・単一バイナリの軽量さ・視覚的フィードバックループを重視するならOfficeCLIが最適。一方、人間による共同編集GUIが主目的なら「ONLYOFFICE」、LLMへの読み込み・Markdown抽出だけなら「MarkItDown」、完全互換のPDF変換エンジンが必要なら「LibreOffice (headless)」や既存Pythonコードベースでの直接制御が必要なら「python-pptx / python-docx / openpyxl」との使い分け・併用が有効である。
