---
title: Magnitude 調査レポート
tool_name: Magnitude
tool_reading: マグニチュード
category: ローカルAI実行環境
developer: Magnitude (YC S25)
official_site: https://magnitude.dev/
date: '2026-12-11'
last_updated: '2026-12-11'
tags:
  - AI
  - オープンソース
  - ローカルAI
  - 大規模言語モデル
  - 開発者ツール
  - エージェント
description: GPU・RAM・NVMe SSDの3階層にモデルを分散し、実機ハードウェア向けにカーネルを自動最適化するエージェント向けローカルLLM推論エンジン
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AI開発者
    - ソフトウェアエンジニア
    - ローカルLLM利用者
  latest_highlight: 2026年12月にv0.3.25をリリースし、Seismic推論エンジンのカーネルチューニング・ストリーミング安定性を強化
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: GPU・RAM・SSDの3階層メモリ分散と先読みプリフェッチにより、VRAM容量を超える大規模MoEモデルを日常的なPCで実行可能
    - point: 5
      reason: 独自のSeismicコンパイラが実機ハードウェア上でカーネルを自動最適化し、Apple SiliconやNVIDIA GPUで高い推論速度を発揮
    - point: 4
      reason: Apache 2.0のオープンソースかつ完全無料で、データはローカル完結のためプライバシー・コスト面で優秀
    - point: 4
      reason: Claude Code・Cline・OpenCode・Codex等の主要コーディングエージェントとワンクリック連携可能
  minus_points:
    - point: -3
      reason: UIおよび公式ドキュメントは英語のみで日本語対応がない
    - point: -2
      reason: 2026年公開の新しいOSSプロジェクトであり、仕様変更やバージョン間の不具合修正が頻繁に発生している
    - point: -2
      reason: SSDからのストリーミング時はNVMe性能に依存し、マルチGPU構成での単一モデル分散には非対応
  summary: VRAM容量の壁を越えて大規模MoEモデルをローカルで高速実行でき、コーディングエージェントとの連携にも優れた次世代ローカル推論エンジン。
links:
  github: https://github.com/magnitudedev/magnitude
  documentation: https://docs.magnitude.dev/
relationships:
  related_tools:
    - Ollama
    - LM Studio
    - Foundry Local
    - Thunderbolt
    - Claude Code
    - Cline
    - OpenCode
---

# **Magnitude 調査レポート**

## **1. 基本情報**

* **ツール名**: Magnitude
* **ツールの読み方**: マグニチュード
* **開発元**: Magnitude (Y Combinator Summer 2025 / Tom Greenwald, Anders Lie)
* **公式サイト**: [https://magnitude.dev/](https://magnitude.dev/)
* **関連リンク**:
  * GitHub: [https://github.com/magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
  * ドキュメント: [https://docs.magnitude.dev/](https://docs.magnitude.dev/)
* **カテゴリ**: ローカルAI実行環境
* **概要**: Magnitudeは、GPU（VRAM）・システムRAM・NVMe SSDの3階層にモデルを分散配置し、日常的なMacやPC上で大規模なオープンウェイトモデルを実行できるオープンソース（Apache 2.0）のローカル推論エンジンである。独自のコンパイラ基盤「Seismic」により実機ハードウェア向けにカーネルを自動最適化し、Claude CodeやClineなどのAIコーディングエージェントとワンクリックで連携して動作する。

## **2. 目的と主な利用シーン**

* **解決する課題**: クラウド型LLM APIの高額なトークン課金やデータ外部送信によるプライバシーリスクを解消しつつ、従来のローカル推論エンジンではVRAM容量不足で動作しなかった大規模なMoE（Mixture-of-Experts）モデルを、一般のコンシューマー向けPCで高速に実行できるようにする。
* **想定利用者**: ソフトウェアエンジニア、AIエージェント開発者、機密コードベースを扱う開発チーム、ローカルLLMを実用速度で動かしたい個人開発者。
* **利用シーン**:
  * Claude Code、Cline、OpenCode、Codexなどの自律型コーディングエージェントを、トークン課金なしの完全ローカル環境で長時間稼働させる
  * 複数のエージェントセッションを並行実行し、共有プレフィックスキャッシュと動的KVメモリ管理により省メモリで推論する
  * 機密性の高いソースコードや社内ドキュメントを外部サーバーへ送信せずにコード生成・リファクタリングを行う

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["ハードウェア診断とモデル選択"]
    F["コード変更や回答を確認"]
  end
  subgraph Agent["AIエージェント (Claude Code等)"]
    B["推論リクエスト送信 (HTTP/SSE)"]
    E["ツール実行・結果生成"]
  end
  subgraph Engine["Magnitude (Seismic推論エンジン)"]
    C["実機最適化カーネルで推論・先読み"]
  end
  subgraph Storage["メモリ・ストレージ階層"]
    D["VRAM / RAM / SSDからエキスパート供給"]
  end
  A --> B
  B --> C
  C -->|"エキスパート要求"| D
  D -->|"非同期プリフェッチ"| C
  C -->|"トークン応答"| E
  E --> F
```

* **代表的な流れ**: ユーザーがMagnitudeのハードウェア診断に基づきモデルをダウンロードすると、対応するAIエージェントがローカルポート `10100` のOpenAI/Anthropic互換API経由でMagnitudeへ推論を要求する。MagnitudeはVRAM・RAM・NVMe SSDから必要なMoEエキスパートを先読み供給しながら実機最適化済みカーネルで推論を実行し、結果をエージェントへ返す。

## **3. 主要機能**

* **3階層メモリ分散（Tier-Spanning Inference）**: GPUのVRAMに共有レイヤーと頻出エキスパートを配置し、システムRAMに次点のエキスパート、NVMe SSDに残りのエキスパートを配置することで、VRAM容量を超える大規模なスパースMoEモデルを実行する。
* **予測プリフェッチと読み取り専用SSDストリーミング**: トークン生成ごとに次に必要となるMoEエキスパートを予測し、SSD→RAM→VRAMへと非同期で先読み転送する。OSのスワップを使わずダイレクト・アンキャッシュの読み取り専用I/Oを用いるため、SSDのフラッシュ摩耗を発生させない。
* **Seismicによる実機カーネル自動最適化**: Rust製の推論エンジンと独自の数値コンパイル基盤「Seismic」を搭載し、モデルダウンロード時または初回ロード時にユーザーのチップ（Apple Silicon / NVIDIA / AMD / Intel / CPU）に合わせてカーネルを自動コンパイル・チューニングする。
* **投機的デコーディング（Speculative Decoding）**: 推奨モデルに対して最適なドラフターモデル（Drafter）を自動的に組み合わせ、メインモデルでの検証と並行して高速なトークン生成を行う。
* **エージェント向けの動的KVメモリと共有プレフィックスキャッシュ**: 複数のコーディングエージェントによる並行リクエストを想定し、ハイブリッドPaged Attentionによるプレフィックスキャッシュ共有と、アイドル時の動的KVメモリ縮小機能を備える。
* **主要エージェントとのワンクリック接続**: `magnitude connections` コマンドまたはデスクトップUIの「Connections」から、Pi、OpenCode、Hermes、OpenClaw、Codex、Claude Code、Oh My Pi、Clineの設定を自動構成できる。
* **既存ローカルGGUF資産の自動検出**: LM Studio、Ollama、llama.cpp、Hugging Faceキャッシュに保存済みのGGUFファイルを自動検出し、ファイルを複製せずにそのまま実行できる。

## **4. 動作原理・システム構成**

```mermaid
flowchart TD
    Client["AIエージェント / 外部クライアント"] -->|"HTTP / SSE (Port 10100)"| Service["サービス層 (magnitude-inference)"]
    Service -->|"モデル管理・プロファイリング"| Catalog["モデルカタログ / ハードウェア診断"]
    Service -->|"推論ジョブ投入"| Engine["エンジン層 (magnitude-engine / Rust)"]
    Engine -->|"スケジューリング・KV管理"| Scheduler["ハイブリッドPaged Attention・動的KVメモリ"]
    Engine -->|"計算プログラム実行"| Seismic["Seismicコンパイラ・ランタイム"]
    Seismic -->|"バックエンド実行"| Backend["Metal / CUDA / Vulkan / CPU"]
    Scheduler <-->|"エキスパート先読み・階層管理"| TieredMem["3階層メモリ (VRAM / RAM / NVMe SSD)"]
```

* **アーキテクチャ**: ローカルファーストのクライアント・サーバー構成。Rustで実装された推論エンジン（`magnitude-engine`）、HTTPサービスおよびワーカー監視を担うサービス層（`magnitude-inference`）、独自の数値コンパイル・実行基盤である「Seismic」の3層で構成される。
* **主要コンポーネントとデータフロー**:
  * **サービス層（Port `10100`）**: OpenAI互換（`/inference/v1`）およびAnthropic互換（`/inference/anthropic`）のHTTP/SSEエンドポイントを提供し、モデルのロード・アンロード（1時間無通信で自動解放）、ハードウェア能力の測定、ワーカープロセスの監視を行う。
  * **エンジン層**: トークン生成、サンプリング、文法制約、バッチング、論理状態（履歴のフォーク・チェックポイント）を管理する。
  * **Seismic層**: 計算構造を記述する独自言語・コンパイラ・ランタイムから成り、実機のデバイス構成を探索・実測した上で最適なネイティブ実行カーネルを生成する。
* **特筆すべき要素技術**:
  * **対応ハードウェアバックエンド**: Apple Silicon（Metal）、NVIDIA GPU（Ampere世代以降・CUDA）、AMD/Intel等のGPU（Vulkan 1.1以降、ROCm不使用）、およびCPU実行に対応。
  * **コンテキスト自動調整**: メモリに収まりきらない場合でも、コーディングエージェントのプロンプト・ツール定義を収容できるよう、最小32Kコンテキストを下回らない範囲で最大の2のべき乗サイズ（例: 64K）を自動選択する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * 対応OS: macOS（Apple Silicon / Intel）、Windows（x64）、Linux（x64 / ARM64）。
  * NVIDIA GPU使用時はNVIDIAドライバが必要（CUDA Toolkitの個別インストールは不要）。AMD/Intel GPU使用時はVulkan 1.1以降のランタイムが必要。
  * アカウント登録は不要（Hugging FaceのGatedモデルを取得する場合のみ `magnitude hf login` で認証）。
* **インストール/導入**:
  * デスクトップアプリ版（macOS `.dmg`、Windows `.exe`、Linux `.deb`/`.rpm`/`.pkg.tar.zst`）を [magnitude.dev/download](https://magnitude.dev/download) から入手するか、サーバー・ヘッドレス環境向けにCLI版をインストールする。

  ```sh
  # macOS / Linux (CLIのみ)
  curl -fsSL https://magnitude.dev/install.sh | sh

  # Windows PowerShell (CLIのみ)
  irm https://magnitude.dev/install.ps1 | iex
  ```

* **初期設定**:
  * 初回起動時にハードウェア自動診断が実行され、推奨モデルと推定速度が提示される。設定ファイルは `~/.magnitude/config.json`、ダウンロード済みモデルは `~/.magnitude/models` に保存される。
* **クイックスタート**:

  ```sh
  # サーバーをフォアグラウンドで起動（Desktop起動時は自動起動）
  magnitude serve

  # 推奨モデルの確認とダウンロード
  magnitude models recommend
  magnitude models pull "<MODEL_ID>"

  # Claude Codeなどのエージェントを接続
  magnitude connections connect claude-code --set-model "<MODEL_ID>"
  ```

## **6. 特徴・強み (Pros)**

* **VRAM不足を補う3階層ストリーミング**: スパースMoEモデルの性質を活かし、アクティブでないエキスパートをRAMやNVMe SSDへ逃がしながら先読み実行するため、VRAMが限られたノートPCでも大型モデルを動作させられる。
* **実機チューニングによる高い推論速度**: 汎用カーネルをそのまま配布するのではなく実機上でカーネルを探索・最適化するため、Apple Silicon（M4 Pro等）やNVIDIA GPU環境で `llama.cpp` 等の汎用エンジンを上回るデコード速度を実現している。
* **コーディングエージェントへの徹底した最適化**: 複数セッションでのプレフィックスキャッシュ共有やAnthropic互換エンドポイント（`/inference/anthropic/v1/messages`）の標準サポートにより、Claude CodeやClineなどのエージェントループを低遅延で回せる。
* **完全無料・プライバシー保護**: Apache 2.0ライセンスのOSSであり、モデルダウンロード後は完全オフラインで動作するため、トークン費用や機密データの外部流出をゼロにできる。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の不足**: デスクトップUI、CLI出力、公式ドキュメントはいずれも英語のみであり、日本語のUIローカライズや日本語公式サポートは提供されていない。
* **NVMe SSDおよびハードウェア帯域への依存**: SSDストリーミング時の実行速度はNVMeの読み取り性能（PCIe 4.0/5.0等）に大きく左右され、低速なストレージやメモリ帯域が狭い環境では速度が低下する。
* **マルチGPU分散に非対応**: 複数のGPUを搭載したマシンであっても、1つのモデルは単一のGPU上で実行される仕様となっている。
* **急速な開発に伴う仕様変化**: 2026年6月に公開されたばかりの新しいOSSであるため、パッチリリースが連日行われており、一部バージョン（0.3.21〜0.3.22など）でアプリ内アップデータが失敗し手動再インストールが必要になるケースなどが報告されている。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版 (Apache 2.0)** | 無料 | デスクトップアプリ、CLI、Dockerイメージ、ローカルAPIの全機能を無制限・商用利用可で提供 |

* **課金体系**: 完全無料のオープンソースソフトウェアであり、トークン課金やサブスクリプションプランは存在しない。
* **無料トライアル**: 全機能が恒久的に無料のため該当なし。

## **9. 導入実績・事例**

* **導入企業**: 2026年リリースの新しいオープンソースプロジェクトであるため、大企業における公式な導入事例プレスリリースはまだ公開されていない。ただし、Y Combinator Summer 2025（S25）採択企業として開発されており、個人開発者やスタートアップのローカルAI開発環境での利用が急速に拡大している。
* **導入事例**: Claude CodeやOpenCode、Clineなどのコーディングエージェントをローカル環境で動かすバックエンドとしての活用や、Mac mini・RTX 3090/5090搭載ワークステーションでのオフライン開発環境構築での利用がコミュニティで報告されている。
* **対象業界**: ソフトウェア開発、AIスタートアップ、機密コードを扱うエンタープライズ開発部門の個人・検証環境。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメントサイト（[https://docs.magnitude.dev/](https://docs.magnitude.dev/)）に、インストール手順、ハードウェア要件、CLIリファレンス、API仕様、各種エージェント連携ガイドが英語で網羅されている。CLIから `magnitude docs` でオフライン閲覧も可能。
* **コミュニティ**: GitHub Issues/Discussions（[magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)）、公式Discordサーバー、公式Xアカウント（`@usemagnitude`）で活発に情報交換やバグ報告が行われている。
* **公式サポート**: OSSのため有償SLA付きサポート窓口は設けられていないが、GitHub IssueやDiscord上での開発者による迅速な修正・対応が行われている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: デフォルトで `http://127.0.0.1:10100` 上に **OpenAI互換API**（`/inference/v1/chat/completions`, `/inference/v1/responses`, `/inference/v1/models`）および **Anthropic互換API**（`/inference/anthropic/v1/messages`, `/inference/anthropic/v1/messages/count_tokens`）を公開している。同一マシンからは認証キー不要、別端末からのネットワークアクセス時は設定済みのAPIキー（`Authorization: Bearer <YOUR_API_KEY>` または `x-api-key`）でアクセス可能。
* **外部サービス連携**:
  * **ネイティブ統合エージェント**: Claude Code, Cline, OpenCode, Codex, Pi, Hermes, OpenClaw, Oh My Pi
  * **モデルハブ**: Hugging Face Hub（GGUFモデルの検索・ダウンロード・Gatedモデル認証）
  * **既存ローカルツール資産**: Ollama, LM Studio, llama.cpp, Hugging FaceキャッシュのローカルGGUFファイル直接読み込み
  * **コンテナ実行**: Docker（NVIDIA Container Toolkit / Vulkan経由のGPUパススルー）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Apple Silicon (macOS)** | ◎ | Metalネイティブ実行とユニファイドメモリにより、初期設定不要で高速かつ大容量モデルを実行可能 | OSや他アプリとメモリを共有するため、空きメモリ管理に注意 |
| **Linux / Windows (NVIDIA GPU)** | ◎ | CUDAバックエンド（Ampere世代以降）を自動利用し、CUDA Toolkitの事前導入も不要 | 専用VRAMはRAMと分離しているため、大規模モデルはSSD/RAMストリーミングとなる |
| **Linux / Windows (AMD・Intel GPU)** | ◯ | Vulkan 1.1以降を通じてGPUアクセラレーションを利用可能 | ROCmには非対応であり、一部GPUではCPU実行や速度低下の可能性がある |
| **Docker (macOS上)** | △ | Linuxコンテナ環境での再現性を確保可能 | macOS上のDocker VMはApple GPUへアクセスできないためCPU実行に限定される |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカルループバック（`127.0.0.1:10100`）からのアクセスは認証不要。LAN内や別マシンへ公開する「Network access」を有効化する場合は、APIキー（Bearerトークン / `x-api-key`）による認証が必須となる。リモートブラウザ利用時はSSHトンネル経由が推奨されている。
* **データ管理**: すべての推論処理、プロンプト、会話履歴、モデルファイルはユーザーのローカルマシン内で完結し、外部クラウドへ送信されない。モデルダウンロード完了後はインターネット接続なしで利用可能。
* **準拠規格**: ローカル実行型のオープンソースソフトウェア（Apache 2.0）であるため、クラウドSaaS向けのSOC2やISO27001などの第三者認証は該当しない（公式サイト上で別途の認証取得に関する記載はない）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: デスクトップアプリ（macOS/Windows/Linux）およびCLI起動時のブラウザUI（`http://127.0.0.1:10100`）を提供しており、ハードウェア診断結果、推奨モデルの可視化（VRAM/RAM/SSDの占有内訳表示）、チャット画面、エージェント接続カードが分かりやすく整理されている。
* **学習コスト**: 推奨モデルの自動提案とエージェントへのワンクリック接続により、CLIに不慣れなユーザーでも数分で導入可能。高度なサーバー運用やネットワーク公開を行う場合のみ、CLIコマンドや設定ファイル（`~/.magnitude/config.json`）の理解が必要になる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 最初はパラメータ数だけでモデルを選ばず、`magnitude models recommend` で実機プロファイリングに基づく推奨量子化（Quant）とドラフター構成を選択する。
  * Claude Code等のコーディングエージェントを接続する際は、32K以上のコンテキストを確保しつつプレフィックスキャッシュが効く同一モデルを継続利用することで応答レイテンシを抑える。
  * すでにLM StudioやOllama等でダウンロード済みのGGUFファイルがある場合は、`magnitude models folders` で既存フォルダを参照させ、ディスク容量の重複消費を防ぐ。
* **陥りやすい罠 (Antipatterns)**:
  * macOS環境でDockerコンテナ版を起動してしまうこと（Docker VM経由ではMetal GPUが使えずCPU実行となるため、macOSではネイティブアプリまたはネイティブCLIを使用する）。
  * 複数GPU環境にモデルを跨いでロードしようとすること（1モデル1GPU制限のため、単一GPUのVRAM＋RAM/SSD構成を前提にモデルを選ぶ必要がある）。
  * リモートアクセス有効化時にAPIキーやファイアウォール設定を行わずにポート `10100` を外部ネットワークへ露出させること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreviewには2026年リリースの新興OSSプロジェクトのためレビュー登録なし。Hacker News（Launch HN）およびReddit（`r/LocalLLaMA`等）の技術コミュニティにおける評価・議論を調査。
* **総合評価**: 定量スコア未集計（GitHub Stars 16,300超と高い注目を集めている）
* **ポジティブな評価**:
  * 「実機上でカーネルを自動コンパイル・チューニングするアプローチにより、汎用エンジンよりも高いデコード速度が出る点が画期的」（Hacker News / Redditより要約）
  * 「Claude CodeやClineなどのエージェントと即座に連携でき、API料金やレート制限を気にせずローカルで自律ループを回せるのが便利」（コミュニティレビューより要約）
  * 「VRAMに収まらない大型MoEモデルでも、RAM・SSDストリーミングと先読み機能のおかげで実機で動かせる可能性が広がった」（`r/LocalLLaMA`より要約）
* **ネガティブな評価 / 改善要望**:
  * 「GPUのメモリ帯域やNVMe速度の物理的な制約を完全に魔法のように超えられるわけではなく、ローエンド環境では体感速度に限界がある」（Redditより要約）
  * 「リリース直後で開発ペースが非常に速いため、一部バージョンでのアップデータ不具合やキャッシュ互換性など初期特有の粗さがある」（GitHub Issues / コミュニティより要約）
  * 「日本語のUIやドキュメントが未整備で、ハードウェア詳細や設定の把握には英語読解が求められる」（国内ユーザー視点）
* **特徴的なユースケース**:
  * Mac miniやM4 Pro/M5 Pro搭載Mac、あるいはRTX 3090/5090搭載PCをローカル推論サーバー（`magnitude serve`）として常駐させ、複数台の端末からコーディングエージェントのバックエンドとして利用する構成。

## **16. 直近半年のアップデート情報**

* **2026-12-10**: `@magnitudedev/cli@0.3.25` をリリース。`ReferenceFallback` チューニングキャッシュの自動無効化によるリカバリ改善、ストリーミング時の `HostTier` 飢餓状態およびLinux CUDA `RLIMIT_MEMLOCK` クランプ問題の修正、Windowsでの `inference.log` ローテーション安定化を実施。
* **2026-12-09**: `0.3.21` 〜 `0.3.24` を連続リリース。インメモリ最適化およびストリーミング安定性を段階的に強化（なお `0.3.21`/`0.3.22` のアプリ内更新不具合に対し最新インストーラでの上書き更新を案内）。
* **2026-12-04**: `0.3.16` 〜 `0.3.17` をリリース。CLIおよびローカル推論サービスの機能改善と不具合修正を継続。
* **2026-06-12**: `magnitudedev/magnitude` リポジトリを公開し、GPU・RAM・SSD分散型のローカルAI推論エンジンとしてオープンソース開発を本格始動。

(出典: [GitHub Releases](https://github.com/magnitudedev/magnitude/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Magnitude | Ollama | LM Studio | Foundry Local |
|:---:|:---|:---:|:---:|:---:|:---:|
| **実行性能** | 実機カーネル自動最適化 | ◎<br><small>Seismicによる実機チューニング</small> | ◯<br><small>llama.cpp / MLXベース</small> | ◯<br><small>llama.cpp / MLXベース</small> | ◯<br><small>ONNX Runtimeベース</small> |
| **メモリ効率** | GPU+RAM+SSD階層分散 | ◎<br><small>MoE先読みストリーミング対応</small> | △<br><small>GPUオフロード中心</small> | △<br><small>GPUオフロード中心</small> | △<br><small>GPU/NPU/CPU選択</small> |
| **エージェント連携** | 外部エージェント自動設定 | ◎<br><small>Claude Code等ワンクリック接続</small> | ◯<br><small>`ollama launch` 等の連携機能</small> | ◯<br><small>APIサーバー＋内蔵エージェント</small> | △<br><small>OpenAI互換API経由</small> |
| **UI・操作性** | 公式GUIの完成度 | ◯<br><small>デスクトップ＆Web UI提供</small> | △<br><small>CLI中心（外部UI併用）</small> | ◎<br><small>直感的で高機能なGUI</small> | △<br><small>CLI中心</small> |
| **ライセンス** | オープンソース性 | ◎<br><small>Apache 2.0 完全OSS</small> | ◎<br><small>MITライセンス OSS</small> | ×<br><small>プロプライエタリ（無料利用可）</small> | ◯<br><small>一部OSS（Microsoft提供）</small> |
| **非機能要件** | 日本語対応 | ×<br><small>英語のみ</small> | △<br><small>英語中心（コミュニティ情報多数）</small> | △<br><small>英語中心（日本語記事豊富）</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Magnitude** | Seismicコンパイラ搭載の3階層分散型ローカル推論エンジン | 大規模MoEモデルのSSD/RAMストリーミング、実機カーネル最適化、エージェント連携 | 英語のみ、リリース直後で更新が頻繁、マルチGPU分散非対応 | - |
| **Ollama** | ローカルLLM実行の定番CLIフレームワーク | 圧倒的なエコシステムと安定性、豊富なドキュメントと対応ツール数 | VRAMに収まらない超大型MoEの高速ストリーミングや実機自動最適化では劣る | 安定性と情報量を重視し、幅広いツールと手軽に連携したい場合 |
| **LM Studio** | 直感的なGUIとヘッドレス運用を備えたローカルLLMアプリ | 初心者にも扱いやすいGUI、モデル検索からチャット・サーバー化まで完結 | GUI自体は非オープンソースであり、大容量MoEのSSDストリーミング特化機能はない | GUIベースで手軽にモデルを管理・テストしたい場合 |
| **Foundry Local** | Microsoft製のオンデバイス推論ランタイム | Windows/macOSのGPU・NPU（ONNX Runtime）に最適化された軽量実行 | 対応モデル形式がONNX中心で、Hugging Faceの汎用GGUF群を広く扱う用途には不向き | Windows環境やNPUを活用してMicrosoftエコシステム内で推論したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Magnitudeは、従来の「VRAMにモデルが収まらないと極端に遅くなる」というローカルLLMの最大の壁に対し、MoEモデルの構造を活かしたVRAM・RAM・NVMe SSDの3階層分散と先読みプリフェッチ、そしてSeismicコンパイラによる実機カーネル最適化で正面から挑む意欲的なオープンソース推論エンジンである。2026年6月の公開から半年でGitHub Stars 16,000超を獲得し、ローカル環境でAIコーディングエージェントを実用速度で動かしたい開発者にとって非常に有力な選択肢となっている。
* **推奨されるチームやプロジェクト**:
  * Claude Code、Cline、OpenCode、CodexなどのAIコーディングエージェントを、クラウドAPIのコストやデータ外部送信の懸念なしにローカル環境で運用したい開発者やスタートアップ。
  * Apple Silicon搭載Mac（Mac mini / MacBook Pro）や大容量RAM・高速NVMe SSDを備えたワークステーションで、大型のオープンウェイトMoEモデルを動かしたいエンジニア。
* **選択時のポイント**:
  * 安定性や日本語情報の豊富さを最優先する場合は **Ollama** や **LM Studio** が無難だが、「手元のマシンで大型MoEモデルを限界まで高速に動かしたい」「複数のコーディングエージェントをローカル推論で常時回したい」という要件においては、**Magnitude** が最も有力な候補となる。
