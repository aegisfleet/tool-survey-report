---
title: irodori-cpu 調査レポート
tool_name: irodori-cpu
tool_reading: イロドリ シーピーユー
category: AI音声生成
developer: nyosegawa
official_site: https://github.com/nyosegawa/irodori-cpu
date: '2026-12-18'
last_updated: '2026-12-18'
tags:
  - AI
  - オープンソース
  - 生成AI
  - ローカルAI
  - 開発者ツール
description: 日本語音声合成モデルIrodori-TTS v5およびDeNAのPDD蒸留版を、GPU・Python・CUDA不要の単一C++バイナリとしてCPUのみで高速実行するローカルTTSランタイム。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AI開発者
    - AIエージェント利用者（Muse等）
    - 音声アプリ開発者
  latest_highlight: 2026年12月17日にv0.2.0をリリースし、Linux arm64・AppleシリコンMac対応、OpenAI互換serveコマンド、DeNAのPDD蒸留モデル・軽量デコーダーに対応
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 6
      reason: GPU・Python・CUDA不要の単一バイナリで動作し、4 vCPUのCPU環境でもint8量子化により実時間の最大11.9倍〜20.8倍（RTFx）で高速生成できる
    - point: 5
      reason: Apache-2.0ライセンスの完全OSSであり、GGUFモデル・voice file・workerプロトコルでspeech.cppと互換性を保ちつつOpenAI互換HTTP APIも内蔵する
    - point: 4
      reason: 公式実装との段階別SNR照合テストやSSH署名付きセルフアップデートを備え、信頼性と再現性が高い
    - point: 4
      reason: x86（AMX/AVX-512/AVX2）およびARM（SME/i8mm/dotprod/NEON）向けの専用最適化カーネルを搭載し、幅広いCPU環境に対応する
  minus_points:
    - point: -3
      reason: 対応モデルは日本語特化のIrodori-TTS v5系に限定されており、多言語音声合成やWindowsネイティブバイナリ（WSL2経由推奨）には対応していない
  summary: GPUを持たない一般的なCPUサーバーやエージェントVM（Muse等）、AppleシリコンMac上で高品質な日本語音声合成を高速かつ安全に実行できる革新的なC++ランタイム。
links:
  github: https://github.com/nyosegawa/irodori-cpu
  documentation: https://github.com/nyosegawa/irodori-cpu/blob/main/README.md
videos:
  youtube: https://youtu.be/SdFA1CpAsI0
  youtube_shorts: https://youtu.be/usiuwRQHzGs
relationships:
  parent: Irodori-TTS
  related_tools:
    - Irodori-TTS Distill
    - chibi-tts
    - Muse
    - VoxCPM
    - VibeVoice
    - OmniVoice
    - ElevenLabs
---

# **irodori-cpu 調査レポート**

## **1. 基本情報**

* **ツール名**: irodori-cpu
* **ツールの読み方**: イロドリ シーピーユー
* **開発元**: nyosegawa（個人開発者・OSSコントリビューター）
* **公式サイト**: [https://github.com/nyosegawa/irodori-cpu](https://github.com/nyosegawa/irodori-cpu)
* **関連リンク**:
  * GitHub: [https://github.com/nyosegawa/irodori-cpu](https://github.com/nyosegawa/irodori-cpu)
  * ドキュメント: [https://github.com/nyosegawa/irodori-cpu/blob/main/README.md](https://github.com/nyosegawa/irodori-cpu/blob/main/README.md)
* **カテゴリ**: AI音声生成
* **概要**: irodori-cpu は、日本語テキスト音声合成モデル「Irodori-TTS」（v5-Small、v5-Small-MF）および DeNA AI が蒸留した PDD（Parallel Decoding Distillation）版を、GPU や Python、CUDA を一切使用せず CPU のみで高速に動作させる C++17 製のローカル音声合成ランタイムです。単一の静的・自己完結型バイナリとして配布され、4 vCPU の x86 CPU 環境では `int8` 精度で実時間の約11.9倍〜20.8倍（RTFx）の速度で日本語音声を生成できます。CLI での読み上げ（`say`）、`speech.cpp` 互換の JSON Lines ワーカー（`worker`）、OpenAI 互換の音声合成 API サーバー（`serve`）を標準搭載し、AI エージェントプラットフォーム「Muse」の VM 上でもそのまま利用できるよう設計されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の拡散モデル（RF-DiT）ベースの日本語 TTS は高品質である反面、PyTorch・CUDA 環境や高価な GPU（VRAM）が前提となっており、GPU を持たないクラウド VM、一般的なノート PC、AI エージェントのサンドボックス環境（Muse 等）で手軽に高速動作させることが困難でした。irodori-cpu はこの制約を解消し、CPU のみで実用速度を超える日本語 TTS 実行環境を提供します。
* **想定利用者**: AI エージェント開発者・利用者（Muse ユーザー等）、ローカル環境で日本語音声合成を組み込みたいソフトウェアエンジニア、低コストな CPU サーバーで TTS API を運用したい開発者。
* **利用シーン**:
  * **AI エージェントの音声出力**: GPU のない VM 上で動作するエージェント（Muse 等）にスキルとして組み込み、自然な日本語の読み上げやナレーションを生成する。
  * **ローカル・オンプレミス TTS API**: `irodori-cpu serve` を起動し、既存の OpenAI TTS クライアント（`/v1/audio/speech`）の接続先をローカルへ切り替えてコストゼロで音声合成を行う。
  * **ボイスクローニングと音声デザイン**: 数秒〜120秒の参照音声から `.voice.gguf` ファイルを作成し、同じ声質・話し方で長文や対話の続きを読み上げる（本人の同意がある音声のみ）。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー / 開発者"]
    A["テキスト・参照音声または声の指示を入力"]
    E["生成された音声ファイル・ストリームを受領"]
  end
  subgraph Agent["AIエージェント / クライアント (Muse等)"]
    B["リクエスト送信 (CLI / worker / OpenAI API)"]
    D["音声データの保存またはストリーミング再生"]
  end
  subgraph Runtime["irodori-cpu (CPUランタイム)"]
    C["テキスト正規化・DiT推論・Codecデコード (int8/bf16/f32)"]
  end
  subgraph HF["Hugging Face / GitHub Releases"]
    F["初回のみGGUFモデル・署名付きバイナリを取得"]
  end
  F -->|"モデル読込"| C
  A --> B
  B --> C
  C --> D
  D --> E
```

* **代表的な流れ**: ユーザーや開発者がテキスト・参照音声・話し方の指示を与えると、AI エージェントや OpenAI クライアントが `irodori-cpu`（`say` / `worker` / `serve`）を呼び出します。初回実行時のみ Hugging Face 等から検証済み GGUF モデルを取得し、CPU 専用カーネルで音声合成とエンコード（WAV/MP3/AAC/Opus/FLAC/PCM）を行って結果を返却します。

## **3. 主要機能**

* **CPU 専用・超高速推論エンジン**: Python や CUDA、外部ランタイムに依存しない単一 C++17 バイナリとして動作し、4 vCPU の AMD EPYC 環境において `v5-Small-MF`（`int8`）で 1 秒あたり約 11.9 秒分（RTFx 11.9）、`PDD4` + 蒸留デコーダー（`w384-48k`）で最大 20.8 秒分の音声を生成します。
* **マルチモデル・蒸留デコーダー対応**: `irodori-tts-v5-mf`（4ステップ、既定）、`irodori-tts-v5`（40ステップ、guidance・voice caption 対応）、`irodori-tts-v5-pdd4` / `pdd2`（DeNA 蒸留版）、さらに蒸留済み DACVAE デコーダー（`w768-48k` / `w384-48k`）を 1 バイナリで切り替え可能です。
* **ゼロショット音声クローン & 言葉による音声デザイン**: `voice` コマンドで参照音声（最大120秒の WAV）から再利用可能な `.voice.gguf` ファイルを生成できるほか、`--voice-caption` による声質指定や `--instructions` による話し方指示、`[笑い]` や `<whisper>...</whisper>` 等の v5 タグに対応しています。
* **OpenAI 互換 HTTP API サーバー（`serve`）**: `/v1/audio/speech` エンドポイントを提供し、MP3・AAC・Opus・FLAC・WAV・PCM の各フォーマット（外部ライブラリ不要の自前エンコーダー実装）と Server-Sent Events（SSE）ストリーミング出力に対応します。
* **`speech.cpp` 互換ワーカープロトコル（`worker`）**: 標準入出力で JSON Lines（protocol 4）をやり取りし、`speech.cpp` の `speech worker` と同じオプション名・エラーコード・GGUF ファイル配置・`.voice.gguf` 形式を共有できます。
* **前の音声の続きを話す（Continuation）機能**: 直前の音声データとテキスト（`original_audio` / `original_text`）を渡すことで、同じ声質と話し方の文脈を維持したまま自然な続きを生成できます（合計 60 秒まで）。
* **長文の自動分割・結合と並列処理**: 1 回の合成上限（60 秒）を超えるテキストは段落（0.7秒無音）および文（0.3秒無音）単位に自動分割して合成・結合します。`--parallel N` による複数リクエストの同時合成にも対応します。
* **SSH 署名検証付きセルフアップデート（`update`）**: リリースバイナリの SHA256SUMS と SSH 署名を内蔵公開鍵で検証してからバイナリを入れ替える安全な更新機構を備えています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 外部依存ゼロのローカル完結型 C++17 スタンドアロンランタイム。CLI（`say` / `voice` / `pull` / `update` / `options`）、標準入出力ワーカー（`worker`）、組み込み HTTP サーバー（`serve`）の 3 つのインターフェースから共通の `Synthesizer` パイプラインを呼び出す構成です。

```mermaid
graph TB
  subgraph Interface["インターフェース層"]
    CLI["CLI (say / voice / pull / update / options)"]
    Worker["JSON Lines Worker (speech.cpp互換)"]
    Serve["HTTP Server (/v1/audio/speech, SSE対応)"]
  end

  subgraph Pipeline["音声合成パイプライン (src/)"]
    Norm["テキスト正規化・文分割・トークナイザ (f32)"]
    Enc["Text / Caption / Speaker エンコーダ・Duration予測 (f32)"]
    DiT["RF-DiT 拡散サンプリング (int8 / bf16 / f32)"]
    Codec["DACVAE Codec デコーダ (通常版 / 蒸留版 w768・w384)"]
    Audio["内蔵音声エンコーダ (WAV / PCM / FLAC / MP3 / AAC / Opus)"]
  end

  subgraph Kernel["CPU命令セット別カーネル (src/kernels/)"]
    X86["x86: AMX / AVX-512 (VNNI・SKX) / AVX-VNNI / AVX2"]
    ARM["ARM: SME / i8mm / dotprod / NEON"]
    Plain["汎用フォールバック (plain)"]
  end

  CLI --> Norm
  Worker --> Norm
  Serve --> Norm
  Norm --> Enc
  Enc --> DiT
  DiT --> Codec
  Codec --> Audio
  DiT -.->|"行列積・Attention"| Kernel
  Codec -.->|"畳み込み・FFT・Upsample"| Kernel
```

* **主要コンポーネントとデータフロー**:
  * **GGUF ローダーとキャッシュ（`src/gguf.cpp`, `tools/models.cpp`）**: `speech.cpp` カタログでリビジョンと SHA-256 が固定ピン留めされた GGUF モデルを取得・検証します。既定では起動時に重みを計算しやすいレイアウトへパッキングしてメモリに保持し、速度を最優先します（`--low-memory` 指定時は段階ごとに読み込み・解放を実行）。
  * **精度制御（`--precision`）**: DiT と Codec の行列積には `int8`（既定・最速・ピークメモリ 0.9 GiB）、`bf16`（1.6 GiB）、`f32`（1.7 GiB）を選択できます。一方、計算負荷が数%にとどまり品質劣化に敏感なテキストエンコーダ、正規化層、活性化関数、Duration 予測は常に `f32` で計算されます。
  * **自前音声エンコーダ群（`src/audio/`）**: FFmpeg 等の外部ライブラリへの依存を排除するため、MP3、AAC-LC（ADTS）、Opus（CELT）、FLAC、WAV、24kHz ハーフバンドリサンプリング PCM のエンコーダをすべて C++ で自前実装しています。
* **特筆すべき要素技術**:
  * **CPU 命令セット自動ディスパッチと ISA 隔離**: 起動時に CPU 機能を検出し、x86 では `amx` → `avx512` → `avx512-vnni` → `avx512-skx` → `avx-vnni` → `avx2`、ARM では `sme` → `i8mm` → `dotprod` → `neon` の順に最適カーネルを選択します（未対応 CPU では `plain` へフォールバック）。各 ISA のコードは独立したオブジェクトファイルに隔離され、ビルド時の `tests/isa-audit.py` によって他カーネルへの命令リーク（SIGILL の原因）を自動検出しています。
  * **cgroup 対応スレッド制御**: 物理コア数を既定値としつつ、Linux の `cpu.max`（cgroup CPU 割り当て制限）を読み取って自動的にスレッド数を最適化します。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応 OS・CPU**: Linux x86-64 / arm64（glibc 2.34 以降）、macOS 11 以降の Apple シリコン Mac（Windows は WSL2 上の Linux 版を利用）
  * **ランタイム・アカウント**: Python、CUDA、アカウント登録、クレジットカード登録はいずれも不要。初回モデル取得時のみインターネット接続が必要（約 1.65〜2.85 GB）。
* **インストール/導入**:

  ```sh
  # 公式インストーラーによる導入（~/.local/bin/irodori-cpu に配置・署名検証付き）
  curl -fsSL https://raw.githubusercontent.com/nyosegawa/irodori-cpu/main/install.sh | sh
  ```

  ソースからビルドする場合は CMake 3.20 以上と C++17 コンパイラを用意し、`cmake -B build && cmake --build build -j` を実行します。

* **初期設定**:
  * モデルの事前取得（未取得の場合は `say` 等の実行時に自動ダウンロードされます）：

  ```sh
  irodori-cpu pull irodori-tts-v5-mf
  ```

* **クイックスタート**:

  ```sh
  # 1. 参照音声から再利用可能な voice file を作成
  irodori-cpu voice me.wav me.voice.gguf

  # 2. 作成した声で読み上げ（[笑い] は v5 の感情タグ）
  irodori-cpu say irodori-tts-v5-mf --voice me.voice.gguf --text "[笑い]明日の東京は晴れです。" -o out.wav

  # 3. 声と話し方を言葉で指定して合成（v5-Small または PDD4 を使用）
  irodori-cpu say irodori-tts-v5-pdd4 --voice none --voice-caption "落ち着いた低い男性の声" \
    --instructions "ゆっくり話す" --text "明日の東京は晴れです。" -o out.wav

  # 4. OpenAI 互換 API サーバーとして起動
  irodori-cpu serve irodori-tts-v5-mf
  ```

## **6. 特徴・強み (Pros)**

* **GPU 不要かつ圧倒的な CPU 実行速度**: AVX-512 / VNNI / AMX / AVX2 や Apple シリコン（SME2 等）の命令セットに特化した手書きカーネルと `int8` 量子化により、同じ CPU 環境の `speech.cpp` 比較で約 9.8 倍以上（`f32` 同士でも大幅高速、4 vCPU 環境で RTFx 11.9〜20.8）の生成速度を達成しています。
* **単一バイナリ・依存関係ゼロの運用性**: Python 環境構築や PyTorch / CUDA バージョン不整合、FFmpeg 等の外部ライブラリが一切不要で、Muse のような一時的な VM やコンテナ環境にも数秒で配備できます。
* **徹底した精度検証と再現性**: 公式 PyTorch 実装（`dump.py`）の各処理段階の出力と SNR（信号対雑音比）を自動照合するテストスイートを備え、さらに `qwen3-asr-1.7b` による文字誤り率（CER）測定（`int8` でも MF 1.16%、v5-Small 0.91%）で品質を担保しています。
* **エコシステム互換性**: `speech.cpp` とモデルディレクトリ・GGUF ファイル・`.voice.gguf`・`worker` プロトコルを共有でき、さらに OpenAI `/v1/audio/speech` API サーバー（`serve`）も標準搭載しているため既存ツールとの統合が容易です。

## **7. 弱み・注意点 (Cons)**

* **日本語専用モデルへの特化**: 対応している Irodori-TTS v5 系モデルは日本語音声合成に特化しており、英語や中国語など多言語の汎用音声合成には対応していません。
* **Windows ネイティブ非対応**: 公式リリースバイナリは Linux（x64 / arm64）および macOS（Apple シリコン）向けのみ提供されており、Windows 環境では WSL2 経由で Linux 版を利用する必要があります。
* **一部モデル・オプションの制約とリソース要件**: 既定の高速モデル `v5-Small-MF` は `--voice-caption`（言葉による声のデザイン）に非対応のため、声のデザインには `v5-Small` または `PDD4` を使う必要があります。また、`int8` 実行時でも約 0.9 GiB（`--low-memory` 時で約 432 MiB）の RAM を消費するため、超小型マイコン等では動作しません。
* **音声クローンに関する倫理的制限**: 基盤モデルである Irodori-TTS の利用規約により、本人の同意なく他者の声を模倣することや人を欺く目的での音声生成は禁止されています。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **オープンソース版 (Apache-2.0)** | 無料 | すべての機能（CLI / worker / serve / 各種量子化・最適化カーネル）を無制限に利用可能 |

* **課金体系**: 完全無料のオープンソースソフトウェア（コードは Apache License 2.0、モデル重みは MIT License）。クラウド API の従量課金は発生せず、自身のローカル PC やサーバーの電気代・VM 計算リソース費用のみで利用できます。
* **無料トライアル**: 該当なし（全機能が恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業**: 公開事例なし（2026年12月に公開されたばかりの OSS プロジェクトのため、特定企業の公式導入事例は未公開）。ただし、パーソナル AI エージェント「Muse」の VM 上での標準的な日本語音声合成手段としてリポジトリ内に専用スキル（`skills/irodori-cpu/SKILL.md`）が同梱され、多数の開発者や Muse ユーザーによる活用が広がっています。
* **導入事例**: Muse のエージェントにリポジトリ URL と読み上げ指示・録音 WAV を渡すことで、クラウド VM 内の `/home/hatch/irodori/` 領域へ永続的に声ファイルを保存し、会話応答や長文読み上げを行うユースケースが確立されています。
* **対象業界**: AI エージェント基盤、音声対話システム開発、個人開発・クリエイターツール、ローカル AI 研究・検証分野。

## **10. サポート体制**

* **ドキュメント**: 日本語・英語の `README.md` / `README.en.md` に加え、`docs/` 配下に `options.md`（全オプション解説）、`worker.md`（ワーカープロトコル仕様）、`serve.md`（OpenAI API 利用手順）、`accuracy.md`（公式実装との SNR 照合・CER ベンチマーク）、`ROADMAP.md`（設計方針）が極めて丁寧に整備されています。
* **コミュニティ**: GitHub リポジトリの Issues / Releases を中心に開発・フィードバックが行われており、AI エージェント向けのスキル定義（`skills/irodori-cpu/SKILL.md`）も公開されています。
* **公式サポート**: 個人開発の OSS プロジェクトであるため、有償のエンタープライズ SLA や電話・チャットサポートは提供されていません。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `irodori-cpu serve` により OpenAI Audio Speech API（`POST /v1/audio/speech`、`GET /v1/models`、`GET /health`）をローカル提供します。`--api-key-file` または環境変数による Bearer トークン認証（定数時間比較）や、`--model-alias tts-1=irodori-tts-v5-mf` による既存クライアント互換設定も可能です。
* **外部サービス・ツール連携**:
  * **Muse**: 専用スキル（`SKILL.md`）を通じて、録音からの声登録、言葉による5候補の声生成、長文読み上げをエージェントから自律実行可能。
  * **speech.cpp**: `worker` の JSON Lines プロトコル（v4）、GGUF モデルキャッシュディレクトリ、`.voice.gguf` ファイル形式を相互共有。
  * **OpenAI 公式 SDK / 各種クライアント**: Python `openai` ライブラリや `curl` 等の `base_url` を `http://127.0.0.1:8080/v1` に向けるだけで透過的に利用可能。
  * **Hugging Face Hub**: `irodori-cpu pull` により変換済み GGUF モデルを自動取得。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python / Node.js (OpenAI SDK)** | ◎ | `irodori-cpu serve` で OpenAI 互換エンドポイントを提供しており、接続先 URL の変更のみで即座に連携可能 | 既定ボイス名（`alloy` 等）は未登録だとエラーになるため `--add-voice` 等での登録が必要 |
| **AI エージェント基盤 (Muse / MCP 等)** | ◎ | `skills/irodori-cpu/SKILL.md` や `--json` オプション出力、JSON Lines `worker` を備えエージェント統合に最適化 | VM の CPU 制限が見えにくい環境では `--threads 2` 等の明示指定を推奨 |
| **Linux サーバー (x86-64 / arm64)** | ◎ | AVX-512 / AVX2 / ARM NEON・dotprod・i8mm カーネルと cgroup 対応により高効率に動作 | glibc 2.34 以降が必要 |
| **macOS (Apple シリコン)** | ◎ | v0.2.0 よりネイティブ対応し、M4 以降の SME2 を含む ARM カーネルで高速動作 | Intel Mac は公式バイナリ対象外（ソースビルドまたは x86 Linux 利用） |
| **Windows ネイティブ** | △ | WSL2 上の Linux バイナリとして問題なく利用可能 | Windows ネイティブの `.exe` バイナリは未提供 |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル CLI / `worker` 実行時は認証不要。`serve` コマンドは既定で `127.0.0.1` のみにバインドされ、`--api-key-file` 指定時は定数時間比較による `Authorization: Bearer` 認証を有効化できます（プロセス一覧 `ps` からの漏洩を防ぐためコマンドライン引数でのキー直接渡しを禁止する設計）。
* **データ管理**: 音声合成・ボイスクローン処理はすべてローカル CPU 上で完結し、入力テキストや参照音声が外部サーバーへ送信されることはありません。また、モデル取得時はピン留めされた SHA-256 ハッシュを検証し、セルフアップデート（`update`）やインストーラー（`install.sh`）では公開鍵指紋を用いた SSH 署名検証を行います。さらに子プロセス起動にはシェルを介さない `posix_spawn` を使用しコマンドインジェクションを防止しています。
* **準拠規格**: OSS ランタイムのため ISO27001・SOC2・ISMAP 等のクラウドサービス認証は該当しません（ライセンスは Apache License 2.0、同梱・利用モデルは MIT License）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Web GUI 自体は付属しませんが、CLI コマンド（`say` / `voice` / `serve` / `worker` / `options` / `pull` / `update`）は極めてシンプルかつ直感的で、日本語ドキュメントとエラーメッセージ（`invalid_argument` / `out_of_range` / `unsupported`）が整理されています。Muse 上では自然言語のチャット指示だけで裏側のセットアップから音声生成まで完結します。
* **学習コスト**: `curl | sh` の 1 行で導入でき、`say` コマンドだけでモデル自動取得から音声出力まで完了するため導入障壁は非常に低いです。`--precision` や `codec_decoder` などの高度な最適化オプションも `irodori-cpu options MODEL --json` で機械可読な一覧を確認できます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **用途別のモデル使い分け**: 普段の高速読み上げや登録済み音声での発話には `irodori-tts-v5-mf`（4ステップ）を使い、言葉による声質デザイン（`--voice-caption`）や長い文章の続きを正確に話させたい場合は `irodori-tts-v5-pdd4`（CER 5.61%）と蒸留デコーダー `--codec-decoder w768-48k` の組み合わせが最適です。
  * **声の永続化**: `--voice none` や `--voice-caption` のみではリクエストごとに声が変わるため、気に入った声が生成できたら `irodori-cpu voice` で `.voice.gguf` ファイルとして保存し、以後は同じ声で安定して複数文を生成します。
  * **コンテナ・仮想環境でのスレッド調整**: 物理コア数が見えにくい制限付き VM（Muse 等）では、`--threads 2` のように利用可能 CPU 数に合わせてスレッド数を抑えることでコンテキストスイッチを防ぎ高速化できます。
* **陥りやすい罠 (Antipatterns)**:
  * **1 度の生成で 60 秒を超える長文や続き音声を渡す**: 続き機能（Continuation）では前の音声と新しいテキストの合計が 60 秒を超えると古い音声が削られ、`original_text` との不整合から前の言葉を繰り返す現象が起きます。長文時は最後の数文だけを切り出して渡すことが推奨されます。
  * **PDD2 モデルで長い続きを生成する**: `irodori-tts-v5-pdd2` は高速（MF の約 1.3 倍）ですが、長い続き音声では言葉が崩れやすい（段落 CER 19.9%）ため、短い単発発話に用途を限定すべきです。
  * **同意のない他者の音声模倣**: Irodori-TTS の倫理規定に反する利用は避ける必要があります。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub リポジトリ（スター数 310 超・フォーク 30 超）、X (Twitter)、Zenn・Qiita・note 等の国内技術コミュニティおよび海外フォーラム
* **総合評価**: 該当なし（G2、Capterra、ITreview 等の BtoB レビューサイトへの登録なし）
* **ポジティブな評価**:
  * 「GPU なし・Python なしの CPU だけで Irodori-TTS が実時間より遥かに速く動くのは驚異的」というパフォーマンスと導入の手軽さに対する高い評価。
  * Muse のような GPU を持たないクラウド VM 上で、そのまま高品質な日本語音声合成や自分の声の登録が完結する実用性が注目されている。
  * 2026年12月公開直後から数日間で 300 以上の GitHub スターを獲得し、v0.2.0 での Apple シリコン・ARM 対応や OpenAI API 互換サーバー実装のスピード感が高く評価されている。
* **ネガティブな評価 / 改善要望**:
  * 日本語特化モデルのみが対象であるため、英語など他言語の読み上げ用途には別ツールが必要になる点。
  * Windows ネイティブバイナリが提供されておらず、WSL2 の導入が必要になる点。
  * 参照音声を用いない `voice_caption` での声の候補生成は、CPU 環境では数分程度の待ち時間が発生する場合がある点。
* **特徴的なユースケース**:
  * Muse エージェントへ自身の録音 WAV を渡してパーソナルボイスを登録し、日々のニュースや長文テキストの読み上げ音声を生成する活用。
  * `irodori-cpu` の C++ エンジンをベースにした WebAssembly（WASM）ブラウザ実行の実験的応用。

## **16. 直近半年のアップデート情報**

* **2026-12-17**: **v0.2.0** をリリース。Linux arm64 および macOS（Apple シリコン、M4 SME2 含む ARM カーネル）に対応。OpenAI 互換の `serve` コマンド（MP3/AAC/Opus/FLAC/WAV/PCM 自前エンコーダー・SSE ストリーミング・Bearer 認証）を追加。DeNA の PDD 蒸留モデル（`pdd4` / `pdd2`）および蒸留済みデコーダー（`w768-48k` / `w384-48k`）、x86 AVX2 カーネル、前の音声の続きを話す機能（Continuation）、`--parallel N` 同時合成に対応。
* **2026-12-14**: **v0.1.5 〜 v0.1.7** をリリース。AVX-512 カーネルおよび `int8` / `bf16` 量子化パスの最適化、スレッド制御・プロファイリング改善を実施。
* **2026-12-13**: **v0.1.2 〜 v0.1.4** をリリース。`irodori-cpu update` の SSH 署名検証機能および `install.sh` の署名チェック機構を導入。
* **2026-12-12**: **v0.1.0 〜 v0.1.1** を初回リリース。Linux x64 向けに GPU・Python 不要の Irodori-TTS v5-Small / v5-Small-MF 推論ランタイム、`say` / `worker` / `voice` / `pull` コマンドを公開。

(出典: [irodori-cpu Releases (GitHub)](https://github.com/nyosegawa/irodori-cpu/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (irodori-cpu) | Irodori-TTS (Original) | Irodori-TTS Distill | VoxCPM | ElevenLabs |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | CPU単体での高速推論 | ◎<br><small>int8でRTFx 11.9〜20.8達成</small> | ×<br><small>GPU/PyTorch環境が前提</small> | △<br><small>GPU向け最適化が主体</small> | △<br><small>GPU推論が前提</small> | ◎<br><small>クラウドAPIで高速生成</small> |
| **基本機能** | 日本語品質・漢字読み | ◎<br><small>v5系モデルでCER 0.9〜1.9%</small> | ◎<br><small>最高水準の日本語自然度</small> | ◎<br><small>v5-PDD4で文CER 0.73%</small> | ◯<br><small>30言語対応の一部として対応</small> | ◎<br><small>非常に高い自然さ</small> |
| **カテゴリ特定** | ボイスクローン・スタイル制御 | ◎<br><small>.voice.gguf・caption・タグ対応</small> | ◎<br><small>参照音声・絵文字/タグ制御</small> | ◎<br><small>PDD4でcaption・タグ対応</small> | ◎<br><small>ゼロショット・自然言語記述</small> | ◎<br><small>高精度クローン・指示対応</small> |
| **非機能要件** | 多言語対応 | ×<br><small>日本語専用</small> | ×<br><small>日本語専用</small> | ×<br><small>日本語専用</small> | ◎<br><small>30言語に対応</small> | ◎<br><small>多言語対応</small> |
| **非機能要件** | 単一バイナリ・依存ゼロ | ◎<br><small>C++17単一バイナリ・OSS</small> | ×<br><small>Python/PyTorch環境が必要</small> | ×<br><small>Python/上流パッチが必要</small> | ×<br><small>Python環境が必要</small> | -<br><small>クラウドSaaS提供</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **本ツール (irodori-cpu)** | GPU・Python 不要の Irodori-TTS v5 向け C++17 高速 CPU ランタイム | CPU のみで実時間超えの高速生成、単一バイナリ、OpenAI 互換 API・Muse 統合 | 日本語専用、Windows ネイティブ非対応 | GPU なし環境（VM・Mac・CPU サーバー）で高品質な日本語 TTS をローカル運用したい場合 |
| **Irodori-TTS (Original)** | Aratako 氏開発の RF-DiT ベース日本語 TTS 本体 | ファインチューニング（LoRA）や学習機能、40ステップの最高峰品質 | Python / CUDA GPU 環境の構築が必要 | 独自データセットでのモデル学習・ファインチューニングを行う場合 |
| **Irodori-TTS Distill** | DeNA AI による PDD 蒸留版（2/4ステップ）モデル群 | GPU 上で元モデル比最大 11 倍超の超低遅延推論、MIT ライセンス | PyTorch ランタイムへのパッチ差し替えが必要 | GPU サーバー上で極限まで低遅延な PyTorch 推論を行いたい場合 |
| **VoxCPM** | OpenBMB 開発のトークナイザーフリー多言語 TTS | 30 言語対応、48kHz 出力、Apache-2.0 ライセンス | 日本語特化の漢字読み精度や CPU 実行速度では特化型に譲る | 多言語混在の音声合成をローカル GPU 環境で行いたい場合 |
| **ElevenLabs** | 業界最高峰の商用音声・メディア生成クラウド | インフラ管理不要で最高品質の多言語音声・効果音 API を利用可能 | 従量課金コストとクラウドへのデータ送信制約 | コストやローカル完結性よりも、管理不要の多言語商用 API を優先する場合 |

## **18. 総評**

* **総合的な評価**:
  irodori-cpu は、高品質な日本語 TTS モデルとして評価の高い Irodori-TTS（および DeNA 蒸留版 PDD モデル）を、「GPU・Python・CUDA 不要の単一 C++ バイナリ」へと昇華させた極めて実用性の高いランタイムです。x86・ARM 双方の最新 CPU 命令セットを徹底的に引き出す最適化カーネルと、外部ライブラリを一切使わない音声エンコーダ群・OpenAI 互換 API サーバー・署名検証付きアップデートを備えており、ローカル AI エージェント（Muse 等）や CPU サーバーにおける日本語音声合成の実用解となっています。
* **推奨されるチームやプロジェクト**:
  * GPU を搭載していないクラウド VM・AI エージェント環境（Muse 等）で、高品質な日本語読み上げやボイスクローニングを実装したい開発チーム。
  * API 課金や外部へのデータ送信を避けつつ、既存の OpenAI TTS クライアントをそのままローカル TTS サーバーへ切り替えたいプロジェクト。
* **選択時のポイント**:
  日本語以外の多言語読み上げや Windows ネイティブ実行が必須の場合は他ツール（OmniVoice や ElevenLabs、WSL2 利用など）の検討が必要ですが、Linux または Apple シリコン Mac 上で日本語音声合成を行う場合は、まず `irodori-cpu` と既定の `irodori-tts-v5-mf`（声のデザインが必要な場合は `irodori-tts-v5-pdd4`）を試用することを強く推奨します。
