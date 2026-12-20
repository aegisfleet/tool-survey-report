---
title: chibi-tts 調査レポート
tool_name: chibi-tts
tool_reading: チビ ティーティーエス
category: AI音声生成
developer: 株式会社Simulacra（Simulacra Inc.）
official_site: https://github.com/simulacra-inc/chibi-tts
date: '2026-12-20'
last_updated: '2026-12-20'
tags:
  - AI
  - オープンソース
  - 生成AI
  - ローカルAI
  - 開発者ツール
description: 4.5Mパラメータ・int4量子化時3.1 MBという超軽量設計で、24 kHzの日本語音声をブラウザ（WebAssembly）やCPU上で高速合成するオープンソースTTSモデルおよび学習・推論パッケージ。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Webアプリ開発者
    - AI開発者
    - 個人開発者
  latest_highlight: 2026年12月19日にchibi-yomiのHTTPS取得対応とadd-voiceの公開ベースモデル案内を追加し、GPU不要の音声追加ワークフローを整備
  update_frequency: 高
evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 7
      reason: 4.5Mパラメータ・int4量子化3.1 MBの超軽量設計で、ブラウザ（WebAssembly）単体で実時間の40.9倍〜60.9倍の超高速推論が可能
    - point: 5
      reason: Apache-2.0ライセンスの完全OSSで、推論・データ作成・学習・話者追加（add-voice）まで一貫したコードと学習済み重みを公開している
    - point: 5
      reason: 非自己回帰モデルとchibi-yomiの分離設計により、音素誤り率（PER）0.43%〜0.73%と教師モデルを上回る安定性と再現性を実現
    - point: 3
      reason: 10〜30秒の参照音声から新規話者を追加できるadd-voiceを備え、GPU環境だけでなくirodori-cpuによるCPU完結の教師音声生成にも対応
  minus_points:
    - point: -4
      reason: 標準話者がyamato・mioの2名に限定されており、絵文字による感情・スタイル制御や多言語対応は非対応
    - point: -2
      reason: 推論時には別途chibi-yomiのチェックポイントと英単語辞書（words.tsv）の用意が必要で、初期構成がやや分かれている
  summary: Open JTalkの設計思想を現代の深層学習で再解釈した超軽量・高速な日本語TTSで、プライバシー重視のブラウザ完結型Webアプリへの組み込みに最適。
links:
  github: https://github.com/simulacra-inc/chibi-tts
  documentation: https://huggingface.co/simulacra-inc/chibi-tts
videos:
  youtube: https://youtu.be/PjhFjqyZ29U
  youtube_shorts: https://youtu.be/gwYOWXez1sc
relationships:
  related_tools:
    - Irodori-TTS
    - irodori-cpu
    - Irodori-TTS Distill
    - VoxCPM
    - ElevenLabs
---

# **chibi-tts 調査レポート**

## **1. 基本情報**

* **ツール名**: chibi-tts
* **ツールの読み方**: チビ ティーティーエス
* **開発元**: 株式会社Simulacra（Simulacra Inc. / 開発者: @gyakuse・Sakasegawa）
* **公式サイト**: [https://github.com/simulacra-inc/chibi-tts](https://github.com/simulacra-inc/chibi-tts)
* **関連リンク**:
  * GitHub: [https://github.com/simulacra-inc/chibi-tts](https://github.com/simulacra-inc/chibi-tts)
  * ドキュメント（Hugging Face モデルカード）: [https://huggingface.co/simulacra-inc/chibi-tts](https://huggingface.co/simulacra-inc/chibi-tts)
  * 関連リポジトリ（ブラウザ実行ランタイム）: [https://github.com/simulacra-inc/chibi-runtime](https://github.com/simulacra-inc/chibi-runtime)
  * 関連リポジトリ（読み・アクセント推定）: [https://github.com/simulacra-inc/chibi-yomi](https://github.com/simulacra-inc/chibi-yomi)
* **カテゴリ**: AI音声生成
* **概要**: chibi-ttsは、テキストから24 kHzの日本語音声を生成する超軽量（4.5Mパラメータ）のオープンソース音声合成（TTS）モデルおよびPythonパッケージです。読み・アクセント決定を担う姉妹モデル「chibi-yomi」と組み合わせることで、サーバーサイドのGPUや外部APIに依存せず、CPUやWebブラウザ（`chibi-runtime` 経由のWebAssembly）上で実時間の数十倍の速度でローカル推論を実行できます。また、学習データ生成・モデル学習・10〜30秒の音声から話者を追加する `add-voice` 機能までをApache-2.0ライセンスで公開しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の高品質なニューラルTTSはモデルサイズが大きくGPUやクラウドAPIを前提とするため、Webアプリへの組み込みやプライバシー保護が求められるクライアント完結型の音声読み上げにはレイテンシ・コスト・セキュリティ面の障壁がありました。また、自己回帰型TTS特有の読み飛ばしや幻覚（テキストにない発話）も課題でした。chibi-ttsは「読み・アクセント推定」と「非自己回帰型の軽量音響・ボコーダー」を分離することで、これらの課題を解消します。
* **想定利用者**: Webフロントエンド・個人アプリ開発者、ローカル環境で日本語音声合成を組み込みたいAIエンジニア、独自ボイスモデルをブラウザで動かしたいクリエイター。
* **利用シーン**:
  * **ブラウザ完結型の読み上げ機能**: ブログ、ニュースサイト、チャットUI、AIコンパニオンアプリ（Animyuデモ等）に `chibi-runtime` を介して組み込み、サーバーコストゼロで音声合成を行う。
  * **プライバシー重視のローカル音声合成**: 入力テキストを外部サーバーへ送信せず、手元のPC（Python / CPU）や端末内ブラウザだけで音声を生成する。
  * **カスタム話者モデルの構築**: 自身が利用許諾を持つ10〜30秒の収録音声から `chibi-tts add-voice` で新しい話者を追加し、Webアプリやローカルツールで再利用する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー / 開発者"]
    A["日本語テキストと話者名を入力"]
    E["24 kHz音声の再生・保存を確認"]
  end
  subgraph Yomi["chibi-yomi (読み・アクセント)"]
    B["文分割・音素とピッチ値(0〜3)に変換"]
  end
  subgraph TTS["chibi-tts (4.5Mモデル)"]
    C["持続時間・韻律・音響特徴を予測"]
    D["ソース・フィルターボコーダーで波形合成"]
  end
  subgraph Runtime["実行環境 (Python / chibi-runtime)"]
    F["重み読込・WASMキャッシュ管理"]
  end
  A --> F
  F --> B
  B --> C
  C --> D
  D --> E
```

* **代表的な流れ**: 開発者またはユーザーが入力した日本語テキストは、実行環境（Pythonまたはブラウザの `chibi-runtime`）上でまず `chibi-yomi` に渡され、音素列とピッチ値へ変換されます。続いて `chibi-tts` が持続時間・韻律・音響特徴を予測し、ソース・フィルターボコーダーで24 kHz波形を合成して返却します。

## **3. 主要機能**

* **超軽量・高速な日本語音声合成**: 4.5Mパラメータ（float32チェックポイント18.2 MB、int8量子化GGUF 5.1 MB、int4量子化GGUF 3.1 MB）で、24 kHzの日本語音声を生成します。Chrome（Apple M5・1スレッド）上で `chibi-yomi` 込みで実時間の57.1倍〜60.9倍（relaxed SIMD時）の速度を達成しています。
* **chibi-yomiとの分離設計による高精度な読み上げ**: 読みとアクセントの推定を `chibi-yomi`（と英単語辞書 `words.tsv`）へ分離することで、評価用191文における音素誤り率（PER）が `yamato` で0.43%、`mio` で0.73%となり、教師モデル（Irodori-TTS v4.1-Small: 0.67% / 1.29%）を上回る安定性を示しています。
* **完全決定論的な非自己回帰合成**: 非自己回帰（Non-autoregressive）アーキテクチャを採用しているため、読み飛ばしや不要な語の挿入が起こらず、同一テキスト・同一シード値であれば常に同じ波形サンプルが再現されます。
* **2種類の標準話者（yamato / mio）**: テキストキャプションから教師モデル（Irodori-TTS v4.1-Small）で生成された16,144クリップの音声を学習した、`yamato`（男性系）と `mio`（女性系）の2話者を標準収録しています。
* **ソース・フィルターボコーダーによる軽量波形生成**: ニューラルネットワークが各フレーム（256サンプル単位）のパルス列フィルターとノイズフィルターを制御する古典的・効率的なソース・フィルター構造を採用し、少ない計算量でクリアな24 kHz音声を得ています。
* **話者追加機能（`add-voice`）**: 10〜30秒の参照音声と公開済みのベースディレクトリ（`base/`、約450 MB）を用い、700文の教師音声と既存話者のリプレイデータを混ぜて学習することで新しい話者を追加できます。`--stop-after reference` で2文だけ先行生成して声質を確認することも可能です。
* **CPU完結およびModal対応の学習パイプライン**: `prepare dataset`、`train`、`checkpoint`、`evaluate`、`add-voice` の各CLIサブコマンドを提供しています。GPU環境では `speech.cpp`、GPUがない環境では `irodori-cpu`（`--teacher irodori-cpu`）を教師エンジンとして利用でき、`--modal` オプションでModalクラウド上での学習実行にも対応します。
* **ブラウザ実行（WebAssembly）エコシステム連携**: Pythonパッケージが参照実装およびチェックポイント（`model.safetensors` / `config.json`）生成を担い、姉妹リポジトリ `chibi-runtime` でGGUF変換・int4/int8量子化・ブラウザキャッシュ・WebAssembly SIMD実行を行います。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 読み推定（G2P/アクセント予測）と音響合成（TTS）を疎結合に分けたパイプライン型・ローカルファースト構成です。学習・検証・参照実装はPython（PyTorch）で提供され、本番Web配信時は `chibi-runtime`（Rust/WebAssembly）へGGUF形式でエクスポートしてクライアントサイド完結で動作します。
* **主要コンポーネントとデータフロー**:
  * **前処理（`text.py` + `chibi-yomi`）**: 入力テキストを文単位に分割し、`chibi-yomi` が各文を音素列と0〜3のピッチ値に変換します。さらに固定ルールで無声化母音をマーキングします。
  * **Text Encoder（Transformer 4層）**: 話者埋め込み（Voice Embedding）と音素・ピッチトークンを符号化します（チャネル幅192、ヘッド数4、FFN幅640、Depthwise Convカーネル7）。
  * **Duration Predictor**: 各トークンのフレーム長（1フレーム＝256サンプル、24 kHzで約10.67 ms）を予測し、フレーム長に合わせて表現を展開（Length Regulator）します。
  * **Prosody Transformer（2層）**: フレーム単位の基本周波数（log F0）、有声/無声ロジット、エネルギーを予測します。
  * **Acoustic Transformer（5層）**: 韻律特徴を受け取り、ソース・フィルターボコーダー用のケプストラム系パラメータを出力します。
  * **Source-Filter Vocoder**: 各フレームに対し、予測ピッチに基づく帯域制限パルス列用フィルターと白色ノイズ用フィルターの2系統を適用し、加算して24 kHz波形を生成します。

```mermaid
flowchart TB
  subgraph Input_Layer["入力・前処理層"]
    T["日本語テキスト"] --> S["文分割 (text.py)"]
    S --> Y["chibi-yomi (音素・ピッチ値 0〜3・無声化マーク)"]
  end
  subgraph Core_Model["chibi-tts 音声モデル (4.5Mパラメータ)"]
    direction TB
    VE["話者埋め込み (yamato / mio 等)"]
    E["Text Encoder (RoPE Transformer 4層)"]
    DP["Duration Predictor (256サンプル/フレーム)"]
    EX["フレーム展開・話者埋め込み結合"]
    P["Prosody Transformer (2層: F0・有声判定・エネルギー)"]
    A["Acoustic Transformer (5層)"]
    Y --> E
    VE --> E
    E --> DP
    DP --> EX
    VE --> EX
    EX --> P
    P --> A
  end
  subgraph Vocoder_Layer["ソース・フィルターボコーダー層"]
    PT["帯域制限パルス列生成 (整数位相累積)"]
    NS["白色ノイズ生成 (シード固定)"]
    HF["有声フィルター (causal 80 / anti 16)"]
    NF["無声フィルター (noise cepstrum 32)"]
    SUM["波形加算・ピーク正規化 (0.99)"]
    A --> HF
    A --> NF
    P --> PT
    PT --> HF
    NS --> NF
    HF --> SUM
    NF --> SUM
  end
  SUM --> OUT["24 kHz 音声波形"]
```

* **特筆すべき要素技術**:
  * **float64非依存の整数位相累積**: `pulse_train()` ではフレームをまたぐ位相を整数分割（`PHASE_STEPS = 1 << 24`）で保持し、フレーム内のみfloat32で累積することで、float64非対応のMac GPUやWebAssembly上でも精度劣化なくパルス列を生成できます。
  * **RoPE + Depthwise Conv + FFN統合ブロック**: 3つのTransformer（Encoder/Prosody/Acoustic）は共通の `Block` 構造を採用し、Rotary Positional Embedding（RoPE）により学習時より長い発話でも位置表現が破綻しにくい設計です。
  * **教師モデル蒸留パイプライン**: 学習コーパス（`src/chibi_tts/corpus/`、LLMが作成した合成文・CC0 1.0）をIrodori-TTS v4.1-Small（Semantic-DACVAE-Japanese-32dim）で読み上げ、`japanese-hubert-base-phoneme-ctc-v4` と `Qwen3-ASR-1.7B` の二重チェックで誤読を除外、`torchfcpe` でF0抽出、Haqumei 0.12.4で読み・アクセント付与を行う高度なデータ品質管理パイプラインを備えています。
  * **位相ノイズ制御（合成時のみ）**: 話者ごとに500 Hz〜2,000 Hzで滑らかに立ち上がる位相ノイズをハーモニックフィルターへ付与し、高域の機械的な響きを和らげています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.11以降および [uv](https://docs.astral.sh/uv/)（またはpip + Git）
  * 推論のみであればCPU環境で動作（GPU不要）
  * 学習データ作成・学習を行う場合は `data` extra に加え、`speech.cpp`（ローカルGPU）または `irodori-cpu`（CPU）、あるいはModalアカウントが必要
  * 推論時には `chibi-tts` の重みと、`chibi-yomi` の重み・英単語辞書（`words.tsv`）が必要
  * アカウント登録・クレジットカード登録は不要（Hugging Faceからの公開ファイル取得のみ）
* **インストール/導入**:

  ```bash
  # リポジトリをクローンしてuvで依存関係をインストール
  git clone https://github.com/simulacra-inc/chibi-tts.git
  cd chibi-tts
  uv sync

  # 学習・話者追加（add-voice）も行う場合
  uv sync --extra data --extra modal
  ```

  Pythonパッケージとして直接インストールする場合は以下でも導入できます。

  ```bash
  pip install git+https://github.com/simulacra-inc/chibi-yomi git+https://github.com/simulacra-inc/chibi-tts
  ```

* **初期設定**:
  Hugging Face Hubから `chibi-tts` および `chibi-yomi` の公開モデルファイルをダウンロードします。

  ```bash
  hf download simulacra-inc/chibi-tts model.safetensors config.json --local-dir chibi-tts
  hf download simulacra-inc/chibi-yomi model.safetensors config.json words.tsv --local-dir chibi-yomi
  ```

* **クイックスタート**:
  CLIでWAVファイルを生成する例:

  ```bash
  uv run chibi-tts speak --model chibi-tts --yomi chibi-yomi --yomi-words chibi-yomi/words.tsv \
      --voice mio --text "はじめまして。" --output hello.wav
  ```

  Python APIから呼び出す例:

  ```python
  import soundfile
  import chibi_tts
  from chibi_tts.text import reader

  model = chibi_tts.load("chibi-tts")
  yomi = reader("chibi-yomi", "chibi-yomi/words.tsv")
  wave, utterances = chibi_tts.speak(model, yomi, "今日はいい天気ですね。", "yamato")
  soundfile.write("hello.wav", wave.numpy(), 24000)
  ```

  ブラウザ（JavaScript）で `chibi-runtime` を使用する例:

  ```javascript
  import { load } from "chibi-runtime/tts";

  const speaker = await load("chibi-tts");
  const { audio, sampleRate } = speaker.speak("今日はいい天気ですね。", { voice: "mio" });
  ```

  新規話者を追加する例（CPU教師 `irodori-cpu` 使用時）:

  ```bash
  uv run hf download simulacra-inc/chibi-tts --include "base/*" --local-dir .
  uv run chibi-tts add-voice --voice me --reference me.wav --base base/ --work work/me \
      --yomi chibi-yomi --yomi-words chibi-yomi/words.tsv --teacher irodori-cpu
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なコンパクトさとブラウザ動作速度**: 音声モデル本体が4.5Mパラメータ・int4量子化時3.1 MB（WebAssemblyメモリ消費10.3 MB）に収まり、`chibi-yomi`（10.7 MB）を含めても極めて軽量です。Apple M5のChrome（1スレッド）で実時間の57.1倍〜60.9倍（relaxed SIMD）という実用を大幅に超える速度で動作します。
* **読み上げの安定性と高い音素精度**: 自己回帰型ではないためハルシネーションや読み飛ばしが発生せず、固定シードで完全な再現性を得られます。評価セット191文での音素誤り率（PER）は `yamato` 0.43%・`mio` 0.73%と、教師モデルを上回る結果です。
* **プライバシー保護とランニングコストゼロ**: ブラウザやローカルPC内で処理が完全に完結するため、外部API課金やテキストデータの外部送信が不要です。
* **再現性の高いフルオープンソース構成**: コード・重み・ベース学習状態（`base/`）・学習コーパス（CC0 1.0）まで公開されており、ライセンスも商用利用しやすいApache-2.0です。独自話者の追加（`add-voice`）から `chibi-runtime` でのWeb配信まで一貫したパイプラインが整っています。

## **7. 弱み・注意点 (Cons)**

* **標準話者数と表現力の制約**: 標準で用意されているのは `yamato` と `mio` の2話者のみです。教師モデルのIrodori-TTSが備える絵文字による感情・スタイル制御や、ゼロショットの即時ボイスクローニングには対応していません（新話者には `add-voice` による追加学習が必要）。
* **日本語専用設計**: 日本語テキスト音声合成に特化しており、英語・中国語など多言語の本格的な読み上げには向いていません（英単語は `chibi-yomi` の辞書 `words.tsv` でカタカナ読み等に対応）。
* **前処理コンポーネントの分離による手間**: Python環境では `chibi-tts` 本体に加えて、`chibi-yomi` のリポジトリ・チェックポイント・英単語辞書（`words.tsv`）を別途管理する必要があります。
* **日本語対応状況**: モデルの対象言語・READMEの例文・コミュニティ事例はいずれも日本語中心ですが、GitHubリポジトリのREADMEやCLIヘルプは英語で記述されています。UIを持たないCLI/ライブラリ型のため、日本語GUIは付属していません。
* **ソース・フィルターボコーダー特有の音質上限**: 大規模な拡散モデルやニューラルボコーダーと比較すると、息遣いや豊かな感情変化・超自然な肉声感では教師モデル（Irodori-TTS）や商用のElevenLabs等に譲ります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS（Apache-2.0）** | 無料 | 全ソースコード、学習済み重み（float32 / int8 / int4）、`base/` データ、コーパス（CC0 1.0）を商用利用含め無料で利用可能 |
| **Modal（任意・学習時）** | 従量課金（外部サービス） | 大規模データ作成や `train` / `add-voice` を `--modal` でクラウドGPU実行する場合のみ、Modal側の利用料金が発生（L40S 1基で約3.8時間など） |

* **課金体系**: ツール自体は完全無料（オープンソース）。クラウドGPU（Modal）を使う場合のみ外部プラットフォームの計算資源に応じた従量課金。
* **無料トライアル**: 該当なし（全機能が永続的に無料）。

## **9. 導入実績・事例**

* **導入企業**: 株式会社Simulacra（開発元自身によるWebデモ・アプリ「Animyu」等での活用が報告されている）。法人単位の大規模導入事例は公式サイト（GitHub）上では公開されていない。
* **導入事例**: 公開されている公式事例のほか、個人開発者・クリエイターによるカスタム声モデル（お姉さん声・ささやき声・ASMR向けモデル等）のBOOTH配布や、ブログ・Webサービスのローカル読み上げ機能への組み込み検討がコミュニティで見られます。
* **対象業界**: Webアプリケーション開発、AIコンパニオン・対話UI、個人開発ツール、アクセシビリティ（ブラウザ完結のテキスト読み上げ）、インディーゲーム・同人音声ツール制作。

## **10. サポート体制**

* **ドキュメント**: GitHubの `README.md`、`AGENTS.md`、およびHugging Faceモデルカード（`simulacra-inc/chibi-tts`）にインストール・推論・学習・ベンチマーク・ライセンス情報が簡潔かつ明確に整理されています。コード内コメントも設計意図に絞って記述されており、保守性が高い構成です。
* **コミュニティ**: 開発元が公開しているGitHubリポジトリのIssues/Discussions（`simulacra-inc/chibi-tts`、`chibi-runtime`、`chibi-yomi`）およびX（旧Twitter）やはてなブックマーク等の技術コミュニティで活発に議論されています。専用の公式DiscordやSlackの案内は確認されていません。
* **公式サポート**: 商用SLA付きの公式サポート窓口は公開されていない。不具合報告や質問はGitHub Issuesを通じたコミュニティベースの対応となります（英語/日本語）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST/HTTPサーバー機能は本体には含まれず、Python API（`chibi_tts.load` / `chibi_tts.speak`）とCLI（`chibi-tts speak` 等）を提供します。ブラウザ向けにはnpmパッケージ `chibi-runtime`（`chibi-runtime/tts`）がJavaScript APIを提供します。
* **外部サービス連携**:
  * **chibi-yomi**: 必須の読み・アクセント推定モデル（`simulacra-inc/chibi-yomi`）。
  * **chibi-runtime**: ブラウザ（WebAssembly）実行用Rust製ランタイム（GGUF変換・キャッシュ管理）。
  * **Hugging Face Hub**: チェックポイント・GGUF・`base/` の配信元。
  * **speech.cpp**: ローカルGPU環境での教師音声生成エンジン。
  * **irodori-cpu**: GPUなし環境で `add-voice` を実行する際のCPU教師エンジン（Irodori-TTS v5-Small-MF）。
  * **Modal**: `--modal` フラグでデータ作成・学習・話者追加をオフロードするクラウドGPU基盤。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python 3.11+ (PyTorch / uv)** | ◎ | 公式パッケージおよび全学習・推論・評価CLIをファーストクラスでサポート | 別途 `chibi-yomi` のチェックポイント・辞書配置が必要 |
| **Webブラウザ / JS・TS (Vite / Next.js等)** | ◎ | `chibi-runtime` のnpmパッケージでint4量子化モデルをキャッシュ・高速実行可能 | WASM relaxed SIMD非対応ブラウザでは速度がやや低下（約40.9倍〜43.3倍） |
| **CPU専用Linux / macOS環境** | ◯ | GPU不要で推論および `irodori-cpu` 経由の `add-voice` が可能 | 大規模な一からの本学習（100,000ステップ）はGPU/Modal推奨 |
| **Cloudflare Workers / サーバーレスAPI** | △ | サーバー側ではなくクライアント（ブラウザ）での実行を前提に設計されている | サーバー側でOpenAI互換TTS APIを置きたい場合は `irodori-cpu` 等のほうが適合 |

## **12. セキュリティとコンプライアンス**

* **認証**: 推論・ローカル利用にアカウントやAPIキー、SSO、2段階認証は不要です。学習時に `--modal` を利用する場合のみ、Modal側の認証設定が必要です。
* **データ管理**: 完全なローカル実行（Python / ブラウザ内WebAssembly）のため、入力テキストや生成音声は外部サーバーへ送信されず、ユーザーの端末内で処理・破棄されます。ブラウザ版では `chibi-runtime` がモデルファイルをブラウザキャッシュに保存します。なお、教師モデル（Irodori-TTS）の公式出力にはSilentCipherによる電子透かしが含まれており、READMEおよびモデルカードに明記されています。
* **準拠規格**: OSSライブラリ・重み配布のため、ISO27001 / SOC2 / ISMAP等のクラウドサービス向け認証は該当なし（公式サイト上での記載なし）。ライセンスはコード・重み・`base/` ともにApache-2.0、学習コーパスはCC0 1.0、`tiny-voca` や `Haqumei` 等のクレジットとライセンス条項が明示されています。`add-voice` については「利用許諾のある1名の話者の録音のみ」を使用するよう明記されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: GUI管理画面は提供せず、開発者向けのPython API・CLI（`chibi-tts`）およびJavaScript API（`chibi-runtime/tts`）に特化したシンプルな設計です。CLIは `speak`・`prepare dataset`・`train`・`checkpoint`・`evaluate`・`add-voice` と役割が明確に整理されています。
* **学習コスト**:
  * **推論利用**: 非常に低い。`uv sync` とモデルダウンロード、またはnpmの `chibi-runtime` 導入だけで数分で音声合成を試せます。
  * **話者追加・再学習**: 中程度。`chibi-yomi`、`base/`、`speech.cpp` または `irodori-cpu`（あるいはModal）の組み合わせを理解する必要がありますが、`--stop-after reference` のような段階的確認機能が親切に用意されています。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * Webアプリへの組み込み時は、Python側で無理にAPIサーバーを立てず、`chibi-runtime` のint4量子化モデルをクライアントサイドで動かして遅延とサーバーコストをゼロにする。
  * 新規話者を追加（`add-voice`）する際は、いきなり全700文を学習させる前に `--stop-after reference` を付けて2文だけ生成し、教師モデルの声質再現度を確認してから本学習へ進む。
  * GPUのない環境で `add-voice` を使う場合は、`--teacher irodori-cpu` とAVX512_VNNI対応CPUでの `--teacher-precision int8` を活用し、CPU時間制限のあるコンテナでは `--teacher-threads` を適切に絞る。
  * 固定のテキストに対して常に同じ出力を得たいテストやゲームアセット生成では、シード値を固定して決定論的な合成を活用する。
* **陥りやすい罠 (Antipatterns)**:
  * `chibi-tts` の重みだけをダウンロードし、必須の `chibi-yomi` チェックポイントおよび英単語辞書（`words.tsv`）の指定を忘れて起動エラーにする。
  * `add-voice` にノイズの多い音声や複数話者が混ざった録音、または利用許諾のない第三者の音声を入力してしまう（10〜30秒のクリーンな単一話者・許諾済み音声が前提）。
  * GGUFやWebAssemblyの変換・ブラウザ実行コードを `chibi-tts` リポジトリ側で探す（それらは姉妹リポジトリ `chibi-runtime` 側の責務）。
  * 一から新規モデルを学習（100,000ステップ）する際に、ローカルCPUだけで回そうとして膨大な時間を要する（15分超の学習はModalやGPU環境を推奨）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: はてなブックマーク、技術ブログ・メディア解説（nyosegawa.com、hashout.jp等）、およびBOOTH等の個人開発コミュニティ。なお、G2、Capterra、ITreviewには2026年12月時点でレビューの登録なし。
* **総合評価**: BtoBレビューサイトのスコアはなし。日本の技術コミュニティ・Web開発者層からは非常に高い関心と肯定的な評価を集めています。
* **ポジティブな評価**:
  * 「この品質の音声がブラウザ単体、しかも約10MB程度の軽さで動くのはすごい」と、軽量性と実行速度のバランスが高く評価されています（はてなブックマークより要約）。
  * 「最初のモデルダウンロードも数MB程度で済むためユーザーを待たせずに組み込め、個人ブログやWebサービスへの応用アイデアが広がる」といった導入の手軽さへの好意的な声が挙がっています（はてなブックマークより要約）。
  * 「読み・アクセントの `chibi-yomi` と波形生成の `chibi-tts` に分かれた設計は、Open JTalkの精神を現代の深層学習で美しく再解釈している」とアーキテクチャ面が称賛されています（技術コミュニティ・はてなブックマークより要約）。
* **ネガティブな評価 / 改善要望**:
  * 標準話者が2名（`yamato` / `mio`）にとどまるため、用途によっては追加学習（`add-voice`）やコミュニティ配布モデルの利用が必要になる点が指摘されています。
  * 大規模モデルに比べると感情表現や声色のバリエーションには限界があり、表現力重視のナレーション用途には大型TTSとの使い分けが求められます。
  * `chibi-tts`・`chibi-yomi`・`chibi-runtime` の3リポジトリに機能が整理・分離されているため、初見では全体の関係性を把握してから導入する必要があります。
* **特徴的なユースケース**:
  * 個人開発者がお姉さん声やささやき声・ASMR向けなどのカスタム話者モデルを作成し、BOOTHで配布する動きが見られます。
  * AIコンパニオンやブラウザ常駐型アシスタント（Animyuデモ等）での、低遅延・プライバシー保護型のクライアントサイド音声出力として活用されています。

## **16. 直近半年のアップデート情報**

* **2026-12-19**: `add-voice` の公開ベースモデル（`base/`）の取得先をHugging Faceリポジトリ（`simulacra-inc/chibi-tts`）として明記し、`chibi-yomi` の依存取得をHTTPS化してSSH鍵なしでインストールできるよう改善。
* **2026-12-15**: `add-voice` から特定VM運用向けだった `--minutes` オプションを削除し、CLIインターフェースを整理。
* **2026-12-14**: `irodori-cpu` の公開リポジトリ（`nyosegawa/irodori-cpu`）への参照を更新し、CPU教師の精度指定オプションやワーカー停止時に残りの応答を読み切る修正（ハング防止）を追加。
* **2026-12-11〜12**: CPU環境向けの教師エンジンとして `irodori-cpu`（Irodori-TTS v5-Small-MF、4ステップ）を統合し、`speech.cpp` なしで音声ファイル生成まで行えるよう対応。また勾配累積によりCPU上での `add-voice` 学習メモリ消費を削減。
* **2026-12-05**: `chibi-yomi` のロックコミットを複数回更新し、英単語辞書（`chibi-yomi-words 2`）のフレーズ対応・英単語読み精度向上・他ラテン文字隣接時のASCII文字処理改善を反映。
* **2026-11-24**: `chibi-tts` 0.1.0（タグ `v0.1.0`）を初回公開。学習済みチェックポイント・学習パイプライン・参照実装パッケージに加え、ブラウザ実行用の `chibi-runtime` への連携案内を整備。

(出典: [GitHub コミット履歴・Releases (simulacra-inc/chibi-tts)](https://github.com/simulacra-inc/chibi-tts/commits/main))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | chibi-tts | Irodori-TTS | irodori-cpu | Irodori-TTS Distill | VoxCPM | ElevenLabs |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **基本・推論性能** | モデル軽量性・ブラウザ動作 | ◎<br><small>4.5M / int4 3.1 MB・WASM対応</small> | ×<br><small>GPU前提・大規模モデル</small> | △<br><small>CPU高速動作だがブラウザ不可</small> | △<br><small>蒸留で高速だがPyTorch/GPU前提</small> | △<br><small>ローカルGPU推奨</small> | -<br><small>クラウドAPI型</small> |
| **基本・推論性能** | 日本語読み上げの安定性 | ◎<br><small>非自己回帰・PER 0.43%〜0.73%</small> | ◯<br><small>高品質だが稀に読み誤り</small> | ◯<br><small>Irodori-TTS v5準拠</small> | ◯<br><small>蒸留版でも高品質</small> | ◯<br><small>多言語で自然</small> | ◎<br><small>商用最高水準</small> |
| **表現力・多機能** | 感情・スタイル制御 | △<br><small>話者追加・ピッチ幅調整中心</small> | ◎<br><small>絵文字による直感的な制御</small> | ◯<br><small>v5系の仕様に対応</small> | ◯<br><small>元のモデル仕様を継承</small> | ◯<br><small>音声デザイン機能あり</small> | ◎<br><small>豊かな感情・SSML等</small> |
| **表現力・多機能** | ゼロショットボイスクローン | ×<br><small>10〜30秒から追加学習方式</small> | ◎<br><small>短い参照音声で即時複製</small> | ◎<br><small>voice file生成に対応</small> | ◎<br><small>蒸留版でも対応</small> | ◎<br><small>高品質クローニング対応</small> | ◎<br><small>即時・プロ複製あり</small> |
| **表現力・多機能** | 多言語対応 | ×<br><small>日本語特化</small> | ×<br><small>日本語中心</small> | ×<br><small>日本語特化</small> | ×<br><small>日本語特化</small> | ◎<br><small>多言語対応</small> | ◎<br><small>多言語・吹き替え対応</small> |
| **運用・ライセンス** | ローカル完結・OSS | ◎<br><small>Apache-2.0・完全ローカル</small> | ◎<br><small>OSS・ローカル実行可</small> | ◎<br><small>Apache-2.0・単一バイナリ</small> | ◎<br><small>OSS・モデル公開</small> | ◎<br><small>OSS・ローカル実行可</small> | ×<br><small>プロプライエタリSaaS</small> |
| **運用・ライセンス** | 日本語ドキュメント・UI | △<br><small>README英語・GUIなし</small> | △<br><small>デモあり・基本英語</small> | △<br><small>CLI中心・英語中心</small> | △<br><small>モデルカード中心</small> | △<br><small>英語中心</small> | ◯<br><small>Web UI完備・日本語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **chibi-tts** | 4.5Mパラメータ・ソース・フィルターボコーダー採用の超軽量日本語TTS | ブラウザ（WASM）単体で実時間の数十倍で動作、3.1 MB（int4）、完全決定論・高PER精度、Apache-2.0 | 標準2話者のみ、感情制御や多言語は非対応、ゼロショット複製は不可 | - |
| **Irodori-TTS** | Flow Matchingベースの日本語TTS（chibi-ttsの教師モデル） | 絵文字での感情・スタイル制御、高品質な肉声感、ゼロショット複製 | GPU前提でモデルが重く、ブラウザ完結には不向き | 感情表現豊かな長文ナレーションやゼロショット複製をGPU環境で行いたい場合 |
| **irodori-cpu** | Irodori-TTS v5系をCPUのみで動かす単一C++バイナリ | GPU/Python不要、OpenAI互換API（`serve`）搭載、高い表現力 | ブラウザ上でのWASM直接実行は非対応、ファイルサイズが大きい | サーバーやVM上でGPUなしのまま高品質な日本語TTS APIを運用したい場合 |
| **Irodori-TTS Distill** | DeNA AIによるIrodori-TTSのPDD蒸留高速化版 | 2〜4ステップで最大11倍超の高速化、元の品質を高く維持 | 主にPyTorch/Python環境・GPU利用が前提 | GPUサーバー上でIrodori-TTS品質の音声を低レイテンシで大量生成したい場合 |
| **VoxCPM** | トークナイザーフリーの多言語TTS基盤 | 多言語対応、クリエイティブな音声デザイン、高品質クローニング | ブラウザ向けの超軽量実行は困難 | 日本語だけでなく英語・中国語など多言語の音声合成・複製が必要な場合 |
| **ElevenLabs** | 商用クラウド総合音声AIプラットフォーム | 最高水準の表現力・Web UI・多言語・効果音/音楽生成まで網羅 | 従量課金コスト、外部サーバー送信が必須（プライバシー制約） | コストや外部送信より最高の音質・サポート・多機能性を最優先する場合 |

## **18. 総評**

* **総合的な評価**:
  * chibi-ttsは、「品質は少し妥協しても、ブラウザ単体・CPU環境で安全・高速・安価に日本語を喋らせたい」というこれまで空白だった領域を正面から解決する、極めて完成度の高いオープンソースTTSです。4.5Mパラメータ・int4量子化3.1 MBというサイズでありながら、`chibi-yomi` との分離設計と非自己回帰構造によって教師モデルを上回る音素誤り率を達成しており、実務に耐える安定性とエンジニアリングの美しさが光ります。
* **推奨されるチームやプロジェクト**:
  * Webサービス・個人ブログ・ドキュメントサイトにサーバーレスの音声読み上げを組み込みたいフロントエンド/個人開発者。
  * 入力テキストを外部サーバーに送れないプライバシー重視のアプリや、オフライン環境で動くデスクトップ/AIコンパニオンアプリを開発するチーム。
  * 10〜30秒の自社・許諾済み音声を使って軽量なカスタム日本語ボイスをWeb配信したいクリエイターやスタートアップ。
* **選択時のポイント**:
  * 「ブラウザ完結・超低メモリ・低遅延・ランニングコストゼロ・高い読み上げ再現性」を重視するなら、chibi-tts（＋`chibi-yomi`・`chibi-runtime`）が最有力候補となります。一方、絵文字等による豊かな感情表現やゼロショットの即時ボイスクローニング、サーバー側でのOpenAI互換API運用が必要な場合は `Irodori-TTS` や `irodori-cpu`、多言語対応が必要なら `VoxCPM`、商用最高品質とGUIの充実度を求めるなら `ElevenLabs` を選択するのが合理的です。
