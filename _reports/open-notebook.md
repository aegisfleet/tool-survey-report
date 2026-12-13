---
title: Open Notebook 調査レポート
tool_name: Open Notebook
tool_reading: オープンノートブック
category: 特定用途AIアシスタント
developer: Luis Novo (lfnovo)
official_site: https://www.open-notebook.ai/
date: '2026-12-11'
last_updated: '2026-12-11'
tags:
  - AI
  - オープンソース
  - 生成AI
  - ローカルAI
  - 大規模言語モデル
description: Gemini Notebook（旧NotebookLM）のオープンソース代替として開発された、プライバシー重視・マルチAIプロバイダー対応のセルフホスト型AIリサーチ＆ノートプラットフォーム。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 研究者
    - 開発者
    - ライター・アナリスト
  latest_highlight: 2026年11月にv1.16.0をリリースし、パスワード未設定時のCORS制限強化とカスタムVisionモデル連携を追加
  update_frequency: 高
evaluation:
  score: 88
  base_score: 70
  plus_points:
    - point: 10
      reason: MITライセンスの完全セルフホスト対応により、データ主権と高度なカスタマイズ性を両立
    - point: 5
      reason: 20以上のAIプロバイダー（クラウドAPIおよびOllama等のローカルLLM）を用途別に柔軟に選択可能
    - point: 5
      reason: 1〜4人の話者設定が可能なポッドキャスト生成や全機能網羅のREST APIなど拡張性が極めて高い
    - point: 5
      reason: 日本語を含む多言語UI対応と極めて活発な開発・リリース頻度（GitHubスター4.2万超）
  minus_points:
    - point: -3
      reason: Docker Composeの構築や環境変数設定など、非エンジニアには初期導入のハードルがやや高い
    - point: -2
      reason: 公式のマネージドクラウド版がなく、運用・バックアップ・アップデートはユーザー自身の管理が必要
    - point: -2
      reason: ローカルLLMやOCR（Docling）を併用する場合、相応のメモリ・GPUリソースを要求する
  summary: データ主権とマルチモデル対応を重視するユーザーにとって、Gemini Notebook（旧NotebookLM）の最も有力なオープンソース代替ツール。
links:
  github: https://github.com/lfnovo/open-notebook
  deepwiki: https://deepwiki.com/lfnovo/open-notebook
  documentation: https://www.open-notebook.ai/basics
videos:
  youtube: https://youtu.be/KIZdEhg4UJU
  youtube_shorts: https://youtu.be/QVjN8tAP8tE
relationships:
  related_tools:
    - Gemini Notebook
    - Obsidian
    - AFFiNE
    - Ollama
---

# **Open Notebook 調査レポート**

## **1. 基本情報**

* **ツール名**: Open Notebook
* **ツールの読み方**: オープンノートブック
* **開発元**: Luis Novo（GitHub: `lfnovo` / MITライセンスのオープンソースプロジェクト）
* **公式サイト**: [https://www.open-notebook.ai/](https://www.open-notebook.ai/)
* **関連リンク**:
  * GitHub: [https://github.com/lfnovo/open-notebook](https://github.com/lfnovo/open-notebook)
  * DeepWiki: [https://deepwiki.com/lfnovo/open-notebook](https://deepwiki.com/lfnovo/open-notebook)
  * ドキュメント: [https://www.open-notebook.ai/basics](https://www.open-notebook.ai/basics)
* **カテゴリ**: 特定用途AIアシスタント
* **概要**: Open Notebookは、Gemini Notebook（旧NotebookLM）のオープンソース代替として開発されたセルフホスト型のAIリサーチ＆知識整理プラットフォームである。PDF・Webページ・動画・音声などの多様なソースをローカルまたは自社サーバー上のSurrealDBへ取り込み、OpenAI・Anthropic・Google・Ollamaなど20以上のAIプロバイダーを自由に組み合わせて根拠付きの対話やマルチスピーカーのポッドキャスト生成を行える。

## **2. 目的と主な利用シーン**

* **解決する課題**: クラウド型AIリサーチツールにおける「機密データの外部送信リスク（プライバシー・データ主権の喪失）」や「特定ベンダーのAIモデルへのロックイン」、および「生成ワークフローやAPI連携の制限」を解消する。
* **想定利用者**: 機密文書や未公開論文を扱う研究者、企業のR&D・アナリスト、プライバシー重視の個人開発者、ローカルLLM環境を活用したいエンジニア。
* **利用シーン**:
  * **機密資料のローカル分析**: 社外秘のPDFや議事録音声を外部クラウドへ送信せず、Ollamaや社内API経由のLLMで要約・検索・Q&Aを行う。
  * **論文・技術調査の知識ベース化**: 複数の論文PDFやWeb記事、YouTube解説動画をノートブック単位で整理し、引用元付きの回答や構造化ノートを生成する。
  * **カスタムポッドキャストによる音声学習**: 調査資料をもとに1〜4人の話者プロファイルを指定して対話形式の音声サマリーを生成し、MP3としてダウンロードして移動中に聴取する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["資料URL・PDF・音声を登録"]
    E["引用付き回答や音声を確認"]
  end
  subgraph Frontend["Web UI (Next.js)"]
    B["ノートブック作成・変換指示"]
  end
  subgraph Backend["API・ワーカー (FastAPI / SurrealDB)"]
    C["抽出・チャンク分割・ベクトル保存"]
    D["コンテキスト検索・出力統合"]
  end
  subgraph AIProvider["AIプロバイダー (クラウド / Ollama)"]
    F["Embedding・推論・音声合成を実行"]
  end
  A --> B
  B --> C
  C --> F
  F --> D
  D --> E
```

* **代表的な流れ**: ユーザーがWeb UI（Next.js）から資料を登録して操作すると、バックエンド（FastAPI）が `content-core` を用いてテキスト抽出・チャンク分割を行い、設定されたAIプロバイダー（クラウドAPIまたはローカルのOllama等）でEmbedding生成および推論・音声合成を実行し、SurrealDBの検索結果と統合して引用元付きの回答やポッドキャストをユーザーへ返す。

## **3. 主要機能**

* **マルチモーダル・ソース取り込み**: PDF、Office文書、Markdown、EPUB、Webページ（Crawl4AIによるJSレンダリング対応）、YouTube動画、音声ファイルなど多様な形式を単一のノートブックへ統合管理する。
* **20以上のAIプロバイダー対応（Esperanto統合）**: 独自の抽象化ライブラリ `esperanto` により、OpenAI、Anthropic、Google GenAI、Groq、Mistral、DeepSeek、Ollama、LM Studio、oMLXなど20以上のクラウド・ローカルモデルをタスク別に割り当てられる。
* **ハイブリッド検索（全文検索＋ベクトル検索）**: SurrealDBの検索基盤を活用し、登録した全ソース・ノート・インサイトを横断するキーワード検索およびセマンティック検索を実行する。
* **コンテキスト制御付きAIチャット**: チャットに含めるソースやノートを細かく選択（コンテキスト制御）でき、ソース内の根拠（Citations）を明示した回答を生成する。
* **高度なポッドキャスト生成（1〜4話者）**: `podcast-creator` エンジンを搭載し、エピソードプロファイルや1〜4人の話者設定・カスタム指示に基づいて多人数対話のポッドキャスト音声（MP3ダウンロード対応）を生成する。
* **カスタム・トランスフォーメーション**: 資料から要約・フラッシュカード・インサイト抽出などを行うプロンプト変換パイプラインを自由に作成・編集できる。
* **推論モデル・Visionモデル対応**: DeepSeek-R1やQwen3などの思考モデル（Reasoning Models）に加え、Docling経由で任意のOpenAI互換Visionモデルを用いた画像解析・OCR処理に対応する。
* **完全なREST APIと多言語UI**: Swagger/OpenAPIドキュメント付きの全機能REST APIを提供し、UIは日本語を含む10以上の言語にローカライズされている。

## **4. 動作原理・システム構成**

```mermaid
flowchart LR
  subgraph Client["クライアント層"]
    Browser["Webブラウザ / 外部APIクライアント"]
  end
  subgraph AppContainer["open_notebook コンテナ"]
    NextUI["Next.js フロントエンド (Port 8502)"]
    FastAPI["FastAPI バックエンド (Port 5055)"]
    Worker["バックグラウンドワーカー (surreal-commands)"]
    CoreLibs["content-core / esperanto / podcast-creator"]
  end
  subgraph DBContainer["surrealdb コンテナ"]
    SurrealDB["SurrealDB v2 (RocksDB永続化 / Port 8000)"]
  end
  subgraph Models["外部・ローカルAI実行基盤"]
    CloudLLM["クラウドAPI (OpenAI / Anthropic / Gemini等)"]
    LocalLLM["ローカルLLM (Ollama / LM Studio / oMLX)"]
  end

  Browser -->|"HTTP"| NextUI
  Browser -->|"REST API"| FastAPI
  NextUI -->|"プロキシ通信"| FastAPI
  FastAPI --> Worker
  FastAPI --> CoreLibs
  Worker --> CoreLibs
  FastAPI -->|"WebSocket RPC"| SurrealDB
  Worker -->|"WebSocket RPC"| SurrealDB
  CoreLibs -->|"HTTPS"| CloudLLM
  CoreLibs -->|"HTTP (ローカル)"| LocalLLM
```

* **アーキテクチャ**: Docker Composeを標準としたセルフホスト型のクライアント・サーバー構成。フロントエンド（Next.js + React）、API・ワーカー（Python / FastAPI）、データベース（SurrealDB v2）の2コンテナ構成で動作する。
* **主要コンポーネントとデータフロー**:
  * **フロントエンド（Next.js / Port 8502）**: Radix UIやTanStack Queryを用いたSPA/Web UIを提供し、バックエンドAPIへのリクエストをプロキシする。
  * **バックエンド＆ワーカー（FastAPI / LangGraph / Port 5055）**: 認証、暗号化されたプロバイダー認証情報の管理、LangGraphによるRAGチャット制御、および `surreal-commands` を用いた非同期ジョブ（資料抽出・Embedding・ポッドキャスト生成）を処理する。
  * **データベース（SurrealDB v2 / RocksDB）**: ノートブック、ソース、ノート、Embeddingベクトル、ジョブキューを単一DB内で管理し、`./surreal_data` ボリュームに永続化する。
* **特筆すべき要素技術**:
  * **Esperanto**: 自社開発のPythonライブラリにより、LLM・Embedding・STT（音声認識）・TTS（音声合成）の20以上のプロバイダー差異を吸収し、モデル単位での動的な差し替えを実現している。
  * **Content Core 2.0**: PDF抽出（MITライセンスの `pdfplumber`）、レイアウト解析・OCR（オプトインの `Docling`）、動的Webスクレイピング（オプトインの `Crawl4AI`）を統合したコンテンツ抽出エンジン。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Docker Desktop（macOS / Windows）または Docker Engine + Composeプラグイン（Linux）。ソースから実行する場合は Python 3.11.5以上（3.13未満）および Node.js 22.12.0以上が必要。
  * クラウドAIプロバイダーのAPIキー、またはローカルのOllama等のエンドポイント（外部アカウント登録は不要）。
* **インストール/導入**:

  ```bash
  # 作業ディレクトリを作成し、公式 docker-compose.yml を取得
  mkdir open-notebook && cd open-notebook
  curl -o docker-compose.yml https://raw.githubusercontent.com/lfnovo/open-notebook/main/docker-compose.yml
  ```

* **初期設定**:
  * `docker-compose.yml` と同じディレクトリに `.env` ファイルを作成し、APIキー暗号化用のランダムなシークレットおよび必要に応じてアクセスパスワードを設定する（未設定時はローカルホスト限定CORSが適用される）。

  ```env
  OPEN_NOTEBOOK_ENCRYPTION_KEY=<GENERATED_HEX_SECRET>
  OPEN_NOTEBOOK_PASSWORD=<OPTIONAL_UI_PASSWORD>
  ```

* **クイックスタート**:
  1. `docker compose up -d` を実行し、約30秒待機後にブラウザで `http://localhost:8502` を開く。
  2. サイドバーの **Models** から利用するAIプロバイダー（OpenAIやOllamaのBase URL等）と認証情報を登録し、**Test** で接続確認する。
  3. 最低1つの **Language** モデルと **Embedding** モデルを追加し、**Auto-assign Defaults** で既定モデルを割り当てれば、ノートブック作成とチャットが開始できる。

## **6. 特徴・強み (Pros)**

* **完全なデータ所有権とプライバシー**: セルフホストにより機密ドキュメントや研究ノートが第三者の学習データやクラウドストレージに保存される心配がなく、ローカルLLMと組み合わせれば完全オフライン環境でも運用できる。
* **ベンダーロックインのないモデル選択**: 言語モデル・Embedding・音声認識・音声合成をそれぞれ別々のプロバイダーから組み合わせられ、コスト最適化や最新モデルへの即座の乗り換えが可能。
* **Gemini Notebookを超えるポッドキャスト＆変換の柔軟性**: 2話者固定のGemini Notebookに対し、1〜4人の話者・カスタムプロファイル・プロンプト変換を自由にカスタマイズでき、自動化用のフルREST APIも備える。
* **非常に活発なOSSコミュニティ**: 2026年12月時点でGitHubスター数42,700超を獲得しており、セキュリティ修正や新プロバイダー対応のリリースが高頻度で行われている。

## **7. 弱み・注意点 (Cons)**

* **非エンジニアには導入・運用の敷居が高い**: Docker Compose、環境変数（`.env`）、SurrealDBボリュームのバックアップ、リバースプロキシ設定などの知識が求められ、ブラウザを開くだけで使えるSaaS型に比べると初期セットアップの手間がかかる。
* **OCR・高度スクレイピングの有効化によるリソース消費**: 高精度なOCR（Docling）やJSレンダリング（Crawl4AI / Chromium同梱）を有効にするとコンテナの初回起動時間やメモリ消費が増大する。
* **日本語対応の状況**: Web UIおよびドキュメントの一部は日本語にローカライズされており、日本語資料の取り込み・チャットも利用可能（利用するLLMの日本語性能に依存）。ただし、公式ドキュメントの最新詳細やDiscordコミュニティでのサポートは英語が中心となる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSSセルフホスト版 (MITライセンス)** | 無料 | 全機能利用可能。自身のPC・サーバー上でDocker等により無制限に運用できる。 |
| **クラウドAI API利用時（従量課金）** | 各プロバイダー実費 | OpenAI・Anthropic・Google等のAPIトークン消費量に応じた従量課金が別途発生。 |
| **ローカルAI併用（Ollama等）** | 完全無料 | ローカルGPU/CPUで推論・Embeddingを実行する場合、ソフトウェア・API費用ともに0円。 |

* **課金体系**: オープンソースソフトウェアのためライセンス費用は無料。公式の有料クラウドプランは提供されていない（なお、サードパーティによる独立したホスティングサービスが有償で提供されている事例はあるが、公式プロジェクトとは別運営である）。
* **無料トライアル**: OSSとして制限なく即座に試用可能。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト上での特定企業の導入事例・ロゴ掲載は公開されていない。
* **導入事例**: GitHub上で42,700以上のスターを獲得しており、プライバシーを重視する個人研究者、ソフトウェアエンジニア、ローカルLLMコミュニティ（Ollama / LM Studioユーザー）、および社内ネットワーク内に閉じたナレッジ検索・音声ブリーフィング環境を構築したい開発チームでの活用が広く報告されている。
* **対象業界**: 研究開発（R&D）、ソフトウェア開発、教育・学術研究、コンサルティング、セキュリティ要件の厳しい企業内ナレッジ管理。

## **10. サポート体制**

* **ドキュメント**: 公式サイト（[https://www.open-notebook.ai/basics](https://www.open-notebook.ai/basics)）およびGitHubリポジトリ内の `docs/`（インストールガイド、プロバイダー設定、トラブルシューティング等）が体系的に整備されている。
* **コミュニティ**: 公式Discordサーバー（ユーザー同士のワークフロー共有・質問対応）およびGitHub Issues/Discussionsが活発に運営されている。
* **公式サポート**: OSSプロジェクトのため、電話やSLA付きの商用エンタープライズサポート窓口は提供されていない。不具合報告や要望はGitHub IssuesおよびDiscordを通じて受け付けている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: FastAPIベースの包括的なREST API（デフォルト Port 5055、`/docs` にてSwagger/OpenAPI仕様を提供）を公開しており、ノートブック作成、ソース登録、検索、チャット、ポッドキャスト生成をすべてプログラムから自動化できる。
* **外部サービス連携**:
  * **クラウドAIプロバイダー**: OpenAI、Anthropic、Google (GenAI / Vertex AI)、Azure OpenAI、Groq、Mistral、DeepSeek、xAI、OpenRouter、Cohere、ElevenLabs、Deepgram など
  * **ローカルLLM・推論基盤**: Ollama、LM Studio、vLLM、oMLX（Apple Silicon向け）、OpenAI互換サーバー全般
  * **コンテンツ抽出エンジン**: Docling（OCR・レイアウト解析）、Crawl4AI（Webクローリング）、YouTube文字起こし

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Docker / Docker Compose** | ◎ | 公式が標準デプロイ手段として提供しており、SurrealDBを含め数分で起動可能 | 本番公開時はポート制限や環境変数での認証設定が必須 |
| **Python (FastAPI / LangChain)** | ◎ | バックエンド自体がPython/FastAPI製であり、ソース改修やAPI連携が極めて容易 | ローカル開発にはPython 3.11.5〜3.12系が必要 |
| **Ollama / LM Studio** | ◎ | Esperanto経由でネイティブ対応しており、完全オフラインのRAG環境を構築可能 | 並列処理時にGPU負荷が高まるためワーカー同時実行数の調整が必要 |
| **Next.js / TypeScript** | ◯ | フロントエンドがNext.js製であり、REST API経由で他アプリへの組み込みもしやすい | 公式のJS/TS用専用クライアントSDKはなく、HTTP/OpenAPI経由で連携する |

## **12. セキュリティとコンプライアンス**

* **認証**: 環境変数 `OPEN_NOTEBOOK_PASSWORD` によるパスワード認証機能を搭載。v1.16.0以降では、パスワードおよび `CORS_ORIGINS` が未設定の場合にブラウザからのクロスオリジンアクセスを同一ホスト（localhost等）のみに制限する安全なデフォルト設計が採用されている。なお、エンタープライズ向けのSAML/OIDC SSO機能は標準搭載されていない。
* **データ管理**: すべてのノートブック・ソース・ベクトルデータはユーザー管理下のSurrealDB（RocksDB）および `./notebook_data` に保存される。登録した外部AIプロバイダーのAPIキーは `OPEN_NOTEBOOK_ENCRYPTION_KEY` を用いて暗号化保存される。また、v1.14.0〜v1.15.1にかけてプロバイダー接続時のDNSリバインディング対策やアップロードディレクトリのパス検証などセキュリティ強化が継続的に実施されている。
* **準拠規格**: OSSソフトウェアであるため、プロジェクト自体としてのSOC2やISO27001などの第三者認証は取得していない（コンプライアンス要件はデプロイ先のインフラおよび接続するAIプロバイダーの契約に依存する）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Next.jsとRadix UIをベースとしたモダンなWebインターフェースを採用しており、v1.15.0で「Quiet Green」と呼ばれる洗練されたデザインへ刷新された。ソース一覧・ノート・チャットを並べて操作でき、日本語UIにも対応しているため日常的な操作感は直感的である。
* **学習コスト**: ノートブックへの資料追加やチャット操作自体の学習コストは低い。一方で、初回導入時のDocker設定、モデル役割（Language / Embedding / TTS / STT）ごとの割り当て理解、およびプロンプト変換（Transformations）のカスタマイズには中程度の技術的理解を要する。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **用途別のモデル最適化**: 大規模な推論・チャットには高精度モデル（ClaudeやGPT等）、大量のEmbeddingや下処理には高速・低コストモデルやローカルのOllamaを組み合わせることで、品質とコストを最適化する。
  * **ローカルLLM運用時の並列数制御**: 単一GPU環境でOllama等を使用する場合は、環境変数 `OPEN_NOTEBOOK_WORKER_MAX_TASKS=1` を設定し、バックグラウンドジョブによるモデル過負荷・タイムアウトを防止する。
* **陥りやすい罠 (Antipatterns)**:
  * **暗号化キーのデフォルト値放置**: `.env` に `OPEN_NOTEBOOK_ENCRYPTION_KEY` を設定せず公開プレースホルダーのまま運用し、プロバイダーAPIキーを保存してしまうこと。
  * **無認証での外部ネットワーク公開**: `OPEN_NOTEBOOK_PASSWORD` 未設定かつポート `8502`/`5055` を `0.0.0.0` に開放した状態で共有サーバーやクラウドVM上に公開すること。
  * **非対応プロバイダー単体での構成**: Embeddingモデルを提供していないAnthropicやGroqのみを登録して検索・RAGが動作しなくなるミス（Embedding対応プロバイダーとの併用が必須）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/selfhosted`, `r/LocalLLaMA`）、Product Hunt、GitHubコミュニティの議論（なお、G2、Capterra、ITreviewには2026年12月時点で登録なし）。
* **総合評価**: 定量スコアの集計サイトへの登録はないものの、GitHubスター数42,700超およびセルフホスト系コミュニティで高い評価を獲得している。
* **ポジティブな評価**:
  * 「Googleのクラウドに機密資料を預けずに、Gemini Notebookと同等以上のリサーチ体験と音声生成をローカルで実現できる」（Reddit `r/selfhosted` より要約）
  * 「タスクごとに異なるLLMプロバイダーやローカルのOllamaを自由に切り替えられる点が非常に柔軟」（Product Hunt / コミュニティより要約）
  * 「1〜4人の話者を設定できるポッドキャスト機能やカスタム変換により、単なるRAGチャット以上の価値がある」（技術コミュニティレビューより要約）
* **ネガティブな評価 / 改善要望**:
  * 「Docker Compose前提の複数コンテナ構成は、非技術者やデスクトップアプリ感覚で使いたいユーザーには敷居が高い」（Redditより要約）
  * 「急速な開発に伴う初期バージョンのUI・アップロード周りの不具合に遭遇することがあったが、頻繁なアップデートで急速に安定してきた」（Redditより要約）
  * 「クラウド版のようにURLを開くだけで即開始できる手軽さはないため、ローカル環境構築の手順をさらに簡略化してほしい」（コミュニティフィードバックより要約）
* **特徴的なユースケース**:
  * 社外秘の会議録音や法務・医療系ドキュメントをローカルのOllama＋Whisper互換STTで処理し、外部通信ゼロの環境で音声サマリーと引用付きQ&Aを行う運用が報告されている。

## **16. 直近半年のアップデート情報**

* **2026-11-29**: **v1.16.0** をリリース。パスワード未設定インスタンスにおけるブラウザからのクロスオリジンアクセスを同一ホストのみに制限する安全なデフォルト設定を導入し、Docling経由のカスタムOpenAI互換Visionモデル連携および50件以上の不具合修正を実施。
* **2026-11-04**: **v1.15.1** をリリース。ソース処理におけるアップロードディレクトリのパス検証強化や `content-core 2.2.1` によるURL取得の堅牢化を含むセキュリティリリースを実施。
* **2026-10-04**: **v1.15.0** をリリース。新ビジュアルアイデンティティ「Quiet Green」の採用、SiliconFlow・Z.ai・MiniMax TTSプロバイダーの追加、および音声生成・ワーカー停滞に関する多数の修正を実施。
* **2026-07-21**: **v1.14.0** をリリース。6つの新規モデル接続方式を追加するとともに、すべての外部プロバイダー通信に対するDNSリバインディング対策を実施。
* **2026-07-14**: **v1.13.0** をリリース。抽出基盤を **Content Core 2.0** へ刷新し、オプトインのDocling（OCR・レイアウト解析）およびCrawl4AI（JSレンダリング）エンジン、EPUB/Reddit対応、MITライセンスの `pdfplumber` への移行を実現。
* **2026-06-18**: **v1.10.0** をリリース（直前の **v1.9.0** では `esperanto 2.22` 統合および新規オーディオプロバイダー対応を実施）。

(出典: [GitHub Releases - lfnovo/open-notebook](https://github.com/lfnovo/open-notebook/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Open Notebook | Gemini Notebook | Obsidian | AFFiNE |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 資料に基づくRAGチャット | ◎<br><small>20+プロバイダー対応</small> | ◎<br><small>高精度グラウンディング</small> | △<br><small>プラグイン導入で対応</small> | ◯<br><small>AI BYOK対応</small> |
| **基本機能** | ポッドキャスト・音声生成 | ◎<br><small>1〜4話者・MP3保存可</small> | ◎<br><small>高品質な音声概説</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **基盤・制御** | セルフホスト・データ主権 | ◎<br><small>MIT・Docker完全制御</small> | ×<br><small>Googleクラウド専用</small> | ◎<br><small>ローカルMarkdown保存</small> | ◎<br><small>OSS・セルフホスト対応</small> |
| **基盤・制御** | AIモデルの自由選択 | ◎<br><small>クラウド・Ollama両対応</small> | ×<br><small>Gemini固定</small> | ◯<br><small>プラグイン経由で対応</small> | ◯<br><small>BYOKで主要LLM対応</small> |
| **拡張・連携** | REST API・自動化 | ◎<br><small>全機能網羅のAPI搭載</small> | △<br><small>限定的な外部連携のみ</small> | △<br><small>CLI・コミュニティAPI</small> | △<br><small>限定的な連携</small> |
| **文書・作図** | ノート編集・ホワイトボード | ◯<br><small>AIノート・変換機能</small> | △<br><small>メモ保存中心</small> | ◎<br><small>Markdown・Canvas</small> | ◎<br><small>ドキュメント＋Miro風ボード</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>UI多言語対応・公式doc英語</small> | ◎<br><small>UI・音声・処理とも対応</small> | ◎<br><small>UI・コミュニティ充実</small> | ◯<br><small>UI対応・一部英語</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Open Notebook** | セルフホスト型AIリサーチ＆ポッドキャスト基盤 | データ主権、20+AI対応、1〜4話者ポッドキャスト、REST API | Docker等の導入手間、公式クラウド版なし | - |
| **Gemini Notebook** | Google製AIリサーチアシスタント（旧NotebookLM） | 登録即利用の手軽さ、高精度なグラウンディング、日本語音声概説 | Googleクラウド依存、API非公開、モデル選択不可 | サーバー管理なしで手軽に高精度な資料分析・音声解説を使いたい場合 |
| **Obsidian** | ローカルMarkdown中心のナレッジベース | 高速動作、膨大なプラグイン群、グラフビュー・Bases機能 | AI機能や音声生成は標準搭載ではなく外部プラグイン依存 | テキスト執筆や長期的・構造的な個人PKM（知識管理）を重視する場合 |
| **AFFiNE** | ドキュメントとホワイトボード統合型OSS | ローカルファースト設計、作図・カンバン・AI BYOKを一体化 | 資料横断のRAG検索やポッドキャスト生成機能は弱い | チームでの視覚的ブレストやNotion/Miro代替を求める場合 |

## **18. 総評**

* **総合的な評価**:
  * Open Notebookは、Gemini Notebook（旧NotebookLM）が切り開いた「ソース根拠に基づくAIリサーチと音声ブリーフィング」という体験を、完全なデータ主権とマルチモデル対応のもとで再構築した極めて完成度の高いOSSプロジェクトである。Next.js + FastAPI + SurrealDBというモダンな技術基盤と、`esperanto` / `content-core` による高い拡張性により、個人利用からAPI連携を組み込んだ業務自動化まで幅広く対応できる。
* **推奨されるチームやプロジェクト**:
  * 社外秘資料や未公開研究データを外部クラウドへ送信できないR&Dチーム、学術研究者、法務・コンサルティング担当者、およびOllama等のローカルLLMや最新APIモデルを自在に組み合わせてリサーチワークフローを自動化したい開発者に強く推奨できる。
* **選択時のポイント**:
  * 手軽さと導入ゼロを最優先する場合は **Gemini Notebook**、Markdownベースの長期的知識蓄積には **Obsidian**、作図を含むチームコラボレーションには **AFFiNE** が適している。一方、「機密性を守りながら多様なAIモデルとAPIでリサーチ・音声生成を自由自在に制御したい」という要件においては、Open Notebookが第一の選択肢となる。
