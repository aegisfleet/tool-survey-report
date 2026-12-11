---
title: Ollaya 調査レポート
tool_name: Ollaya
tool_reading: オラヤ
category: ローカルAI実行環境
developer: Ollaya (Mert Cobanov)
official_site: https://ollaya.dev/
date: '2026-12-11'
last_updated: '2026-12-11'
tags:
  - AI
  - オープンソース
  - ローカルAI
  - 開発者ツール
  - エージェント
description: ルーティング・ガードレール・トリアージ向けのオープンな意思決定モデルをローカルで高速実行する、TypeSafe互換のランタイム兼APIサーバー。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - AIエージェント開発者
    - MLエンジニア
  latest_highlight: 2026年12月にOllaya Cloudクローズドベータ連携やPrometheus /metricsエンドポイントを追加
  update_frequency: 高
evaluation:
  score: 79
  base_score: 70
  plus_points:
    - point: 5
      reason: 意思決定モデルに特化したミリ秒単位の高速推論とキャリブレーション済み確率出力
    - point: 5
      reason: TypeSafe互換API（/v1/systemone）とOllamaライクなCLI/MCPサーバーによる高いエコシステム親和性
    - point: 3
      reason: Apache-2.0のオープンソースで、Hugging Faceの原作者ウェイトを直接参照する透明性とローカル完結の安全性
    - point: 3
      reason: クロスプラットフォーム（Linux/macOS/Windows/Docker）およびブラウザ実行（@ollaya/web）への対応
  minus_points:
    - point: -3
      reason: 日本語公式ドキュメントや日本語専用サポート窓口が未整備
    - point: -2
      reason: テキスト生成（チャット等）には非対応であり、汎用LLM用途には別ツールとの併用が必要
    - point: -2
      reason: 2026年9月公開の新興プロジェクトであり、エンタープライズ実績やG2/Capterra等の第三者レビューがまだ少ない
  summary: AIエージェントの判断層（System 1）をローカルで安価・高速に構築できる有力なOSSランタイムだが、日本語情報と汎用LLM用途の切り分けに留意が必要
links:
  github: https://github.com/ollaya-dev/ollaya
  deepwiki: https://deepwiki.com/ollaya-dev/ollaya
  documentation: https://ollaya.dev/docs
relationships:
  related_tools:
    - Ollama
    - TypeSafe AI
    - LM Studio
---

# **Ollaya 調査レポート**

## **1. 基本情報**

* **ツール名**: Ollaya
* **ツールの読み方**: オラヤ
* **開発元**: Ollaya（作成者・メンテナー: Mert Cobanov）
* **公式サイト**: [https://ollaya.dev/](https://ollaya.dev/)
* **関連リンク**:
  * GitHub: [https://github.com/ollaya-dev/ollaya](https://github.com/ollaya-dev/ollaya)
  * DeepWiki: [https://deepwiki.com/ollaya-dev/ollaya](https://deepwiki.com/ollaya-dev/ollaya)
  * ドキュメント: [https://ollaya.dev/docs](https://ollaya.dev/docs)
  * Hugging Face: [https://huggingface.co/ollaya-dev](https://huggingface.co/ollaya-dev)
  * Ollaya Bench: [https://bench.ollaya.dev/](https://bench.ollaya.dev/)
* **カテゴリ**: ローカルAI実行環境
* **概要**: Ollayaは、テキスト生成ではなく分類・スコアリング・ルーティング・ガードレールなどの判断に特化したオープンな「意思決定モデル（Decision Models）」を、ローカルマシンや自社サーバー上で実行するためのRust製ランタイム兼APIサーバーである。Ollamaのような単一バイナリのCLI・デーモン体験（`pull` / `run` / `serve` / `Modelfile`）を提供し、TypeSafeの `/v1/systemone` とワイヤー互換のAPIを公開することで、既存のJevクライアントや主要AIフレームワークをローカルモデルへシームレスに切り替えられる。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の生成LLMを「分類・判定（yes/no、選択肢、スコア評価）」に流用する際に発生する高レイテンシ、トークン課金、出力パースの失敗（ハルシネーション）、および外部APIへの機密データ送信といった課題を解決する。
* **想定利用者**: AIエージェント開発者、バックエンドエンジニア、MLエンジニア、プライバシーやレイテンシを重視するプロダクトチーム。
* **利用シーン**:
  * AIエージェントにおけるリクエストのルーティング（軽量モデル／高性能モデルの振り分け）やツール実行前の安全性承認
  * プロンプトインジェクション・ジェイルブレイク・有害コンテンツのローカルガードレール検査
  * カスタマーサポートチケットや問い合わせメールの自動トリアージ（緊急度、返金要求、解約リスクの確率算出）
  * クラウドLLMへの分類API呼び出しをローカルモデルへ置き換えることによるコスト削減とデータ保護

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph UserApp["ユーザー・アプリ"]
    A["テキストやJSONのステートと型付き質問を送信"]
    E["確率付き回答を受け取り分岐・閾値判定を実行"]
  end
  subgraph OllayaAPI["Ollaya サーバー"]
    B["リクエスト検証とモデル選択 (ルーター含む)"]
    D["キャリブレーション済み確率をJSONで返却"]
  end
  subgraph Runtime["推論エンジン (ONNX / llama.cpp / MLX)"]
    C["単一フォワードパスで全質問を一括推論"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
```

* **代表的な流れ**: ユーザーやアプリケーション（あるいはMCP経由のAIエージェント）がステート（テキストやJSON）と型付き質問（`choice` / `score` / `noul`）をOllayaサーバーへ送信すると、必要に応じてルーターが適切なモデルを選択し、推論エンジンが単一フォワードパスで全質問を処理してキャリブレーション済みの確率を返却する。

## **3. 主要機能**

* **型付き意思決定推論（Typed Decisions）**: 自由文を生成せず、選択肢（`choice`）、段階評価（`score`）、真偽判定（`noul`）の3種類の型付き質問に対して、単一フォワードパスでキャリブレーション済みの確率をミリ秒単位で返す。
* **TypeSafe互換API（`/v1/systemone` 等）**: TypeSafeの `/v1/systemone`、`/v1/decisions`、`/v1/models` とワイヤー互換のHTTP APIを提供し、`TYPESAFE_BASE_URL` 等の環境変数を変更するだけで公式SDKや既存Jevクライアントをそのまま動作させられる。
* **OllamaライクなCLIとローカルデーモン**: 単一バイナリで `ollaya serve`、`ollaya run`、`ollaya pull`、`ollaya list`、`ollaya ps`、`ollaya show`、`ollaya stop`、`ollaya create` などを提供し、未起動時はCLIが自動でバックグラウンドサーバーを起動する。
* **原作者ウェイトの直接参照とSHA-256検証**: Ollaya自体はモデルウェイトを再ホスティングせず、Hugging Face上の原作者リポジトリ（特定コミット固定）から重みを取得し、約3MBの派生ONNXグラフやGGUFと組み合わせてSHA-256検証付きで実行する。
* **20以上の意思決定モデルファミリーとルーター**: `winnow`、`laya`、`pplx-decider`、`clef`、`kev`、`decima`、`nli`、`gliclass`、`qwen3guard`、`coba` など多数のエンコーダー／デコーダー系モデルに対応し、`laya` は入力言語に応じて英語モデルと多言語モデルを自動振り分けする。
* **Modelfileとプリセット管理**: `Modelfile` により質問セット（`QUESTIONS`）、精度（`PARAMETER precision`）、独自データで再適合したキャリブレーション（`CALIBRATION`）をモデルに焼き込んで再利用できる。さらに `triage`、`guard`、`router`、`agent` などの組み込みプリセットやカスタムプリセットも利用可能。
* **独自データによる温度スケーリング校正（`ollaya calibrate`）**: ラベル付きJSONLデータを用いて実機環境（量子化・デバイス条件込み）でメディア別・質問型別の温度パラメータを適合させ、NLLやECE（期待較正誤差）を改善できる。
* **MCPサーバーとエージェントスキル**: `ollaya mcp` によりClaude Code、Claude Desktop、Cursor、VS CodeなどへstdioまたはStreamable HTTPでツール（`decide`、`list_models`、`show_model`、`pull_model`）を公開でき、`ollaya-decisions` スキルも同梱される。

## **4. 動作原理・システム構成**

```mermaid
flowchart LR
  subgraph Client["クライアント層"]
    CLI["Ollaya CLI / デスクトップアプリ (Tauri)"]
    SDK["TypeSafe SDK / LiteLLM / LangChain / HTTP"]
    MCPClient["MCPクライアント (Claude Code / Cursor)"]
  end
  subgraph Server["Ollaya サーバー (Rust / Axum, ポート11435)"]
    API["APIハンドラ (/api/*, /v1/*, /metrics)"]
    MCPServer["MCPサーバー (rmcp, stdio / ポート11436)"]
    Router["言語ルーター・プリセット・Modelfile管理"]
    Queue["モデルローダー・リクエストキュー"]
  end
  subgraph Engines["推論バックエンド層"]
    ONNX["ONNX Runtime (CPU / CUDA)"]
    Llama["llama.cpp (CPU / CUDA / Metal / Vulkan / ROCm)"]
    MLX["Apple MLX (macOS Apple Silicon)"]
  end
  subgraph Storage["外部・ローカルストレージ"]
    HF["Hugging Face (原作者モデルウェイト)"]
    LocalStore["ローカルストア (~/.ollaya/models)"]
  end

  CLI --> API
  SDK --> API
  MCPClient --> MCPServer
  MCPServer --> API
  API --> Router
  Router --> Queue
  Queue --> ONNX
  Queue --> Llama
  Queue --> MLX
  HF -->|"コミット固定・SHA256検証取得"| LocalStore
  LocalStore --> Queue
```

* **アーキテクチャ**: ローカルファーストのクライアント・サーバー型単一バイナリアーキテクチャ（Rust製ワークスペース構成：`ollaya-api`、`ollaya-server`、`ollaya-runner`、`ollaya-decision`、`ollaya-registry`、`ollaya-mlx` 等）。デスクトップアプリは分離されたTauriワークスペースとして構築されている。また、WebAssembly経由のブラウザ内推論用パッケージ（`@ollaya/web` / `ollaya-web`）や、ホスト型APIであるOllaya Cloud（クローズドベータ）も用意されている。
* **主要コンポーネントとデータフロー**:
  * **HTTP/MCPサーバー**: `axum` ベースのHTTPサーバーがデフォルトで `127.0.0.1:11435`（Ollamaの11434の隣）で待機し、ネイティブAPI（`/api/decide` 等）とTypeSafe互換API（`/v1/systemone` 等）を提供する。`ollaya mcp` は `rmcp` クレートを用いてstdioまたはStreamable HTTP（デフォルト `127.0.0.1:11436/mcp`）で接続を受け付ける。
  * **並列性とキュー制御**: ロード済みモデル1つあたり同時に1リクエストを処理し、同一リクエスト内の全質問を1パスで回答する。同一モデルへの同時リクエストはキュー（`OLLAYA_MAX_QUEUE=512`）に入り、異なるモデル間では並列実行される。
  * **ストレージとマニフェスト**: コンテンツアドレス方式のレイヤー構造で `~/.ollaya/models` に保存され、共有Blobは重複ダウンロードされない。
* **特筆すべき要素技術**:
  * **マルチバックエンド推論**: エンコーダー系や変換モデルにはONNX Runtime（GPUはfp16、CPUはfp32、CUDA/CPU対応）、GGUFモデル（`winnow`、`jevk5`、`jeb` 等）には `llama.cpp`（CUDA、ROCm/HIP、Windows Vulkan、Apple Metal、CPU対応）、macOSの `laya` 等にはApple MLXを利用する。
  * **テキスト非生成の単一パス設計**: ロジット読み出し・ポインタヘッド・ジョイントスキーマヘッド等を用いて自己回帰デコードを伴わずに確率分布を直接算出する（fp32エクスポートはPyTorch参照実装と全2,383問で100%一致を検証済み）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**: Linux（x86-64 / ARM64、glibc 2.38以降：Ubuntu 24.04、Debian 13、Fedora 39等）、macOS 14以降（Apple Silicon対応）、Windows 10/11（64-bit x86 / WSL 2）。Dockerイメージ（`ghcr.io/ollaya-dev/ollaya`、NVIDIA GPU向け `:cuda` / `:cuda12` タグ）も利用可能。
  * **GPU（任意）**: GPUなしでもCPUで動作する。NVIDIA GPU利用時はドライバR525以降（R580以降はCUDA 13ライブラリ、それ以前はCUDA 12）に対応。Apple SiliconやWindows Vulkan GPUでもGGUFモデルのGPU推論が可能。
  * **アカウント登録**: ローカル利用ではアカウント登録・クレジットカード不要（Ollaya Cloudベータ利用時のみウェイトリスト登録とメールワンタイムコード認証が必要）。
* **インストール/導入**:

  ```bash
  # Linux / macOS
  curl -fsSL https://ollaya.dev/install.sh | sh

  # Windows (PowerShell)
  irm https://ollaya.dev/install.ps1 | iex

  # Docker (CPU)
  docker run -d --name ollaya -p 127.0.0.1:11435:11435 -v ollaya:/home/ollaya/.ollaya ghcr.io/ollaya-dev/ollaya
  ```

  ※ 公式サイトからmacOS / Windows / Linux（AppImage / .deb / .rpm）向けデスクトップアプリもダウンロード可能。

* **初期設定**:
  * インストーラーがGPU環境に応じたCUDAライブラリを自動取得し、Linux（systemd環境かつroot権限時）では `ollaya` サービスとして `127.0.0.1:11435` に常駐させる。
  * 外部公開時やDocker Compose利用時は環境変数 `OLLAYA_API_KEY` の設定が推奨される。TypeSafe SDKを接続する場合は以下を設定する。

  ```bash
  export TYPESAFE_BASE_URL=http://localhost:11435
  export TYPESAFE_API_KEY=local
  export TYPESAFE_DEFAULT_MODEL=winnow:e4b
  export NO_PROXY=localhost,127.0.0.1
  ```

* **クイックスタート**:

  ```bash
  # CPUでも高速に動くルーターモデル laya でトリアージを実行
  ollaya run laya --preset triage "今月二重請求されました。至急返金してください。"

  # 独自の質問をインラインで指定して実行
  ollaya run kev --ask "返金要求か？" --ask "担当チームは？" --choice billing --choice support "請求書に誤りがあります。"
  ```

## **6. 特徴・強み (Pros)**

* **ミリ秒単位の超低レイテンシとゼロトークンコスト**: 単一フォワードパスで回答を返すため、RTX 5090上で `laya:en` は5問あたり18ms、`winnow:e4b` は113msで応答し、クラウドLLMのAPI課金なしに大量の分類・ルーティング・ガードレール処理を実行できる。
* **キャリブレーション済みの信頼できる確率値**: 単純な生のsoftmaxではなく、モデル作者が適合させた温度スケーリング（および独自データでの `ollaya calibrate` 再校正）により、閾値判定や人間へのエスカレーション設計がしやすい。
* **TypeSafe SDKおよび主要エコシステムとの即時互換性**: `/v1/systemone` 互換APIにより、`typesafe-sdk`、LiteLLM、LangChain、Vercel AI SDK、DSPy、LlamaIndex などの既存実装を環境変数とモデル名の変更だけでローカル化できる。
* **完全ローカル完結とサプライチェーンの透明性**: データは外部へ送信されず、モデルウェイトもHugging Face上の原作者リポジトリをコミット固定・SHA-256検証して直接取得する仕組みとなっている。
* **エージェント時代を見据えたMCP・スキル標準搭載**: `ollaya mcp` と `ollaya-decisions` スキルにより、コーディングエージェント自身が判断ツールとして呼び出せる構成が最初から用意されている。

## **7. 弱み・注意点 (Cons)**

* **日本語ドキュメント・サポートの不在**: 公式サイト、ドキュメント、CLI、コミュニティともに英語のみであり、日本語での公式解説やサポート窓口は提供されていない（ただし `laya:multilingual`、`decima`、`qwen3guard` などの多言語モデル自体は日本語入力を処理可能）。
* **テキスト生成・長文抽出には不向き**: 意思決定モデルは選択肢・スコア・真偽判定のみを返す設計であり、要約・返信文作成・固有表現や注文番号の自由文字列抽出には別途生成LLMが必要となる。
* **モデルのコンテキスト長・選択肢数と精度のトレードオフ**: エンコーダーモデル（`laya:en` の512トークン等）はCPUでも高速だが複雑な設問や20個超の選択肢では精度が落ちる。一方、Jevに迫る精度を持つ4Bクラスのデコーダーモデル（`winnow:e4b` 等）は快適な速度（100ms台）のために8〜10GB以上のVRAMを持つGPUが推奨される。
* **新興プロジェクトゆえの実績とWindowsデスクトップの署名状況**: 2026年9月公開の新しいOSSプロジェクトであり、大規模エンタープライズの長期運用事例や第三者レビューサイトの評価蓄積はまだ限定的である。また、Windows版デスクトップアプリはコード署名未実施のためSmartScreenの警告が表示される場合がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版（ローカル・セルフホスト）** | 無料 | Apache-2.0ライセンス。CLI、サーバー、デスクトップアプリ、Dockerイメージ、MCPサーバーの全機能を無制限に利用可能（モデル側のライセンスに従う） |
| **Ollaya Cloud（クローズドベータ）** | 非公開（初期無料クレジット付与） | インストール・GPU不要のマネージドHTTPS API（`https://api.ollaya.dev`）。ウェイトリスト承認制で開始時に無料クレジットが付与される。ベータ時点の正式稼働モデルは `coba:68m-ternary` のみで、課金体系の詳細は公式サイトで非公開 |

* **課金体系**: ローカル・セルフホスト版は完全無料。Ollaya Cloudはクレジット消費型（組織単位でクレジット・上限・APIキーを管理）だが、単価表はクローズドベータ時点で未公開。
* **無料トライアル**: ローカル版は制限なく恒久的に無料。ブラウザ上で `coba:150m-ternary` を試せるデモページ（`/try`）およびOllaya Cloudの初期無料クレジットが用意されている。

## **9. 導入実績・事例**

* **導入企業**: エンタープライズ企業としての公開導入事例はまだ公表されていない。ただし、モデルライブラリには Perplexity AI（`pplx-decider`）、Cloudflare（`clef`）、PostHog（`jeeves`）、LiquidAI（`d1`）、Bespoke Labs（`nimble`）、Strands Agents（`strands-decider`）、vLLM Semantic Routerコントリビューター（`decision` / `decision2` / `d3`）などが公開したオープン意思決定モデルが統合されている。
* **導入事例**: 公開事例なし。ただし、開発者コミュニティや公式エコシステム連携を通じて、LiteLLMプロキシでのコンテキスト圧縮ガードレール、LangChainエージェントミドルウェアでのモデルルーティング、サポートチケットの自動トリアージなどでの活用が報告されている。
* **対象業界**: AIエージェント開発企業、SaaSカスタマーサポート基盤、セキュリティ／モデレーション基盤、オンプレミス・機密環境でのAIシステム構築を行う開発チーム。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://ollaya.dev/docs](https://ollaya.dev/docs)）が非常に充実しており、Quickstart、CLI/APIリファレンス、Modelfile、TypeSafe互換ガイド、CPU/GPU別モデル選定、主要フレームワーク連携手順、さらにLLM向け `llms.txt` / `llms-full.txt` まで整備されている（英語のみ）。
* **コミュニティ**: GitHub Issues（[https://github.com/ollaya-dev/ollaya/issues](https://github.com/ollaya-dev/ollaya/issues)）およびモデル作者向けの連絡窓口（メンテナーのXアカウント `@mertcobanov`）が案内されている。専用のDiscordやSlackコミュニティの公式案内は見当たらない。
* **公式サポート**: Apache-2.0のオープンソースプロジェクトとしてGitHub Issuesを通じたコミュニティベースのサポートが中心。SLA付きの商用サポートプランは公式サイトで公開されていない（問い合わせが必要）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 2系統のREST APIを提供。ネイティブAPI（`POST /api/decide`、`GET /api/tags`、`POST /api/show`、`GET /api/ps`、`POST /api/pull`、`DELETE /api/delete`、`POST /api/copy`、`POST /api/create`、`GET /api/version`）に加え、Prometheus形式の `/metrics` エンドポイント、およびTypeSafe互換API（`POST /v1/systemone`、`POST /v1/decisions`、`GET /v1/models`）を備える。
* **外部サービス連携**:
  * **TypeSafe Python SDK**: 環境変数設定のみでそのまま接続可能
  * **LiteLLM（Python / Proxy）**: `typesafe/` プロバイダーおよびプリコール・ガードレールとして連携
  * **LangChain（Python / JS）**: `TypeSafeClassifier` およびエージェントミドルウェアとして連携
  * **Vercel AI SDK**: `@ai-sdk/typesafe-ai` 経由で `experimental_decide` に接続
  * **DSPy**: `dspy.experimental.TypeSafe` による署名出力フィールド連携
  * **LlamaIndex**: コミュニティ製パッケージ（`llama-index-postprocessor-jev`、`llama-index-selectors-jev`）経由で連携
  * **n8n / Dify**: HTTP Requestノードおよびカスタムツール（OpenAPIスキーマ）経由で `/api/decide` を呼び出し
  * **MCPクライアント**: Claude Code、Claude Desktop、Cursor、VS Code
  * **ブラウザ**: `@ollaya/web` npmパッケージによるクライアントサイド推論

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (FastAPI / LangChain / DSPy / LiteLLM)** | ◎ | `typesafe-sdk` や各主要AIライブラリのTypeSafe連携をそのまま利用可能 | Mac環境ではシステムプロキシ回避のため `NO_PROXY=localhost,127.0.0.1` の設定が必要 |
| **TypeScript / Node.js / Vercel AI SDK** | ◎ | `@ai-sdk/typesafe-ai` や標準 `fetch`、`@ollaya/web` によりサーバー・ブラウザ双方で容易に統合可能 | `@ai-sdk/typesafe-ai` では `baseURL` 末尾に `/v1` の付与が必要 |
| **Docker / コンテナ基盤** | ◎ | CPU用・CUDA用公式イメージがありヘルスチェックも内蔵。既存Compose環境へ容易に組込可能 | `0.0.0.0` バインドになるため `OLLAYA_API_KEY` の設定が必須 |
| **Claude Code / Cursor (MCP環境)** | ◎ | `ollaya mcp` コマンド1つで即座にツール登録でき、`ollaya-decisions` スキルも利用可能 | 初回推論時はモデルダウンロード・ロードの待機時間が発生する |
| **n8n / Dify (ノーコード・ワークフロー)** | ◯ | プラグイン不要でHTTP/OpenAPI経由で `/api/decide` を呼び出し可能 | Difyのコンテナ運用時はSSRFプロキシのプライベートIP許可設定が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: デフォルトでは `127.0.0.1:11435` にバインドされローカル呼び出しを信頼する設計。外部バインド時は環境変数 `OLLAYA_API_KEY` により全エンドポイント（`/` とCORSプリフライト除く）で `Authorization: Bearer <OLLAYA_API_KEY>` 認証を強制できる。さらに `OLLAYA_READ_ONLY=1` によりモデルのpull・作成・削除・プリセット変更を禁止（`403 READ_ONLY`）できる。なお、Ollayaサーバー自体はTLS終端を行わないため、リモート公開時はリバースプロキシの併用が必要。Ollaya Cloudでは組織ロール（Owner / Admin / Member）、`inference` / `management` スコープ付きAPIキー、ブラウザからの `Origin` 付きリクエスト拒否（`403 BROWSER_NOT_ALLOWED`）を備える。
* **データ管理**: ローカル版では入力ステートや質問内容は外部に一切送信されず、サーバーログやエラーレスポンスにも記録・出力されない。ブラウザからのDNSリバインディング対策として `Origin` および `Host` ヘッダの検証を実施する。Ollaya Cloud利用時は組織設定の保持期間（デフォルト30日、0〜365日で設定可能）に応じてリクエスト入出力が保存される。
* **準拠規格**: ローカル版はOSS（Apache-2.0）のため認証取得対象外。Ollaya CloudにおけるSOC 2、ISO 27001、GDPR等のコンプライアンス認証取得状況は公式サイトで公開されていない。問い合わせが必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Ollamaとほぼ同じコマンド体系（`run`, `pull`, `serve`, `list`, `ps`, `Modelfile`）を採用しており、ターミナル上でのプログレスバー表示や確率バーの視覚的出力が見やすい。CLIに不慣れなユーザー向けにはmacOS・Windows・Linux対応のTauri製デスクトップアプリも用意されている。
* **学習コスト**: OllamaやREST APIの経験がある開発者であれば数分で導入・実行できる。一方、意思決定モデル特有の概念（`choice`/`score`/`noul` の使い分け、温度キャリブレーション、エンコーダーとデコーダーの精度・VRAM特性の違い）を本番精度につなげるには公式ベンチマークや検証スクリプトを用いた理解が必要になる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 同一ステートに対する複数の質問は1回の `/api/decide` リクエストにまとめて送信する（同一モデルへの並列リクエストは内部でキュー待ちになるため、一括送信が最速）。
  * 本番導入前に、過去のLLM判定結果や人手ラベルデータ数百件を用いて合意率を計測し、必要に応じて `ollaya calibrate` で独自データ向けの温度パラメータを再適合させて `Modelfile` に焼き込む。
  * 初回リクエストのロード遅延を避けるため、起動時に `state` なしで `{"model": "<name>", "keep_alive": -1}` を送信してウォームアップしておく。
* **陥りやすい罠 (Antipatterns)**:
  * **汎用LLMタスクへの誤用**: 要約・翻訳・自由形式の抽出などを意思決定モデルで行おうとすること（テキスト生成は不可）。
  * **`OLLAYA_API_KEY` 未設定での外部公開**: Dockerやサーバー上で `OLLAYA_HOST=0.0.0.0` に設定しつつAPIキーを設定しないと、第三者によるモデル削除や推論実行が可能になる。
  * **長文ステートの無検証投入**: `/v1/systemone` はモデルのコンテキスト長を超過すると `422 STATE_TRUNCATED` を返すため、長文を扱う場合は対応コンテキスト長の長いモデル（`decision:eos` や `von` 等）を選ぶか事前分割が必要。
  * **TypeSafe互換利用時のプロキシ罠**: macOSなどでシステムプロキシ有効時に `NO_PROXY=localhost,127.0.0.1` を設定しないと、ローカル通信がプロキシ経由になり `502` エラーやデータ漏洩の原因になる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit、X（Twitter）、GitHub（Issues / Stars推移）を対象に調査を実施。なお、公開直後の新興OSSツールであるため、G2、Capterra、ITreview には製品ページおよびレビューがまだ登録されていない。
* **総合評価**: レビューサイトのスコアなし（GitHubスター数は約1,500超、フォーク約98件と高い開発者関心を集めている）。
* **ポジティブな評価**:
  * TypeSafe Jevの公開後すぐにオープンな代替環境を「Ollama for decision models」として完成させた点と開発スピードが高く評価されている。
  * クラウドLLMの分類呼び出しや有料APIをローカル環境へ置き換え、ミリ秒台の応答とデータプライバシーを確保できる点に好意的な反応が多い。
  * `typesafe-sdk` やLiteLLM等とそのまま接続できる `/v1/systemone` の互換性が導入のハードルを下げているとの評価がある。
* **ネガティブな評価 / 改善要望**:
  * エンコーダーモデルと4BクラスのLLMベースモデルで精度差が大きく、Jev並みの精度を出すには8GB以上のVRAMを持つGPUが必要になる点が議論されている。
  * 従来型の構造化出力（Structured Outputs）を用いた小型LLMプロンプトとの使い分けや、キャリブレーション精度の検証を求める声がある。
  * 一部の比較ベンチマークにおいて、量子化版モデルを用いるOllamaの方がスループットで勝るケースがあり、高速化（fp16/量子化対応の拡大）への期待がある。
* **特徴的なユースケース**:
  * AIコーディングエージェント（Claude Code等）が危険なシェルコマンドを実行する前に、`agent` プリセットでリスクと破壊性をローカル判定する用途。
  * LLM呼び出し前のプロンプトインジェクション検知や、LiteLLMプロキシ上での古いツール結果の自動トリミング。

## **16. 直近半年のアップデート情報**

* **2026-12-05**: モデルエクスポート時の整合性チェック強化および `kev` モデルのギャップ制御を改善（[コミット履歴](https://github.com/ollaya-dev/ollaya/commits/main)）。
* **2026-12-01**: Ollaya Cloud（クローズドベータ）の公式ドキュメントを公開し、デスクトップアプリからのOllaya Cloudサインイン・Playground実行に対応。あわせてPrometheus形式の `/metrics` エンドポイントや、`kev` / `decider` グラフでの共有ステート1回評価最適化を追加。
* **2026-11-27**: 公式サイトの `/try` デモおよびOllaya Cloud連携を `coba:68m-ternary` 対応へ更新。
* **2026-10-25 (`v0.18.0`)**: 公式サイトのUI刷新（ベンチマークチャートやモデルタグ表示の強化）、Windowsデスクトップビルドと `cuda12` Dockerイメージのエンジン共有化、パリティテスト（K1-K3ティア）の導入を実施。
* **2026-10-23**: ブラウザ内実行にも対応する独自軽量意思決定モデル `coba` を発表。
* **2026-09-23**: OllayaプロジェクトをGitHub上で公開し、ローカル意思決定モデルランタイムとして初期リリースを展開。

（出典: [GitHub Releases](https://github.com/ollaya-dev/ollaya/releases)、[Ollaya Blog](https://ollaya.dev/blog)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Ollaya | Ollama | TypeSafe AI | LM Studio |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 意思決定モデル特化（単一パス確率出力） | ◎<br><small>24以上のモデルファミリーに対応し温度校正を標準装備</small> | ◯<br><small>v0.35以降で/v1/systemoneに対応（9モデル）</small> | ◎<br><small>System One (Jev) の元祖プラットフォーム</small> | ×<br><small>汎用LLMのテキスト生成が中心</small> |
| **基本機能** | 汎用テキスト生成（チャット・要約） | ×<br><small>非対応（生成LLMは別ツールが必要）</small> | ◎<br><small>多数のオープンLLMに対応</small> | ×<br><small>意思決定特化のため非対応</small> | ◎<br><small>GGUF/MLX等の汎用LLMをGUIで実行可能</small> |
| **互換性・連携** | TypeSafe互換API (`/v1/systemone`) | ◎<br><small>SDK・エラー形式までワイヤー互換</small> | ◯<br><small>/v1/systemoneに対応（温度校正は一部未適用）</small> | ◎<br><small>公式仕様の提供元</small> | ×<br><small>OpenAI互換APIのみ</small> |
| **実行環境** | ローカル完結・データ保護 | ◎<br><small>完全ローカル（Ollaya Cloudも選択可）</small> | ◎<br><small>完全ローカル実行</small> | ×<br><small>クラウドAPI専用（データは外部送信）</small> | ◎<br><small>完全ローカル・オフライン動作</small> |
| **運用・拡張** | MCPサーバー・エージェント統合 | ◎<br><small>ollaya mcpと専用スキルを標準内蔵</small> | △<br><small>外部連携やツール呼び出し経由で対応</small> | ◯<br><small>SDKおよびフレームワーク連携を提供</small> | ◯<br><small>BionicエージェントやAPI連携を提供</small> |
| **ライセンス・価格** | オープンソース・無料利用 | ◎<br><small>Apache-2.0・ローカル版完全無料</small> | ◎<br><small>MIT・ローカル版完全無料</small> | ×<br><small>プロプライエタリ・従量課金</small> | △<br><small>基本無料だがGUI本体はクローズドソース</small> |
| **非機能要件** | 日本語UI・ドキュメント | △<br><small>多言語モデル対応だがUI/文書は英語のみ</small> | △<br><small>英語中心（日本語コミュニティ情報は豊富）</small> | △<br><small>公式文書は英語のみ</small> | △<br><small>英語中心だがGUIで直感的に操作可能</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Ollaya** | 意思決定モデル専用のローカルランタイム兼TypeSafe互換APIサーバー | キャリブレーション済み確率、エンコーダー〜デコーダーまで24種超のモデル対応、MCP標準搭載 | テキスト生成不可、日本語情報・企業事例がまだ少ない | - |
| **Ollama** | ローカルLLM実行のデファクトスタンダードCLI/サーバー | LLMと一部意思決定モデルを1つのデーモンで運用可能、量子化GGUFによる高速性 | エンコーダー型意思決定モデルが少なく、温度キャリブレーションが一部未適用 | すでにOllamaを本番運用しており、汎用LLMと意思決定モデルを単一サーバーに統合したい場合 |
| **TypeSafe AI** | System One（Jev）を提供する商用クラウドプラットフォーム | インストール・GPU管理不要、最大65,536トークン対応、多数選択肢での高い精度 | クラウド送信が必要、従量課金コストが発生、プロプライエタリ | インフラ運用を避け、長文コンテキストや最高水準のゼロショット精度をすぐ使いたい場合 |
| **LM Studio** | GUI中心のローカル汎用LLM実行プラットフォーム | 直感的なGUI、ヘッドレス運用や自律型エージェント機能を備え導入が容易 | 意思決定モデルの単一パス確率API（`/v1/systemone`）に非対応、GUIは非OSS | 非エンジニアを含むチームでローカルLLMのチャット・検証環境を手軽に構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Ollayaは、AIエージェントやバックエンドシステムにおける「判断（ルーティング、ガードレール、分類、承認）」を、重い生成LLMから高速・低コスト・ローカル完結の意思決定モデルへ切り出すための非常に完成度の高いOSSランタイムである。単一バイナリの扱いやすさ、原作者ウェイトを直接参照する透明性、キャリブレーション機能の充実、そしてTypeSafe互換APIおよびMCP対応により、実務のAI開発パイプラインへ即座に組み込める実用性を備えている。
* **推奨されるチームやプロジェクト**:
  * クラウドLLMによる分類APIのコストやレイテンシを削減したいAIプロダクト開発チーム
  * 機密データ（顧客メール、社内チケット、ソースコード周辺情報）を外部送信せずにガードレールやトリアージを実装したい組織
  * Claude CodeやCursorなどのコーディングエージェントや、LiteLLM/LangChain/Dify/n8nワークフローに高速なローカル判定レイヤーを追加したいエンジニア
* **選択時のポイント**:
  * 本番導入時は「生成はLLM、判断はOllaya」と役割を明確に分離し、対象タスクの必要精度・コンテキスト長・利用可能なハードウェア（CPUのみか、8GB以上のNVIDIA GPUがあるか）に応じて、`laya` 系の軽量エンコーダーと `winnow:e4b` / `pplx-decider` 系のデコーダーを使い分けることが重要である。すでにOllamaを運用中で量子化速度や単一デーモン管理を優先する場合はOllamaとの比較検証を行い、長文・高精度をクラウドで即座に利用したい場合はTypeSafe AIが有力な選択肢となる。
