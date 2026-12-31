---
title: tinyasr 調査レポート
tool_name: tinyasr
tool_reading: タイニーエーエスアール
category: 機械学習フレームワーク
developer: dkaraush / Telegram
official_site: https://dkaraush.github.io/tinyasr/web/
date: '2026-12-31'
last_updated: '2026-12-31'
tags:
  - AI
  - オープンソース
  - ローカルAI
  - 開発者ツール
  - Rust
description: 約30〜38 MiBのINT4量子化Zipformerモデルにより75言語のオンデバイス音声認識を実現する、ゼロ依存Rust・C API・WebAssembly対応の超軽量ASRライブラリ。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - モバイルアプリ開発者
    - Web開発者
  latest_highlight: 2026年12月29日にライセンスをGPL-v3からApache 2.0へ変更し、75言語対応・コンテキストバイアス・tinylid統合・crates.io公開を完了
  update_frequency: 高
evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 9
      reason: 約30〜38 MiBの超軽量INT4量子化モデルで75言語をカバーし、CPUのみで実時間の数十〜155倍の高速推論を実現
    - point: 5
      reason: Apache 2.0ライセンスの完全オープンソース（ゼロ依存Rust / C API / WebAssembly対応）で商用組み込みが容易
    - point: 5
      reason: ストリーミング＋フルコンテキスト2パス認識、句読点・段落分割（tinypar）、Silero VAD、言語識別（tinylid）、コンテキストバイアスを単一ライブラリに統合
    - point: 4
      reason: 公開約2ヶ月でGitHubスター11,500超・活発なコミュニティ開発と継続的なモデル追加・高速化
  minus_points:
    - point: -4
      reason: 英語・スペイン語・日本語など主要言語の精度は大型モデルやApple Speech等のOS組み込みモデルにやや劣る
    - point: -3
      reason: ネイティブの話者分離・音声翻訳機能が未搭載で、1セッション1言語制約のため多言語混在発話に制限がある
    - point: -3
      reason: 2026年11月公開の新規プロジェクトのため、G2等のレビュー登録や長期的な本番運用実績がまだ少ない
  summary: 圧倒的な軽量性・高速性とApache 2.0の扱いやすさでエッジ・モバイル・ブラウザ向けローカルASRの有力な選択肢となる一方、最高精度の主要言語文字起こしや話者分離用途では大型モデルとの使い分けが推奨される。
links:
  github: https://github.com/dkaraush/tinyasr
  documentation: https://dkaraush.github.io/tinyasr/benchmark.html
videos:
  youtube: https://youtu.be/fU03uKTLOew
  youtube_shorts: https://youtu.be/BCXmgpHcxp8
relationships:
  related_tools:
    - OpenAI Whisper
    - LiteRT.js
    - Aqua Voice
    - Notely Voice
---

# **tinyasr 調査レポート**

## **1. 基本情報**

* **ツール名**: tinyasr
* **ツールの読み方**: タイニーエーエスアール
* **開発元**: dkaraush / Telegram（モデルはHugging Faceの `TelegramMessenger/TinyASR` で公開）
* **公式サイト**: [https://dkaraush.github.io/tinyasr/web/](https://dkaraush.github.io/tinyasr/web/)
* **関連リンク**:
  * GitHub: [https://github.com/dkaraush/tinyasr](https://github.com/dkaraush/tinyasr)
  * Hugging Face Models: [https://huggingface.co/TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
  * crates.io: [https://crates.io/crates/tinyasr](https://crates.io/crates/tinyasr)
  * ドキュメント（ベンチマーク）: [https://dkaraush.github.io/tinyasr/benchmark.html](https://dkaraush.github.io/tinyasr/benchmark.html)
* **カテゴリ**: 機械学習フレームワーク
* **概要**: tinyasrは、約30〜38 MiB（gzip圧縮時）のINT4量子化Zipformerモデルを用いて75言語・文字体系の音声認識（ASR）を実現する、超軽量・ゼロ依存のオープンソース音声認識ライブラリです。Rustで実装され、C API（静的ライブラリ `libtinyasr.a`）およびWebAssembly（SIMD128 / Relaxed SIMD）を提供しており、GPUを使わずモバイル端末・デスクトップ・ブラウザ上で完全オフラインかつ高速に動作します。句読点・大文字小文字付与、単語タイムスタンプ、Silero VADによる発話区間検出、発話終了検出（EOU）、言語識別（`tinylid`）、段落分割（`tinypar`）までを単一ライブラリに統合しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: クラウドASR APIに伴うプライバシー懸念・通信遅延・従量課金コスト、およびOpenAI Whisper等の大規模モデルが抱える「数百MB〜数GBのダウンロードサイズ・GPU前提の計算負荷」を解決し、一般のスマートフォンやブラウザ環境でも実用的な多言語・リアルタイム音声認識を手軽に組み込めるようにします。
* **想定利用者**: モバイルアプリ開発者（iOS / Android）、デスクトップアプリ開発者（Linux / macOS / Windows）、Webフロントエンド開発者、メッセージング・音声入力ツール・組み込みエッジデバイスのエンジニア。
* **利用シーン**:
  * メッセージングアプリや音声キーボードにおける完全オフラインのリアルタイム音声入力・ディクテーション
  * Webブラウザ上（WebAssembly）でサーバーへ音声を送信せずに完結する文字起こしツール・プライバシー重視のボイスメモ
  * 長時間の録音ファイルに対する省メモリ（音声バッファ約2〜3 MiB固定）での高速バッチ文字起こし
  * 英語・ロシア語・ヒンディー語・アラビア語・ウズベク語など、低リソース言語を含む多言語音声のローカル処理

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["音声入力・ファイル指定"]
    F["句読点・段落付きテキストを確認"]
  end
  subgraph App["アプリ / 実行環境"]
    B["16kHzモノラルPCMへ変換"]
    C["必要に応じてコンテキスト情報を設定"]
  end
  subgraph TinyLID["tinylid / Silero VAD"]
    D["発話区間検出と言語自動識別"]
  end
  subgraph TinyASR["tinyasr エンジン"]
    E["ストリーミングおよび2パス推論"]
  end
  A --> B
  B --> C
  C --> D
  D -->|"単一言語コード"| E
  E -->|"JSONイベント / 単語時刻"| F
```

* **代表的な流れ**: アプリ側で音声を16 kHzモノラルPCMへ整えた後、言語が不明な場合は組み込みのSilero VADと `tinylid` で発話区間のみを対象に単一言語を特定し、`tinyasr` がストリーミング認識およびフルコンテキスト2パス推論を実行して単語タイムスタンプ・句読点・段落付きのJSON結果をユーザーへ返します。

## **3. 主要機能**

* **超軽量INT4量子化多言語モデル（75言語対応）**: 言語グループごとに約28.7〜38.7 MiB（gzip圧縮時）のコンパクトなモデルを提供し、合計75言語・文字体系（日本語の漢字かな混じり・ひらがな・カタカナやウズベク語のラテン/キリル文字等）をカバーします。
* **2パス音声認識（ストリーミング＋フルコンテキスト）**: リアルタイム入力時は低遅延なZipformer2ベースのストリーミング推論（greedy）で即時テキストを表示し、ポーズや録音終了時にはより高精度なフルコンテキスト2パス推論（デフォルト `beam=4`）で再デコードを行います。
* **長時間ファイル文字起こし（省メモリ設計）**: 録音済みファイルのバッチ処理ではスライディングウィンドウ方式を採用し、数時間規模の音声であっても約2〜3 MiB程度の一定の音声RAM消費で逐次処理できます。
* **組み込みSilero VADとEnd-of-Turn検出**: Silero VAD（v5またはv6のONNXファイル）を内蔵し、無音・雑音区間を除外します。さらにモデル付属のEnd-of-Turn（EOU）ヘッドにより、発話の一時停止と文の終了を確率付きイベント（`eou`）として通知します。
* **スポークン言語識別（`tinylid`）**: 4ビット量子化Whisper-tinyエンコーダをベースとした約4 MiB（gzip時3.8 MiB）の言語識別モデル（78言語対応）を同一ライブラリに統合しています。`tinylid_set_vad` でSilero VADと連携し、音楽・ノイズ・無音を除いた発話音声のみから言語を判定できます。
* **自動句読点・大文字小文字・単語タイムスタンプ・段落分割**: 生テキストだけでなく、句読点・大文字小文字・単語ごとの開始/終了時刻（秒単位）をJSONで出力します。さらにオプションの `tinypar` モデル（約700 KB gzip）を読み込むことで、300文字超の長文に自動で改行（`\n`）および段落区切り（`\n\n`）を挿入します。
* **コンテキストバイアス（Context Biasing）**: `tinyasr_session_set_context` / `tinyasr_file_set_context` APIにより、チャット名・連絡先名・説明文・キャプションなどの生テキストを渡すことで固有名詞や専門用語の認識率を向上させます（BPE語彙を用いて一般的な1ピース単語は自動除外）。
* **クロスプラットフォームSIMD・マルチスレッド推論**: 外部依存ゼロの純粋なRustで記述され、ARM（`i8mm` / `dotprod` / NEON）、x86_64（AVX-512 VNNI / AVX-VNNI / AVX2 / AVX）、WebAssembly（SIMD128 / Relaxed SIMD）向けの最適化カーネルを搭載し、独自スレッドプール連携（`set_parallel_for`）にも対応します。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Input_Layer["入力・前処理層"]
    PCM["16kHz モノラルPCM (float32)"]
    FB["Fbank 特徴量抽出 (fbank.rs)"]
    VAD["Silero VAD v5 / v6 (onnx.rs)"]
  end
  subgraph LID_Layer["言語識別層 (任意)"]
    LID["tinylid (4-bit Whisper-tiny エンコーダ)"]
  end
  subgraph ASR_Engine["tinyasr 推論エンジン (INT4 SIMD)"]
    ENC["Zipformer2 / Zapformer エンコーダ (.tzf)"]
    DEC["TDT + LSTM デコーダ / ジョイナー"]
    CTX["コンテキストバイアス (context.rs)"]
    EOU["End-of-Turn ヘッド"]
  end
  subgraph Post_Layer["後処理・出力層"]
    PAR["tinypar 段落分割 (.tpar)"]
    OUT["UTF-8 JSON イベント (commit / partial / replace / eou)"]
  end
  PCM --> FB
  PCM --> VAD
  VAD -->|"発話区間のみ"| LID
  LID -->|"単一言語コード"| ENC
  FB --> ENC
  CTX --> DEC
  ENC --> DEC
  ENC --> EOU
  DEC --> PAR
  EOU --> OUT
  PAR --> OUT
```

* **アーキテクチャ**: 完全ローカル実行・ゼロ外部依存（`Cargo.toml` の `[dependencies]` が空）のオンデバイス推論ライブラリです。`#![deny(unsafe_code)]` の制約と `#![no_std]` 対応（`std` フィーチャー無効時）を備え、Rustクレート（`rlib`）、C ABI互換の静的ライブラリ（`staticlib` / `libtinyasr.a`）、WebAssemblyモジュールとして組み込めます。
* **主要コンポーネントとデータフロー**:
  * **モデルローダー（`model.rs` / `onnx.rs`）**: INT4量子化モデル（`.tzf`、TZF1〜TZF7形式）、Silero VAD（ONNX）、段落分割モデル（`.tpar`、TPAR4形式）、言語識別モデル（`tinylid.bin`）をメモリまたはファイルから直接読み込み、破損・バージョン不一致時はクラッシュせずエラーを返します。`tinyasr_load_file` ではテンソル単位でストリーミング読込を行い、生バッファとの二重メモリ保持を回避します。
  * **推論エンジン（`zapformer.rs` / `kernels.rs`）**: Fbankフロントエンドで音響特徴量を抽出し、INT4量子化重みをメモリ上で展開せずに直接演算するSIMDマイクロカーネル（`MR x NR` タイル）でZipformer2 / ZapformerエンコーダおよびTDT + LSTMデコーダ/ジョイナーを実行します。
  * **セッション管理（`session.rs` / `file.rs`）**: ライブ入力（`Session`）ではストリーミング結果（`partial`）を逐次出しつつ、ポーズ検出時にフルコンテキスト再デコードして確定（`commit`）します。ファイル入力（`Transcription`）ではスライディングウィンドウで一定RAM量（約2〜3 MiB）を維持して全編を処理します。
* **特筆すべき要素技術**:
  * **単一言語強制設計（v10 API）**: 1回の認識セッションには必ず1つの言語コードのみを指定する仕様です。言語自動切替を内蔵せず、事前の `tinylid_detect` 呼び出しに責務を分離することで、推論の軽量性と予測可能性を両立しています。
  * **ハードウェア別SIMDと決定的並列実行**: ARM64・x86_64・Wasm32それぞれに最適化されたレジスタタイル設計を採用し、スレッド数を変えてもビット単位で同一の推論結果を得られる設計となっています。Android向けのビッグコア固定（`sched_setaffinity`）やAppleプラットフォーム向けのGCD（`dispatch_apply_f`）連携ガイドもヘッダーに明記されています。
  * **公開ベンチマーク性能（README公表値・`beam=4`）**: Samsung Galaxy Z Fold7で約48×リアルタイム、Apple Silicon（M5 Pro・4スレッド）で約155×リアルタイム、シングルスレッドWebAssembly（M5 Pro・Relaxed SIMD）で約65×リアルタイム（Chrome 4スレッドで約90×+）を達成しています。メモリ使用量はREADMEで「約120 MiB RAM」と記載されています（モデルファイルサイズ自体は約30〜38 MiB gzipped）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Rustツールチェーン（`Cargo.toml` で `edition = "2024"` を指定）
  * アカウント登録・APIキー・クレジットカード登録はすべて不要（モデルはHugging FaceまたはGitHubリポジトリから直接ダウンロード可能）
  * WebAssemblyビルドの場合は `web/build.sh` に準じたWasmターゲット環境
* **インストール/導入**:

  ```bash
  # リポジトリをクローンしてC API対応の静的ライブラリをビルド
  git clone https://github.com/dkaraush/tinyasr.git
  cd tinyasr
  cargo build --release --features c-api
  # 生成物: target/release/libtinyasr.a
  # ヘッダー: include/tinyasr.h, include/tinylid.h
  ```

  Rustプロジェクトから利用する場合は `Cargo.toml` に追加できます（`crates.io` に公開済み）。

  ```toml
  [dependencies]
  tinyasr = "0.1.0"
  ```

* **初期設定**:
  * 必要なモデルファイル（`.tzf.gz` を解凍した `.tzf`、および `silero_vad.onnx.gz` を解凍した `silero_vad.onnx`）を準備します。日本語用モデルは `models/ja.tzf.gz`（約37.0 MiB）です。
  * 言語自動識別を使う場合は `models/tinylid.bin.gz`（約3.8 MiB）、段落分割を使う場合は `models/tinypar.tpar.gz`（約700 KB）も同様に解凍して配置します。
* **クイックスタート**:
  * コードを書かずに動作を試す場合は、ブラウザ上で完結する公式Webデモ（[https://dkaraush.github.io/tinyasr/web/](https://dkaraush.github.io/tinyasr/web/)）を開くだけでマイク入力・ファイル文字起こしを体験できます。
  * Rustからの最小実行コード例（公式 `src/lib.rs` より）：

  ```rust
  let read = |p: &str| std::fs::read(p).unwrap();
  let (asr, vad) = (read("ja.tzf"), read("silero_vad.onnx"));
  let models = tinyasr::Models::load(tinyasr::Files { asr: &asr, vad: &vad }).unwrap();
  let mic: Vec<f32> = vec![0.0; 16000]; // 16kHz モノラルPCM [-1.0, 1.0]

  let mut s = tinyasr::Session::new(&models, "ja", Default::default()).unwrap();
  for e in s.push(&mic).into_iter().chain(s.finish()) {
      if let tinyasr::Event::Commit(words) = e {
          println!("{words:?}");
      }
  }
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的な軽量性とCPUオンデバイス高速推論**: 各モデルパック約30〜38 MiB（gzip時）という極小サイズで、GPUなしでもApple M5 Proで約155×リアルタイム、スマートフォンでも約48×リアルタイムの高速処理が可能です。
* **商用利用しやすいApache 2.0ライセンスとゼロ依存設計**: 2026年12月29日にGPL-v3からApache 2.0へ変更されたため、プロプライエタリなモバイルアプリやデスクトップ製品への静的リンク組み込みが大幅に容易になりました。Rustクレートに外部依存がなく、`no_std` と `#![deny(unsafe_code)]` により安全性と移植性にも優れます。
* **実用アプリに必要な周辺機能のオールインワン提供**: 音声認識本体だけでなく、Silero VAD、End-of-Turn検出、句読点・大文字小文字付与、単語タイムスタンプ、段落分割（`tinypar`）、言語識別（`tinylid`）、コンテキストバイアスが一つのライブラリにまとまっています。
* **低〜中リソース言語における高い競争力**: ヒンディー語（FLEURS WER 10.4 vs MLKit 26.5 / Apple Speech 26.1）、ロシア語（5.1 vs MLKit 11.6）、ウクライナ語（6.5）、ウルドゥー語（13.1 vs Apple Speech 92.1）、ベンガル語（14.4 vs Apple Speech 71.4）など、既存オンデバイスAPIを大きく上回る言語が多数含まれます。
* **WebAssembly対応によるブラウザ完全ローカル動作**: SIMD128 / Relaxed SIMDおよびマルチスレッドWasmビルドがリポジトリ内に用意されており、サーバーコストゼロでプライバシー保護されたWebアプリを構築できます。

## **7. 弱み・注意点 (Cons)**

* **主要言語での絶対精度は大型モデル・OS標準機能にやや劣る**: 公式ベンチマーク（FLEURS / Common Voice 17）において、英語（FLEURS WER 7.8 vs Apple Speech 7.4）、スペイン語（5.7 vs 4.9）、ドイツ語（7.7 vs 6.8）、中国語簡体（10.0 vs 9.2）ではApple Speechがわずかに上回ります。また日本語（漢字かな混じり）ではFLEURS CER 7.7 / Common Voice 17 CER 15.1と、Apple Speech（6.2 / 14.6）に僅差で及ばず、Whisper大規模モデルと比較すると誤り率がやや高くなる傾向があります。
* **1セッション1言語の制約と翻訳・話者分離の未搭載**: API v10以降、1回の認識に複数言語や空指定を渡すとエラーとなり、必ず単一言語を指定する必要があります。またOpenAI Whisperのような英語音声翻訳機能や、ネイティブの話者分離（Speaker Diarization）機能は提供されていません。
* **公開直後で長期実績・ドキュメント資産が発展途上**: リポジトリ作成が2026年11月9日と新しく、GitHub Releasesページや詳細なユーザーガイド・トラブルシューティング集、Python / Node.js等の公式バインディングは未整備です（現状はREADME、Cヘッダーコメント、`src/lib.rs` のdocコメントが主な情報源）。
* **日本語対応の状況**: 日本語専用モデル（`ja.tzf.gz`・37.0 MiB）が公式提供されており、漢字かな混じり・ひらがな・カタカナの3出力バリアントに対応しています。一方でライブラリ自体のREADMEやAPIドキュメント、エラーメッセージは英語のみです。
* **アプリ側の前処理・スレッド制御負担**: 音声は呼び出し側で16 kHzモノラルfloat（`[-1, 1]`）にデコード・リサンプリングして渡す必要があり、gzip圧縮モデルの展開処理やモバイル環境でのビッグコアアフィニティ設定もホストアプリ側の実装が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（Apache 2.0）** | 無料 | ライブラリ本体および全75言語の量子化モデル・`tinylid`・`tinypar` が商用利用を含め無償で利用可能。APIキー・回数制限なし |

* **課金体系**: 完全無料のオープンソースソフトウェア（Apache License 2.0）。クラウドAPIではなくローカル実行のため、推論量に応じた課金は一切発生しません。
* **無料トライアル**: 該当なし（全機能が恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業**: Telegram（開発元 / Hugging Face `TelegramMessenger/TinyASR` でモデルを公開）。ウズベク語モデルは [kotib.ai](https://kotib.ai/) との共同学習・ベンチマーク協力により作成されています。
* **導入事例**: 公開直後ながら個人・OSS開発者による組み込みが急速に進んでおり、Reddit上ではAndroid向けオフライン音声キーボード「Kural」、Linuxデスクトップ向け音声入力ユーティリティ「TinyType」、TUI / コーディングツール向けディクテーションプラグインなどの採用事例が報告されています。
* **対象業界**: メッセージング・SNSアプリ、モバイル生産性ツール、プライバシー重視のローカル音声入力アプリ、組み込み・エッジAI機器、教育・多言語アクセシビリティ分野。

## **10. サポート体制**

* **ドキュメント**: 公式の独立ドキュメントサイトはありません。`README.md`、インタラクティブなベンチマークページ（[benchmark.html](https://dkaraush.github.io/tinyasr/benchmark.html)）、および非常に詳細なコメントが記述された `include/tinyasr.h` / `include/tinylid.h` / `src/lib.rs` が実質的な技術ドキュメントとなっています。
* **コミュニティ**: GitHub Issues（[dkaraush/tinyasr/issues](https://github.com/dkaraush/tinyasr/issues)）およびPull Requestsで活発に議論・開発が行われています。またReddit（r/LocalLLaMA、r/speechtech）にも関連スレッドや派生プロジェクト紹介が多数投稿されています。
* **公式サポート**: 商用サポート窓口・SLA・日本語サポートは提供されていません。不具合報告や質問はGitHub Issues（英語）経由で行います。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Rust API（`tinyasr` クレート）およびC ABI（`include/tinyasr.h`、`include/tinylid.h`）を提供しています。ネットワーク通信やREST/gRPCサーバー機能は内蔵しておらず、アプリプロセス内へ直接組み込む設計です。戻り値はUTF-8のJSON文字列（`commit` / `replace` / `partial` / `eou` イベント配列）です。
* **外部サービス連携**:
  * Hugging Face（`TelegramMessenger/TinyASR`）: 公式モデル配布元
  * crates.io（`tinyasr`）: Rustパッケージ配布
  * Silero VAD（MITライセンス）: 発話区間検出ONNXモデルとして連携
  * YODAS v3（ESPnet / CC BY 3.0）: 主な学習データセット
  * Webブラウザ（WebAssembly / Service Worker）: `web/` ディレクトリにデモおよびビルドスクリプトを同梱
  * 各種ネイティブ言語（C/C++、Swift/Objective-C、Kotlin/JNI）: C API経由で組み込み可能

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Rust（ネイティブ）** | ◎ | 公式クレート（`crates.io`）提供、ゼロ依存、`no_std` 対応、型安全なAPI | 2024エディション対応のRustツールチェーンが必要 |
| **C / C++ / Swift (iOS・macOS)** | ◎ | `libtinyasr.a` とCヘッダーを直接リンク可能、GCD（`dispatch_apply_f`）並列化例を公式掲載 | 16kHz PCM変換・gzip解凍・モデル配布はアプリ側で実装 |
| **Kotlin / Android (NDK)** | ◯ | C API経由で組み込み可能、ARM NEON/dotprod/i8mm最適化とビッグコア固定ガイドあり | JNIラッパーの自作が必要 |
| **Web / TypeScript (Wasm)** | ◯ | `web/` にSIMD128・Relaxed SIMD・マルチスレッドWasmビルドとデモを公式提供 | マルチスレッドWasmはCOOP/COEPヘッダー設定が必要 |
| **Python** | △ | 公式Pythonバインディングは未提供 | `ctypes` / `cffi` 等で `libtinyasr.a`（または共有ライブラリ）をラップする必要あり |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル実行ライブラリのため、ユーザー認証・SSO・2段階認証・APIキー管理といった仕組みは該当せず不要です。
* **データ管理**: 音声データ・認識結果ともに端末内で完結し、外部サーバーへの送信は一切行われません。ゼロ外部依存かつ `#![deny(unsafe_code)]` で実装されており、破損モデルファイルや不正バージョンをロードした場合もクラッシュせず安全にエラーを返します。また `tinyasr_load_file` ではテンソル単位で読み込みを行うためメモリ安全性と省メモリ性が考慮されています。
* **準拠規格**: OSSライブラリ単体としてのISO27001、SOC2、ISMAP等の第三者認証取得はありません。音声が端末外に出ないため、GDPRや社内機密保持要件を満たすオンデバイスアーキテクチャの基盤として組み込みやすい特性を持ちます。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ライブラリ製品のため専用のGUI管理画面はありませんが、公式のWebデモ（`dkaraush.github.io/tinyasr/web/`）がブラウザ上で直感的に利用できます。出力が句読点・大文字小文字・段落・タイムスタンプ付きのJSONイベントとして構造化されているため、アプリ側でのチャット風UIやリアルタイム字幕UIへの反映が容易です。
* **学習コスト**: APIサーフェスが小さく（`load` / `session_new` / `push` / `finish` / `free` など）、Cヘッダー内の解説も丁寧なため、Rust・C・Wasmに慣れた開発者であれば短時間で組み込めます。ただし「1セッション1言語制約」「`tinylid` との組み合わせ」「モバイル向けビッグコア最適化」「16 kHz PCMリサンプリング」といった低レイヤーの設計理解は求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **言語不明時は `tinylid` ＋ Silero VAD を前段に配置する**: `tinylid_set_vad` を有効化したうえで、アプリが同梱するモデル言語コード群を `candidates` に渡して `tinylid_detect` を1回実行し、返された単一言語コードで `tinyasr` セッションを初期化します。
  * **モバイルでは高性能コアのみにスレッド数を合わせる**: ビッグコアとリトルコアを混在させると最遅タスク待ちで性能が低下するため、Androidでは `cpu_capacity` 上位コアへのアフィニティ固定、Apple環境ではパフォーマンスコア数（`hw.perflevel0.physicalcpu`）指定やGCD連携が公式に推奨されています。
  * **ディスク読込時は `tinyasr_load_file` を活用する**: `std` 環境ではメモリバッファ経由の `tinyasr_load` ではなく `tinyasr_load_file` を使用し、生 `.tzf` ファイルと展開済みモデルの二重メモリ保持を回避します。
  * **固有名詞にはコンテキストバイアスを渡す**: 連絡先名やドメイン用語などを `set_context` で渡すことで、極小モデルでも実務上の認識精度を引き上げられます。
* **陥りやすい罠 (Antipatterns)**:
  * **複数言語コード（例: `"en,ru"`）や空文字を `tinyasr` に渡す**: API v10以降では即座にエラーとなりセッション作成に失敗します。言語候補リストは必ず `tinylid_detect` 側へ渡す必要があります。
  * **`.tzf.gz` を未解凍のまま渡す**: ライブラリ側は非圧縮の `.tzf` / `.tpar` バイト列を期待するため、ホスト側で事前にgzip解凍しておく必要があります。
  * **全CPUコアをスレッド数に割り当てる**: 省電力コアを巻き込むとステップ間同期のボトルネックとなり、かえって推論速度が低下するケースがあります。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/LocalLLaMA、r/speechtech）、note、Medium、MindStudio等の技術レビュー記事（2026年11月公開の新規OSSのため、G2・Capterra・ITreviewへのレビュー登録はありません）。
* **総合評価**: 定量スコア登録なし（公開約2ヶ月でGitHubスター11,594 / フォーク1,156を獲得し、エッジAIコミュニティで高い評価と関心を集めています）。
* **ポジティブな評価**:
  * 「約35 MBのファイルサイズで完全オフライン・GPU不要・CPUのみで驚くほど高速に動作し、Apple Siliconでは実時間の100倍以上で処理できる」といった軽量性と速度への絶賛が多く見られます（Hugging Face / Reddit / Mediumのレビューより要約）。
  * 「2026年12月末にコピーレフト（GPL-v3）からApache 2.0へライセンスが変更され、クローズドソースの商用アプリにも安心して組み込めるようになった」点が高く評価されています（Medium / MindStudioより要約）。
  * 「ヒンディー語・アラビア語・ペルシャ語・各種地域言語など、低リソース言語で大型モデルに匹敵あるいは上回る精度を発揮しつつ、句読点やタイムスタンプまで出力できる」点が支持されています（Reddit / MindStudioより要約）。
* **ネガティブな評価 / 改善要望**:
  * 「英語やスペイン語などリソース豊富な言語では、Whisper Large-v3-TurboやNVIDIA Parakeet等のGPUモデルと比べてWER（単語誤り率）で見劣りする場合がある」との指摘があります（CellCog等の比較レビューより要約）。
  * 「日本語の音声で検証した際、30秒を0.5秒未満で文字起こしできる圧倒的な速さである一方、大型のWhisperモデルと比べると認識誤りがやや目立つ」という報告があります（noteの検証記事より要約）。
  * 「Pythonバインディングや話者分離・翻訳機能がなく、多言語混在発話に対する1言語制約もワークフローによっては工夫が必要」という開発上の要望が見られます（GitHub Issues / Reddit議論より要約）。
* **特徴的なユースケース**:
  * Androidのオフライン音声入力キーボード（Kural）や、Linuxデスクトップ向け音声タイピングツール（TinyType）、ターミナル・コーディングツール向けディクテーション拡張など、クラウド遅延を嫌うリアルタイム入力用途での活用が目立ちます（Redditより要約）。

## **16. 直近半年のアップデート情報**

* **2026-12-29**: READMEにZipformerアーキテクチャの記載を追記。またライセンスをGPL-v3から **Apache License 2.0** へ変更し、商用・アプリストア向け組み込みの制約を大幅に緩和。
* **2026-12-23**: `tinyasr` 本体への複数言語・未指定の受け渡しを禁止し、`tinylid` で単一言語を特定してから認識する設計（API v10）を明確化。ベンチマークのクイックチャートを追加。
* **2026-12-22**: ベンチマーク比較対象にOWSMを追加。
* **2026-12-19**: コンテキストバイアス（`set_context`）機能をサポート。また言語識別（`tinylid`）の推論速度をARM64で2.5倍、WebAssemblyで1.9倍高速化し、Wasmデモを再ビルド。
* **2026-12-16**: Rustパッケージレジストリ `crates.io` に `tinyasr` クレートを公開。Hugging Faceリポジトリ（`TelegramMessenger/TinyASR`）へのリンクを整備。
* **2026-12-15**: `tinylid` を `tinyasr` 本体ライブラリ（`libtinyasr.a`）へ統合し、マルチスレッド対応TinyLIDを含むWasmを再ビルド。文字起こしの初回テキスト出力（first text chunk）を高速化。
* **2026-12-14**: ペルシャ語モデルを更新し、タジク語・トルクメン語・アムハラ語・ベラルーシ語・ベンガル語のモデルを追加。
* **2026-12-11〜2026-12-13**: ギリシャ語、ルーマニア語、アルバニア語、ハンガリー語、フィンランド語、エストニア語、タミル語、テルグ語、カンナダ語、マラヤーラム語、ジョージア語、アルメニア語、広東語、リトアニア語、ラトビア語、クルド語、モンゴル語、タタール語、バシキール語などのモデルを連続追加し、カザフ語・キルギス語モデルを改善。

（出典: [tinyasr GitHub コミット履歴](https://github.com/dkaraush/tinyasr/commits/main) / [tinyasr リポジトリ](https://github.com/dkaraush/tinyasr)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | tinyasr | OpenAI Whisper | Apple Speech | Google ML Kit (音声認識) |
|:---:|:---|:---:|:---:|:---:|:---:|
| **軽量性・実行** | モデルサイズ（最小〜標準） | ◎<br><small>約30〜38 MiB (INT4)</small> | △<br><small>約75 MB (tiny)〜3 GB (large)</small> | ◎<br><small>OS内蔵で追加DL小</small> | ◯<br><small>OS・モデルパック依存</small> |
| **軽量性・実行** | CPUオンデバイス推論速度 | ◎<br><small>M5 Proで約155×実時間</small> | △<br><small>PyTorch公式実装はGPU推奨</small> | ◎<br><small>Neural Engine等活用</small> | ◯<br><small>モバイル向け最適化済み</small> |
| **認識・言語** | 対応言語数 | ◯<br><small>75言語・文字体系</small> | ◎<br><small>99言語</small> | ◯<br><small>主要言語中心</small> | ◯<br><small>主要言語中心</small> |
| **認識・言語** | 低リソース言語の認識精度 | ◎<br><small>ヒンディー語・ウルドゥー語等で優位</small> | ◎<br><small>large-v3系で高精度</small> | △<br><small>一部言語で精度差あり</small> | △<br><small>一部言語が非対応</small> |
| **認識・言語** | 主要言語の認識精度 | ◯<br><small>英語FLEURS WER 7.8</small> | ◎<br><small>large-v3-turbo等で最高水準</small> | ◎<br><small>英語FLEURS WER 7.4</small> | △<br><small>英語FLEURS WER 11.6</small> |
| **機能** | リアルタイムストリーミング＋2パス | ◎<br><small>標準内蔵・EOUヘッド付</small> | ×<br><small>公式実装は非対応</small> | ◎<br><small>OS標準で対応</small> | ◯<br><small>対応</small> |
| **機能** | 音声翻訳（英語翻訳） | ×<br><small>非対応</small> | ◎<br><small>単一モデルで対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **移植性・権利** | クロスプラットフォーム（Wasm含む） | ◎<br><small>Rust / C API / Wasm</small> | ◯<br><small>Python中心・派生多数</small> | ×<br><small>Apple環境限定</small> | ×<br><small>モバイル環境中心</small> |
| **移植性・権利** | オープンソース・ライセンス | ◎<br><small>Apache 2.0（完全無料）</small> | ◎<br><small>MIT（完全無料）</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>漢字かな・ひらがな・カタカナ</small> | ◎<br><small>高精度対応</small> | ◎<br><small>FLEURS CER 6.2</small> | ◯<br><small>FLEURS CER 11.9</small> |

※ OpenAI Whisperの仕様・評価は本リポジトリ内レポート（`_reports/openai-whisper.md`）および公開情報、Apple Speech・ML Kitのベンチマーク数値は `tinyasr` 公式README公表値に基づきます。

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **tinyasr** | ゼロ依存Rust＋INT4 Zipformerの超軽量ASR | 約30〜38 MiBで超高速CPU推論、Wasm対応、Apache 2.0、VAD・EOU・言語識別内蔵 | 主要言語の最高精度や翻訳・話者分離では大型モデルに劣る | - |
| **OpenAI Whisper** | 99言語対応の汎用Transformer ASR（MIT） | 高い絶対精度、英語翻訳対応、faster-whisper/whisper.cpp等の巨大エコシステム | 公式実装のメモリ・速度負荷、リアルタイム非対応、無音時ハルシネーション | GPU環境やバッチ処理で最高水準の精度・翻訳・派生エコシステムが必要な場合 |
| **Apple Speech** | iOS/macOS標準のオンデバイス音声認識API | 英語・日本語・欧州主要言語で極めて高精度、アプリ容量を増やさない | Appleプラットフォーム限定、ウルドゥー語・ベンガル語等の非主要言語が弱い | iOS/macOS専用アプリで主要言語の認識を最小工数で組み込みたい場合 |
| **Google ML Kit** | モバイルアプリ向け組み込みMLキット | Google提供のAndroid/iOS向け統合SDKで導入しやすい | プラットフォーム制約、公式ベンチマーク上のWER/CERが比較的高め | 既存のGoogleモバイルSDKスタック内で簡易的な音声認識を利用したい場合 |

## **18. 総評**

* **総合的な評価**:
  * tinyasrは、「約30〜38 MiBの極小サイズ」「CPUオンデバイスでの実時間数十〜155倍の推論速度」「75言語対応」「句読点・タイムスタンプ・VAD・言語識別のオールインワン統合」、そして「Apache 2.0ライセンス」という極めてバランスの良い特性を備えた次世代ローカルASRライブラリです。公開から約2ヶ月でGitHubスター11,500超を獲得していることからも、エッジAI・プライバシー重視アプリ開発者からの期待の高さがうかがえます。
* **推奨されるチームやプロジェクト**:
  * アプリサイズやメモリ消費を厳しく制限しつつ、iOS・Android・デスクトップ・Webブラウザで共通のオフライン音声入力を提供したい開発チーム。
  * クラウドASRのAPIコストや音声データの外部送信リスクを排除したいメッセージングアプリ、ボイスメモ、キーボードアプリの開発プロジェクト。
  * 中央アジア・南アジア・東欧・中東など、既存OS標準ASRの対応や精度が不十分な言語を扱う多言語プロダクト。
* **選択時のポイント**:
  * **軽量性・即時性・マルチプラットフォーム（特にWasm）・商用組み込みのしやすさ**を重視するなら `tinyasr` が非常に有力です。一方で、**日本語や英語での極限の文字起こし精度・英語への直接翻訳・話者分離**を最優先するサーバーサイド/デスクトップバッチ用途では、`OpenAI Whisper`（および `faster-whisper` 等の派生実装）や大規模商用ASRとの使い分けが最適です。
