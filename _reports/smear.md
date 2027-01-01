---
title: smear 調査レポート
tool_name: smear
tool_reading: スミア
category: 動画生成/マルチメディア処理
developer: alecharmon
official_site: https://github.com/alecharmon/smear
date: '2027-01-01'
last_updated: '2027-01-01'
tags:
  - オープンソース
  - 開発者ツール
  - CLI
  - 自動化
  - エージェント
description: Blood言語で実装されたmacOS・Linux向けのFFmpeg/FFprobe互換オープンソース・メディアツールキット（未対応コマンドは既存FFmpegへ自動フォールバック）
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - 動画制作者
    - AIエージェント開発者
  latest_highlight: 2026年12月30日にv0.1.0を公開し、12月31日に無音検出(silencedetect)や画像シーケンス対応などの互換性PRを連続マージ
  update_frequency: 高
evaluation:
  score: 76
  base_score: 70
  plus_points:
    - point: 5
      reason: MITライセンスの完全無料OSSで、FFmpegライセンスの複雑性を抑えつつネイティブ実装を利用可能
    - point: 4
      reason: FFmpeg互換CLIと自動フォールバック設計により既存ワークフローを壊さずに段階的導入できる
    - point: 3
      reason: AIエージェント向けスキル(smear --skill)を同梱し、自動化ワークフローとの親和性が高い
    - point: 2
      reason: 公開直後から活発な開発・PRマージが行われており、Windows対応なども進行中
  minus_points:
    - point: -5
      reason: 公開直後（v0.1.0）のため実績・サードパーティレビューが少なく、一部フォーマットはFFmpeg依存
    - point: -3
      reason: 公式ドキュメント・CLIともに日本語非対応で、Linux/macOS（Apple silicon）が主な対象
  summary: FFmpegへの自動フォールバックとMITライセンスの独自実装を両立した次世代メディアCLIで、開発者・AIエージェント向けの段階的移行先として注目される
links:
  github: https://github.com/alecharmon/smear
  documentation: https://github.com/alecharmon/smear/blob/main/docs/README.md
relationships:
  related_tools:
    - FFmpeg
    - yt-dlp
    - ffmpeg-skill
---

# **smear 調査レポート**

## **1. 基本情報**

* **ツール名**: smear
* **ツールの読み方**: スミア
* **開発元**: alecharmon（オープンソースコミュニティ）
* **公式サイト**: [https://github.com/alecharmon/smear](https://github.com/alecharmon/smear)
* **関連リンク**:
  * GitHub: [https://github.com/alecharmon/smear](https://github.com/alecharmon/smear)
  * ドキュメント: [https://github.com/alecharmon/smear/blob/main/docs/README.md](https://github.com/alecharmon/smear/blob/main/docs/README.md)
* **カテゴリ**: 動画生成/マルチメディア処理
* **概要**: smearは、メモリ安全なシステムプログラミング言語「[Blood](https://github.com/anomalyco/blood)」で実装された、macOSおよびLinux向けのオープンソース・メディアツールキットです。使い慣れたFFmpeg/FFprobe互換のコマンドライン引数をそのまま受け付け、動画のトリミング、コンテナ変換、音声抽出、サムネイル作成、エンコードなどの日常的な処理をネイティブ実装で高速に行います。smearが単独で処理できない複雑なコマンドや未対応フォーマットに遭遇した場合は、インストール済みのFFmpeg/FFprobeへ自動的にフォールバックして処理を継続します。

## **2. 目的と主な利用シーン**

* **解決する課題**: FFmpegの巨大な機能セットやLGPL/GPLライセンス管理の煩雑さを抑えつつ、日常的なメディア変換・解析処理においてシンプルで軽量・安全に動作するドロップイン互換ツールを提供すること。また、既存のスクリプトやアプリケーションを書き換えることなく、ネイティブ処理とFFmpegフォールバックを透過的に組み合わせること。
* **想定利用者**: ソフトウェア開発者、バックエンド/メディア処理エンジニア、動画制作者、AIエージェント・自動化ワークフロー開発者。
* **利用シーン**:
  * 既存スクリプトの `ffmpeg` / `ffprobe` 呼び出し互換を保ったまま、動画のトリミング（`-c copy`）、コンテナ変換（MKV⇔MP4）、音声トラック抽出（AAC/Opus等）を実行する日常処理
  * `yt-dlp` の `--ffmpeg-location` にシンボリックリンク経由で渡し、ダウンロードした映像・音声のマージやOpus抽出を透過的に処理するワークフロー
  * 同梱のAgent Skill（`smear --skill`）をAIコーディングエージェントへ読み込み、入力の事前検査（`smear-probe`）から変換・出力検証までを自律的に実行するメディア自動化
  * Apple silicon Mac（Metal / VideoToolbox）やNVIDIA GPU（CUDA / NVDEC / NVENC）の専用ツールを用いた、HDRからSDRへの変換、フレーム補間（スローモーション生成）、ノイズ低減

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー・AIエージェント"]
    A["FFmpeg互換コマンドを実行 (SMEAR_SAY=1等)"]
    F["出力メディア・stderrの実行元ログを確認"]
  end
  subgraph Smear["smear / smear-probe CLI"]
    B["引数・入力ストリーム・出力形式を解析"]
    C["ルーティング判定 (rules.blood / SMEAR_USE)"]
    D["Bloodネイティブ処理を実行 (done by smear)"]
  end
  subgraph Fallback["システム既存FFmpeg / FFprobe"]
    E["未対応コマンドをそのまま委譲実行 (ffmpeg does it)"]
  end
  A --> B
  B --> C
  C -->|"ネイティブ対応"| D
  C -->|"未対応・FFmpeg優先"| E
  D --> F
  E --> F
```

* **代表的な流れ**: ユーザーまたはAIエージェントが通常のFFmpeg/FFprobe形式でコマンドを実行すると、smearが入力ストリームとオプションを解析してルーティングルールに基づき処理先を判定します。ネイティブ対応の操作はBlood製の独自ライブラリ群で直接完了し、未対応の操作やFFmpeg優先指定のある処理のみ既存のFFmpeg/FFprobeへ元の引数のまま委譲されます。

## **3. 主要機能**

* **FFmpeg互換CLI（`smear`）**: 動画の切り出し（`-ss` / `-t` / `-sseof`）、コンテナ変換（`-c copy`）、音声抽出（`-vn -c:a copy` / WAVダウンミックス）、リサイズ（`-vf scale=...`）、画像変換・クロップ・反転・パディングなど日常的なFFmpegオプションに対応しています。
* **FFprobe互換CLI（`smear-probe`）**: 同一バイナリを `smear-probe` という名前で起動することでプローブモードに切り替わり、MP4/MOV/MKV/WebM/WAV/FLAC/MP3/Opusのストリーム、フォーマット、チャプター、パケット、メタデータ、およびJPEG/PNGサイズをJSON/CSV/デフォルト形式で出力します。
* **自動フォールバックと透過的ルーティング**: `dropin/rules.blood` に定義されたルールに基づき、未対応のフォーマットやオプションを検出した場合は元の引数をそのままシステムFFmpeg/FFprobeに引き渡します。`SMEAR_SAY=1`（または `-smear_say`）で標準エラー出力に `done by smear` / `ffmpeg does it` の判定理由を表示できます。
* **多様なコンテナ・コーデックのネイティブ実装**: MP4/MOV、Matroska/WebM、HLS/MPEG-TS、字幕（SRT/WebVTT/ASS）に加え、H.264/HEVC/VP9/AV1のデコード・エンコード、ProRes/FFV1、AAC/MP3/FLAC/Opus/Vorbis/AC-3/DTS、JPEG/WebP/GIFなどの個別ライブラリ（`libs/*`）をBloodで内包しています。
* **画像シーケンスから動画へのエンコード**: 連番のPNG（RGB/RGBA）またはJPEG画像（`-framerate` / `-start_number`）からH.264 MP4を生成でき、モノラル/ステレオPCM音声（WAV）との多重化にも対応しています。
* **音声処理・無音検出・ラウドネス正規化**: リサンプリング、音量調整（定数ゲイン）、モノラル/ステレオのシングルパス `loudnorm`、および全サンプルを走査せずに無音区間を探索する `silencedetect` に対応しています。
* **AIエージェント向けスキル同梱**: `smear --skill` でオフライン表示でき、`npx skills add alecharmon/smear --skill smear` でも導入可能な `.agents/skills/smear/SKILL.md` を提供し、エージェントによるコマンド選定・実行元検証・出力確認の作法を標準化しています。
* **リモートHTTP/HTTPS入力とライブ系ツール**: バイトレンジ要求を用いたリモートファイル読み取りやセグメント化されたプレイリスト（HLS）の処理に対応します（LinuxのHTTPSにはOpenSSL 3を使用する同梱ヘルパー `smear-tls` を利用）。
* **GPU専用パイプライン（別ビルド）**: Apple silicon向けにMetal・VideoToolboxを用いたフレームレート変換/補間（`--fps` / `--slow`）・HDR→SDR変換・オーバーレイを行うMac GPU版と、NVIDIA GPU向けにCUDA・NVDEC・NVENCを用いたNon-local meansノイズ低減・HDR→SDR変換を行う `bbnvidia` を備えています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカル完結のシングルバイナリ（マルチコール形式）＋外部フォールバック構成です。クラウドサービスや常駐サーバーを必要とせず、実行ファイル名（`smear` または `smear-probe` / `ffprobe` シンボリックリンク）によって動作モードを切り替えます。
* **主要コンポーネントとデータフロー**:
  * **CLIフロントエンド（`dropin/`）**: FFmpeg互換のコマンドライン引数をパースし、入力ファイルのコンテナ・ストリーム特性・出力指定を検査します。
  * **ルーティングエンジン（`dropin/rules.blood`）**: 環境変数 `SMEAR_USE`（`best` / `ours` / `ffmpeg`）とルールテーブルを参照し、ネイティブ実行かFFmpeg委譲かを決定します。診断メッセージは標準出力のメディアデータと分離して標準エラー出力に出力します。
  * **プローブエンジン（`probe/`）**: 既存 `ffprobe` のバイナリ内容（ELF / 64-bit Mach-O）を実行せずに検査し、FFprobe 6.1互換、または認識された9.0.x / 9.1互換のJSON/CSV出力レイアウトを再現します。
  * **メディアライブラリ群（`libs/`）**: コンテナ（`mp4`, `mkv`, `hls`, `net`）、動画コーデック（`h264`, `hevc`, `vp9`, `av1`, `prores`, `ffv1`）、音声コーデック（`aac`, `mp3`, `opus`, `flac`, `vorbis`, `ac3`, `dts`）、画像・フィルタ（`scale`, `edit`, `titles`, `subs`, `frames`, `gif`, `jpeg`, `webp`, `thumbs`）を独立パッケージとして管理し、個別CLI（`bbmp4`, `bbh264enc`, `bbnvidia` 等）としてもビルド可能です。
* **特筆すべき要素技術**:
  * **Blood 0.0.25**: ネイティブコンパイルにより高速に動作するシステム言語で、ワークスペース構成（`workspace.blood` / `package.blood`）で全ライブラリを統合しています。
  * **OpenSSL 3 TLSヘルパー（`smear-tls`）**: LinuxでHTTPS入力をネイティブ処理するため、本体とは別バイナリでOpenSSL 3連携を分離しています。ヘルパーがない場合はFFmpegにフォールバックします。
  * **ハードウェアパイプライン**: Mac GPU版は `native/kernels.metal` と `VTFrameRateConversion` を並列セッションで駆動し、NVIDIA版（`bbnvidia`）はキーフレーム分割した各パートを独立スレッドでNVDEC→CUDAカーネル→NVENCへ通して画像をGPUメモリ外へ出さずに処理します。

```mermaid
flowchart TD
  Input["入力: CLI引数・メディアファイル / URL"] --> Mode{"実行ファイル名判定"}
  Mode -->|"smear"| Parser["引数・入力ストリーム解析 (dropin)"]
  Mode -->|"smear-probe / ffprobe"| Probe["プローブ解析・出力レイアウト判定 (probe)"]

  Parser --> Policy{"SMEAR_USE / rules.blood"}
  Probe --> ProbeCheck{"ネイティブ対応クエリ?"}

  Policy -->|"ネイティブ実行"| Libs["Bloodメディアライブラリ群 (libs/*)"]
  Policy -->|"HTTPS取得 (Linux)"| TLS["smear-tls (OpenSSL 3)"]
  TLS --> Libs
  Policy -->|"未対応 / FFmpeg優先"| FFmpeg["システムFFmpeg (SMEAR_FFMPEG)"]

  ProbeCheck -->|"はい (6.1 / 9.0.x / 9.1互換)"| ProbeOut["JSON / CSV / テキスト出力"]
  ProbeCheck -->|"いいえ"| FFprobe["システムFFprobe (SMEAR_FFPROBE)"]

  subgraph Native_Libs["主要ネイティブライブラリ (libs/*)"]
    Containers["コンテナ: mp4 / mkv / hls / net"]
    Video["動画: h264 / hevc / vp9 / av1 / prores / ffv1"]
    Audio["音声: aac / mp3 / opus / flac / vorbis / ac3 / dts"]
    Img["画像・編集: scale / edit / jpeg / webp / gif / subs"]
  end

  Libs --> Output["出力ファイル / 標準出力"]
  FFmpeg --> Output
  Libs -.->|"処理委譲なし"| Native_Libs
  ProbeOut --> Result["解析結果 (stdout)"]
  FFprobe --> Result
  Policy -.->|"SMEAR_SAY=1"| Log["実行元トレース (stderr)"]
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS / CPU**: macOS 15以降（Apple silicon）、またはLinux x86-64（AVX2対応・glibc 2.34以降）。LinuxでHTTPS入力を使う場合はOpenSSL 3が必要。
  * **フォールバック環境**: 既存のFFmpegおよびFFprobeをPATH上にインストールしておくことを推奨（未対応コマンドの委譲・比較検証用）。
  * **ソースビルド時**: Blood 0.0.25 コンパイラツールキットが必要。Mac GPU版のビルド時はXcodeおよびMetal toolchain（`xcodebuild -downloadComponent MetalToolchain`）が必要。
  * **アカウント登録**: 不要（クレジットカード登録も不要）。
* **インストール/導入**:
  * Homebrewを使う場合（macOS Apple silicon / Linux x86-64）:

    ```bash
    brew tap alecharmon/smear https://github.com/alecharmon/smear.git
    brew install alecharmon/smear/smear
    ```

  * LinuxでHomebrewを使わない場合（`~/.local/bin` へ導入）:

    ```bash
    base=https://github.com/alecharmon/smear/releases/download/v0.1.0
    file=smear-linux-x86_64.tar.gz
    curl -fLO "$base/$file"
    curl -fLO "$base/$file.sha256"
    sha256sum -c "$file.sha256" &&
      tar -xzf "$file" &&
      ./smear-linux-x86_64/install.sh
    export PATH="$HOME/.local/bin:$PATH"
    ```

  * ソースコードからビルドする場合:

    ```bash
    git clone https://github.com/alecharmon/smear.git
    cd smear
    mkdir -p build
    blood build dropin --release -o build/smear
    ln -s smear build/smear-probe
    export PATH="$PWD/build:$PATH"
    ```

* **初期設定**:
  * 必須の設定ファイルやAPIキーは不要です。既存の `ffmpeg` と `ffprobe` は上書きされません。
  * 必要に応じて以下の環境変数で動作を制御できます。
    * `SMEAR_SAY=1`: 実行元（`done by smear` または `ffmpeg does it`）をstderrに表示。
    * `SMEAR_USE=best|ours|ffmpeg`: ルーティング方針を切替（デフォルトは `best`）。
    * `SMEAR_FFMPEG` / `SMEAR_FFPROBE`: フォールバック先のバイナリパスを明示指定。
* **クイックスタート**:

  ```bash
  # 再エンコードなしで10秒間トリミングし、どちらが処理したか確認
  SMEAR_SAY=1 smear -ss 10 -i input.mp4 -t 10 -c copy clip.mp4

  # 動画からAAC音声トラックを無劣化抽出
  smear -i input.mp4 -vn -c:a copy audio.m4a

  # ストリーム情報をJSONで取得
  smear-probe -show_streams -of json clip.mp4

  # AIエージェント向けスキル定義を表示
  smear --skill
  ```

## **6. 特徴・強み (Pros)**

* **既存ワークフローを壊さない安全なドロップイン設計**: FFmpeg互換のCLIを採用し、未対応コマンドや品質・互換性差が出やすいエンコード（デフォルト設定でのMP3/Opusなど）を自動的にシステムFFmpegへ委譲するため、移行リスクが極めて低い。
* **MITライセンスの独自実装基盤**: コアのコードベースがMITライセンスで提供されており（RFC 6716 Opus / RFC 6386 WebPのサードパーティ通知を明記）、GPL/LGPLが混在するFFmpeg本体と比較してコード監査や独自組み込みの見通しが良い。
* **実行元の可視化と検証容易性**: `SMEAR_SAY=1` でネイティブ処理かフォールバックかを即座に確認でき、`probe/tools/check_layout.py` のようなバイト単位の互換性比較スクリプトも備えている。
* **AIエージェント時代を見据えたネイティブ対応**: オフライン参照可能なAgent Skill（`smear --skill`）を本体に同梱しており、AIエージェントがコマンド選択・実行元判定・結果検証を正しく行うための指示書が整備されている。
* **モジュール化されたライブラリ群**: `libs/` 配下にコンテナ・コーデック・画像処理・GPU処理が個別のBloodパッケージとして分離されており、`bbmp4` や `bbh264enc`、`bbnvidia` のように用途別の単独ツールとしてもビルド・利用できる。

## **7. 弱み・注意点 (Cons)**

* **v0.1.0公開直後の初期成熟度**: 2026年12月30日に公開リリースされたばかりの新規プロジェクトであり、エッジケースでの挙動差（Issue報告されたMKVフレーム選択位置や大文字拡張子シーケンス等）が継続的に修正されている段階。
* **完全なFFmpeg代替ではない**: デフォルトポリシーではMP3やOpusのエンコード、複雑なフィルタグラフ、一部コーデック・ビットレート指定などは既存FFmpegに委譲されるため、完全独立で全機能を使えるわけではない。
* **対応プラットフォームの制約**: 公式リリースはApple siliconのmacOS 15以降とLinux x86-64（AVX2・glibc 2.34以降）に限られており、Windowsネイティブ対応は執筆時点ではオープンPR（#68）で開発中。また、`smear-probe` のネイティブJSON/CSV出力は通常のローカルMP4/MOV（特定プロファイル）など対象範囲が限定される。
* **日本語対応の状況**: リポジトリ、ドキュメント、CLIヘルプ・診断メッセージ、Agent Skillはいずれも英語のみで、日本語UI・日本語ドキュメント・日本語サポートは提供されていない。
* **ハードウェアパイプラインの分離**: Apple siliconのMetal/VideoToolbox機能（フレーム補間・HDR→SDR等）やNVIDIA CUDA機能（`bbnvidia`）は通常のFFmpeg互換CLIビルドとは別のビルド手順が必要で、入力形式や色空間（HLG非対応など）に制限がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（MITライセンス）** | 無料 | 全機能・ソースコード・Homebrew/Linuxリリースアーカイブ・Agent Skill・Mac/NVIDIA GPUツールを無料で利用可能 |

* **課金体系**: 完全無料・オープンソース（MITライセンス）。有料プランや商用サブスクリプションは存在しない。
* **無料トライアル**: 該当なし（全機能を制限なく無料利用可能）。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月30日に公開された新規オープンソースプロジェクトのため、企業ごとの公式導入事例は公開されていない。
* **導入事例**: 公式リポジトリのドキュメントでは、`yt-dlp` との連携による動画・音声ダウンロード時のマージ/Opus抽出や、`smear --skill` を用いたAIエージェントからの自律的なメディア検査・トリミング・サムネイル抽出が代表的な活用パターンとして紹介されている。
* **対象業界**: メディア処理基盤を開発するソフトウェア企業、動画・音声配信ツール利用者、AIエージェント・CLI自動化を進める個人開発者やスタートアップ。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリの `docs/` 配下に充実した英語ドキュメント（コマンドガイド `everyday.md`、ルーティング解説 `dropin.md`、プローブ仕様 `ffprobe.md`、全ツール一覧 `tools.md`、各コーデック/コンテナ個別ドキュメント、`yt-dlp.md`、`mac-gpu.md`、`nvidia.md`）が整備されている。
* **コミュニティ**: [GitHub Issues / Pull Requests](https://github.com/alecharmon/smear/issues) を中心に活発な開発・バグ報告・コントリビューションが行われている（公開2日間でスター363、フォーク20、Issue/PR 44件以上）。専用のDiscordやSlack等の公式フォーラムはREADME上では案内されていない。
* **公式サポート**: 商用サポート窓口やSLAは提供されていない。不具合報告や質問はGitHub Issues（英語）で受け付けられている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST APIやクラウドサービスではなくローカルCLI・ライブラリ群として提供される。Blood言語で開発する場合は `libs/*` の各パッケージ（`mp4`, `mkv`, `h264`, `aac`, `opus` 等）をワークスペース内で直接インポートして利用できる。
* **外部サービス連携**:
  * **FFmpeg / FFprobe**: 未対応コマンドやエンコード処理の自動フォールバック先としてシームレスに連携。
  * **yt-dlp**: 一時ディレクトリに `ffmpeg`/`ffprobe` のシンボリックリンクを作成し、`--ffmpeg-location` で指定することで透過的に連携可能。
  * **Skills CLI（`vercel-labs/skills`）**: `npx skills add alecharmon/smear --skill smear` によるAIエージェントスキル配布に対応。
  * **Homebrew**: カスタムTap（`alecharmon/smear`）経由でのmacOS/Linuxインストールに対応。
  * **OpenSSL 3**: LinuxでのHTTPS入力処理（`smear-tls`）で利用。
  * **Apple Metal / VideoToolbox・NVIDIA CUDA / NVDEC / NVENC**: 各専用GPUビルド（Mac GPUツール / `bbnvidia`）で連携。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Blood (0.0.25)** | ◎ | リポジトリ自体がBloodパッケージ群で構成され、`libs/*` をネイティブ利用可能 | 言語自体が新しくエコシステムは発展途上 |
| **シェル / CI・CD自動化 (Linux/macOS)** | ◯ | 単一バイナリと環境変数（`SMEAR_SAY`, `SMEAR_USE`）で既存スクリプトへ容易に組込可能 | LinuxはAVX2・glibc 2.34以降が必要 |
| **AIエージェント / LLMツールチェーン** | ◎ | `smear --skill` を同梱し、出力検証やフォールバック判定の指示が標準化されている | MCPサーバーとしての公式提供はない |
| **Python / Node.js / Go 等** | ◯ | `subprocess` / `child_process` 経由でFFmpeg互換CLIとして呼び出し可能 | 言語別の公式SDKは未提供（CLI実行が前提） |
| **Windows環境** | △ | リリースv0.1.0時点ではネイティブ非対応 | オープンPR #68 でWindows対応が進行中 |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル実行型CLIツールのため、アカウント認証、SSO、2段階認証、APIキー管理は不要。
* **データ管理**: すべてのメディア変換・解析処理はローカルマシン上で完結し、テレメトリ送信や外部クラウドへのデータアップロードは行われない（リモートURLを入力として指定した場合のみ該当サーバーへアクセス）。Linux版のリリースアーカイブにはSHA-256チェックサムファイル（`.sha256`）が添付され、macOSのHomebrewバイナリはad hoc署名されている。LinuxでHTTPSをネイティブ処理する際はOpenSSL 3を利用する `smear-tls` を使用する。
* **準拠規格**: 個人/OSSプロジェクトのためISO27001、SOC2、ISMAP等のエンタープライズ認証は取得していない（公式サイト上で公開されていない）。ライセンスはMIT（一部コンポーネントにRFC 6716 / RFC 6386のBSD系条項あり）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: GUIを持たない純粋なCLIツールだが、FFmpeg/FFprobe互換のコマンド体系を採用しているため、既存のFFmpegユーザーは操作体系を学び直す必要がない。`SMEAR_SAY=1` によるバックエンド判定ログは標準出力（メディアデータ）と分離して標準エラー出力に出されるため、パイプ処理でも安全に利用できる。
* **学習コスト**: 既存のFFmpeg経験者であれば導入当日から利用可能。`docs/everyday.md` に日常用途のレシピがまとめられており、初心者やAIエージェントでも `smear --skill` を参照することで迷いにくい。一方、GPU専用ビルド（Mac GPU / `bbnvidia`）やBloodソースビルド・個別 `bb*` ツールの活用には中級以上のCLI知識を要する。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **必ず `SMEAR_SAY=1` でルーティングを確認する**: ベンチマークやネイティブ動作検証を行う際は、`done by smear`（ネイティブ実行）と `ffmpeg does it`（フォールバック）を判別し、委譲された処理をネイティブ高速化の結果に混同しない。
  * **作業前に `smear-probe` でストリーム構造を確認する**: 複数トラックを含む動画から音声を抽出・コピーする際は、事前に `-show_entries` でコーデックやインデックスを確認し、`-map` で明示的に選択する。
  * **元の入力ファイルと別の出力パスを指定する**: 安全のため新規出力ファイル名を使用し、クォートでパスを保護する。
  * **`yt-dlp` 連携時は専用の一時ディレクトリにリンクする**: システム全体の `ffmpeg` / `ffprobe` を上書きせず、`--ffmpeg-location` で対象アプリのみに限定適用する。
* **陥りやすい罠 (Antipatterns)**:
  * **システム標準の `ffmpeg` を無検証で置き換える**: v0.1.0時点ではエッジケースや未対応オプションがあるため、既存コマンドを残したまま `smear` として導入するか、アプリ単位で段階適用するのが推奨される。
  * **`-c copy` でフレーム単位の正確なカットを期待する**: ストリームコピーは近くのキーフレーム位置から開始されるため、フレーム精度が必要な場合は再エンコードして先頭フレームを確認する。
  * **`SMEAR_USE=ours` で完全ネイティブ実行を過信する**: オプションの独自エンコーダーを有効化しても、未対応の組み合わせでは引き続きFFmpegにフォールバックする場合がある。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreview、GitHub Issues/PR、Web検索結果。G2、Capterra、ITreviewには公開直後のためレビュー登録なし。
* **総合評価**: レビューサイト上の平均スコアなし（GitHubスター363・フォーク20、2027年1月1日時点）。
* **ポジティブな評価**:
  * Blood言語のネイティブコーデックライブラリを活用し、日常的なメディア処理でFFmpegと同じCLI構文がそのまま使える手軽さが開発者コミュニティで紹介動画等を通じて注目されている。
  * 未対応のコマンドやフォーマットに遭遇しても自動的に既存FFmpegへフォールバックし、ワークフローを止めない現実的な設計が評価されている。
  * 公開から2日以内に外部コントリビューターによるPR（`silencedetect`、PNGシーケンスのCRF指定、スチールのスケール式など）が複数マージされており、開発の勢いが強い。
* **ネガティブな評価 / 改善要望**:
  * Windows x86_64プラットフォームへのネイティブ対応を求めるIssue（#67）が立っており、対応PR（#68）で開発中となっている。
  * macOSでの大文字拡張子（`.PNG`）連番画像の欠落（#71）や、MKVからフレーム・GIFを抽出した際の1フレームずれ（#75）など、FFmpegとの細かな互換性差異が報告されている。
  * AACに対する `silencedetect` 実行時のストリーム情報出力の欠落（#72）など、標準出力・診断レポートの互換性改善要望が挙がっている。
* **特徴的なユースケース**:
  * AIコーディングエージェントに同梱スキル（`.agents/skills/smear/SKILL.md`）を読み込ませ、FFmpegコマンドの実行元トレースを確認しながら安全にトリミングや音声抽出・検証を自動化する用途。

## **16. 直近半年のアップデート情報**

* **2026-12-31**: 互換性改善PRを連続マージ（`#48` 音声抽出・WAV出力の拡張、`#47` 静止画リサイズ/色差アライメント、`#46` 画像シーケンスのタイムベース保持、`#45` 無音検出テスト・Vorbis境界維持、`#44` 外部コントリビューターによる `silencedetect` 実装、`#39` 静止画スケール式、`#38` PNGシーケンスCRF対応）。
* **2026-12-30**: 初回公開リリース **v0.1.0** を公開。FFmpeg互換CLI、プローブ互換CLI（`smear-probe`）、オフラインAgent Skill、Homebrew tapおよびLinux x86-64リリースアーカイブ（SHA-256チェックサム付き）を提供開始。

（出典: [GitHub Releases](https://github.com/alecharmon/smear/releases) / [コミット履歴](https://github.com/alecharmon/smear/commits/main)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | smear | FFmpeg | HandBrake | GStreamer |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 動画・音声の変換 / トリミング | ◯<br><small>ネイティブ＋FFmpeg委譲</small> | ◎<br><small>事実上の標準</small> | ◯<br><small>トランスコード特化</small> | ◯<br><small>パイプライン構築型</small> |
| **基本機能** | メタデータ検査（Probe） | ◯<br><small>smear-probe（一部限定）</small> | ◎<br><small>ffprobeで網羅対応</small> | △<br><small>スキャン情報のみ</small> | △<br><small>gst-discoverer等</small> |
| **互換性・導入** | FFmpeg CLI互換性 | ◎<br><small>自動フォールバック内蔵</small> | ◎<br><small>本家</small> | ×<br><small>独自CLI/GUI</small> | ×<br><small>独自パイプライン記法</small> |
| **開発者・AI対応** | AIエージェントスキル同梱 | ◎<br><small>smear --skillを標準同梱</small> | ×<br><small>非同梱（別ツール依存）</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **成熟度・対応環境** | クロスプラットフォーム（Win含む） | △<br><small>Linux/macOS（WinはPR開発中）</small> | ◎<br><small>全主要OS対応</small> | ◎<br><small>Win/macOS/Linux</small> | ◎<br><small>全主要OS対応</small> |
| **ライセンス** | ライセンスの扱いやすさ | ◎<br><small>MIT（一部RFC BSD系）</small> | △<br><small>LGPL/GPL/nonfree混在</small> | △<br><small>GPLv2</small> | ◯<br><small>LGPLv2.1+</small> |
| **GPU・高度処理** | ハードウェアアクセラレーション | ◯<br><small>別ビルドでMetal/CUDA対応</small> | ◎<br><small>NVENC/Vulkan/QSV等網羅</small> | ◯<br><small>主要HWエンコーダ対応</small> | ◎<br><small>プラグインで幅広く対応</small> |
| **非機能要件** | 日本語対応 | ×<br><small>英語のみ</small> | △<br><small>CLI英語（日本語記事豊富）</small> | ◯<br><small>GUI日本語対応</small> | ×<br><small>英語のみ</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **smear** | Blood言語製のFFmpeg互換メディアツールキット（自動フォールバック付き） | MITライセンス、段階的移行の容易さ、Agent Skill同梱、モジュール構成 | v0.1.0公開直後で成熟度は途上、Windows未対応（PR中）、日本語非対応 | - |
| **FFmpeg** | 動画・音声処理における不動のデファクトスタンダード（9.1 "Gauss"） | あらゆるコーデック/フィルタ/HW加速を網羅する圧倒的実績と互換性 | ライセンス構成が複雑、CLIオプションが膨大で学習コストが高い | 本番配信パイプラインや全フォーマット・全OSで確実な互換性が必須な場合 |
| **HandBrake** | GUIを備えたオープンソースのバッチ動画トランスコーダー | 直感的な日本語GUI、プリセットによる手軽な変換・チャプター/字幕処理 | FFmpeg互換CLIはなく、ストリーム解析や細かな自動化パイプラインには不向き | GUIで手軽に動画を圧縮・変換したいエンドユーザーや制作担当者 |
| **GStreamer** | パイプライン指向のマルチメディアフレームワーク | リアルタイム配信・組込み・低遅延処理に強く、プラグインで柔軟に拡張可能 | 学習コストが高く、単純な単発ファイル変換には過剰になりやすい | リアルタイム映像処理や組込みアプリにメディアエンジンを組み込む場合 |

## **18. 総評**

* **総合的な評価**:
  * smearは、話題のシステムプログラミング言語Bloodで書かれた野心的なオープンソース・メディアツールキットです。「FFmpeg互換のCLIを提供しつつ、処理できないものは本家FFmpegに委譲する」という現実的な設計により、公開直後（v0.1.0）から開発者やAIエージェント利用者の注目を集めています。現時点ではエッジケースの互換性修正やWindows対応が進行中の初期フェーズにあるものの、MITライセンスの見通しの良さ、同梱のAgent Skill、独立ビルド可能なモジュール群は従来のメディアツールにはない強みです。
* **推奨されるチームやプロジェクト**:
  * macOS（Apple silicon）またはLinux環境でFFmpegを日常利用しており、既存ワークフローを壊さずに次世代の軽量・メモリ安全なネイティブツールを試したい開発者・自動化エンジニア。
  * AIエージェントに動画・音声の検査やトリミング、音声抽出を安全に実行させたいチーム（同梱の `smear --skill` と `SMEAR_SAY=1` トレースがそのまま活かせる）。
* **選択時のポイント**:
  * 本番のミッションクリティカルなトランスコード基盤やWindows環境での完全互換が求められる場合は、実績・機能網羅性で勝る **FFmpeg** をそのまま利用すべきです。一方、日常的なファイル操作・`yt-dlp` 後処理・AIエージェント向けCLIにおいて「まずはsmearで試し、未対応ならFFmpegへ逃がす」というハイブリッド運用であれば、今すぐ安全に導入・検証できる価値があります。
