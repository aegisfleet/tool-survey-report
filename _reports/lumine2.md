---
title: Lumine 2 調査レポート
tool_name: Lumine 2
tool_reading: ルミネ ツー
category: デスクトップ/GUIエージェント
developer: LumineResearch
official_site: https://www.lumine2-ai.org/
date: '2026-12-12'
last_updated: '2026-12-12'
tags:
  - AI
  - オープンソース
  - エージェント
  - 自律型
  - 大規模言語モデル
  - Python
description: 画面の視覚入力（5Hz）とOSレベルのキーボード・マウス操作（30Hz）のみで、長編AAAゲームのメインストーリーを最初から最後まで自律的にクリアできるオープンソースの汎用ゲームエージェント基盤。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AI研究者
    - ゲーム開発者・QAエンジニア
    - 自律型エージェント開発者
  latest_highlight: 2026年12月にarXiv技術論文（2612.02332）・推論エンジン（SASH）・モデル重み・8,788時間のプレイデータセットを一挙公開
  update_frequency: 高
evaluation:
  score: 80
  base_score: 70
  plus_points:
    - point: 6
      reason: Cyberpunk 2077やMarvel's Spider-Man 2等の長編AAAゲームを完全自律クリアできる圧倒的な長距離タスク遂行能力とゼロショット汎化性能
    - point: 5
      reason: コード・モデル重み（Apache-2.0）および134タイトル・8,788時間分のデータセット（CC BY 4.0）がすべてオープンソースで公開
    - point: 4
      reason: 独自FP8推論エンジン（SASH）により、RTX 5090等の単一コンシューマーGPU上でゲームと共存しながらリアルタイム動作（平均136ms/ターン）を実現
  minus_points:
    - point: -3
      reason: 128Kコンテキストをゲームと共有して動かすには16GB〜24GB以上の高性能NVIDIA GPU（RTX 40/50系またはH100）が必須
    - point: -2
      reason: ドキュメントは英語・簡体字中国語のみで日本語対応がなく、OSレベルの直接入力を行うためVM等の隔離環境での運用が推奨される
  summary: 単一コンシューマーGPUでのリアルタイム動作と長編AAAゲームの自律クリアを両立し、コード・重み・大規模データセットを完全公開した画期的なオープン汎用エージェント基盤。
links:
  github: https://github.com/LumineResearch/Lumine2
  documentation: https://arxiv.org/abs/2612.02332
relationships:
  related_tools:
    - Gamer
    - UI-TARS Desktop
    - Cua Driver
    - Computer use（Gemini）
    - Qwen
---

# **Lumine 2 調査レポート**

## **1. 基本情報**

* **ツール名**: Lumine 2（`Lumine2`）
* **ツールの読み方**: ルミネ ツー
* **開発元**: LumineResearch（シンガポール南洋理工大学（NTU）、シンガポール国立大学（NUS）、上海交通大学、ブリストル大学、ETH Zurich等の研究者チーム）
* **公式サイト**: [https://www.lumine2-ai.org/](https://www.lumine2-ai.org/)
* **関連リンク**:
  * GitHub: [LumineResearch/Lumine2](https://github.com/LumineResearch/Lumine2)
  * 技術論文 (arXiv): [Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games (2612.02332)](https://arxiv.org/abs/2612.02332)
  * モデル重み (Hugging Face): [LumineResearch/Lumine2](https://huggingface.co/LumineResearch/Lumine2) / [Lumine2-EN](https://huggingface.co/LumineResearch/Lumine2-EN)
  * データセット (Hugging Face): [LumineResearch/Lumine2-data](https://huggingface.co/datasets/LumineResearch/Lumine2-data)
* **カテゴリ**: デスクトップ/GUIエージェント
* **概要**: Lumine 2は、人間と同じようにPC画面（720p・5Hz）を見ながらキーボードとマウス（30Hz）を操作し、現代の長編AAAゲームを自律的にプレイ・クリアできるオープンソースの汎用ゲームエージェント基盤です。Qwen3.5-9Bをベースとした視覚言語モデルと独自の2段階時間スケール記憶機構「SASH」およびリアルタイムFP8推論エンジンを組み合わせ、単一のコンシューマー向けGPU上でゲームと同時稼働しながらリアルタイム制御を実現しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のGUI・ゲームエージェントは、短時間のタスクや限定的な環境では動作するものの、数十時間に及ぶ複雑な長編AAAゲームのストーリー完走や、未学習のタイトルへのゼロショット適応、そしてゲーム本体とGPUリソースを共有しながら200ms以内の低遅延で操作し続けることが困難でした。Lumine 2は、2時間スケールの記憶保持（SASH）と適応的推論（Adaptive Thinking）、高速なFP8推論エンジンによりこれらの課題を解決します。
* **想定利用者**: 汎用AI・身体性AI（Embodied AI）の研究者、ゲームAIや自動QAテスト基盤を構築するゲーム開発者・QAエンジニア、およびOSレベルのGUI自律操作を検証したい開発者。
* **利用シーン**:
  * 長編3DオープンワールドゲームやRPGにおける自律プレイ・ストーリー完走のベンチマーク評価
  * ゲーム開発における長時間の自動プレイスルーおよびバグ・進行不能箇所の自動QAテスト
  * 8,788時間分の同期済み人間プレイデータセットを用いた次世代Vision-Language-Action（VLA）モデルの研究開発

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー (研究者・開発者)"]
    A["対象ゲーム起動・タスク指示を設定"]
    F["ログ確認・Ctrl+F12で停止"]
  end
  subgraph Client["Lumine 2 Client (OS操作層)"]
    B["画面を720p・5Hzでキャプチャ"]
    E["6スライス分のキーボード・マウス操作を実行"]
  end
  subgraph Server["Lumine 2 Server (SASH推論エンジン)"]
    C["SASH記憶を参照し適応的推論を実行"]
    D["30Hzアクション列を生成し返却"]
  end
  subgraph Game["対象ゲーム (Windows / Linux)"]
    G["画面状態とゲーム進行を更新"]
  end
  A --> B
  B -->|"JPEGフレーム・プロンプト送信"| C
  C --> D
  D -->|"アクションJSON返却"| E
  E -->|"OSレベル入力 (200ms枠)"| G
  G -->|"次フレーム描画"| B
  G --> F
```

* **代表的な流れ**: ユーザーが対象ゲームを起動してClientに指示を与えると、Clientが5Hzで画面をキャプチャしてSASH Serverへ送信します。Serverは直近フレームと過去の推論エピソードを参照して200ms（33ms×6スライス）分のキーボード・マウス操作を生成し、ClientがOSレベルの入力としてゲームへ反映するループを継続します。

## **3. 主要機能**

* **長編AAAゲームの完全自律クリア**: 『サイバーパンク2077』のメインストーリーを約23.7時間（平均的な人間プレイヤーより高速）、『Marvel's Spider-Man 2』を約23時間で最初から最後まで自律クリアする長距離タスク遂行能力を備えています。
* **未学習ゲームへのゼロショット汎化**: 学習時に未見の拡張パック（『サイバーパンク2077 仮初めの自由』）をクリアしたほか、『崩壊：スターレイル』や『Phantom Blade Zero』を含む14の未見タイトル（計35タイトルの評価群）で数時間規模の進行を達成しています。
* **SASH（2段階時間スケール記憶管理）**: 最大24秒間（120フレーム）の連続した直近視覚履歴（Recent History）と、数分〜数十分前の判断を保持する最大15個の推論エピソード記憶（Episodic History）を128Kコンテキスト内に統合管理します。
* **適応的推論（Adaptive Thinking）と即時モード**: 状況に応じて「考えてから行動する（Adaptive Thinking）」か「思考をスキップして即座に行動する（Instant / `--no-reasoning`）」かを動的に切り替え、応答遅延（平均136ms/ターン）と長期的判断力を両立します。
* **30Hz・85キー対応のOSレベル操作空間**: 1ステップ（200ms）あたりマウス移動量（`dx`, `dy`, `wheel`）と33msごとの6つのキー操作スライスを出力し、アルファベット・ファンクションキー・修飾キーなど85種類のキーを人間と同等の粒度で制御します。
* **ゲーム別システムプロンプトとカスタマイズ**: 『原神』『サイバーパンク2077』『Marvel's Spider-Man 2』向けの英語・中国語プロンプトを標準同梱し、テンプレートを複製して操作方法や攻略知識を記述するだけで任意のPCゲームへ拡張できます。
* **2つのモデルバリエーションと大規模データセット**: 中国語UI向け最適化を含む標準版 `Lumine2` と英語UI・プロンプト向けの `Lumine2-EN`、さらに134本の商用PCゲーム・計8,788時間の人間プレイデータセット `Lumine2-data` を公開しています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クライアント・サーバー分離型のローカルリアルタイム推論構成です。ゲーム本体とOS入力を行う **Lumine 2 Client**（主にWindows、実験的にLinux対応）と、GPU上でモデル推論を担う **Lumine 2 Server**（Linux / WSL2、またはビルド不要のNative Windows）に分かれて動作します。
* **主要コンポーネントとデータフロー**:
  1. **視覚入力とHTTP通信**: Clientが画面を720pのJPEGにリサイズし、OpenAI互換の `POST /v1/chat/completions` エンドポイントへ5Hz間隔で送信します。
  2. **SASH コンテキスト管理**: Server（`sash/server.py` / `sash/engine.py`）は1セッションのKVキャッシュを保持し、思考が発生するたびに直近フレーム群をエピソード記憶へ圧縮してリセットする「鋸歯状リセット（Sawtooth Reset）」により128Kコンテキスト内で長期記憶を維持します。
  3. **高速デコードと行動出力**: GPUアクション文法マスキング（`ACTION_GRAMMAR=1`）で構文エラーを完全に防ぎつつ、T=4 Multi-Token Prediction（MTP）投機的デコードで思考と行動トークンを生成し、ClientがOSネイティブAPIでキー・マウス入力を実行します。

```mermaid
flowchart TB
  subgraph ClientNode["Client側 (Windows / Linux)"]
    Capture["画面キャプチャ (720p JPEG / 5Hz)"]
    Prompt["ゲーム別プロンプト管理"]
    Executor["OS入力エミュレータ (30Hz・85キー)"]
  end

  subgraph ServerNode["Server側 (SASH Engine / Python 3.13)"]
    API["OpenAI互換API (/v1/chat/completions)"]
    SASH["SASH記憶管理 (直近24秒 + 15エピソード)"]
    Model["Qwen3.5-9B ハイブリッドモデル (24 GatedDeltaNet + 8 GQA)"]
    Kernels["アーキテクチャ別FP8カーネル (SM120 CuTeDSL / SM89 Triton / SM90 FA3 / Portable)"]
    MTP["T=4 MTP投機的デコード & GPU文法マスク"]
  end

  Capture -->|"HTTP / SSE"| API
  Prompt --> API
  API --> SASH
  SASH --> Model
  Model --> Kernels
  Kernels --> MTP
  MTP -->|"アクション列 (200ms分)"| Executor
```

* **特筆すべき要素技術**:
  * **Qwen3.5-9B ハイブリッド構造**: 24層の線形アテンション（GatedDeltaNet）と8層のGQA（Grouped-Query Attention）を組み合わせ、長いコンテキストでも高速に推論可能です。
  * **Zero-JIT ウォームアップとアーキテクチャ別FP8最適化**: Blackwell（SM120）向けCuTeDSL FP8 TMA、Ada（SM89）向けTriton FP8、Hopper（SM90）向けFA3、ビルド不要のPortableバックエンドを備え、起動時の直交ウォームアップにより実行中のJITコンパイル遅延（スパイク）をゼロに抑えています。
  * **実測VRAMとレイテンシ**: 『原神』と同一GPU（RTX 5090 D v2・24GB）で同時稼働させた際、Server側のピークVRAMは **14.1 GB**、アクション1ターンあたりの平均レイテンシは **136 ms** に収まります（定常128Kコンテキストのみでは約13.1〜13.6 GB）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Server**: Linux `x86_64`（Ubuntu 22.04/24.04 または WSL2）あるいは Native Windows `x64`、Python 3.13、NVIDIA GPU（RTX 50系 SM120 / RTX 40系 SM89 / H100 SM90、推奨VRAM 24GB以上、最低16GB以上）。Linux/WSL2ではCUDA Toolkit 13.0/13.3とC++ビルド環境が必要（Native Windows版はC++ビルド不要）。
  * **Client**: Windows（推奨）または Linuxデスクトップ（実験的）、Python 3.10以上、対象ゲーム（推奨解像度 1920×1080・スケーリング100%・マウスの「ポインターの精度を高める」オフ）。
  * **アカウント登録**: 不要（モデル重みはHugging Faceからローカルへダウンロード）。
* **インストール/導入**:

  ```bash
  # リポジトリのクローン
  git clone https://github.com/LumineResearch/Lumine2.git
  cd Lumine2

  # Server側（WSL2 / Linuxでの推奨スクリプト導入）
  cd server
  bash install.sh --model-path /path/to/Lumine2-model
  ```

  Client側はWindows PowerShellで `client/` に移動し、専用インストーラを実行します。

  ```powershell
  cd client
  powershell -ExecutionPolicy Bypass -File .\install.ps1
  ```

* **初期設定**:
  * Hugging Faceから `LumineResearch/Lumine2` または英語向けの `LumineResearch/Lumine2-EN` の重みをローカルに配置します。
  * Serverを起動し、`Uvicorn running on ...:8000` の表示を確認します（`--idle-reset-secs 3600` 等を指定可能）。VRAM 16GB環境でゲームと共有する場合は `MAX_LEN=32768` 等でコンテキスト長を調整します。
* **クイックスタート**:

  ```powershell
  # Client側（Windows PowerShell）からサイバーパンク2077を操作する例
  $env:MODEL_API_URL="http://127.0.0.1:8000/v1/chat/completions"
  .\.venv\Scripts\python.exe run.py `
    --process-name "Cyberpunk2077.exe" `
    --game "cyberpunk_2077_en" `
    --instruction "Progress through the main storyline" `
    --start-delay 5 `
    --max-steps 0 `
    --execution-data-path "execution_data/cyberpunk2077_run1.jsonl"
  ```

  5秒のカウントダウン中にゲーム画面をアクティブにすると自律操作が始まります。緊急停止はグローバルホットキーの **Ctrl+F12** またはターミナルでの **Ctrl+C** で即座に行えます。

## **6. 特徴・強み (Pros)**

* **長編AAAゲーム完走を実証した希少なオープン基盤**: 数分程度のベンチマークではなく、20時間超のフルキャンペーン（『サイバーパンク2077』『Marvel's Spider-Man 2』）を最初から最後まで自律クリアできる実用レベルの長期記憶・意思決定能力を備えています。
* **単一コンシューマーGPUでのリアルタイム共存**: データセンター級のマルチGPUクラスターを必要とせず、RTX 40/50シリーズの単一GPU上でゲーム本体と同時に動かしながら5Hz視覚取得・30Hz操作を維持できます。
* **モデル・エンジン・データセットの完全公開**: 推論エンジン（Apache-2.0）、モデル重み（Apache-2.0）、および134タイトル・8,788時間の同期済みデータセット（CC BY 4.0）がすべて公開されており、研究の再現性と二次開発の自由度が極めて高いです。
* **GPU文法マスクと安全停止機構**: GPU上でのアクション文法強制により不正な出力形式を排除し、不正アクション連続時の自動コンテキストリセットや `Ctrl+F12` による即時停止など、実機運用を見据えた安全設計が施されています。

## **7. 弱み・注意点 (Cons)**

* **高いGPUスペック要求と環境構築の複雑さ**: 128KコンテキストでゲームとVRAMを共有するにはRTX 4090/5090クラスの24GB VRAMが推奨され、WSL2・CUDA 13系・Python 3.13・OS表示設定（スケーリング100%・マウス加速オフ）など厳密な環境構築が求められます。
* **OSレベル直接操作によるホスト環境へのリスク**: ゲーム専用APIではなくOSのマウス・キーボードイベントを直接発行するため、ゲームウィンドウ外をクリックしたりシステムダイアログを誤操作したりする恐れがあります。公式でもVMや専用テスト機・制限付きユーザーアカウント・人間による監視下での実行が強く推奨されています。
* **Server側の認証機能なし**: Serverは認証機構を持たず `start.sh` のデフォルトでは `0.0.0.0` で待機するため、リモート運用時は `SERVER_HOST=127.0.0.1` とSSHトンネルまたはファイアウォールでの制限が必須です。
* **日本語対応の状況**: 付属のドキュメント（README・Server/Clientガイド）は英語と簡体字中国語のみで、日本語ドキュメントは未提供です。モデル自体も英語UI（`Lumine2-EN`）および中国語UIが推奨されており、日本語UIゲームでの精度は公式推奨外となります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版 (Apache-2.0)** | 無料 | GitHubコード、推論エンジン、モデル重み（`Lumine2` / `Lumine2-EN`）を無償利用可能 |
| **データセット (CC BY 4.0)** | 無料 | Hugging Face上で8,788時間分のプレイデータ `Lumine2-data` を無償利用可能 |

* **課金体系**: 完全無料のオープンソースソフトウェア（ローカルGPUのハードウェア費用・電気代、またはクラウドGPUインスタンス費用のみ利用者負担）。
* **無料トライアル**: 該当なし（全機能が制限なく無償公開）。

## **9. 導入実績・事例**

* **導入企業**: 公開企業事例なし（2026年12月公開の研究・オープンソースプロジェクトのため、商用企業での導入公表事例は現時点では確認されていません）。
* **導入事例（公式ベンチマーク・検証実績）**:
  * 『サイバーパンク2077』メインストーリー完走（23.7時間）および未学習DLC『仮初めの自由』の自律クリア
  * 『Marvel's Spider-Man 2』メインストーリー完走（約23時間）
  * 『原神』新規アカウントからモンド編ストーリー完走（14.3時間・冒険ランク19到達）
  * 『World of Warcraft』新規キャラクターのレベル31到達（21時間）
* **対象業界**: AI・Embodied AI研究開発機関、ゲーム開発スタジオの自動QA・プレイテスト部門。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内にServer/Client別のインストールガイド、設定リファレンス、SASHアーキテクチャ解説、APIガイドが英語および簡体字中国語で非常に体系的に整備されています。
* **コミュニティ**: [GitHub Issues / Pull Requests](https://github.com/LumineResearch/Lumine2) を中心に活発な開発・議論が行われています（公開直後から多数のPRがマージされています）。
* **公式サポート**: 商用サポート窓口（メール・電話・SLA等）は提供されていません。不具合報告や質問はGitHub Issuesを通じて行います。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: ServerはOpenAI互換の `POST /v1/chat/completions`（SSEストリーミング対応）、セッションリセット用の `POST /reset`、状態確認用の `GET /health` を提供します。独自クライアントや他ツールからもHTTP/JSON経由で容易に呼び出せます。
* **外部サービス連携**:
  * **Hugging Face Hub**: モデル重みおよび大規模データセットの配布基盤として統合
  * **Windows / Linux デスクトップ環境**: OSネイティブ入力および画面キャプチャにより、Steam・Epic Games・各種ゲームランチャー上の任意のPCゲームと直接連携
  * **FlashInfer / NVIDIA CUTLASS (CuTeDSL)**: Blackwell等の最新GPU向けFP8カーネル基盤として連携

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Windows + WSL2 (NVIDIA RTX 40/50系)** | ◎ | 公式の標準推奨構成。ClientはWindowsネイティブ、ServerはWSL2で最大性能を発揮 | CUDA 13系とWindows側ドライバの整合性確認が必要 |
| **Linux (Ubuntu 22.04/24.04 + NVIDIA GPU)** | ◯ | Serverのネイティブ稼働・マルチGPU（TP2 NVLink）構成に最適 | ClientのLinux対応は実験的（ポインタ加速設定等の調整が必要） |
| **Native Windows (Server + Client)** | ◯ | C++ビルドツール・CUDA Toolkit不要で手軽に動かせる | 一部ハードウェアでの検証がWSL2版ほど十分ではない |
| **Python 3.10+ / 3.13** | ◎ | Server（3.13）とClient（3.10+）が純Python中心で構成され、拡張や独自クライアント実装が容易 | ServerとClientで仮想環境（`.venv`）を分離する必要がある |
| **macOS / AMD GPU / CPUのみ** | × | NVIDIA GPU専用（FP8/CUDAカーネル依存）のため非対応 | クラウド上のNVIDIA GPUインスタンスとリモート接続する構成が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ServerのHTTP APIには認証機能（APIキーやOAuth等）が組み込まれていません。信頼されたローカルネットワーク外で公開する場合はSSHトンネルやファイアウォールによるアクセス制御が必須です。
* **データ管理**: 完全にローカル（オンプレミス／ローカルGPU）で完結して推論を行うため、画面キャプチャや操作履歴が外部クラウドへ送信されることはありません。実行ログ（`execution_data/*.jsonl`）はローカルディスクに保存されます。
* **準拠規格**: OSS研究プロジェクトのため、SOC2やISO27001等の商用認証は取得していません（公式サイトでも商用コンプライアンス認証の記載はありません）。なお、公式ガイドラインでは「オンラインマルチプレイゲームでのチートや利用規約違反の自動化には使用しないこと」が明記されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 専用のGUI管理ダッシュボードは持たず、Server・ClientともにCLIベースで起動・監視します。実行中はターミナルにタスク情報やステップログが出力され、対象ゲーム画面をアクティブにして動作を確認するシンプルな設計です。
* **学習コスト**: 環境構築（GPU要件の確認、モデル重みの取得、OSの解像度・マウス設定の調整）と、未対応ゲーム向けのシステムプロンプト記述に一定の技術知識を要するため、学習コストは「中〜高」です。一度環境が整えば、同梱ゲームの起動自体はコマンド1つで完結します。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * ゲーム実行PCの画面解像度を **1920×1080**、Windowsスケーリングを **100%** に固定し、Windowsの「ポインターの精度を高める」を**必ずオフ**にする（有効だとマウス移動距離が速度依存になり、GUIボタンのクリック精度が著しく低下します）。
  * 実験ごとに `--execution-data-path` に新しいファイル名を指定し、過去の実行ログへの追記混入を防ぐ。
  * 英語UIのゲームには `Lumine2-EN` と英語システムプロンプトを組み合わせるなど、UI言語とモデル・プロンプトの言語を一致させる。
* **陥りやすい罠 (Antipatterns)**:
  * **検証用の `--no-reasoning` を本番プレイに使う**: Instantモードはテスト用であり、長期目標の維持や複雑な場面判断が失われるため、通常プレイではデフォルトの Adaptive Thinking モードを使用する。
  * **日常利用のPCで無監視実行する**: OSレベルの入力が別ウィンドウやシステム設定へ誤爆するリスクがあるため、機密データのない隔離環境（専用機・VM）と `Ctrl+F12` 待機のもとで実行する。
  * **Serverを無防備に `0.0.0.0` で外部公開する**: 認証がないため、リモートサーバー運用時は `SERVER_HOST=127.0.0.1` にしてSSHポートフォワーディング経由で接続する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/LocalLLaMA等）、技術ニュース・解説メディア（Neurohive, AI-TLDR, NextFit等）
* **総合評価**: 研究・OSSコミュニティにおいて極めて高い技術的評価を獲得（公開直後にGitHubスター2,000超）。G2/Capterra等の商用BtoBレビューサイトには未掲載。
* **ポジティブな評価**:
  * 「未学習のAAAタイトル（『サイバーパンク2077』等）のメインストーリーを丸ごとクリアできたのは、オープンエージェントとして画期的なマイルストーン」（Reddit / 技術メディア要約）
  * 「コードや重みだけでなく、8,788時間もの高品質なプレイデータセットまでApache-2.0 / CC BY 4.0で公開した点が再現性の観点から素晴らしい」（r/LocalLLaMA要約）
  * 「単一のRTX 5090クラスのGPU上でゲームと同時にリアルタイム推論が回る最適化技術（SASH/FP8）が驚異的」（開発者レビュー要約）
* **ネガティブな評価 / 改善要望**:
  * 「環境構築とハイエンドGPU（24GB VRAM推奨）のハードルが高く、一般のPC環境では手軽に試しにくい」（技術レビュー要約）
  * 「論文のベンチマーク外における幅広いタイトルでの第三者検証はまだ始まったばかりで、GUIクリック等の細かな挙動は設定依存度が高い」（開発者コミュニティ要約）
  * 「一般ゲーマー層からは『AIにゲームをクリアさせる実用性は限定的』と捉える声もある」（YouTube/SNSコメント要約）
* **特徴的なユースケース**:
  * ゲームの自動クリア実験だけでなく、ゲーム会社の自動QAテスト基盤や、汎用コンピュータ操作（Computer-Use）エージェントの長期記憶アーキテクチャ（SASH）の研究ベースとしての活用が注目されています。

## **16. 直近半年のアップデート情報**

* **2026-12-10**: Windows版Clientのポインタ閉じ込め処理（ClipCursor）の強化とフォーカス喪失時の保護、自己完結型ハードウェアベンチマークスイート（`sash.bench`）の追加、およびSM89向けネイティブCUTLASS BF16 prefill最適化を実施。
* **2026-12-08**: マルチGPU Linuxホスト向けの推論GPU選択ドキュメント整備、Client側の720pリサイズ後BGRA→BGR変換によるパフォーマンス最適化を実施。
* **2026-12-02**: arXiv技術論文（`2612.02332`）公開にあわせ、Lumine 2の推論エンジン（SASH）・Client・モデル重み（`Lumine2` / `Lumine2-EN`）・データセット（`Lumine2-data`）を正式公開。

(出典: [GitHub コミット履歴 / リポジトリ](https://github.com/LumineResearch/Lumine2/commits/main))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Lumine 2 | Gamer | UI-TARS Desktop | Cua Driver | Computer use（Gemini） |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | リアルタイム3Dゲーム操作 | ◎<br><small>5Hz視覚・30Hz操作でAAA完走</small> | ◎<br><small>5Hz視覚・200ms操作対応</small> | △<br><small>一般デスクトップ操作向け</small> | △<br><small>一般デスクトップ・ブラウザ向け</small> | △<br><small>ブラウザ・一般GUI向け</small> |
| **基本機能** | 長期記憶・長距離タスク | ◎<br><small>SASH 128K記憶で20時間超</small> | ◯<br><small>疎推論＋要約で1時間超</small> | △<br><small>短期タスク中心</small> | ◯<br><small>呼び出し側LLMに依存</small> | ◯<br><small>Geminiコンテキスト依存</small> |
| **動作環境** | ローカル単一GPU完結 | ◎<br><small>RTX 40/50系単体で稼働</small> | △<br><small>H200等の高環境前提</small> | ◎<br><small>Ollama/vLLM等でローカル可</small> | ◯<br><small>ドライバー自体は軽量</small> | ×<br><small>クラウドAPI依存</small> |
| **公開性** | コード・重み・データ公開 | ◎<br><small>全公開 (Apache-2.0 / CC BY 4.0)</small> | △<br><small>一部コード・重みが未公開</small> | ◎<br><small>Apache-2.0で完全公開</small> | ◎<br><small>MITで完全公開</small> | ×<br><small>プロプライエタリAPI</small> |
| **実用性** | 非ゲーム業務GUI自動化 | △<br><small>ゲーム特化設計</small> | ×<br><small>ゲーム特化</small> | ◎<br><small>アクセシビリティツリー併用</small> | ◎<br><small>フォーカスを奪わず裏で操作</small> | ◎<br><small>クロスOS・Android対応</small> |
| **非機能要件** | 日本語ドキュメント対応 | ×<br><small>英語・簡体字中国語のみ</small> | ×<br><small>英語中心</small> | △<br><small>英語・中国語中心</small> | ×<br><small>英語中心</small> | ◎<br><small>日本語公式ドキュメントあり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Lumine 2** | Qwen3.5-9BとSASH記憶を用いたリアルタイム汎用ゲームエージェント | 長編AAAゲームを完全自律クリア可能。エンジン・重み・8,788時間データが全公開で単一GPU動作 | 16〜24GB VRAMが必要でゲーム特化。業務RPAには不向き | オープンソースで長距離・リアルタイムな3Dゲーム操作やEmbodied AI研究を行いたい場合 |
| **Gamer** | miHoYo Honkai AI R&D TeamによるVLAゲームエージェント基盤 | Streaming-vLLMによる超低遅延（65ms級）とTA-GRPO強化学習手法 | 一部の実装やファインチューニング済み重みが未公開でH200等を想定 | 強化学習（TA-GRPO）やゲーム開発スタジオ内のQA研究を参照したい場合 |
| **UI-TARS Desktop** | 画面視覚とアクセシビリティツリーを併用するOSSデスクトップエージェント | 一般的なPC業務アプリやブラウザ操作の精度が高く、ローカルLLM連携も容易 | 30Hz連続入力を要するリアルタイム3Dアクションゲームには非対応 | 業務のGUI自動化やデスクトップ作業をローカル環境で自動化したい場合 |
| **Cua Driver** | フォーカスを奪わずにバックグラウンドでOS操作できるOSS基盤 | macOS/Windows/Linux対応でMCP・SDK完備。ユーザー作業と並行稼働可能 | モデル自体は外部（Claude/Gemini等）に依存し、リアルタイムゲーム用途ではない | AIエージェントに安全なバックグラウンドデスクトップ操作基盤を組み込みたい場合 |
| **Computer use（Gemini）** | Google Gemini APIに組み込まれたマルチプラットフォームGUI操作機能 | クラウドAPIでGPU不要、ブラウザ・デスクトップ・Androidを統一的に操作可能 | 従量課金で遅延があり、30Hzのリアルタイムゲーム制御には向かない | GPUを用意せず、Webや業務用アプリの操作自動化を手早く構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Lumine 2は、これまで「不可能」あるいは「クローズドな巨大クラスター専用」と見なされていた長編AAAゲームの完全自律クリアを、オープンソースの9Bモデルと独自のSASH記憶・FP8推論エンジンによって単一のコンシューマーGPU上で実現した画期的なプロジェクトです。コード・モデル重み・大規模データセットをすべて公開した点でも、オープンAI研究およびゲームQA自動化の分野に極めて大きなインパクトを与えています。
* **推奨されるチームやプロジェクト**:
  * 身体性AI（Embodied AI）や長期記憶（Long-Horizon）エージェントを研究する大学・企業R&Dチーム
  * 3Dゲームの自動プレイスルーや長時間QAテスト基盤の構築を検討しているゲーム開発スタジオ
* **選択時のポイント**:
  * **3Dゲームのリアルタイム自律操作や大規模データセット活用**が目的ならば、現時点で最も再現性と完成度が高い **Lumine 2** が最有力候補です。一方、**業務アプリやブラウザの自動化（RPA）**が目的ならば、アクセシビリティツリーや非破壊バックグラウンド操作に優れた **UI-TARS Desktop** や **Cua Driver**、またはクラウド完結の **Computer use（Gemini）** を選択するのが適切です。
