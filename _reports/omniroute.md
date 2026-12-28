---
title: OmniRoute 調査レポート
tool_name: OmniRoute
tool_reading: オムニルート
category: AIゲートウェイ
developer: Diego Souza / cheaper-inference
official_site: https://omniroute.online
date: '2026-12-24'
last_updated: '2026-12-24'
tags:
  - オープンソース
  - AI
  - 大規模言語モデル
  - 開発者ツール
  - API
description: 400超のAIプロバイダーを単一のOpenAI互換エンドポイントに統合し、クオータ認識型スマートルーティング・自動フォールバック・多段トークン圧縮・MCP/A2A連携を提供するMITライセンスのローカルファーストAIゲートウェイ。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - AIコーディングエージェント利用者
    - 小規模〜中規模エンジニアリングチーム
  latest_highlight: 2026年12月6日にv3.8.55をリリース。190名のコントリビューターによる1,071件の変更（OpenAI Decisions API対応、検索可能なComboセレクター、expiry-first改善等）を反映
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 8
      reason: 412〜541規模のプロバイダー対応、22種のルーティング戦略、多段トークン圧縮（RTK/Caveman/LLMLingua-2）、MCP 110ツール・A2A 6スキルなど機能が極めて豊富
    - point: 4
      reason: 完全オープンソース（MITライセンス）かつセルフホスト無料で、無料枠カタログ（Radar）も含めペイウォールなしで提供
    - point: 4
      reason: GitHubスター9.5万超・200名規模のコントリビューターによる極めて活発な開発・更新ペース（v3.9.0 LTSに向けた継続的リリース）
    - point: 3
      reason: READMEやARCHITECTUREを含む66言語のドキュメント翻訳（日本語 docs/i18n/ja/ あり）およびnext-intlによる多言語UI基盤を備える
  minus_points:
    - point: -3
      reason: Web Cookieやサブスクリプション認証のルーティングは各プロバイダーの利用規約（ToS）違反・アカウント制限リスクを伴い、コンボ設定やOAuth管理の学習・運用コストが高い
  summary: 圧倒的なプロバイダー統合力とトークン圧縮・MCP/A2A対応を完全無料で備える次世代AIゲートウェイ。ToSリスク管理と初期設定の複雑さに留意すれば個人開発からチーム運用まで非常に強力。
links:
  github: https://github.com/cheaper-inference/OmniRoute
  documentation: https://github.com/cheaper-inference/OmniRoute/blob/main/docs/README.md
videos:
  youtube: https://youtu.be/Tgz5opqNxdk
  youtube_shorts: https://youtu.be/eRv1wOJYD3M
relationships:
  related_tools:
    - LiteLLM
    - Portkey
    - Kong AI Gateway
    - 9router
    - FreeLLMAPI
    - magpie
---

# **OmniRoute 調査レポート**

## **1. 基本情報**

* **ツール名**: OmniRoute
* **ツールの読み方**: オムニルート
* **開発元**: Diego Souza（`@diegosouzapw`） / cheaper-inference（GitHub Organization）
* **公式サイト**: [https://omniroute.online](https://omniroute.online)
* **関連リンク**:
  * GitHub: [https://github.com/cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute)
  * ドキュメント: [https://github.com/cheaper-inference/OmniRoute/blob/main/docs/README.md](https://github.com/cheaper-inference/OmniRoute/blob/main/docs/README.md)
* **カテゴリ**: AIゲートウェイ
* **概要**: OmniRouteは、数百のAIプロバイダー（公式README上のカタログ記載は412プロバイダー、GitHubリポジトリ概要では541プロバイダーと案内）を単一のOpenAI互換エンドポイント（`http://localhost:20128/v1`）に集約する、MITライセンスのオープンソース・ローカルファーストAIゲートウェイです。クオータ認識型のスマートルーティング、3層レジリエンス（サーキットブレーカー・キークールダウン・モデルロックアウト）、RTKやCavemanなどの多段トークン圧縮、さらにMCPサーバー（110ツール）とA2Aエージェント（6スキル）を標準搭載しています。Claude Code・Codex・Cursor・Cline・GitHub Copilotなど39種のコーディングツール／エージェントと連携できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 複数のAIプロバイダーや無料枠を組み合わせて利用する際、SDKやエンドポイント・APIキー・レート制限（429エラー）の管理が煩雑になり、長時間のコーディングセッションや自律型エージェント実行がクオータ上限や障害で中断してしまう課題、およびプロンプトの肥大化によるトークン消費増大の課題を解決します。
* **想定利用者**: 複数のLLM APIやサブスクリプションを使い分ける個人開発者、Claude Code / Cursor / ClineなどのAIコーディングエージェント利用者、チームでキー・コストセンター・予算上限を一元管理したい小規模〜中規模のエンジニアリングチーム。
* **利用シーン**:
  * **コーディングエージェントの無停止運用**: Claude CodeやCursorなどの接続先を `http://localhost:20128/v1` に統一し、レート制限や障害発生時に別アカウント・安価プロバイダー・無料枠へ自動フォールバックする。
  * **トークンコスト・コンテキスト量の削減**: 冗長なログやGit差分、システムプロンプトをRTK・Caveman・LLMLingua-2等の圧縮パイプラインで削減し、コンテキストウィンドウ超過やAPI課金を抑える。
  * **マルチモーダル・検索の統合ルーティング**: チャットだけでなく、埋め込み、リランク、画像・動画・音楽生成、音声入出力、OCR、Web検索をエンドポイント別のCombo戦略で統一的に扱う。
  * **AIエージェントからのゲートウェイ自律制御**: MCP（stdio / Streamable HTTP / SSE）やA2A（JSON-RPC 2.0）経由で、外部エージェントにモデル探索・クオータ確認・コスト分析・ルーティング設定を委譲する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー・開発者"]
    A["CLIまたはIDEからプロンプト送信"]
    F["回答・ツール実行結果を確認"]
  end
  subgraph Client["AIコーディングツール"]
    B["OpenAI互換APIへリクエスト発行"]
  end
  subgraph Gateway["OmniRouteゲートウェイ"]
    C["認証・ガードレール・トークン圧縮"]
    D["スマートルーターで最適先を選定"]
    E["応答変換・使用量記録・キャッシュ"]
  end
  subgraph Provider["上流AIプロバイダー群"]
    G["推論実行・フォールバック応答"]
  end
  A --> B
  B -->|"POST /v1/chat/completions"| C
  C --> D
  D -->|"優先度・クオータ・コスト判定"| G
  G -->|"ストリーム応答または429通知"| E
  E -->|"正規化レスポンス"| F
```

* **代表的な流れ**: 開発者がAIコーディングツールから通常通りリクエストを送ると、OmniRouteが認証・ガードレール・トークン圧縮を適用した上で22種のルーティング戦略に基づき最適なプロバイダーへ振り分けます。上流で429エラーや障害が起きた場合は自動的にフォールバック先へ切り替え、応答とコスト・レイテンシ情報を記録してから正規化して返却します。

## **3. 主要機能**

* **単一OpenAI互換エンドポイントとフォーマット変換**: `/v1/chat/completions`・`/v1/responses`・`/v1/embeddings`・`/v1/images/*`・`/v1/audio/*`・`/v1/videos/generations`・`/v1/music/generations`・`/v1/search`・`/v1/rerank`・`/v1/moderations`・`/v1/decisions`・WebSocketブリッジ（`/v1/ws`）などを単一ゲートウェイで提供し、プロバイダー間のロール正規化や思考タグ（`<think>...</think>`）パース、JSON Schema構造化出力変換を自動実行します。
* **大規模プロバイダー統合と無料枠カタログ（Radar）**: 412〜541規模のプロバイダーと1,600超のチャットモデルIDをカタログ化。オプトイン・GET専用の署名付きカタログ「OmniRoute Radar」により、サードパーティの無料枠・共有クオータプール（26プール）の残量を `/dashboard/free-tiers` で可視化できます（テレメトリ送信なし）。
* **22種のスマートルーティング戦略とCombo**: `auto` によるゼロコンフィグ選択に加え、`expiry-first`（失効間近のクオータを優先）、`quota-weighted`、`jev`、アカウント単位のPreferred / Normal / Reserve / Excluded指定、エンドポイント別のCombo構成に対応します。
* **3層レジリエンス（耐障害性）**: サーキットブレーカー、キー単位のクールダウン、モデル単位のロックアウトの3層を独立して備え、アンチサンダリングハード保護（mutexロック）とクオータ事前チェックにより無停止フォールバックを実現します。
* **多段トークン圧縮と出力スタイル制御**: RTK、Caveman、LLMLingua-2サイドカーなどの圧縮エンジンをスタック構成で適用でき、公式READMEでは15〜95%（平均約89%）のトークン削減をうたっています。さらに `terse prose` / `less code` などの出力スタイル制御や適応型コンテキスト予算（`reserve-output` 等）を備えます。
* **MCPサーバーとA2Aエージェント統合**: stdio・Streamable HTTP（`/api/mcp/stream`）・SSE（`/api/mcp/sse`）の3トランスポートで110ツール・33スコープ（SECURITY.md記載は32スコープ）を提供するMCPサーバーと、`/.well-known/agent.json`・`POST /a2a` による6スキルのA2Aサーバーを内蔵します（HTTP MCPとA2Aはデフォルト無効で明示的に有効化）。
* **豊富なCLIとリモートモード**: 91のトップレベルコマンド／グループ（サブコマンド込み754コマンド）を持つCLIを提供し、`--output table|json|jsonl|csv` でのスクリプト連携や、`omniroute connect <host>` によるスコープ付きトークン（`read` / `write` / `admin`）でのリモートサーバー操作に対応します。
* **認証・予算管理・監査ログ**: APIキーのHMAC署名＋CRC検証、再利用可能なキーポリシーテンプレート、5時間ローリングUSD予算上限、コストセンター管理、Entra ID SSO、2要素認証、SQLiteへのコンプライアンス監査ログ保存（`/dashboard/audit`）を備えます。
* **記憶（Memory）・スキル・評価フレームワーク**: セッションを跨ぐ記憶の抽出・注入・要約、サンドボックス化されたスキル実行、プロンプト圧縮やLLM出力品質を検証するためのEvalハーネス（`npm run eval:compression`）を統合しています。
* **ガードレールとプライバシー保護**: `vision-bridge`（非ビジョンモデルへの画像説明付与とSSRF防御）、`pii-masker`（メール・電話・カード番号等のマスク）、`prompt-injection`（脱獄・インジェクション検知）の3つのホットリロード可能なガードレールを標準搭載し、オプトインの可逆PIIトークンボールトも備えます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファーストのクライアント・サーバー型**（Next.js 16 + React 19 + TypeScript 6.0ベースのモノリシックなルーティングゲートウェイ＆ダッシュボード）。ダッシュボードなしのプロキシ専用「ヘッドレスモード」や、Electronによるデスクトップアプリ（Windows / macOS / Linux）、Docker / Podman / Kubernetes、Android（Termux）での動作にも対応します。
* **主要コンポーネントとデータフロー**:
  * **API・ダッシュボード層（`src/app/api/*`）**: 管理APIおよびOpenAI互換エンドポイント（`/v1/*`）を提供。
  * **SSE・ルーティングコア（`src/sse/*` + `open-sse/*`）**: プロバイダーごとの159のExecutorモジュール、リクエスト/レスポンス変換、ストリーミング、フォールバック、使用量計測を統括。
  * **永続化層（SQLite / 122のDBモジュール）**: Node.jsでは `better-sqlite3` または `sql.js`、Bunでは `bun:sqlite` を使用し、プロバイダー接続・APIキー・エイリアス・Combo・予算・サーキットブレーカー状態・監査ログをローカル保存。オプションのクラウド同期にも対応。
  * **セキュリティパイプライン**: `Request -> CORS -> Authz Pipeline (PUBLIC / CLIENT_API / MANAGEMENT) -> Guardrails -> Rate Limiter -> Circuit Breaker -> Cooldown -> Model Lockout -> Provider` の多段パイプラインで全リクエストを処理します。

```mermaid
flowchart TB
  subgraph ClientLayer["クライアント・エージェント層"]
    IDE["IDE・CLIツール<br>(Claude Code / Cursor / Cline)"]
    MCPClient["MCP・A2Aクライアント"]
  end

  subgraph GatewayCore["OmniRoute ゲートウェイ (Next.js / Port 20128)"]
    API["API・ダッシュボード層<br>(src/app/api/*)"]
    Authz["認証・認可パイプライン<br>(JWT / HMAC Key / IP制御)"]
    Guard["ガードレール・圧縮層<br>(PIIマスク / Injection防御 / RTK+Caveman)"]
    Router["スマートルーター・Combo<br>(22戦略 / 3層レジリエンス)"]
    Exec["Executor・プロトコル変換<br>(open-sse / 159モジュール)"]
  end

  subgraph StorageLayer["ローカル永続化層"]
    DB[("SQLite DB<br>(AES-256-GCM暗号化)")]
    Radar["Radar 署名付きカタログ<br>(GET専用・オプトイン)"]
  end

  subgraph UpstreamLayer["上流AIプロバイダー層"]
    T1["Tier 1: サブスクリプション / OAuth"]
    T2["Tier 2: APIキープロバイダー"]
    T3["Tier 3: 低コスト / 安価推論"]
    T4["Tier 4: 無料枠 / ローカルモデル"]
  end

  IDE -->|"REST / SSE / WS"| API
  MCPClient -->|"MCP / A2A JSON-RPC"| API
  API --> Authz
  Authz --> Guard
  Guard --> Router
  Router --> Exec
  Exec --> T1
  Exec --> T2
  Exec --> T3
  Exec --> T4
  Router -->|"状態・使用量・監査ログ"| DB
  Radar -->|"無料枠情報取得"| API
```

* **特筆すべき要素技術**:
  * **Next.js 16.4 / React 19.2 / TypeScript 6.0 / Zod 4 / `jose`**: 起動時の環境変数バリデーションやJWT認証に活用。
  * **`@modelcontextprotocol/sdk` (`^1.31.0`)**: MCPサーバー（stdio / Streamable HTTP / SSE）の公式SDK実装。
  * **AES-256-GCM + scrypt暗号化**: `STORAGE_ENCRYPTION_KEY` 設定時、SQLite内のAPIキーやOAuthトークンを `enc:v1:<iv>:<ciphertext>:<authTag>` 形式で暗号化保存。
  * **Context Relay & SSRF防御**: アカウントローテーション時のセッション引き継ぎ要約や、プライベートURL遮断を伴う安全なアウトバウンドFetchを実装。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js `>=22.22.2 <23` または `>=24.0.0 <27`（`package.json` の `engines.node` 準拠）。Bunもベストエフォートで互換動作。
  * ゲートウェイ自体の利用にアカウント登録やクレジットカードは不要（各上流プロバイダーの認証情報は必要に応じて各自で用意）。
* **インストール/導入**:

  ```bash
  # npm によるグローバルインストール（推奨）
  npm install -g omniroute
  omniroute
  ```

  ```bash
  # pnpm を使用する場合
  pnpm add -g omniroute@latest --allow-build=better-sqlite3 --allow-build=@swc/core && omniroute
  ```

  ```bash
  # Docker で起動する場合（公式 Organization イメージ）
  docker run -d -p 20128:20128 -v omniroute-data:/app/data cheaperinference/omniroute:latest
  ```

  ※ Dockerイメージのデフォルトヒープは `OMNIROUTE_MEMORY_MB=1024` のため、Claude CodeやCodexなどの長時間・複数同時エージェント利用時はメモリ上限を大きめに割り当てることが推奨されています。Windows/macOS/Linux向けElectronデスクトップアプリもGitHub Releasesから入手可能です。

* **初期設定**:
  1. 起動後、`http://localhost:20128` のダッシュボードにアクセスし、管理パスワードを設定する。
  2. プロバイダー画面からAPIキーまたはOAuth等で利用したいプロバイダーを接続する。
  3. 本番・サーバー運用時は暗号化キー `STORAGE_ENCRYPTION_KEY`（32バイトのランダムHex等）と `AUTH_COOKIE_SECURE=true`（HTTPS時）を環境変数に設定する。
  4. API Keys画面でOmniRoute用APIキーを発行する。
* **クイックスタート**:

  ```bash
  # 動作・環境診断
  omniroute doctor

  # 利用可能モデルの一覧確認
  curl http://localhost:20128/v1/models \
    -H "Authorization: Bearer <YOUR_OMNIROUTE_KEY>"

  # model: "auto" での最初のリクエスト
  curl http://localhost:20128/v1/chat/completions \
    -H "Authorization: Bearer <YOUR_OMNIROUTE_KEY>" \
    -H "Content-Type: application/json" \
    -d '{"model":"auto","messages":[{"role":"user","content":"Hello!"}]}'

  # コーディングツール連携の例
  omniroute configure codex
  omniroute run claude --model auto
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なプロバイダー対応と無料枠の可視化**: 400〜540規模のAIプロバイダーを単一エンドポイントで束ね、共有クオータの重複を排除した実効無料トークン量（カタログ監査時点2026-12-04で約111Mトークン/月、全行合算で約11.7Bトークン/月）をペイウォールなしで可視化できます。
* **多段トークン圧縮と出力スタイル制御**: 単なるプロキシにとどまらず、RTK・Caveman・LLMLingua-2のスタック圧縮や適応型コンテキスト予算を内蔵し、コーディングエージェントのコンテキスト膨張とAPIコストを大幅に抑えられます。
* **MCP / A2A / CLIまで備えた高いエージェント親和性**: 110ツールのMCPサーバー、6スキルのA2Aサーバー、754コマンド（サブコマンド含む）のCLIを標準搭載し、39種のコーディングツール・エージェントとの連携ガイドや自動設定コマンドが整備されています。
* **ローカルファーストと充実したセキュリティ機能**: デフォルトでテレメトリ無効・ローカル完結で動作し、AES-256-GCMによる保存時暗号化、3つの標準ガードレール、ルートガード3階層モデル、コンプライアンス監査ログを備えます。
* **極めて活発なOSSコミュニティとLTS計画**: 2026年2月の作成から約10ヶ月でGitHubスター95,000超・フォーク15,000超へ急成長。v3.9.0 LTS（`stable/v3` ブランチ、12ヶ月またはv4公開後90日の長い方）に向けた品質・セキュリティ強化計画が明示されています。

## **7. 弱み・注意点 (Cons)**

* **利用規約（ToS）およびアカウント制限リスク**: 個人向けWebセッション（Cookie）や一部サブスクリプション認証をサードパーティ製プロキシ経由でルーティングする使い方は、上流プロバイダーの利用規約に抵触しアカウント停止につながるリスクがあります（`auto` はデフォルトで `tos: avoid` 指定プロバイダーを除外）。
* **初期設定・運用の複雑さ**: 22種のルーティング戦略、Combo、圧縮プラン、OAuth再認証、MCPスコープなど機能が多岐にわたるため、最適な挙動を引き出すための学習コストがLiteLLMの単純なプロキシ利用やマネージドSaaSより高めです。
* **リソース消費と安定性**: 複数の圧縮エンジンやローカルメモリ・SQLiteを動かすため、軽量プロキシと比べてメモリ消費が大きく、Dockerで複数の長時間コーディングエージェントを同時実行する場合は十分なV8ヒープとコンテナメモリが必要です。
* **日本語対応とサポート**: `docs/i18n/ja/` 配下に日本語ドキュメント翻訳（66言語対応の一部）や `next-intl` 多言語基盤はあるものの、最新リリースの反映ラグが生じる場合があり、公式ドキュメント・Issue・リリースノートは英語が中心です。
* **エンタープライズSLA・商用サポートの不在**: MITライセンスのコミュニティ主導OSSであるため、PortkeyやKong AI Gatewayのような有償SLA・専任サポート・SOC2/ISO27001認証取得済みのマネージドクラウドは公式提供されていません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
| :--- | :--- | :--- |
| **OSS / セルフホスト版** | 無料（MITライセンス） | 全機能（400超プロバイダー、22戦略、多段圧縮、MCP/A2A、Radar無料枠カタログ、Electronデスクトップアプリ）をペイウォールなしで利用可能 |

* **課金体系**: OmniRoute自体のライセンス費用は完全無料です。ただし、接続する上流AIプロバイダーのAPI利用料・サブスクリプション費用、およびセルフホスト先のサーバー／VPSインフラ費用は利用者の自己負担となります。
* **無料トライアル**: 製品自体が恒久無料のため、トライアル期間の制限はありません。

## **9. 導入実績・事例**

* **導入企業**: 公式サイトおよびGitHubリポジトリ上では、特定の企業名による商用導入事例（ケーススタディ）は公開されていません。一方、スポンサー（Open Source Friends）として **Kimi（Moonshot AI）**（マージ検証パイプライン用APIクレジット提供）および **Cheaper Inference** がプロジェクトを支援しています。
* **導入事例**: npmダウンロード・Docker Hub累計プル数（228万回超、2026年2月〜11月末集計）、GitHubスター95,917件（2026年12月24日時点）と極めて幅広い開発者コミュニティで採用されており、個人開発者のAIコーディングコスト最適化やローカル開発ゲートウェイとして多数の実践報告が見られます。
* **対象業界**: ソフトウェア開発、AIエージェント開発、スタートアップ・個人開発、およびコスト・クオータ最適化を重視するエンジニアリング部門。

## **10. サポート体制**

* **ドキュメント**: [docs/README.md](https://github.com/cheaper-inference/OmniRoute/blob/main/docs/README.md) を起点に、スタートガイド、デプロイ（Docker / Podman / Kubernetes / Fly.io / Termux）、ルーティング、圧縮、セキュリティ、API仕様（OpenAPI YAML）まで網羅的なMarkdownドキュメントが整備され、66言語の翻訳（日本語含む）も提供されています。
* **コミュニティ**: GitHub Discussions / Issues、Discord、Telegram、WhatsApp（Global / Brasil）が公式コミュニティチャネルとして案内されています。
* **公式サポート**: 商用SLAサポート窓口はありません。バグ報告や機能要望はGitHub、セキュリティ脆弱性の報告は非公開の GitHub Security Advisories（目標: 初動確認48時間、トリアージ5営業日、重大パッチ14営業日）で受け付けています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: OpenAI互換REST API（`/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/images/*`, `/v1/audio/*`, `/v1/videos/generations`, `/v1/music/generations`, `/v1/search`, `/v1/rerank`, `/v1/moderations`, `/v1/decisions`）、WebSocketブリッジ（`/v1/ws`）、MCP（stdio / Streamable HTTP / SSE）、A2A（JSON-RPC 2.0 + SSE）、HMAC署名付きWebhook（`/api/webhooks`）を提供。`docs/openapi.yaml` によりAPI仕様も公開されています。
* **外部サービス連携**:
  * **AIコーディングツール・エージェント（39統合）**: Claude Code, Codex CLI, Cursor, Cline, GitHub Copilot（VS Code拡張 OmniCopilot あり）, Continue, OpenCode, Gemini CLI など。
  * **主要AIプロバイダー**: OpenAI, Anthropic, Google Gemini, DeepSeek, Groq, Mistral, Kimi（Moonshot AI）, Qwen, MiniMax, Replicate, GitHub Copilot, Microsoft 365 Copilot, Ollama, Docker Model Runner など数百種。
  * **通知・運用連携**: Slack, Discord, Telegram（Webhook経由）、Kubernetes / Helm、Prometheus互換メトリクス／テレメトリ、Entra ID SSO。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
| :--- | :---: | :--- | :--- |
| **TypeScript / Node.js** | ◎ | OmniRoute本体のランタイムであり、npmグローバル導入やOpenAI公式SDKとの接続が最小手順で完結 | Node.js `>=22.22.2` または `>=24` のバージョン要件あり |
| **AIコーディングCLI / IDE (Claude Code / Cursor 等)** | ◎ | `omniroute configure` / `omniroute run` による専用セットアップと多段圧縮・自動フォールバックを標準装備 | 同時長文コンテキスト時はヒープメモリを大きめに確保する必要あり |
| **Python (OpenAI SDK / LangChain 等)** | ◯ | OpenAI互換エンドポイントとして `base_url` とAPIキーを差し替えるだけで透過的に利用可能 | Pythonネイティブの組み込みSDKとしては提供されない |
| **Docker / Kubernetes** | ◯ | 公式マルチアーキテクチャイメージ（`amd64`/`arm64`）、Compose、Kustomize/Helmガイドが充実 | Web Cookie系プロバイダー利用時は別途VNCブラウザコンテナ等の構成が必要 |
| **Bun** | △ | `bun:sqlite` によるベストエフォート互換パスと専用 `Dockerfile.bun` を提供 | Node.jsほどの公式サポート保証はない |

## **12. セキュリティとコンプライアンス**

* **認証**: ダッシュボードはパスワード認証＋JWT（`HttpOnly` Cookie）、2要素認証、Entra ID SSO（APIアクセス向け）に対応。APIキーはHMAC署名＋CRC検証を採用し、管理エンドポイントは `LOCAL_ONLY` / `ALWAYS_PROTECTED` / `MANAGEMENT` の3階層ルートガードで保護されます。上流プロバイダー連携ではOAuth 2.0 + PKCEおよび自動トークンリフレッシュを利用し、リモートMCPは `manage` / `admin` または個別ツールスコープのキーが必要です。
* **データ管理**: ローカルファースト設計で、プロンプトは選択された上流プロバイダーへ直接送信され、OmniRoute自体がクラウド中継やデフォルトのテレメトリ送信を行うことはありません。`STORAGE_ENCRYPTION_KEY` 設定時はSQLite内のAPIキー・各種トークンを **AES-256-GCM（scrypt鍵導出）** で暗号化保存します。ただし `STORAGE_ENCRYPTION_KEY` 未設定時は平文（パススルーモード）になるため、本番運用では必ず設定すべきです。
* **準拠規格**: 商用クラウドサービスではないためSOC2 / ISO27001等の第三者認証取得はありません。代わりにローカルSQLiteへのコンプライアンス監査ログ（`/dashboard/audit`）、SSRF防御、CORS制御、IP許可/拒否リスト、エラーメッセージのサニタイズ、GitHub Security Advisoriesによる脆弱性管理ポリシー（[SECURITY.md](https://github.com/cheaper-inference/OmniRoute/blob/main/SECURITY.md)）を備えています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ダッシュボードはv3.8.53で刷新され、プロバイダー接続、無料枠トラッカー（`/dashboard/free-tiers`）、検索可能なComboビルダー、コスト・p95レイテンシ分析、監査ログ、コマンドパレット（Cmd+K）などをモダンなUIで操作できます。またElectronデスクトップアプリやPWAインストールにも対応しています。
* **学習コスト**: 「`npm install -g omniroute` → `model: auto`」の基本利用であれば数分で開始できますが、エンドポイント別Combo、アカウント優先度制御、22種のルーティング戦略、トークン圧縮プロファイル、MCPスコープ設定まで使いこなすには一定のドキュメント参照が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **暗号化キーと専用APIキーの即時設定**: サーバーや共有環境では必ず `STORAGE_ENCRYPTION_KEY` とダッシュボードパスワードを設定し、ツールごとにスコープ・予算上限（5時間ローリングUSD上限等）を分けたAPIキーやキーテンプレートを発行する。
  * **階層的Comboとフォールバック設計**: Tier 1（サブスクリプション/主力API）→ Tier 2（低コストAPI）→ Tier 4（無料枠/ローカルOllama）の順でフォールバックを組み、アカウント単位でPreferred/Reserveを明示する。
  * **コーディングエージェント向け圧縮の段階的導入**: いきなり最大圧縮にせず、RTKや適応型コンテキスト予算（`reserve-output`）から始めて応答品質と削減率のバランスをEvalハーネス（`npm run eval:compression`）で確認する。
* **陥りやすい罠 (Antipatterns)**:
  * **`STORAGE_ENCRYPTION_KEY` 未設定での本番運用**: APIキーやOAuthトークンがSQLiteに平文保存されてしまう。
  * **プロバイダーToSを無視したアカウント接続**: 利用規約上プロキシ経由を禁じているWebセッションや商用プランを無造作に組み込むと、アカウント凍結のリスクがある。
  * **Dockerのデフォルトメモリ上限のまま複数エージェントを実行**: `OMNIROUTE_MEMORY_MB=1024` のまま長文コンテキストの同時リクエストを受けるとOOMでクラッシュする恐れがある。
  * **HTTP MCPやA2Aの無制限公開**: ループバック以外から公開する際は必ず適切な認証スコープ・IP制限・TLSリバースプロキシを設定する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（開発者コミュニティ議論）、YouTube技術レビュー、GitHub Releases / Discussions（G2、Capterra、ITreviewには2026年12月時点で専用レビュー登録なし）。
* **総合評価**: 第三者SaaSレビューサイトのスコアはないものの、GitHubスター95,917件・フォーク15,358件（2026年12月24日時点）とOSS AIゲートウェイ分野で極めて高い注目を集めています。
* **ポジティブな評価**:
  * 複数の無料枠や低コストプロバイダーを1つのローカルエンドポイントにまとめ、コーディング費用を大幅に削減できる点が広く評価されている（Reddit / 技術ブログ）。
  * レート制限（429エラー）や障害発生時にサーキットブレーカーとCombo戦略で即座にフォールバックし、コーディングセッションが止まらない点が好評（Reddit）。
  * トークン圧縮パイプライン（Git差分や冗長ログの削減）やMCP対応など、多段階エージェント運用向けの機能が充実している点が支持されている（Reddit）。
* **ネガティブな評価 / 改善要望**:
  * サブスクリプション認証やWebアカウントをプロキシ経由で利用すると、各プロバイダーの利用規約（ToS）違反やアカウント制限のリスクがある点への注意喚起が目立つ（YouTube技術レビュー）。
  * カスタムCombo、フォールバック優先度、推論モデル設定のチューニングがプラグ＆プレイとはいかず、不具合時に再認証が必要になることがある（Reddit）。
  * 圧縮やメモリ機能をフル稼働させるとローカルRAM消費が大きくなり（500MB〜）、無料枠依存ではピーク時のレイテンシや安定性にばらつきが出やすい（YouTube技術レビュー）。
* **特徴的なユースケース**:
  * 個人開発者やホビイストがClaude Code・Cursor・Cline・OpenCodeを単一の `localhost:20128/v1` に集約し、複数の無料枠とローカルOllamaを組み合わせてゼロ〜低コストの自律コーディング環境を構築する使い方が代表的です。

## **16. 直近半年のアップデート情報**

* **2026-12-06**: **v3.8.55** リリース。190名のコントリビューターによる1,071件の変更（新機能201件・修正660件）。OpenAI Decisions API（`POST /v1/decisions`）、APIキー保持者向け会話履歴取得（`GET /v1/me/sessions/{id}/messages`）、Leonardo画像編集、ダッシュボード上の検索可能なComboセレクター、`expiry-first` のクオータリセット判定改善などを追加。
* **2026-11-17**: **v3.8.54** リリース（121名・1,024件の変更）。公式「Sign in with ChatGPT」（PKCE）やMicrosoft 365 Copilot職場/学校アカウント対応、エンドポイント別Combo、`jev` / `expiry-first` 戦略、キー単位の5時間ローリングUSD予算、再利用可能なキーポリシーテンプレート、オプトインの可逆PIIトークンボールト、Cheaper Inference公式Dockerイメージ配布開始などを実装。
* **2026-11-06**: **v3.8.53** リリース（222名・1,189件の変更）。ダッシュボードUIを刷新し、チーム向けコストセンター、Entra ID SSO、2要素認証、Kubernetesマニフェストを追加。
* **2026-10-19**: **v3.8.52** リリース（306名外部コントリビューター・1,442件の変更）。ダッシュボードなしのヘッドレスモード、モデル探索フィルタ、キー単位モデル固定、Nadirルーター、LLMLingua圧縮サイドカーを追加。
* **2026-09-30**: **v3.8.51** リリース（301名外部コントリビューター・2,022件の変更）。サブスクリプション優先ルーティング、`quota-weighted` 戦略、オーケストレーションダッシュボード、対応言語拡充、OpenCode v2プラグインを導入。
* **2026-08-26**: **v3.8.50** リリース（248名・1,182件の変更）。Modality Bridge、オプトイン型無料枠カタログ「OmniRoute Radar」、OmniConductorフリート委譲、Electronデスクトップアプリの既存サーバー接続に対応。
* **2026-07-30**: **v3.8.49** リリース（1,383件の変更）。全プロバイダーへの `ensureThinkingBudget` 一般化など推論・安定性改善を実施。

(出典: [GitHub Releases](https://github.com/cheaper-inference/OmniRoute/releases) / [CHANGELOG.md](https://github.com/cheaper-inference/OmniRoute/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OmniRoute | LiteLLM | Portkey | Kong AI Gateway | FreeLLMAPI |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **基本機能** | OpenAI互換統合API | ◎<br><small>400超プロバイダー・多形式変換</small> | ◎<br><small>100超プロバイダー・Python中心</small> | ◎<br><small>250超LLM対応</small> | ◯<br><small>主要LLMプロバイダー対応</small> | ◯<br><small>無料枠中心の統合</small> |
| **ルーティング** | 自動フォールバック・負荷分散 | ◎<br><small>22戦略・3層レジリエンス</small> | ◎<br><small>リトライ・ロードバランス充実</small> | ◎<br><small>条件付きルーティング・フォールバック</small> | ◯<br><small>APIゲートウェイ基盤の制御</small> | ◯<br><small>無料枠ローテーション中心</small> |
| **コスト最適化** | 多段トークン圧縮 | ◎<br><small>RTK・Caveman・LLMLingua-2内蔵</small> | △<br><small>キャッシュ中心</small> | △<br><small>キャッシュ・予算管理中心</small> | △<br><small>プロンプト圧縮専用機能は限定的</small> | ×<br><small>圧縮パイプラインなし</small> |
| **無料枠活用** | 無料枠カタログ・可視化 | ◎<br><small>Radar・実効残量追跡</small> | ×<br><small>専用カタログなし</small> | ×<br><small>専用カタログなし</small> | ×<br><small>エンタープライズ向け</small> | ◎<br><small>無料枠LLM統合に特化</small> |
| **エージェント連携** | MCP / A2A対応 | ◎<br><small>MCP 110ツール・A2A 6スキル</small> | ◯<br><small>MCPツールゲートウェイ対応</small> | ◯<br><small>MCP Gateway強化中</small> | ◎<br><small>3.14でMCP・A2A管理対応</small> | △<br><small>コーディングツール接続中心</small> |
| **エンタープライズ** | 商用SLA・認証・統制 | △<br><small>OSSのみ（Entra ID/監査ログあり）</small> | ◯<br><small>OSS+商用版あり</small> | ◎<br><small>エンタープライズ実績豊富</small> | ◎<br><small>既存API基盤と高信頼運用</small> | ×<br><small>個人・実験用途中心</small> |
| **非機能要件** | 日本語ドキュメント/UI | ◯<br><small>66言語翻訳あり（ラグ注意）</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
| :--- | :--- | :--- | :--- | :--- |
| **OmniRoute** | TypeScript/Next.js製のローカルファースト万能AIゲートウェイ | 400超プロバイダー、22戦略、多段トークン圧縮、無料枠Radar、MCP/A2Aを完全無料OSSで網羅 | 設定の複雑さ、ToSリスク管理が必要、商用SLAなし | 個人〜中規模チームでコーディングエージェントの無停止運用とコスト削減を最大化したい場合 |
| **LiteLLM** | Python製オープンソースAIゲートウェイの定番 | 100超プロバイダー対応、Python/AI基盤チームでの実績、OSSと商用サポートの両立 | 無料枠カタログや多段トークン圧縮はOmniRouteほど特化していない | PythonベースのMLプラットフォームで安定した標準ゲートウェイを運用したい場合 |
| **Portkey** | マネージドSaaS＆OSSのAIゲートウェイ（Palo Alto Networksによる買収完了） | 高いエンタープライズ統制、可観測性、ガードレール、MCP Gateway | 大規模・商用機能は有償プラン中心 | 大企業でSLA・セキュリティ認証・マネージド運用を最優先する場合 |
| **Kong AI Gateway** | 既存APIゲートウェイ（Kong）拡張型のAIゲートウェイ | 既存マイクロサービス基盤との統合、A2A/MCPトラフィック管理、高スループット | 個人利用や軽量ローカル用途にはオーバースペック | すでにKongを採用しており全社APIとAIトラフィックを統一管理したい場合 |
| **FreeLLMAPI** | 無料枠LLMの統合に特化したOSS AIゲートウェイ | 手軽な無料枠プロバイダーの束ね・ローテーション | プレミアム機能は年額$19、高度な圧縮・監査・A2A機能は限定的 | 最小構成で無料枠LLMを手軽に試したい個人開発者・プロトタイピング用途 |

## **18. 総評**

* **総合的な評価**:
  * OmniRouteは、単なる「OpenAI互換プロキシ」の枠を大きく超え、400超のプロバイダー統合・22種のルーティング戦略・多段トークン圧縮・MCP/A2Aサーバー・無料枠可視化（Radar）をMITライセンスで一体提供する、2026年時点のOSS AIゲートウェイの中で最も野心的かつ多機能なツールの一つです。v3.9.0 LTSに向けた安定化・セキュリティ強化フェーズへ移行しており、コミュニティの勢いと更新速度も群を抜いています。一方で、設定項目の多さやToSリスク管理、`STORAGE_ENCRYPTION_KEY` やメモリ設計の適切な運用が求められる点は理解しておく必要があります。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・Cursor・ClineなどのAIコーディングエージェントを日常的に利用し、レート制限回避とトークンコスト削減を両立させたい個人開発者・スタートアップ。
  * データ主権やローカルファーストを重視しつつ、複数プロバイダー・予算上限・監査ログ・MCP連携を自前インフラで一元管理したい開発チーム。
* **選択時のポイント**:
  * **コスト最適化・多段トークン圧縮・コーディングツール即応性・無料枠統合**を最重視するならOmniRouteが有力候補になります。
  * **Pythonエコシステム標準・商用サポートとの両立**ならLiteLLM、**大企業向けのマネージドSLA・セキュリティ認証**ならPortkey、**既存APIゲートウェイ基盤との統合**ならKong AI Gatewayを選ぶと適切です。
