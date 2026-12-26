---
title: CUAWright 調査レポート
tool_name: CUAWright
tool_reading: シーユーエーライト
category: デスクトップ/GUIエージェント
developer: Microsoft（Microsoft Research）
official_site: https://microsoft.github.io/CUAWright/
date: '2026-12-26'
last_updated: '2026-12-26'
tags:
  - オープンソース
  - エージェント
  - 自律型
  - Python
  - 開発者ツール
description: コーディングモデルにBashターミナルとファイルシステムを提供し、Playwrightスクリプト生成やUbuntu VM操作を通じてブラウザ・デスクトップの長距離タスクを自動化するMicrosoft Research発の最小構成CUAフレームワーク
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AIエージェント開発者
    - 研究者
    - ソフトウェアエンジニア
  latest_highlight: 2026年10月にWebwrightからCUAWrightへ改名・統合し、OSWorld-V2のUbuntu VMデスクトップ実行とarXiv論文を公開
  update_frequency: 高
evaluation:
  score: 79
  base_score: 70
  plus_points:
    - point: 8
      reason: ターミナル・ファイルシステムを唯一のインターフェースとする約3,000行の最小構成で、OSWorld-V2・Online-Mind2Web・Odysseys・CAD系ベンチマークで高い精度と大幅なコスト削減を実証
    - point: 4
      reason: MIT / Apache-2.0のオープンソースとして無料公開され、OpenAI・Anthropic・OpenRouterの複数バックエンドやSkill Factory拡張によるコードスキル再利用に対応
    - point: 4
      reason: Microsoft Researchによる活発な開発・論文公開（GitHubスター6,100超、Claude Code・Codex・Hermes Agent向けプラグイン対応）
    - point: 2
      reason: 実行時の軌跡（trajectory）・スクリーンショット・マニフェストを永続化する設計と、トークン比較用ビューアーによる高い検証性・再現性
  minus_points:
    - point: -4
      reason: ドキュメント・プロンプト・コミュニティサポートが英語中心で日本語非対応
    - point: -3
      reason: デスクトップ実行（cuawright desktop）にPython 3.12+・Docker・Hugging Faceのゲート付きデータセット承認が必要で導入ハードルが高い
    - point: -2
      reason: 2026年公開の研究プロジェクトであり、エンタープライズ向けのSLA・SSO・管理コンソールや一般ユーザー向けGUIは未提供
  summary: 最小限のターミナル駆動アーキテクチャで従来型GUIエージェントを上回る性能・コスト効率を達成した先進的OSSフレームワークだが、導入には開発者・研究者向けの環境構築スキルが求められる。
links:
  github: https://github.com/microsoft/CUAWright
relationships:
  related_tools:
    - Playwright
    - Browserbase
    - Cua Driver
    - Microsoft Scout
    - UI-TARS Desktop
    - OpenCode Browse
    - Hermes Agent
---

# **CUAWright 調査レポート**

## **1. 基本情報**

* **ツール名**: CUAWright（旧称: Webwright）
* **ツールの読み方**: シーユーエーライト（旧称 Webwright: ウェブライト）
* **開発元**: Microsoft（Microsoft Research）
* **公式サイト**: [https://microsoft.github.io/CUAWright/](https://microsoft.github.io/CUAWright/)
* **関連リンク**:
  * GitHub: [https://github.com/microsoft/CUAWright](https://github.com/microsoft/CUAWright)
  * 論文（arXiv）: [CUAWright: A Minimal Unified Interface for Digital Agents](https://arxiv.org/abs/2610.04116)
  * 公式ブログ（Microsoft Research）: [Webwright: A Terminal Is All You Need For Web Agents](https://www.microsoft.com/en-us/research/articles/webwright-a-terminal-is-all-you-need-for-web-agents/)
* **カテゴリ**: デスクトップ/GUIエージェント
* **概要**: CUAWright（旧Webwright）は、Microsoft Researchが開発・公開しているオープンソースのComputer-Use Agent（CUA）フレームワークである。従来の「クリックや入力などの固定されたGUIツールをモデルに与える」方式とは異なり、コーディングモデルにBashターミナルとファイルシステムという最小限のインターフェース（約3,000行のコード）のみを提供する。エージェント自身がPython（Playwrightなど）やCLIスクリプトを書いて実行・検証・修正することで、ブラウザ操作からUbuntu VM上のデスクトップアプリ、CAD作業まで長距離タスクを高精度かつ低コストに自動化する。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のGUIネイティブまたは固定ツール型のWeb・デスクトップエージェントは、1ステップごとにスクリーンショットやDOMを見て単一操作（クリック・入力等）を予測するため、長距離タスクでエラーが蓄積しやすくトークン消費も肥大化する課題があった。CUAWrightは「ブラウザやデスクトップを状態（ステート）の置き場とみなす」発想を改め、ローカルワークスペース（コード・ログ・スクリーンショット）を状態として扱うことで、堅牢性と再利用性を高めている。
* **想定利用者**: AIエージェント研究者、LLM活用アプリ・自動化基盤を開発するソフトウェアエンジニア、Claude Code / Codex / Hermes Agentに高度なブラウザ操作能力を追加したい開発者。
* **利用シーン**:
  * **反復可能なWebタスクの自動化**: フライト検索・在庫監視・求人ボード収集・価格比較などを、モデルなしでも再実行可能なパラメータ化Pythonスクリプト（Playwright）として生成・再利用する。
  * **OS・デスクトップアプリの自動化とベンチマーク再現**: OSWorld-V2のUbuntu Docker VM上でデスクトップアプリやCLIを横断するタスクを実行し、公式評価スコアを再現する。
  * **既存コーディングエージェントへのブラウザ機能拡張**: Claude Code、OpenAI Codex、Hermes Agentのプラグイン／スキル（`cuawright-web`）として導入し、ホストエージェントの契約枠内でブラウザタスクを実行する。
  * **CAD・専門ツール連携や結果の可視化**: 視覚理解とCLI操作を組み合わせたCADタスク（CADGenBench / BenchCAD）や、タスク結果をHTMLダッシュボードに出力するTask Showcaseモードに活用する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["利用者・開発者"]
    A["自然言語タスクと開始URLを指定"]
    F["生成スクリプト・結果を確認"]
  end
  subgraph Runtime["CUAWrightランタイム"]
    B["ワークスペース初期化と計画作成"]
    D["実行結果・スクショを検証し修正"]
  end
  subgraph Model["LLMバックエンド"]
    C["コード・Bashコマンドを生成"]
  end
  subgraph Env["ブラウザ・Ubuntu VM環境"]
    E["PlaywrightやCLIを実行して記録"]
  end
  A --> B
  B --> C
  C --> E
  E --> D
  D -->|"必要なら再実行・修正"| C
  D --> F
```

* **代表的な流れ**: 利用者がタスクと開始条件を与えると、CUAWrightがワークスペースを初期化し、LLMバックエンド（OpenAI / Anthropic / OpenRouter）にコードやBashコマンドの生成を依頼する。ブラウザ（Playwright / Browserbase）またはUbuntu VM上で実行した結果をログやスクリーンショットとして検証・修正し、最終的に成果物（スクリプトや `result.json`）を利用者へ返す。

## **3. 主要機能**

* **ターミナル駆動の統合CUAインターフェース（Code-as-Action）**: Bashコマンド実行とファイルシステム操作を中核インターフェースとし、モデルが自由に探索スクリプトや自動化プログラムを作成・デバッグしてブラウザおよびデスクトップを操作できる。
* **2つのWeb実行モード（Script-based / Live-browser）**: 再利用可能なPythonスクリプト（`final_script.py`）を生成するスクリプトベースモードと、OpenAIのネイティブ `run_command` ツール呼び出しでBrowserbaseクラウドセッションを維持しながら逐次操作するライブブラウザモードを備える。
* **OSWorld-V2対応デスクトップ実行（`cuawright desktop`）**: 固定化されたOSWorld-V2 Ubuntu Docker VM上で永続ターミナルActorを動作させ、任意タスクの実行（`cuawright desktop run`）および公式ベンチマークの再現・採点（`cuawright desktop reproduce osworld`）をサポートする。
* **Skill Factory（オプション拡張）**: `cuawright-skill-factory` 拡張により、解決済みタスクから生成されたスクリプトを検証・パラメータ化し、モデル呼び出しなし（約40秒・ゼロトークン）で単独再実行できるコードスキルライブラリを構築・再利用する。
* **マルチバックエンドLLM対応**: OpenAI（Responses API互換エンドポイントを含む）、Anthropic、OpenRouterのバックエンドをYAML設定ファイル（`model_openai.yaml` 等）の重ね合わせで切り替えられる。
* **視覚検証・自己反省ツール**: `image_read`（ライブモードで画像をコンテキストに添付）、`image_qa`、`self_reflection`（軌跡全体のスクリーンショットを判定）などの補助ツールを搭載する。
* **主要コーディングエージェント向けプラグイン／スキル**: `.claude-plugin/`・`.codex-plugin/` のマーケットプレイスマニフェストおよび `skills/cuawright-web/` を同梱し、Claude Code（`/cuawright:run`・`/cuawright:craft`）、OpenAI Codex（`@cuawright-web`）、Hermes Agent（`/cuawright-web`）に統合できる。
* **Task Showcase（HTMLダッシュボード出力）**: `-c task_showcase.yaml` を指定して実行すると `task.json` と `report.json` を生成し、同梱のFlaskアプリ（`assets/task_showcase/app.py`）で反復タスクの結果を一覧表示できる。
* **Trajectory Comparison & Viewer**: CUAWright（Webwright）の `raw_responses.jsonl` / `trajectory.json` と、Codex・GitHub Copilotのセッションログを並べてトークン消費や実行軌跡を比較できるブラウザビューアーを提供する。
* **後方互換のパッケージ構成**: Webwrightからの改名後も `webwright` CLIコマンドおよびPythonインポート互換レイヤー（`src/webwright/__init__.py`）を維持している。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの最小構成CLI・エージェントハーネス（全体約3,000行）。ブラウザランタイム（`cuawright.webwright`）とデスクトップランタイム（`cuawright.desktop`）はループ・メッセージ管理・コンパクション・完了判定を共有しない独立構成を採用している。

```mermaid
flowchart TB
  subgraph CLI_Layer["CLI・プラグイン層"]
    CLI["cuawright CLI (web / desktop)"]
    Plugin["Claude Code / Codex / Hermesスキル"]
  end
  subgraph Core_Layer["ランタイム層"]
    WW["cuawright.webwright (ブラウザループ)"]
    DT["cuawright.desktop (デスクトップActor)"]
    SF["cuawright-skill-factory (任意拡張)"]
  end
  subgraph Model_Layer["LLMバックエンド層"]
    API["OpenAI / Anthropic / OpenRouter / Responses互換"]
  end
  subgraph Exec_Layer["実行環境・成果物"]
    PW["Playwright Chromium / Browserbase"]
    VM["OSWorld-V2 Ubuntu Docker VM"]
    WS["ローカルワークスペース (code / trace / screenshot)"]
  end
  CLI --> WW
  CLI --> DT
  Plugin --> WW
  WW --> API
  DT --> API
  WW --> PW
  DT --> VM
  WW --> WS
  DT --> WS
  WS -->|"解決済みスクリプトを抽出"| SF
  SF -->|"検証済みスキルとして再利用"| WW
```

* **主要コンポーネントとデータフロー**:
  * **コア・ブラウザ層（`src/cuawright/core/`, `webwright/`）**: `httpx`・`pydantic`・`playwright`・`typer` を用いた薄い実装で、各モデルバックエンドは約150〜200行に抑えられている。
  * **デスクトップ層（`src/cuawright/desktop/`）**: 固定バージョンのOSWorld-V2（`v2026.08.08`、Docker VMアーティファクト `v2026.06.24`）を起動し、ゲストブリッジ経由でコマンド実行・スクリーンショット取得を行う。単なるテキスト応答ではタスクを完了できず、VM内の `python /opt/cuawright-tools/submit.py` 実行が完了条件となっている。
  * **成果物（アーティファクト）**: ブラウザ実行では `trajectory.json`・`raw_responses.jsonl`・スクリーンショット・`final_script.py` を保存する。デスクトップ実行では `manifest.json`・`trace.jsonl`（参照画像は埋め込み）・`result.json`（公式タスク時は評価スコア含む）を出力する。
* **特筆すべき要素技術**:
  * **Workspace-as-State**: ブラウザセッションではなくローカルのコード・ログ・スクリーンショットを状態として永続化し、ブラウザは使い捨ての実行環境として扱う。
  * **Skill Factoryの再利用ゲート**: 新規スキル登録前に正解データとの比較（または出力形状と自己申告成功フラグによるフォールバック判定）を行い、モデルなしのリプレイ検証を通過したものだけをライブラリ化する。
  * **Responses API URL正規化**: `--responses-url` に `/responses` で終わるフルPOST URLを受け取り、末尾セグメントだけを除いてOpenAI SDKのAPIルートを算出する設計により、ゲートウェイ利用時の二重付与を防止している。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **ブラウザ実行**: Python 3.10+、Playwright経由でインストールしたChromium、利用するLLMバックエンド（OpenAI / Anthropic / OpenRouter）のAPIキー。ライブブラウザモード利用時はさらにBrowserbaseのアカウント・認証情報が必要。
  * **デスクトップ実行**: Python 3.12+、Docker、Responses互換モデルAPIキー、Hugging Face上のゲート付きデータセット（`xlangai/osworld_v2_tasks`・`xlangai/osworld_v2_assets_gated`）へのアクセス承認。
* **インストール/導入**:

  ```bash
  git clone https://github.com/microsoft/CUAWright.git
  cd CUAWright

  # ブラウザランタイムの基本インストール
  pip install -e .
  playwright install chromium

  # オプション: デスクトップ実行 / Skill Factory を追加する場合
  pip install -e ".[desktop]"
  pip install -e ".[skill-factory]" -e extensions/skill-factory
  ```

* **初期設定**:
  * バックエンドに応じた環境変数を設定する（例: `OPENAI_API_KEY`、`ANTHROPIC_API_KEY`、`OPENROUTER_API_KEY`）。ライブブラウザモードでは `BROWSERBASE_API_KEY` と `BROWSERBASE_PROJECT_ID` も設定する。
  * デスクトップ実行では、認証情報を所有者専用（権限 `0600`）のファイルに保存し、`--credentials` で渡す。APIキーはコードやレポートに直接書かず環境変数・専用ファイルで管理する。
* **クイックスタート**:

  ```bash
  # スクリプトベースのブラウザ実行（例: OpenAIバックエンド）
  python -m cuawright.webwright.run.cli main \
      -c base.yaml -c model_openai.yaml \
      -t "Report the page title and the destination of its main link." \
      --start-url https://example.com \
      --task-id demo_openai \
      -o outputs/default
  ```

  ```bash
  # ライブブラウザモード（Browserbaseセッションを維持）
  cuawright-web main -c best_default_judge_json_persistent_cli.yaml -c model_openai.yaml \
      -t "<task>" --start-url "<url>" --task-id example -o outputs/example
  ```

  ```bash
  # OSWorld-V2公式タスクの再現実行（setup.jsonと認証情報ファイルを指定）
  cuawright desktop reproduce osworld \
      --setup /absolute/path/to/setup.json \
      --credentials /absolute/path/to/api-key \
      --results /absolute/path/to/results/task-001 \
      --task-id 001 --model YOUR_MODEL --reasoning xhigh
  ```

  Claude Codeでプラグインとして利用する場合:

  ```text
  /plugin marketplace add microsoft/Webwright
  /plugin install cuawright@cuawright
  /cuawright:craft search a ticket on Google Flights from LAX to SFO depart June 7 return June 14
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なベンチマーク性能とコスト効率**: 同一モデルで他ハーネスと比較し、OSWorld-V2で67.9%（GPT-5.6 Sol、単独比+5.2pt・APIコスト-$9.5/タスク）および63.2%（GPT-5.5、公式エージェント比+15.7pt・APIコスト-$6.0/タスク）を達成している。Web領域でもOnline-Mind2Webで88.1%、Odysseysで77.5%（GPT-5.4）、CAD領域でもBenchCADで79.0% mean IoU（GPT-5.5）・CADGenBenchで55.7%（GPT-5.6 Sol）と幅広い領域で優位性を示した。
* **約3,000行の極めて読みやすいコードベース**: 隠れた重量級フレームワークに依存せず、ループ・環境・モデル・CLIが明確に分離されているため、研究・デバッグ・フォークが容易である。
* **コード資産としての再利用（Skill Factory）**: 実行結果が一過性の操作履歴で終わらず、パラメータ化されたPythonスクリプトとして残る。WebArena（10テンプレート・3サイト・GPT-5.4）の評価では、スキル再利用により未知タスクの精度が55%→70%（+15pp）に向上し、学習後は約40秒・ゼロトークンで単独再実行できる。
* **既存エージェントエコシステムとの親和性**: Claude Code・OpenAI Codex・Hermes Agentのプラグイン／スキルとして即座に組み込めるため、追加のLLM API課金なしでホスト側のサブスクリプションを活用できる。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の不足**: README・ドキュメント・内蔵プロンプト・Issue議論はすべて英語であり、日本語UIや日本語公式サポートは提供されていない。
* **デスクトップ実行環境の構築ハードル**: `cuawright desktop` はPython 3.12+とDockerに加え、Hugging Face上のゲート付きリポジトリへのアクセス承認とOSWorld-V2 VMイメージのセットアップが必要となる。また、VM内で作成したファイルはホストへ自動コピーされない。
* **Skill Factoryのフォールバック判定リスク**: 正解データ（gold answer）がない場合、出力形式とエージェントの自己申告成功フラグのみでスキル登録を許可するフォールバック動作となり、誤った回答を含むスクリプトがライブラリに混入し得る。
* **研究OSSゆえの運用機能の不在**: 非エンジニア向けのGUI管理画面、エンタープライズ向けのSSO・RBAC・SLA付きサポートなどは提供されていない。また、`cuawright-web` のライブモードはBrowserbaseの認証情報・課金を前提としている。
* **エージェント実行に伴うセキュリティ考慮**: モデルに任意のBashコマンドとPythonスクリプトを実行させる設計のため、ローカル環境で直接動かす場合は実行権限やネットワークアクセスの隔離に注意が必要である。

## **8. 料金プラン**

CUAWright自体はオープンソースソフトウェア（ブラウザ層はMIT、デスクトップ層はApache-2.0）として無料で利用できる。ただし、実行に必要な外部LLM API・クラウドブラウザ・インフラの費用は利用者負担となる。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **CUAWright 本体（OSS）** | 無料 | MIT / Apache-2.0ライセンス。`cuawright web`・`cuawright desktop`・各種プラグインを無料利用可能 |
| **LLM API利用料（従量課金）** | 各社API料金に準拠 | OpenAI・Anthropic・OpenRouter等のAPIキーを使用。プラグイン経由ならホスト側サブスクリプションを利用可能 |
| **Browserbase（ライブモード時）** | 無料枠あり / 有料$20/月〜 | `best_default_judge_json_persistent_cli.yaml` でクラウドブラウザセッションを維持する場合に必要 |

* **課金体系**: ソフトウェア本体は完全無料。従量課金は接続するLLMプロバイダおよびBrowserbaseの利用量に応じて発生する。
* **無料トライアル**: オープンソースのため試用期間の制限はない。

## **9. 導入実績・事例**

* **導入企業**: 2026年5月公開（2026年10月にCUAWrightへ統合）の比較的新しいMicrosoft Research発の研究プロジェクトのため、商用企業の公開導入事例はまだ少ない。
* **導入事例**: Microsoft Research自身による大規模ベンチマーク評価（OSWorld-V2、Online-Mind2Web、Odysseys、WebArena、CADGenBench、BenchCAD）および、GitHubリポジトリ上の反復タスクダッシュボード（Task Showcase）やCodex / GitHub Copilotとのトークン比較事例が公開されている。
* **対象業界**: AI研究機関、エージェント開発スタートアップ、社内自動化・QA自動化を検証するソフトウェア開発チーム。

## **10. サポート体制**

* **ドキュメント**: GitHubの [README.md](https://github.com/microsoft/CUAWright) に加え、`docs/browser.md`、`docs/desktop.md`、`REPRODUCE.md`、`extensions/skill-factory` 配下のREADME、プロジェクトページ（[microsoft.github.io/CUAWright](https://microsoft.github.io/CUAWright/)）が整備されている。
* **コミュニティ**: GitHub Issues / Pull Requestsが中心（2026年12月時点で約6,132スター、393フォーク、オープンIssue 53件）。
* **公式サポート**: 商用SLA付きの有償サポート窓口（電話・日本語チャット等）は提供されていない。セキュリティ脆弱性の報告は公開Issueではなく、Microsoft標準窓口（`https://aka.ms/SECURITY.md`）を利用する。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 自前のホステッドSaaS APIは持たず、Pythonライブラリ（`cuawright.webwright` / `cuawright.desktop`）およびCLI（`cuawright` / `cuawright-web` / `cuawright-desktop` / 互換 `webwright`）として提供する。
* **外部サービス連携**:
  * **LLMバックエンド**: OpenAI（Responses API互換含む）、Anthropic、OpenRouter
  * **ブラウザ基盤**: Playwright（ローカルChromium）、Browserbase（クラウドセッション）
  * **デスクトップ・データセット基盤**: Docker、OSWorld-V2、Hugging Face Hub
  * **コーディングエージェント**: Claude Code、OpenAI Codex、Hermes Agent、GitHub Copilot（Trajectory Viewerでトレース比較対応）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python 3.10+ / Playwright** | ◎ | ファーストクラスサポート。生成スクリプトもPython/Playwrightで直接保守可能 | デスクトップ機能はPython 3.12+が必須 |
| **Claude Code / OpenAI Codex** | ◎ | 同梱のプラグインマニフェストで即導入可能。追加APIキー不要 | ホストエージェント側のトークン消費が大きくなる傾向あり |
| **Docker / Ubuntu（Linux）** | ◎ | OSWorld-V2のVM実行や安全な隔離環境構築に最適 | ゲート付きHugging Faceアセットの事前取得が必要 |
| **Browserbase** | ◯ | ライブブラウザモードの設定ファイルが標準添付されている | APIキーとプロジェクトIDの契約・設定が必要 |
| **Node.js / TypeScript** | △ | Pythonランタイムが中心のため直接のTS SDKは未提供 | CLI呼び出し経由での連携が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ユーザー認証・SSO機能は非搭載（CLI/OSSフレームワークのため）。デスクトップ実行時のAPI認証情報は所有者のみ読み取り可能なモード `0600` ファイルに限定し、公開設定やブラウザスナップショットから認証情報・プロキシパス・エンドポイント識別子を除外する実装がとられている。
* **データ管理**: ローカルファースト設計で、`manifest.json`・`trace.jsonl`・`result.json`・スクリーンショット等は利用者のローカルディスクに保存される。ただし、推論リクエスト時はプロンプトおよび画面情報が選択したLLMバックエンド（OpenAI / Anthropic / OpenRouter等）へ送信され、ライブモード時はBrowserbaseのクラウド環境を経由する。
* **準拠規格**: MicrosoftのOSSリポジトリとしてMIT / Apache-2.0のデュアルライセンス（ブラウザ層: MIT、デスクトップ層: Apache-2.0）を採用し、脆弱性報告は [https://aka.ms/SECURITY.md](https://aka.ms/SECURITY.md) に準拠する。SOC 2やISO 27001などの単独SaaS認証は該当しない（各クラウドAPIプロバイダの規約に依存）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 基本はCLIベースであり、一般ユーザー向けのデスクトップGUIやノーコード画面は持たない。一方で、反復タスク結果を表示するFlask製ダッシュボード（Task Showcase）や、ブラウザ上でハーネス間のトークン消費・実行過程を比較できるTrajectory Comparison & Viewerが同梱されている。
* **学習コスト**: Python・Playwright・Docker・Gitの基本知識がある開発者であれば、ブラウザ実行は数コマンドで試せるため学習コストは低い。ただし、OSWorld-V2のデスクトップベンチマーク再現やSkill Factoryのカスタマイズには中〜高程度の環境構築知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **まずはスクリプトベースモードから始める**: 反復実行するWebタスクは `final_script.py` として出力させ、必要に応じて `/cuawright:craft` やSkill Factoryでパラメータ化することでLLM呼び出しコストを大幅に削減する。
  * **検証用ツールのモデル設定を分離する**: `image_qa` や `self_reflection` を単独実行する際は、`--model-config` にリポジトリ・結果ディレクトリの外にある専用YAMLファイルの絶対パスを指定する。
  * **Trajectory Viewerでハーネス効率を計測する**: 同じタスクをCUAWrightハーネスとCodex等のスキル経由で実行し、トークン消費の差（公式例では入力トークン約42万 vs 約327万）を定量的に比較する。
* **陥りやすい罠 (Antipatterns)**:
  * **非隔離のホスト環境での無制限実行**: モデルが任意のBash・Pythonコードを生成実行するため、機密情報や本番認証情報を含む環境でそのまま動かすのは避け、Docker VMや専用ワークスペースに隔離する。
  * **タスクショーケース設定の付け忘れ**: `base.yaml` 単体ではダッシュボード用の `report.json` は出力されないため、必ず `-c task_showcase.yaml` を重ねる必要がある。
  * **正解データなしの自動スキル登録の過信**: Skill Factoryのフォールバック判定は誤答を通過させる可能性があるため、業務投入前に生成スクリプトの出力を目視・テストで検証する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/machinelearningnews、r/ClaudeCode等）、Hacker News、GitHub（スター数・Issue動向）、Microsoft Research公式ブログ。なお、G2・Capterra・ITreviewには研究OSSのためレビューの登録なし。
* **総合評価**: 定量レビューサイト上のスコアはないが、GitHubでは公開から約8ヶ月（2026年4月作成〜12月時点）で6,132スター・393フォークを獲得し、コミュニティの注目度は非常に高い。
* **ポジティブな評価**:
  * 「モデルがコーディングに強くなるほど、過剰なツールスキーマや固定GUIラッパーはコンテキストを浪費する足かせになる」という “Bitter Lesson” 的なアプローチが高く評価されている（Reddit / Hacker Newsの議論より要約）。
  * 同一モデル（GPT-5.5 / GPT-5.4等）で公式GUIエージェントを大きく上回りつつAPIコストを大幅に削減したベンチマーク結果（OSWorld-V2、Odysseys等）が驚きをもって迎えられている。
  * 生成された自動化スクリプトをローカルに保存・再利用できる点や、Claude Code・Codexプラグインとしてすぐ試せる点が開発者から好評を得ている。
* **ネガティブな評価 / 改善要望**:
  * 研究プロジェクト特有の設計として、デスクトップ実行（OSWorld-V2 VM）のセットアップやHugging Faceゲート承認が煩雑という指摘がある。
  * 英語ドキュメント・プロンプト前提のため、非英語圏での導入や企業でのガバナンス整備には独自のラップが必要とされている。
  * 実行時にモデルへ広いシェル権限を与える構造から、本番運用時のサンドボックス設計・安全性評価を求める声が挙げられている。
* **特徴的なユースケース**:
  * Web調査・価格比較などの反復タスクを1度エージェントに解かせ、生成されたPlaywrightスクリプトを定期バッチやTask Showcaseダッシュボードとして運用する使い方。
  * Claude CodeやCodexのプラグインとして組み込み、開発中のWebアプリ確認や外部リサーチをターミナル内で完結させる使い方。

## **16. 直近半年のアップデート情報**

* **2026-10-27**: GitHub Actionsのピン留め対応（PR #68）を `main` ブランチへマージ。
* **2026-10-06**: arXiv論文（`2610.04116`）、最新ベンチマーク結果、デモ動画、プロジェクトページリンクをREADMEに追加。デスクトップ実行のデフォルト推論強度を `xhigh` に設定し、ブラウザワークフロー手順（`docs/browser.md`）を整備。
* **2026-10-05**: WebwrightからCUAWrightへの改名を実施し、OSWorld-V2デスクトップランタイム（`cuawright.desktop`）を追加。Skill Factoryをオプション拡張（`cuawright-skill-factory`）として分離し、セットアップドキュメント・プライバシーテスト等を整理。
* **2026-10-04**: ツール応答のデフォルト化および永続ブラウザの軌跡検証機能を追加（PR #75）。
* **2026-09-01**: 永続ステップ実行ブラウジングとネイティブ `run_command` ツール呼び出しにより、Online-Mind2Webで88.1%、Odysseysで77.5%へ性能向上。
* **2026-08-24**: CIのGitHub ActionsをフルレングスのコミットSHAに固定化。
* **2026-08-03**: 解決済みスクリプトから検証済み・パラメータ化コードスキルを生成・再利用する「Web Skill Factory」をマージ（PR #62）。

出典: [GitHub コミット履歴（microsoft/CUAWright）](https://github.com/microsoft/CUAWright/commits/main)、[GitHub リポジトリ（microsoft/CUAWright）](https://github.com/microsoft/CUAWright)

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | CUAWright | Cua Driver | Microsoft Scout | UI-TARS Desktop | Browserbase |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **操作対象** | Webブラウザ自動化 | ◎<br><small>Playwrightスクリプト生成・ライブ操作</small> | ◯<br><small>バックグラウンド操作対応</small> | ◯<br><small>ブラウザ横断タスク実行</small> | ◯<br><small>GUI操作ベースで対応</small> | ◎<br><small>クラウドブラウザ基盤に特化</small> |
| **操作対象** | デスクトップ・OS操作 | ◎<br><small>OSWorld-V2 Ubuntu VMで高精度</small> | ◎<br><small>macOS/Windows/Linuxネイティブ</small> | ◎<br><small>ファイル・シェル・M365横断</small> | ◎<br><small>マルチモーダルGUI操作</small> | ×<br><small>ブラウザ専用</small> |
| **設計思想** | ターミナル・コード駆動 | ◎<br><small>Bashとスクリプト生成が主軸</small> | ◯<br><small>API/バックグラウンド制御</small> | ◯<br><small>シェル連携対応</small> | △<br><small>GUIアクション予測が中心</small> | ◯<br><small>Playwright等から接続</small> |
| **再利用性** | スクリプト・スキル化 | ◎<br><small>Skill Factoryでゼロトークン再実行</small> | △<br><small>基盤層で個別実装が必要</small> | △<br><small>ワークフロー中心</small> | ×<br><small>都度VLM推論が基本</small> | △<br><small>利用者側でスクリプト管理</small> |
| **導入・運用** | オープンソース / 無料 | ◎<br><small>MIT / Apache-2.0</small> | ◎<br><small>OSS（無料）</small> | ×<br><small>商用（M365等要契約）</small> | ◎<br><small>OSS（無料）</small> | △<br><small>非OSS（無料枠あり・$20/月〜）</small> |
| **エンタープライズ** | 商用サポート・管理基盤 | ×<br><small>研究OSSのため非提供</small> | △<br><small>OSS中心</small> | ◎<br><small>Microsoftエンタープライズ基盤</small> | △<br><small>コミュニティ中心</small> | ◎<br><small>クラウド管理・商用プランあり</small> |
| **非機能要件** | 日本語対応 | ×<br><small>英語ドキュメント・プロンプトのみ</small> | △<br><small>英語中心</small> | ◯<br><small>M365連携領域で対応</small> | △<br><small>英語・中国語中心</small> | △<br><small>英語UI・ドキュメント中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **CUAWright** | ターミナルとファイルシステムを唯一の行動空間とする最小構成のブラウザ＋デスクトップCUAフレームワーク | ベンチマーク性能とコスト効率が高い。解決手順をPythonスクリプト・スキルとして再利用可能 | 英語中心、デスクトップVM構築の手間、研究OSSゆえ商用サポートなし | 長距離Web/デスクトップタスクを低コストに自動化したい開発者・研究者、Claude Code / Codexにブラウザスキルを追加したい場合 |
| **Cua Driver** | ユーザーのマウスカーソルやフォーカスを奪わずバックグラウンドでアプリを操作するOSS基盤 | macOS・Windows・Linuxのネイティブアプリを裏側で並行操作できる | 単独のエージェントハーネスではなく基盤寄り | 実マシンの作業を邪魔せずに複数アプリを自動操作したい場合 |
| **Microsoft Scout** | ファイル・シェル・ブラウザ・Microsoft 365を横断する企業向け常時稼働デスクトップAI | エンタープライズ向けの統合・ガバナンス・M365連携 | 非OSSでライセンス体系が複雑（要問い合わせ） | 企業全体でM365・セキュリティ統制付きのエージェントを導入したい場合 |
| **UI-TARS Desktop** | 視覚言語モデル（VLM）によるGUI直接操作を行うOSSデスクトップエージェント | 画面ベースの直感的な操作とローカルモデル活用のしやすさ | 長距離タスクでのステップ増・コスト増、コード再利用性の弱さ | GUI操作を視覚ベースで完結させたい場合やOSSのVLMを試したい場合 |
| **Browserbase** | AIエージェント向けクラウドヘッドレスブラウザインフラ | セッション管理・スケーリング・観測性が高くCUAWrightとも補完関係にある | ブラウザ専用でデスクトップ操作は非対応 | ブラウザ実行インフラを自社運用せずクラウドに任せたい場合 |

## **18. 総評**

* **総合的な評価**:
  * CUAWrightは、「強力なコーディングモデルには複雑なGUIツール群よりも、シンプルなBashターミナルとファイルシステムを与えるべき」という設計思想を実証した注目度の高いオープンソースフレームワークである。Web（Online-Mind2Web・Odysseys）、デスクトップ（OSWorld-V2）、CAD（BenchCAD・CADGenBench）のいずれにおいても、従来型ハーネスを上回るスコアと大幅なAPIコスト削減を同時に達成している点は非常に評価できる。一方で、日本語非対応・デスクトップVMの環境構築コスト・研究OSSゆえの商用サポート不在といった制約もあり、現時点では開発者・研究者向けの高度な基盤という位置づけである。
* **推奨されるチームやプロジェクト**:
  * PlaywrightベースのWeb自動化スクリプトをLLMで効率よく生成・保守したいエンジニアリングチーム。
  * Claude Code・OpenAI Codex・Hermes Agentのブラウザ操作能力をプラグインで強化したい開発者。
  * OSWorld-V2やWebArena等でComputer-Use Agentの研究・ベンチマーク比較を行う研究チーム。
* **選択時のポイント**:
  * 再現可能なコード資産として自動化を残したい場合や、長距離タスクのAPIコストを抑えたい場合はCUAWrightが最有力候補となる。逆に、非エンジニア向けの完成品UIやMicrosoft 365・エンタープライズ統制を求める場合はMicrosoft Scout、ユーザーの操作を邪魔しないネイティブアプリ制御にはCua Driver、ブラウザのクラウド実行基盤だけが必要ならBrowserbaseの選択（またはCUAWrightライブモードとの併用）が適切である。
