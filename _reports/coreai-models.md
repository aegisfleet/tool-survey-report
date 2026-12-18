---
title: Core AI Models 調査レポート
tool_name: Core AI Models
tool_reading: コア エーアイ モデルズ
category: 機械学習フレームワーク
developer: Apple
official_site: https://github.com/apple/coreai-models
date: '2026-06-14'
last_updated: '2026-12-19'
tags:
  - AI
  - オープンソース
  - 大規模言語モデル
  - 開発者ツール
  - Python
description: Core AIを用いたオンデバイスAI構築のためのモデルエクスポートレシピ、Pythonプリミティブ、およびSwiftランタイムユーティリティ
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - iOS/macOSエンジニア
    - AIエンジニア
  latest_highlight: 2026年10月にv1.0.0安定版をリリース。12月にかけてQwen4-35B-A3BやGLiNER2.5-Decide対応、llm-serverの構造化出力・並列ツール呼び出し強化を実施
  update_frequency: 高
evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 8
      reason: Apple公式ライブラリとしてiOS/macOS/Apple Silicon (CPU/GPU/Neural Engine) のオンデバイスAIに最適化されている
    - point: 5
      reason: BSD 3-Clauseのオープンソースで、v1.0.0安定版リリース後も日次レベルで活発に開発・モデル拡充が行われている
    - point: 4
      reason: PyTorchからのエクスポートレシピ・圧縮プリセット(INT4/4-bitパレット化)とSwiftランタイム・CLI群が統合されている
  minus_points:
    - point: -4
      reason: macOS/iOS 27.0+およびXcode 27.0+という最新環境に限定され、他OS（Android/Windows等）には非対応
  summary: Appleエコシステムで最新のLLM・VLM・生成AIモデルをオンデバイス実行するための公式ツールキット。対応環境は最新OSに限定されるが、変換から推論まで一貫した強力な基盤を提供する。
links:
  github: https://github.com/apple/coreai-models
  deepwiki: https://deepwiki.com/apple/coreai-models
  documentation: https://developer.apple.com/documentation/coreai
relationships:
  related_tools:
    - PyTorch
    - TensorFlow
    - LiteRT.js
---

# **Core AI Models 調査レポート**

## **1. 基本情報**

* **ツール名**: Core AI Models
* **ツールの読み方**: コア エーアイ モデルズ
* **開発元**: Apple
* **公式サイト**: [https://github.com/apple/coreai-models](https://github.com/apple/coreai-models)
* **関連リンク**:
  * GitHub: [https://github.com/apple/coreai-models](https://github.com/apple/coreai-models)
  * DeepWiki: [https://deepwiki.com/apple/coreai-models](https://deepwiki.com/apple/coreai-models)
  * ドキュメント: [https://developer.apple.com/documentation/coreai](https://developer.apple.com/documentation/coreai)
* **カテゴリ**: 機械学習フレームワーク
* **概要**: AppleのオンデバイスAIフレームワーク「Core AI」を用いて、オープンソースのAIモデルをAppleデバイス上で効率的に実行するための公式リポジトリです。Hugging Face等のモデルを `.aimodel` 形式へ変換するエクスポートレシピ、PyTorch向けの再利用可能なPythonプリミティブ、アプリ統合用のSwiftランタイムパッケージおよびCLIツール群を提供します。

## **2. 目的と主な利用シーン**

* **解決する課題**: オープンソースの大規模言語モデル（LLM）、ビジョン・言語モデル（VLM）、画像・動画生成モデル、音声認識モデルなどを、Apple Silicon（CPU / GPU / Neural Engine）向けに最適化・量子化し、iOS/macOSアプリへシームレスに組み込む際の変換コストと実装の複雑さを解消します。
* **想定利用者**: iOS/macOSアプリ開発者、AIエンジニア、機械学習エンジニア
* **利用シーン**:
  * Hugging Face等で公開されている最新のオープンウェイトモデル（Qwen4、Gemma 4、Mistral、Whisper等）を `.aimodel` 形式へエクスポート・量子化する
  * `coreai-torch` とPythonプリミティブを用いて、独自のカスタムPyTorchモデルをCore AI互換としてオーサリングする
  * Swiftパッケージ（`CoreAILanguageModels` や `CoreAIDiffusionPipeline` 等）やローカルAPIサーバー（`llm-server`）を利用し、クラウドコストゼロ・完全オンデバイスでAI推論を実行する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者"]
    A["対象モデル・レシピを選択"]
    E["アプリ組込み・推論結果を確認"]
  end
  subgraph PythonEnv["Python環境 (coreai-torch / opt)"]
    B["PyTorchモデルを構築・変換"]
    C["量子化・パレット化で.aimodel生成"]
  end
  subgraph SwiftRuntime["Swiftランタイム (coreai-models)"]
    D["モデルロード・KVキャッシュ管理"]
  end
  subgraph AppleSilicon["Apple Silicon (CPU / GPU / ANE)"]
    F["オンデバイス推論を実行"]
  end
  A --> B
  B --> C
  C --> D
  D --> F
  F --> E
```

* **代表的な流れ**: 開発者が `models/` カタログからレシピを選び、Python環境（`uv` / `coreai-torch` / `coreai-opt`）でモデルのエクスポートと圧縮（`.aimodel` 生成）を行います。生成されたアセットをSwiftランタイム（`coreai-models` パッケージ）が読み込み、Apple Silicon上の最適なプロセッサ（CPU・GPU・Neural Engine）へディスパッチしてオンデバイス推論を実行します。

## **3. 主要機能**

* **モデルエクスポートレシピ (`models/`)**: Qwen2.5/3/3.5/4、Gemma 3/3n/4、Mistral/Mixtral、GPT-OSS、Qwen3-VL、FLUX.2、Wan、SAM 3、Whisper、GLiNER2.5-Decideなど、40種類以上のモデルファミリーに対応した変換レシピと設定を提供しています。
* **プラットフォーム別圧縮プリセット (`coreai-opt`)**: macOS向けのINT4ウェイト量子化（デフォルト）およびINT4＋INT8 KVキャッシュ、iOS向けの4-bitパレット化（グループサイズ32または8）といった最適化プリセットを備え、独自のYAML設定によるカスタム圧縮にも対応します。
* **再利用可能なPythonプリミティブ (`python/`)**: Attention、RoPE埋め込み、RMSNorm、KVキャッシュ更新など、Apple Siliconでのオンデバイス実行に最適化されたPyTorchビルディングブロックを提供し、カスタムモデルのオーサリングを支援します。
* **ドメイン別Swiftランタイム (`swift/`)**: `CoreAILanguageModels`、`CoreAIEmbeddings`、`CoreAIDiffusionPipeline`、`CoreAIVideoDiffusionPipeline`、`CoreAIImageSegmenter`、`CoreAIVideoSegmenter`、`CoreAIObjectDetector`、`CoreAISpeech` など、用途別のSwiftライブラリを提供し、XGrammarによる制約付き生成やマルチターンKVキャッシュ再利用、暗黙的プレフィックスキャッシュをサポートします。
* **CLIランナーとOpenAI互換サーバー (`Tools/`)**: Mac上で直接モデルを検証・実行できる `llm-runner`、`llm-server`、`benchmark`、`diffusion-runner`、`videodiffusion-runner`、`image-segmenter`、`speech-recognizer` 等のCLIツールを同梱しています。`llm-server` はツール呼び出し、`tool_choice`、`parallel_tool_calls`、推論モデルの思考タグ解析にも対応します。
* **コーディングエージェント向けSkills (`skills/`)**: `working-with-coreai`、`model-authoring`、`model-compression-exploration`、`auditing-helper-reuse` の4つのスキルをプラグインとして提供し、Claude Code、Codex CLI、Gemini CLI、OpenCodeからCore AIの変換・最適化ワークフローを支援します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Pythonによる**オフラインのモデル変換・圧縮パイプライン**と、Swiftによる**完全オンデバイスのローカルファースト推論ランタイム**の2層構成を採用しています。推論時に外部サーバーへデータを送信せず、端末内のハードウェア資源のみで完結します。
* **主要コンポーネントとデータフロー**:
  1. **変換フェーズ (Python)**: Hugging Face等から取得したPyTorchモデルの重みを、`python/` 配下のCore AI互換プリミティブへマッピングし、`torch.export` と `coreai-torch` を通じて中間表現からスタンドアロンの `.aimodel` ファイル（およびトークナイザー等のリソースフォルダ）へエクスポートします。
  2. **最適化フェーズ (`coreai-opt`)**: ターゲットOS（macOS / iOS）のメモリ・演算制約に合わせて、INT4量子化や4-bitパレット化を適用します。
  3. **実行フェーズ (Swift / Core AI)**: XcodeプロジェクトまたはCLIツールからSwiftパッケージが `.aimodel` をロードし、AOT（Ahead-of-Time）コンパイル済みのグラフをCPU、GPU（MPSGraph）、Apple Neural Engine（ANE）に自動割り当てして推論を実行します。
* **特筆すべき要素技術**:
  * **KVキャッシュ管理とプレフィックス再利用**: マルチターン会話におけるKVキャッシュの永続化、共通プレフィックスの再利用、途中分岐時のキャッシュ巻き戻し、さらにメモリ圧迫時にプリフィル専用グラフをスキップする `--prefill-graph` 制御を実装しています。
  * **サンプリングと構造化出力**: 全エンジンでTopP / MinPサンプリングに対応し、XGrammarのSwiftパッケージ統合によってJSONスキーマ等に沿った制約付き生成を実現します。

```mermaid
flowchart TD
  subgraph Authoring["モデル変換・最適化層 (Python)"]
    HF["Hugging Face / PyTorchモデル"]
    Prim["Pythonプリミティブ (RoPE / KV Cache / Attention)"]
    Opt["coreai-torch / coreai-opt (INT4量子化・4-bitパレット化)"]
  end
  subgraph Asset["出力アセット"]
    AIModel[".aimodel ファイル ＋ トークナイザー等"]
  end
  subgraph Runtime["推論ランタイム層 (Swift / Core AI)"]
    SwiftPkg["Swiftパッケージ (CoreAILanguageModels / Diffusion等)"]
    Cache["KVキャッシュ再利用・XGrammar制約付き生成"]
    CLI["CLIツール (llm-runner / llm-server / benchmark)"]
  end
  subgraph Hardware["Apple Silicon 実行基盤"]
    CPU["CPU (CompositeSampler等)"]
    GPU["GPU (MPSGraph)"]
    ANE["Neural Engine (ANE)"]
  end
  HF --> Prim
  Prim --> Opt
  Opt --> AIModel
  AIModel --> SwiftPkg
  SwiftPkg --> Cache
  SwiftPkg --> CLI
  Cache --> CPU
  Cache --> GPU
  Cache --> ANE
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * macOSおよびiOS 27.0+
  * Xcode 27.0+
  * Python環境管理ツール `uv`（Python 3.11+）
  * アカウント登録・クレジットカード登録は不要（一部Hugging Face上のゲート付きモデル取得時のみHugging Faceトークンが必要）
* **インストール/導入**:

  ```bash
  # uvのインストール
  brew install uv
  # もしくは公式インストーラ
  curl -LsSf https://astral.sh/uv/install.sh | sh

  # リポジトリのクローン
  git clone https://github.com/apple/coreai-models.git && cd coreai-models
  ```

* **初期設定**:
  * モデル変換を行う場合は `models/<モデル名>/README.md` の手順に従い、必要な依存関係を `uv` 経由で同期します。
  * Swiftアプリへ組み込む場合は、`Package.swift` に `https://github.com/apple/coreai-models` を依存パッケージとして追加し、`CoreAILanguageModels` などのターゲットをリンクします。
* **クイックスタート**:

  ```bash
  # サポートされているモデルの一覧を確認
  uv run coreai.model.registry --list-models

  # モデル変換後、Mac上のCLIランナーで推論テストを実行（例: LLM）
  swift run llm-runner --help
  ```

## **6. 特徴・強み (Pros)**

* **Apple Siliconへの徹底した最適化**: Apple自身が開発・保守しているため、CPU・GPU・Neural Engineの協調動作やAOTコンパイル、メモリ制約の厳しいiOS向け4-bitパレット化など、ハードウェア特性を引き出す最適化が充実しています。
* **変換から推論までの一貫したワークフロー**: PyTorchモデルのエクスポートレシピ（`models/`）、圧縮ツール連携（`coreai-opt`）、Swift製ランタイム・CLI（`swift/`）が一つのリポジトリに統合されており、検証からアプリ組み込みまでシームレスに移行できます。
* **最新モデルへの極めて迅速な追随**: Gemma 4、Qwen4、Qwen3.5、FLUX.2、Wan、GLiNER2.5-Decideなど、最新のオープンウェイトモデルがリリース直後からレシピに追加される高い開発速度を持っています。
* **コーディングエージェント対応**: Claude Code、Codex CLI、Gemini CLI、OpenCode向けのSkillsが公式同梱されており、モデル変換や圧縮探索をAIエージェントに委譲しやすい設計です。

## **7. 弱み・注意点 (Cons)**

* **動作環境の厳格な制約**: macOS 27.0+、iOS 27.0+、Xcode 27.0+が必須となっており、旧世代のOSバージョンをターゲットとするアプリでは利用できません。
* **Appleプラットフォーム専有**: Core AIフレームワークに強く依存しているため、Android、Windows、Linuxサーバー向けのクロスプラットフォーム推論基盤としては利用できません。
* **ハードウェア特性に起因する設定の注意点**: 例として、Neural Engine上でのper-block int量子化が安全に動作しないケースがあるなど、ターゲットデバイス（macOS vs iOS / ANE）ごとに適切な量子化・圧縮プリセットを見極める知識が求められます。
* **日本語ドキュメント**: 英語のREADMEおよびソースコード内コメントのみが提供されており、日本語の公式ドキュメントや日本語サポート窓口はありません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **無料プラン (OSS)** | 無料 | BSD 3-Clause Licenseの下でオープンソースとして商用・非商用問わず利用可能 |

* **課金体系**: 完全無料（オープンソースソフトウェア。オンデバイス実行のためAPIトークン課金等も発生しません）
* **無料トライアル**: なし（常に無料）

## **9. 導入実績・事例**

* **導入企業**: Apple（公式オープンソースプロジェクトとして開発・公開）
* **導入事例**: 個別の外部企業における公開導入事例は確認されていません。ただし、Appleプラットフォーム（iPhone、iPad、Mac）向けのアプリ開発において、クラウドAPIに依存しないオフラインAI機能やプライバシー重視のローカルLLM・画像処理機能の統合基盤として広く利用が想定されています。
* **対象業界**: ソフトウェア開発、モバイルアプリ開発、エンタープライズ向けiOS/macOSアプリケーション開発

## **10. サポート体制**

* **ドキュメント**: GitHub上のルート `README.md`、各モデルディレクトリ（`models/<モデル>/README.md`）、およびApple Developer Documentationの [Core AIドキュメント](https://developer.apple.com/documentation/coreai) が提供されています。
* **コミュニティ**: 現在は定義されたスコープ内でのバグ修正・新規モデル追加・ドキュメント・テスト改善のプルリクエストを `CONTRIBUTING.md` に沿って受け付けており、活発なコミュニティ開発が行われています。
* **公式サポート**: GitHub Issuesを通じたバグ報告および機能リクエストの受付が行われています（SLA付きの個別有償サポートはありません）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Swiftパッケージ（`CoreAILanguageModels`, `CoreAIEmbeddings`, `CoreAIDiffusionPipeline`, `CoreAISpeech` 等）およびPythonモジュール（`coreai.model.registry` 等）として提供されます。また、`llm-server` を通じてOpenAI互換のローカルHTTP APIエンドポイントを利用できます。
* **外部サービス連携**:
  * **Hugging Face**: オープンウェイトモデルのチェックポイントおよびトークナイザー取得元として連携
  * **PyTorch / coreai-torch / coreai-opt**: PyPIパッケージ群と連携してモデルのエクスポートと圧縮を実行
  * **XGrammar**: Swiftパッケージ経由で構造化出力（制約付き生成）を実現
  * **コーディングエージェント**: Claude Code、Codex CLI、Gemini CLI、OpenCode向けのSkillsプラグインを提供

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Swift (iOS/macOS)** | ◎ | 公式Swiftパッケージがドメイン別に整備されており、アプリへのシームレスな統合が可能 | macOS/iOS 27.0+およびXcode 27.0+が必須 |
| **Python (PyTorch)** | ◎ | モデルオーサリング用プリミティブとエクスポートレシピが充実 | 推論の最終実行はAppleのCore AIランタイムに依存 |
| **Hugging Face Transformers** | ◯ | 主要なオープンモデル向けの変換レシピが多数用意されている | レシピ未対応の独自アーキテクチャは自前でプリミティブ実装が必要 |
| **Android / Windows / Linux** | × | 非対応 | Core AIはApple専用フレームワークのため他OSでは動作しない |

## **12. セキュリティとコンプライアンス**

* **認証**: ライブラリおよびCLIとしての提供であるため、ツール自体の認証機構はありません（ローカルAPIサーバー利用時のアクセス制御は利用側の設計に依存します）。
* **データ管理**: すべての推論処理がユーザーのAppleデバイス上で完結（オンデバイス実行）するため、入力プロンプトや画像・音声データが外部サーバーへ送信されず、高いプライバシー保護を実現します。
* **準拠規格**: 公式サイト（GitHubリポジトリ）ではISO27001やSOC2等の認証取得状況は公開されていない。AppleのOS標準のセキュリティ境界（App Sandbox等）およびBSD 3-Clause Licenseの下で運用されます。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: CLIツール、Pythonスクリプト、およびSwiftライブラリとして提供されており、独立したGUIアプリケーションは持ちません。Xcode上のCore AIデバッグゲージやInstrumentsと連携してプロファイリングを行う設計です。
* **学習コスト**: PyTorchでのモデル構造理解、量子化・パレット化（INT4/INT8等）の知識、およびSwiftの非同期プログラミング（`async`/`await`）の理解が必要であり、導入には一定の学習コストが伴います。ただし、同梱のAgent Skillsを活用することで学習負荷を軽減できます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * `InferenceEngine` プロトコルの `cancel()` および `isBusy` を活用し、UI操作に応じた推論の中断・状態管理を安全に実装する。
  * メモリ制約の厳しい環境では `--prefill-graph` オプションを用いてプリフィル専用グラフをスキップし、メモリ負荷を抑える。
  * 同梱のAgent Skills（`working-with-coreai`、`model-authoring`、`model-compression-exploration`、`auditing-helper-reuse`）を導入し、量子化設定の探索や既存ヘルパーの再利用を効率化する。
* **陥りやすい罠 (Antipatterns)**:
  * Neural EngineをターゲットとするiOS向けモデルに対して、非推奨となっているper-block int量子化をそのまま適用してしまうこと（macOS向けとiOS向けで推奨プリセットが異なる点に注意）。
  * macOS/iOS 27.0+およびXcode 27.0+の動作要件を満たさない環境でビルドや実機テストを試みること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreviewを調査しましたが、開発者向けオープンソースライブラリであるため、これら商用レビューサイトへの登録・掲載はありません。
* **総合評価**: 公式サイトや主要レビューサイトでの評価スコアは公開されていない。
* **ポジティブな評価**:
  * （主要レビューサイトでの評価コメントは見つからず。GitHub上ではv1.0.0安定版のリリースや最新モデルへの迅速な対応が継続している）
* **ネガティブな評価 / 改善要望**:
  * （主要レビューサイトでの評価コメントは見つからず。技術要件として最新OS・Xcodeが必須である点が導入時の制約として挙げられる）
* **特徴的なユースケース**:
  * （レビューサイトでの評価は見つからず。オフライン環境でのローカルLLMチャット、Xcodeと連携したオンデバイスVLM/音声認識アプリ開発などでの活用が想定される）

## **16. 直近半年のアップデート情報**

* **2026-12-17**: `CoreAILanguageModel` における構造化トランスクリプトセグメントのJSONレンダリング対応、および `llm-server` での `tool_choice` と `parallel_tool_calls` サポートを追加
* **2026-12-14**: macOS向け `Qwen4-35B-A3B`（Dense Attention構成）のサポートを追加、および推論モデルが `</think>` を閉じる前に出力するツール呼び出しのパースに対応
* **2026-12-10〜15**: ゼロショット判定モデル `GLiNER2.5-Decide` をmacOSおよびiOS（Neural Engine）向けに追加、さらにメモリ圧迫時にプリフィル関数をスキップする `--prefill-graph` オプションを実装
* **2026-10-12**: 初の安定版 **v1.0.0** をリリース（`.aimodel` 出力のモデルエクスポートレシピ、macOS/iOS向け圧縮プリセット、各種ドメイン向けSwiftパッケージおよびCLIランナー群を正式化）
* **2026-07-08**: **v0.2.0** をリリース（PyPIの最新 `coreai-core` / `coreai-torch` / `coreai-opt` 採用、Whisper Swiftランナー、Qwen3-VL対応、XGrammarによる制約付き生成、マルチターンKVキャッシュ再利用、暗黙的プレフィックスキャッシュを追加）
* **2026-06-17**: すべてのエンジンにTopPおよびMinPサンプリング機能を追加
* **2026-06-15**: `InferenceEngine` プロトコルに `cancel()` と `isBusy` を追加
* **2026-06-14**: Gemmaのストップトークン修正（トークナイザー設定から追加EOSを読み込むよう改善）
* **2026-06-13**: Whisperエクスポートの動的シェイプトレース対応、およびエクスポートバックエンド名をMLIRからCoreAIへ変更

(出典: [GitHub Releases](https://github.com/apple/coreai-models/releases) / [GitHub Commits](https://github.com/apple/coreai-models/commits/main/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | PyTorch | TensorFlow | LiteRT.js |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | オンデバイス・エッジ推論 | ◎<br><small>Apple Siliconに特化</small> | ◯<br><small>MPS/ExecuTorch等で対応</small> | ◎<br><small>LiteRT(旧TFLite)対応</small> | ◎<br><small>Webブラウザ内推論に特化</small> |
| **基本機能** | モデル学習・動的グラフ | △<br><small>エクスポート・推論中心</small> | ◎<br><small>Define-by-Runで柔軟に学習</small> | ◎<br><small>Keras/Eager Execution</small> | ×<br><small>推論専用ランタイム</small> |
| **カテゴリ特定** | Appleプラットフォーム統合 | ◎<br><small>公式Swiftパッケージ・Xcode連携</small> | ◯<br><small>MPSバックエンド対応</small> | △<br><small>Core ML変換等の手間あり</small> | △<br><small>Safari/WebGPU経由</small> |
| **非機能要件** | クロスプラットフォーム性 | ×<br><small>macOS/iOS 27.0+限定</small> | ◎<br><small>Linux/Win/macOS/各種GPU</small> | ◎<br><small>サーバーからエッジまで対応</small> | ◎<br><small>主要ブラウザで動作</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール** | Appleデバイス向けのオンデバイスAI変換・実行基盤 | Apple Silicon (CPU/GPU/ANE) への深い最適化とSwift統合 | macOS/iOS 27.0+専用で他OS非対応 | 最新のiOS/macOSアプリにLLM・VLM・生成AIをネイティブ組み込みする場合 |
| **PyTorch** | Define-by-Runを採用した業界標準のMLライブラリ | 研究開発の柔軟性、MPS対応を含む広範なハードウェアとエコシステム | モバイル・エッジ単体展開には変換やランタイム選定が必要 | モデルの学習やカスタマイズから汎用的なGPUサーバー推論まで行う場合 |
| **TensorFlow** | 学習から本番デプロイまで網羅するエンドツーエンド基盤 | TFXやServingによる大規模本番運用とクロスプラットフォーム展開力 | APIが複雑で学習コストがやや高い | エンタープライズ規模のMLOpsパイプラインやマルチ環境デプロイを行う場合 |
| **LiteRT.js** | ブラウザ上で動作するJS/Wasm製AI推論ランタイム | WebGPU/WebNN/XNNPACKを活用しサーバーレスで高速推論が可能 | ネイティブアプリ向けではなく一部APIが実験的 | Webアプリ内で完結するプライバシー重視のクライアントサイドAIを実装する場合 |

## **18. 総評**

* **総合的な評価**:
  * Core AI Modelsは、Apple製デバイス上で最先端のオープンウェイトモデル（LLM、VLM、画像・動画生成、音声認識）を高速かつプライバシーを保ったままオンデバイス実行するための公式エコシステムです。v1.0.0のリリースを経て、PyTorchからの変換・量子化レシピとSwiftランタイム・CLIツール群が強固に統合されており、AppleプラットフォームにおけるAIアプリ開発の標準的な基盤となっています。
* **推奨されるチームやプロジェクト**:
  * 最新のiOS/macOS（27.0+）をターゲットとし、クラウドAPIコストや通信遅延を抑えつつ高度なオンデバイスAI機能（ローカルLLM、構造化出力、ツール呼び出し、マルチモーダル推論）を実装したいモバイル・デスクトップアプリ開発チーム。
* **選択時のポイント**:
  * ターゲット環境がAppleデバイス（最新OS）に限定される場合は、ハードウェア最適化とSwift統合の観点から最有力候補となります。一方、モデルの学習そのものを行う場合や、Android・Windows・Webブラウザを含むクロスプラットフォーム展開が必須の場合は、PyTorch、TensorFlow、LiteRT.js等の併用または選択が適切です。
