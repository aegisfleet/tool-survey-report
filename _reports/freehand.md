---
title: Freehand 調査レポート
tool_name: Freehand
tool_reading: フリーハンド
category: 自律型AIエージェント
developer: Microsoft Research
official_site: https://microsoft.github.io/FreeHand/
date: '2026-12-08'
last_updated: '2026-12-08'
tags:
  - AI
  - エージェント
  - オープンソース
  - 自律型
  - 開発者ツール
description: 約200語の最小限プロンプト、単一のbashツール、モデル自身が編集可能なコンテキスト、およびメーターのみをフロンティアモデルに与え、判断をモデルに委ねるMicrosoft Research製のオープンソースエージェントハーネス。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料 (OSS / MITライセンス、API利用料別途)
  target_users:
    - 開発者
    - AI研究者
    - 自律型エージェント活用者
  latest_highlight: 2026年12月に論文（arXiv:2612.02442）公開およびPyPI（freehand-ai）でオープンソース化、v0.1.3でBedrock/Azure/Vertex AIプリセット対応
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 6
      reason: 5つのベンチマーク（Terminal-Bench 4、OSWorld 2.1等）の全11設定でファーストパーティ製ハーネスを上回る精度と平均49%のコスト削減を実証
    - point: 4
      reason: MITライセンスのOSSであり、CLI・Web UI・デスクトップアプリ・ACP v1対応と利用形態が豊富
    - point: 4
      reason: モデル自身によるコンテキスト編集や自由なタイムアウト設定など、フロンティアモデルの能力を最大限に引き出す設計
    - point: 4
      reason: OpenAI、Anthropic、Bedrock、Azure、Vertex AI、GitHub Copilot、ローカルLLMなど多様なプロバイダーに対応
    - point: 2
      reason: 非常に活発な開発・更新（2026年12月時点でほぼ連日リリース）
  minus_points:
    - point: -2
      reason: サンドボックス機構やコマンド実行前の承認プロンプトがなく、信頼できないコードにはコンテナやVMでの隔離が必須
    - point: -2
      reason: アルファ版であり、下位・軽量モデルでは従来の手厚いハーネスに劣る（フロンティアモデル専用）
  summary: 過剰な制約を取り払うことでフロンティアモデルの性能・速度・コスト効率を劇的に高める革新的なミニマルエージェントハーネス。サンドボックス非搭載のため実行環境の隔離設計が重要。
links:
  github: https://github.com/microsoft/FreeHand
  documentation: https://github.com/microsoft/FreeHand/blob/main/docs/usage.md
relationships:
  related_tools:
    - Claude Code
    - OpenAI Codex CLI
    - OpenCode
    - Pi
---

# **Freehand 調査レポート**

## **1. 基本情報**

* **ツール名**: Freehand (PyPIパッケージ名: `freehand-ai` / コマンド名: `freehand`)
* **ツールの読み方**: フリーハンド
* **開発元**: Microsoft Research（および西安交通大学・浙江大学・復旦大学等の研究チームによる共同研究プロジェクト）
* **公式サイト**: [https://microsoft.github.io/FreeHand/](https://microsoft.github.io/FreeHand/)
* **関連リンク**:
  * GitHub: [https://github.com/microsoft/FreeHand](https://github.com/microsoft/FreeHand)
  * ドキュメント: [https://github.com/microsoft/FreeHand/blob/main/docs/usage.md](https://github.com/microsoft/FreeHand/blob/main/docs/usage.md)
  * 論文 (arXiv): [https://arxiv.org/abs/2612.02442](https://arxiv.org/abs/2612.02442)
  * PyPI: [https://pypi.org/project/freehand-ai/](https://pypi.org/project/freehand-ai/)
* **カテゴリ**: 自律型AIエージェント
* **概要**: Freehandは、Microsoft Researchが主導する「AgentOpt」シリーズの一環として開発された、判断をすべてAIモデルに委ねるミニマルなオープンソースエージェントハーネスです。「苦い教訓（The Bitter Lesson）」の思想に基づき、従来のハーネスが持つ複雑なシステムプロンプトや20種以上の専用ツール、固定のタイムアウト・自動コンパクションを排し、約200語のランタイム説明、単一の `bash` ツール、モデル自身が編集・管理できるコンテキストファイル、およびコスト・トークン・経過時間を示すメーターのみを提供します。フロンティアモデル（GPT-6-astra、Claude Opus 5.5、Gemini 4 Carbon等）と組み合わせることで、主要ベンチマークにおいて公式のファーストパーティ製ハーネスを上回るスコア、低コスト、高速な実行を実現しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のエージェントハーネス（Codex、Claude Code、Gemini CLI等）が事前に組み込む長大なプロンプトルール、固定ツール群、短いタイムアウト設定、固定しきい値での自動コンテキスト圧縮は、弱いモデルには助けとなる一方、高度なフロンティアモデルにとっては自律的な問題解決を阻害する「檻（足かせ）」となり、無駄なポーリングやコスト増を招いていた課題を解決します。
* **想定利用者**: ソフトウェア開発者、AI研究者、自動化・ベンチマーク評価エンジニア、フロンティアモデルの能力を最大限に引き出したいパワーユーザー。
* **利用シーン**:
  * **自律的なソフトウェア開発・デバッグ**: 既存リポジトリのコード読解、テスト修正、新機能実装、リファクタリングをシェル経由で自律実行する。
  * **長時間タスク・バックグラウンド処理**: 固定タイムアウトに縛られず、モデル自身が適切なタイムアウトやバックグラウンドジョブ実行を判断してビルドや実験を進める。
  * **ブラウザ・デスクトップUI連携やマルチモーダル作業**: モデルが自身でスクリーンショットをトランスクリプトファイルに注入して確認しながらOS操作やWeb確認を行う。
  * **エディタ・Web・ヘッドレスCI連携**: `freehand web`（ブラウザUI）、デスクトップアプリ（ベータ）、`freehand -p`（ヘッドレス）、`freehand acp`（ACP v1プロトコル経由のエディタ連携）など多様な環境でのタスク実行。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["タスク・指示を入力"]
    F["結果確認・必要に応じ /undo や追記"]
  end
  subgraph Harness["Freehand ハーネス"]
    B["約200語のプロンプトと履歴を送信"]
    D["ターン末にメーター (コスト・時間・サイズ) を付与"]
  end
  subgraph Model["フロンティアモデル"]
    C["bash呼び出しやコンテキスト編集を自律判断"]
    E["完了判断・最終サマリーを応答"]
  end
  subgraph OS["OS・シェル環境"]
    C2["bashコマンドを実行し結果を返却"]
  end
  A --> B
  B --> C
  C -->|"bashツール実行"| C2
  C2 -->|"標準出力・エラー"| D
  D -->|"次ターンでコンテキスト確認"| C
  C -->|"ツール呼び出しなしで完了"| E
  E --> F
```

* **代表的な流れ**: ユーザーがCLI・Web UI・デスクトップアプリ等からタスクを指示すると、Freehandは約200語の最小限プロンプトと現在の会話履歴（`transcript`）をフロンティアモデルへ渡します。モデルは単一の `bash` ツールを使ってコマンド実行や自身のコンテキストファイル編集を行い、Freehandは毎ターン末尾にコンテキストサイズ・トークン数・コスト・経過時間のメーターを付与して次の推論へと引き継ぎます。

## **3. 主要機能**

* **最小限のランタイムプロンプト（約200語 / 約0.35Kトークン）**: ルールや手順を強制せず、実行環境と利用可能な `bash` ツール・コンテキストファイルの仕組みのみを簡潔に記述してモデルに自由な戦略立案を委ねます。
* **単一 `bash` ツールによる汎用実行**: ファイル読み書き・検索・編集・Git操作・テスト実行などを専用ツールに分割せず、1つの `bash` ツールからモデルが必要なコマンドやスクリプトを自律的に組み立てて実行します。
* **モデル自身による自己管理型コンテキスト（Editable Memory）**: 会話履歴がJSON/テキストのトランスクリプトファイルとして保存され、モデルが `bash` 経由で直接ファイルを編集・短縮・再構成したり、画像（`image_part`）を追加して次ターンで視覚的に確認したりできます（従来の自動コンパクションもオプションで利用可能）。
* **リアルタイムメーター（Telemetry Meter）**: 各ターンの終わりに、ターン番号、現在のコンテキストサイズ、キャッシュ割合を含むトークン消費量、累積コスト、経過時間を1行でモデルとユーザー双方に提示します。
* **マルチインターフェース（TUI / Web / Desktop / Headless / ACP）**: ターミナルUI（`freehand`）、ローカルブラウザUI（`freehand web`）、Electronベースのデスクトップアプリ（ベータ版：macOS/Linux）、スクリプト向けヘッドレス実行（`freehand -p`）、エディタ連携用のAgent Client Protocol（`freehand acp`）で同一セッションを共有・継続できます。
* **ターン単位の差分確認とロールバック（`/diff`・`/undo`）**: 毎ターンのファイル変更スナップショットを記録し、後からユーザーが手を加えた行を保護しつつエージェントの変更部分のみを安全に巻き戻す機能を備えています。
* **MCPサーバー連携とカスタムフック**: `~/.freehand/config.json` に設定したMCP（Model Context Protocol）サーバーの呼び出しや、コマンド実行前後に介入できる `pre_bash` 等のフック機能を提供します。
* **多様なプロバイダー・ゲートウェイ対応**: OpenAI（ChatGPT Plus/ProログインまたはAPIキー）、Anthropic、Amazon Bedrock、Azure OpenAI / Microsoft Foundry、Google Vertex AI、GitHub Copilot（実験的）、OpenAI互換API（OpenRouter、LiteLLM、ローカルLLM等）を `/model` でセッション中に切り替え可能です。

## **4. 動作原理・システム構成**

```mermaid
flowchart TD
  subgraph UI_Layer["フロントエンド・UI層"]
    TUI["ターミナルUI (prompt_toolkit / Rich)"]
    WebUI["Web UI (127.0.0.1 + トークン認証)"]
    Desktop["デスクトップアプリ (ベータ)"]
    Headless["ヘッドレス / ACP v1 (stdio)"]
  end

  subgraph Core_Loop["Freehand コアランタイム (Python)"]
    Session["セッション・スナップショット管理 (~/.freehand/sessions)"]
    AgentLoop["最小エージェントループ (agent.py)"]
    Prompt["ランタイム説明 (prompt.md 約200語)"]
    Meter["メーター計測 (meter.py)"]
    Transcript["編集可能トランスクリプトファイル"]
  end

  subgraph External_Layer["外部モデル・実行環境"]
    LLM["フロンティアモデルAPI (OpenAI / Anthropic / Bedrock / Vertex 等)"]
    Bash["ローカル Bash シェル (ユーザー権限で実行)"]
    MCP["MCPサーバー (ユーザー設定)"]
  end

  TUI --> Session
  WebUI --> Session
  Desktop --> Session
  Headless --> Session
  Session --> AgentLoop
  Prompt --> AgentLoop
  AgentLoop -->|"会話履歴を送信"| LLM
  LLM -->|"bash呼び出し / 応答"| AgentLoop
  AgentLoop -->|"コマンド実行"| Bash
  Bash -->|"トランスクリプト編集"| Transcript
  Transcript -->|"次ターンで読み込み"| AgentLoop
  Bash -->|"実行結果"| Meter
  Meter -->|"コスト・時間・トークン追記"| AgentLoop
  AgentLoop <-->|"ツール呼び出し"| MCP
```

* **アーキテクチャ**: ローカルファーストのミニマル・クライアント構成。`src/freehand/runtime` 配下のコアランタイムはPython標準ライブラリのみ（Python 3.9互換）で動作するよう設計されており、ターゲットのDockerコンテナ内でも軽量に動作します。CLI・Webサーバー（`127.0.0.1` のトークン保護されたローカルHTTPサーバー）・デスクトップアプリ間でセッション状態（`~/.freehand/sessions/`）を共有します。
* **主要コンポーネントとデータフロー**:
  * **システムプロンプト (`prompt.md`)**: 開始時に約0.35Kトークンの最小限の説明のみをモデルに提供します。
  * **トランスクリプト管理 (`session.py` / `agent.py`)**: 毎ターン後にトランスクリプトファイルを書き出し、モデルが `bash` 経由でファイルを変更した場合、次ターンのAPIリクエストにはモデルが編集した最新の内容が送信されます。オプションで [Pi](https://github.com/badlogic/pi-mono) ベースの自動コンパクションを有効化することも可能です。
  * **スナップショット (`snapshots.py`)**: 各ターン終了時に作業ディレクトリのファイルスナップショット（1MB以下の追跡対象ファイル）を保存し、`/undo` 時の安全な行単位復元を実現します。
* **特筆すべき要素技術**:
  * **モデル主導タイムアウト・ジョブ制御**: 固定タイムアウトを廃止し、モデルが `bash` ツール呼び出しごとにタイムアウト値を指定したり、長時間コマンドをデタッチ（バックグラウンド）実行して後で出力を確認したりできます。
  * **ACP v1 (`freehand acp`)**: stdio経由のAgent Client Protocol v1を公開し、各種エディタやローカルクライアントからFreehandのエージェントループを呼び出せます。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応OS**: macOS（Apple Silicon / Intel）および Linux（WindowsはWSL2経由でCLI・Web UIが動作、ネイティブWindows版は今後対応予定）。
  * **ランタイム**: Python 3.10以上（公式インストールスクリプト利用時は `uv` とPython 3.12が自動導入されます）。デスクトップアプリをソースビルドする場合はNode.js 22.12以上が必要。
  * **認証情報**: ChatGPT（PlusまたはProプラン）アカウント、またはOpenAI・Anthropic・Bedrock・Azure・Vertex AI等のAPIキー/認証情報。
* **インストール/導入**:

  ```bash
  # 公式インストールスクリプト（uv と Python 3.12 を自動セットアップ）
  curl -LsSf https://raw.githubusercontent.com/microsoft/FreeHand/main/install.sh | sh

  # または PyPI / uv から直接インストール
  pip install freehand-ai
  # uv tool install freehand-ai
  ```

  デスクトップアプリ（ベータ）は [GitHub Releases](https://github.com/microsoft/FreeHand/releases) からmacOS用 `.dmg`/`.zip` またはLinux用 `.AppImage`/`.deb`/`.rpm` を入手可能です（未署名のmacOSプレビュー版は初回起動前に `xattr -cr /Applications/Freehand.app` が必要）。

* **初期設定**:

  ```bash
  # ChatGPT Plus/Pro でログイン（デフォルト）
  freehand login

  # または APIキーを登録（対話形式で入力、~/.freehand/auth.json にモード0600で保存）
  freehand login openai
  freehand login anthropic

  # 環境変数で指定することも可能
  export OPENAI_API_KEY="<YOUR_OPENAI_API_KEY>"
  export ANTHROPIC_API_KEY="<YOUR_ANTHROPIC_API_KEY>"
  ```

* **クイックスタート**:

  ```bash
  cd your/project
  freehand                              # 対話セッションを開始
  freehand -c                           # 直前のセッションを継続
  freehand -p "failing test を修正して" # ヘッドレスモードで実行
  freehand web                          # ブラウザUIを起動
  ```

## **6. 特徴・強み (Pros)**

* **フロンティアモデルにおける圧倒的なスコア・コスト・速度の優位性**: 論文（arXiv:2612.02442）の5ベンチマーク×3モデルファミリー（全11設定）の評価で、Codex・Claude Code・Gemini CLI等のファーストパーティ製ハーネスを平均5.1ポイント上回りつつ、平均コストを49%削減、実行時間も短縮（他ハーネスは17〜62%長く所要）しました。
* **無駄なツール定義・プロンプトによるトークンオーバーヘッドの排除**: 開始時のプロンプトが約0.35Kトークンのため、初期コンテキスト消費とシステムプロンプトのキャッシュコストを最小限に抑えられます。
* **モデル自律型の柔軟なコンテキスト＆タイムアウト制御**: モデル自身が不要な出力を削除・要約し、長いテストやビルドに対しても適切なタイムアウトやバックグラウンド実行を選択できるため、不要なリトライやコンテキスト溢れを防ぎます。
* **充実した人間向けインターフェースとセッション互換性**: モデル側の構造は極小ながら、ユーザー側にはTUI・Web UI・デスクトップアプリ・`/undo`・`/diff`・HTMLエクスポート・セッション検索（⌘K）など実用的な開発体験が揃っています。
* **高いプロバイダー柔軟性とMITライセンスの透明性**: 特定ベンダーにロックインされず、単一セッション内でも `/model` でOpenAI・Anthropic・Vertex AI・Bedrock・ローカルモデルを切り替えられます。

## **7. 弱み・注意点 (Cons)**

* **サンドボックス・事前承認プロンプトが非搭載**: モデルのコマンドはユーザー権限（SSHキー、Git、クラウドCLI、環境変数等へのアクセス権を含む）で即座に実行されます。信頼できないリポジトリや無人実行にはDockerコンテナやVMによる外部隔離が必須です。
* **下位・軽量モデルでは従来ハーネスに劣る**: Terminal-Bench 4において、GPT-6 Sol・Claude Sonnet 5.5・DeepSeek V4.1 Flash等の軽量モデルでは各社の公式ハーネスの方が高スコアを記録しており、フロンティアモデルの使用が前提となります。
* **プロンプトインジェクションへのリスク**: 信頼したフォルダで `AGENTS.md` を読み込む制御はあるものの、モデルが読み取る外部ファイルやWebページに悪意ある指示が含まれる場合、サンドボックスがないため任意のコマンドが実行される危険性があります。
* **アルファ版ステータスとWindowsネイティブ未対応**: 開発ステータスはAlpha（デスクトップ版はBeta・未署名プレビュー）であり、Windows環境ではWSL2が必要でネイティブ対応は開発途上です。
* **日本語対応の状況**: README・公式ドキュメントの一部（`README.ja.md` 等）は日本語翻訳が用意されていますが、CLIのUI・ヘルプ・各種エラーメッセージおよび詳細ドキュメント（`docs/*.md`）は主に英語ベースです（AIとの対話自体はモデルの日本語能力に依存して問題なく行えます）。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版 (freehand-ai)** | 無料 (MITライセンス) | CLI・Web UI・デスクトップアプリ・ACP等の全機能が利用可能。別途LLMプロバイダーの契約またはAPI従量課金が必要。 |

* **課金体系**: Freehandソフトウェア自体は完全無料のオープンソースです。モデル利用料は連携するプロバイダー側の体系に依存します（ChatGPT Plus/Proアカウント連携、またはOpenAI/Anthropic/AWS/Azure/Google Cloud等の従量制API課金、あるいはローカルLLMによる無料実行）。
* **無料トライアル**: ソフトウェア自体は無料（オープンソース）。API利用には各プロバイダーのアカウント・クレジットが必要です。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月にオープンソース化されたばかりの研究・開発プロジェクトであるため、一般企業の商業導入事例はまだ公開されていません。開発元であるMicrosoft Researchおよび共同研究機関（西安交通大学・浙江大学・復旦大学）による大規模ベンチマーク評価が中心です。
* **導入事例**: Terminal-Bench 4、Terminal-Bench Science、Agents' Last Exam、OSWorld 2.1、AutomationBenchといったソフトウェア開発・科学計算・OS GUI操作・自動化タスクの標準ベンチマークにおいて、従来の公式ハーネスやOSSハーネスを上回る成果が報告されています。
* **対象業界**: AIエージェント研究機関、フロンティアモデルを活用したソフトウェア開発チーム、自律エージェント評価・ベンチマーク構築分野。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の `README.md`（日本語含む6言語対応）、[docs/usage.md](https://github.com/microsoft/FreeHand/blob/main/docs/usage.md)、[docs/config.md](https://github.com/microsoft/FreeHand/blob/main/docs/config.md)、[docs/security.md](https://github.com/microsoft/FreeHand/blob/main/docs/security.md)、[docs/container.md](https://github.com/microsoft/FreeHand/blob/main/docs/container.md) 等が非常に詳細に整備されています。
* **コミュニティ**: [GitHub Issues](https://github.com/microsoft/FreeHand/issues) およびPull Requestsにてバグ報告・機能要望・コントリビューションを受け付けています（公開直後からGitHubスター数5,700超と高い注目を集めています）。
* **公式サポート**: 商用SLAを伴う公式サポート窓口はありません。サポート方針は [SUPPORT.md](https://github.com/microsoft/FreeHand/blob/main/SUPPORT.md) に記載されており、GitHub Issuesを通じたコミュニティベースの対応となります（脆弱性報告は `SECURITY.md` 参照）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**:
  * **ACP v1 (`freehand acp`)**: エディタや外部クライアントから標準入出力経由でFreehandエージェントを制御するプロトコルを提供。
  * **ヘッドレスJSON出力 (`freehand -p "..." --json`)**: 1行1JSONイベントのストリーミング出力に対応し、CI/CDパイプラインや外部スクリプトから容易に組み込み可能。
  * **MCP (Model Context Protocol)**: `freehand mcp` コマンドおよび `config.json` により、stdio型（永続サーバー含む）やHTTP型の外部MCPサーバーと連携可能。
* **外部サービス連携**:
  * **LLMプロバイダー**: OpenAI (Responses API / ChatGPTプラン)、Anthropic (Messages API)、Amazon Bedrock、Azure OpenAI / Microsoft Foundry、Google Vertex AI、GitHub Copilot (実験的)、OpenRouter / LiteLLM等のOpenAI互換ゲートウェイ。
  * **開発ツール・プラットフォーム**: Git（差分表示・ファイル補完・安全な `/undo` 連携）、Docker / コンテナ環境（`docs/container.md` に専用Dockerfileを提供）、`models.dev` カタログ連携（`freehand models --sync`）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (3.10+)** | ◎ | Freehand自体がPython製であり、`uv` や `pytest` との親和性が高くCLI・ランタイム拡張も容易 | ランタイム内部（`runtime/`）はPython 3.9互換・標準ライブラリのみという制約あり |
| **Linux / macOS (Bash環境)** | ◎ | 単一の `bash` ツールを前提としているため、UNIX系シェルツール群との相性が極めて良い | サンドボックスがないため信頼できないプロジェクトではコンテナ隔離が必要 |
| **Docker / コンテナ環境** | ◎ | 公式にDockerfileと分離手順が提供されており、安全に自律実行させる標準手段 | ネットワークアクセスはLLM通信のため維持される点に留意が必要 |
| **Node.js / TypeScript** | ◯ | プロジェクト内のテストやビルドを `bash` 経由で問題なく実行可能（デスクトップ版もElectron/Node製） | デスクトップ版のソースビルドにはNode.js 22.12以上が必要 |
| **Windows (ネイティブ環境)** | △ | WSL2上のLinux環境であればCLIおよびWeb UIが動作可能 | ネイティブWindowsサポートは未実装（「coming soon」） |

## **12. セキュリティとコンプライアンス**

* **認証**: ChatGPTアカウント（OAuth/デバイスフロー）または各プロバイダーのAPIキーを `~/.freehand/auth.json` にパーミッション `0600` でローカル保存します。Web UI（`freehand web`）は `127.0.0.1` のみで待ち受け、起動時に生成されるアクセストークン付きURLでのみ認証を行います。Cloud Vertex AI連携では `gcloud auth application-default login` を利用します。
* **データ管理**:
  * **テレメトリなし**: Freehand自体は利用状況の分析やテレメトリを一切送信しません（Web/Desktop UIで返信中の公開URLのファビコンをGoogleファビコンサービスから `no-referrer` で取得する通信、および明示的な `freehand models --sync` 等を除く）。
  * **ローカル保存**: セッション履歴は `~/.freehand/sessions/` にプレーンテキストで保存されます。コマンドが標準出力に機密情報を出力するとセッション履歴にも残るため注意が必要です。
  * **環境変数フィルタ**: `config.json` の `shell_environment_policy`（`{"ignore_default_excludes": false}`）を設定することで、`*KEY*`・`*SECRET*`・`*TOKEN*` を含む環境変数をモデルが実行するコマンドへ引き渡さないよう制御できます。
  * **信頼フォルダ制御**: 初回起動フォルダでは信頼確認を行い、未信頼フォルダでは `AGENTS.md`（または `CLAUDE.md`）やプロジェクトスキルを自動ロードしません。
* **準拠規格**: オープンソースプロジェクト（MITライセンス）として提供されるローカルCLI/デスクトップツールであり、SaaSとしてのISO27001やSOC2等の認証取得対象外です（API通信先の各LLMプロバイダー側のコンプライアンスに準拠します）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: モデルの作業中もコマンド実行状況（「Read 2 files, ran 3 shell commands」等の要約や実行時間）を簡潔に表示し、`Ctrl-O` で詳細出力を展開できる洗練されたTUIを提供します。ブラウザUI（`freehand web`）やデスクトップアプリではファイルツリー、Git差分、統合ターミナルが会話の横に配置され、直感的に操作できます。
* **学習コスト**: `freehand` を起動して自然言語で指示するだけのため、基本的な導入・操作の学習コストは低いです。ただし、サンドボックスがないというセキュリティモデルの理解や、`/context`・`/undo`・コンテナ隔離・`pre_bash` フックの活用など、安全に運用するためのエンジニアリング知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **必ずフロンティアモデルを選択する**: GPT-6-astra、Claude Opus 5.5、Gemini 4 Carbonなどの最先端モデルと組み合わせることで、Freehandの自律判断設計が最大のパフォーマンスを発揮します。
  * **信頼できないコードや無人実行はコンテナに隔離する**: `docs/container.md` に記載されたDockerfileを使い、`FREEHAND_HOME` ボリュームと対象プロジェクトディレクトリのみをマウントして実行する。
  * **環境変数フィルタと `pre_bash` フックを活用する**: 機密情報を含む環境変数が子プロセスに漏れないよう `shell_environment_policy` を構成し、破壊的コマンドを防ぐ `pre_bash` フックを導入する。
* **陥りやすい罠 (Antipatterns)**:
  * **軽量・安価なモデルでそのまま運用する**: 推論・自己管理能力が十分でないモデルでは、自律的なコンテキスト整理やコマンド組み立てに失敗しやすくなります。
  * **ホスト環境で無防備に外部リポジトリを検証させる**: 承認プロンプトがないため、プロンプトインジェクション等によりSSHキーやローカルファイルへアクセスされるリスクがあります。
  * **自動コンパクションを安易に有効化したままにする**: オプション機能として自動コンパクション（Pi由来）も用意されていますが、Freehand本来の強みはモデル自身によるコンテキスト編集にあるため、まずはデフォルト（オフ）での運用が推奨されます。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit（r/LocalLLaMA、r/singularity 等）、開発者ブログ（dev.to 等）。※2026年12月公開のOSS研究プロジェクトのため、G2・Capterra・ITreview等のSaaSレビューサイトには未掲載。
* **総合評価**: 定量スコアは未集計（GitHubスター数 5,700超 / 公開直後から高い評価を獲得）
* **ポジティブな評価**:
  * 「リッチなハーネスが弱いモデルには松葉杖になり、フロンティアモデルには檻になるという『苦い教訓』の主張に強く納得した」
  * 「固定の短いタイムアウトによる無駄なポーリングループをなくし、モデルに委ねるだけで精度向上と約49%のコスト削減を同時に達成したのは驚くべき結果」
  * 「20個以上の専用ツールを作り込む従来のアプローチから、単一シェル＋自己管理メモリ＋メーターへのパラダイムシフトを感じる」
* **ネガティブな評価 / 改善要望**:
  * 「下位モデルでは公式ハーネスの方が勝るため、使うモデルの選定を間違えると期待通りの結果が出ない」
  * 「サンドボックスが内蔵されていないため、実用上の安全性を確保するにはDocker等の隔離環境を自分で用意する手間がかかる」
  * 「プロジェクト紹介動画やビジュアルの雰囲気がややAI生成っぽく見える（研究の本質的な価値とは別のユーモアとしての指摘）」
* **特徴的なユースケース**:
  * 長時間かかるテストやビルド処理を、モデル自身がバックグラウンド実行＋適切な待機戦略で自律的に完結させるワークフロー。
  * 既存の公式ハーネス（Codex / Claude Code等）とのA/B比較や、`freehand stats` を用いた過去7日間のトークン消費量比較。

## **16. 直近半年のアップデート情報**

* **2026-12-06 (v0.1.3 Preview)**: Amazon Bedrock（`freehand login bedrock` / `bedrock-openai`）、Azure（`freehand login azure` / `azure-claude`）、Google Vertex AI（`freehand login vertex` / `vertex-claude`）のサービスプリセットを追加。接続ごとのモデルリスト保存、モデル別の推論労力（Reasoning effort）最適化、セッション検索（⌘K）の一致行ハイライト表示、`freehand -p` でのスラッシュコマンド展開修正などを実施。
* **2026-12-04 (v0.1.2 Preview)**: HTMLファイルのローカル隔離プレビュー機能、実験的なGitHub Copilotログイン・モデル対応、`models.dev` オフラインカタログによるモデル上限値の自動補完（`freehand models --sync`）、Linux x86_64 RPMパッケージの配布を開始。
* **2026-12-03 (v0.1.0 / v0.1.1 Preview)**: `freehand-ai` のPyPI公開およびmacOS/Linux向けデスクトップアプリ（プレビュー版）の初期リリース。
* **2026-12 (論文・OSS公開)**: Microsoft Researchらが論文「Freehand: The Bitter Lesson Comes to Agent Harnesses」（arXiv:2612.02442）を公開し、GitHubリポジトリ `microsoft/FreeHand` をオープンソース化。

(出典: [GitHub Releases](https://github.com/microsoft/FreeHand/releases) / [CHANGELOG.md](https://github.com/microsoft/FreeHand/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Freehand | Claude Code | OpenAI Codex CLI | OpenCode | Pi |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **設計思想** | ミニマルハーネス・モデル主導 | ◎<br><small>約200語・単一bash</small> | ×<br><small>多機能・手厚い規定</small> | △<br><small>専用ツール構成</small> | △<br><small>多機能ツール構成</small> | ◎<br><small>極小プロンプト</small> |
| **基本機能** | 自己管理型コンテキスト編集 | ◎<br><small>モデルが直接編集</small> | △<br><small>自動コンパクション</small> | △<br><small>自動管理</small> | △<br><small>セッション圧縮</small> | △<br><small>拡張で対応可</small> |
| **連携・対応** | マルチLLMプロバイダー対応 | ◎<br><small>OpenAI/Claude/Bedrock等</small> | ×<br><small>Claude中心</small> | ×<br><small>OpenAI中心</small> | ◎<br><small>75以上のプロバイダー</small> | ◎<br><small>主要モデル多数対応</small> |
| **UI・実行環境** | Web UI / デスクトップアプリ | ◎<br><small>TUI・Web・Desktop共有</small> | ◯<br><small>CLI・IDE・Web連携</small> | △<br><small>CLI中心</small> | ◎<br><small>TUI・GUI・IDE拡張</small> | △<br><small>ターミナル中心</small> |
| **セキュリティ** | 内蔵サンドボックス・承認制御 | ×<br><small>非搭載（外部隔離推奨）</small> | ◎<br><small>権限確認・サンドボックス</small> | ◎<br><small>サンドボックス・危険検知</small> | ◯<br><small>権限管理あり</small> | ◯<br><small>設定による制御</small> |
| **拡張性** | オープンソース・MCP対応 | ◎<br><small>MIT・MCP/ACP対応</small> | ◯<br><small>MCP対応（非OSS本体）</small> | ◎<br><small>OSS (Rust)・MCP対応</small> | ◎<br><small>OSS・MCP対応</small> | ◎<br><small>OSS・TS拡張/MCP</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Freehand** | 約200語プロンプト・単一bash・自己管理コンテキストのミニマルハーネス | フロンティアモデルでの高いベンチマーク精度、低コスト、高速実行、マルチUI | サンドボックス非搭載、下位モデルでは精度が落ちる、Windowsネイティブ未対応 | フロンティアモデルを用いて最高精度とコスト効率を引き出したい場合（コンテナ等で隔離できる環境） |
| **Claude Code** | Anthropic公式の自律型コーディングエージェント | Claudeモデルとの深い最適化、豊富な権限・セキュリティ制御、IDE/Slack連携 | Anthropicモデル依存、クローズドな独自ハーネス制約 | Claudeを安全に本番開発フローやIDE内で安定運用したい場合 |
| **OpenAI Codex CLI** | OpenAI公式のRust製オープンソースCLIエージェント | 高速動作、危険コマンド検知やサンドボックス機構、ChatGPTプランとのシームレス連携 | CLI中心でGUI統合は弱い、OpenAIモデル中心 | OpenAIモデルを安全なサンドボックス付きでローカルCLIから使いたい場合 |
| **OpenCode** | プライバシー重視のマルチモデル対応OSSエージェント | 75以上のプロバイダー・ローカルLLM対応、TUI/GUI/IDE対応、コード非保存設計 | 従来の多機能ツール型ハーネスでありコンテキスト制御は自動依存 | 多様なモデルやローカルLLMをプライバシー重視で統一UIから使いたい場合 |
| **Pi** | 極小システムプロンプトとTypeScript拡張性を持つCLIエージェント基盤 | Codemode搭載、高度なカスタマイズ性、パッケージによる拡張エコシステム | ターミナルとTypeScriptによる拡張前提で非エンジニアには敷居が高い | 自身のワークフローに合わせてエージェント基盤をプログラム的に組み替えたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Freehandは「AIモデルの進化に伴い、人間が作り込んだ過剰なプロンプトや専用ツール群はむしろ足かせになる」という『苦い教訓』を、定量的ベンチマークと洗練されたOSS実装の双方で証明した画期的なエージェントハーネスです。モデルに `bash` と編集可能なメモリとメーターだけを与える設計は極めてシンプルでありながら、フロンティアモデルにおいてスコア向上と約49%のコスト削減を両立しています。一方、内蔵サンドボックスを持たないため、セキュリティ境界をユーザー側（コンテナ・VM・環境変数ポリシー）で明確に引く運用が不可欠です。
* **推奨されるチームやプロジェクト**:
  * 最先端のフロンティアモデル（GPT-6-astra、Claude Opus 5.5、Gemini 4 Carbon等）のAPI予算を最適化しつつ、自律タスクの成功率と速度を高めたい開発チーム・AIエンジニア。
  * DockerやVM上でエージェントを安全に隔離実行できるCI/開発基盤を持つ組織や、エージェントハーネスの研究・評価を行うチーム。
* **選択時のポイント**:
  * 「フロンティアモデルを使うか、コンテナ等で実行環境を隔離できるか」が最大の判断軸です。安全な権限確認・内蔵サンドボックスを重視する場合や、軽量モデルを使う場合は Claude Code や OpenAI Codex CLI 等のファーストパーティ製ハーネスが適しています。逆に、モデルの自律性を最大限に解放し、CLI・Web・デスクトップを横断して高効率にタスクを回したい場合、Freehandは非常に有力な選択肢となります。
