---
title: image-to-live2d 調査レポート
tool_name: image-to-live2d
tool_reading: イメージ トゥ ライブツーディー
category: VTuber/アバター配信
developer: 株式会社Mavericks（Mavericks, inc. / mvrks-inc）
official_site: https://github.com/mvrks-inc/image-to-live2d
date: '2026-12-22'
last_updated: '2026-12-22'
tags:
  - AI
  - オープンソース
  - エージェント
  - VTuber
  - 2Dアニメーション
description: 1枚の立ち絵イラストからパーツ分割・隠れ面の補画・リギング・表情や動作の生成を行い、Live2D Cubismランタイム形式のモデルと試写ビューアを自動構築するAIエージェント向け非公式スキル。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（OSS、別途エージェント利用料や画像生成API従量課金が発生する場合あり）
  target_users:
    - 開発者
    - VTuber
    - 動画クリエイター
  latest_highlight: 2026年12月にプレビュー版を公開し、笑顔やウインク時のまつ毛描画保持の改善とNoLang連携ドキュメントの更新を実施
  update_frequency: 不定期
evaluation:
  score: 78
  base_score: 70
  plus_points:
    - point: 6
      reason: 1枚の立ち絵からパーツ分割・補画・リギング・表情/動作/演技生成・試写・ビューア作成までを一気通貫で自動化できる高い実用性
    - point: 5
      reason: Apache License 2.0のOSSとして公開され、Codex・Claude Codeの両方に対応し標準Live2D Cubism形式で出力可能
    - point: 4
      reason: 日本語のREADME・ガイド・トラブルシューティングおよび日本語/英語切替対応のブラウザビューアを標準提供
    - point: 3
      reason: テキストから動画を生成するAIサービスNoLangとの連携（専用ZIP書き出し）に対応
  minus_points:
    - point: -4
      reason: プレビュー版のため立ち絵のポーズや装飾によっては仕上がりにばらつきがあり、不自然な動きが残る場合がある
    - point: -3
      reason: C++17コンパイラ、Live2D Cubism SDK for Native（ビューア利用時はSDK for Web）、Python環境など導入の前提条件がやや多い
    - point: -3
      reason: 内蔵画像生成のないエージェントではOpenAI/Geminiの画像API従量課金が発生し、手動用意を除くと完全無料では完結しにくい
  summary: 1枚の立ち絵から実用的なLive2Dモデルを一貫生成できる野心的なOSSエージェントスキルだが、プレビュー版の品質差と環境構築の手間には留意が必要。
links:
  github: https://github.com/mvrks-inc/image-to-live2d
videos:
  youtube: https://youtu.be/3rPOtN6jAOY
  youtube_shorts: https://youtu.be/eWCIVgQ235A
relationships:
  related_tools:
    - Live2D
    - Inochi2D
    - Mesh Avatar Studio
    - Claude Code
    - OpenAI Codex CLI
    - Oshibana 2D
---

# **image-to-live2d 調査レポート**

## **1. 基本情報**

* **ツール名**: image-to-live2d
* **ツールの読み方**: イメージ トゥ ライブツーディー
* **開発元**: 株式会社Mavericks（Mavericks, inc. / GitHub組織: [mvrks-inc](https://github.com/mvrks-inc)、公式サイト: [https://www.mvrks.co.jp/](https://www.mvrks.co.jp/)）
* **公式サイト**: [https://github.com/mvrks-inc/image-to-live2d](https://github.com/mvrks-inc/image-to-live2d)
* **関連リンク**:
  * GitHub: [https://github.com/mvrks-inc/image-to-live2d](https://github.com/mvrks-inc/image-to-live2d)
  * ドキュメント: [はじめての1体（docs/getting-started.md）](https://github.com/mvrks-inc/image-to-live2d/blob/main/docs/getting-started.md) / [うまくいかない時（docs/troubleshooting.md）](https://github.com/mvrks-inc/image-to-live2d/blob/main/docs/troubleshooting.md)
* **カテゴリ**: VTuber/アバター配信
* **概要**: `image-to-live2d` は、AI動画生成サービス「NoLang」を開発する株式会社MavericksがApache License 2.0で公開した、AIエージェント（Codex・Claude Codeなど）向けの非公式スキルパッケージです。1枚の立ち絵イラストからパーツ分割・隠れ面の補画・リギング・表情や動作の生成・試写検査までを自動化し、標準的なLive2D Cubismランタイム形式（`.moc3`・`.model3.json` 等）のモデルZIPとブラウザビューアを出力します。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来、1枚のイラストからLive2Dモデルを作成するには、PSDレイヤーの細かなパーツ分け、裏面の描き足し（補画）、メッシュ・デフォーマ設計、物理演算やモーション付けといった専門知識と長時間の作業が必要でした。本ツールはこれらの工程をAIエージェントのオーケストレーションとローカル自動ビルドスクリプトに委ねることで、制作ハードルと工数を大幅に削減します。
* **想定利用者**: AIコーディングエージェントを利用する開発者、VTuber・配信者、動画クリエイター、NoLangでキャラクター動画を作りたい制作担当者。
* **利用シーン**:
  * **立ち絵からの迅速なLive2Dプロトタイピング**: 1枚のキャラクター立ち絵を用意し、CodexやClaude Codeに指示するだけで動くLive2Dモデルと試写動画を生成する。
  * **NoLang向けオリジナルキャラクター動画制作**: 書き出した `*-nolang.zip` をNoLangにアップロード（またはNoLang Skill経由で登録）し、セリフごとに表情やしぐさを指定したクイズ動画・解説動画を制作する。
  * **既存Live2Dモデルの診断・修正**: 既存の `.model3.json` やモデルZIPを非破壊で検査し、「表情が出ない」「動作が崩れる」といった原因の特定と修正用ZIPの再作成を行う。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["立ち絵を用意し<br>スキル実行を依頼"]
    G["ビューア・試写を確認し<br>微調整を指示"]
  end
  subgraph Agent["AIエージェント (Codex / Claude Code)"]
    B["姿勢確認・Aポーズ変換と<br>見本画像5枚を準備"]
    C["パーツ分割・隠れ面補画と<br>project.json計測"]
    F["モデルZIP・試写動画・<br>ビューアHTMLを納品"]
  end
  subgraph LocalTool["ローカルスクリプト・Cubism SDK"]
    D["C++17ビルドと<br>Live2Dリギング実行"]
    E["全動作の試写生成と<br>品質検査ループ"]
  end
  subgraph External["外部サービス (任意)"]
    H["画像生成API / NoLang"]
  end
  A --> B
  B -->|"画像生成が必要な場合"| H
  H -->|"見本画像・Aポーズ画像"| B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> G
```

* **代表的な流れ**: ユーザーが立ち絵を置いてエージェントに依頼すると、エージェントが姿勢の確認・見本画像準備・パーツ分割を行い、ローカルのPythonおよびC++17プログラムとLive2D Cubism SDKでモデル構築・試写検査を自動実行します。内蔵画像生成を持たないエージェントでは外部の画像生成APIを利用でき、完成したZIPはそのままNoLangでの動画制作にも渡せます。

## **3. 主要機能**

* **立ち絵のAポーズ自動補正**: 全身が写っていない絵や手を上げたポーズの場合、元絵をキャラクター・絵柄の唯一の参照元として維持したまま、全身で腕を少し離して下ろしたAポーズ画像（`work/input/source.png`）を先に生成してから処理を進めます。
* **パーツ分割と隠れ面の補画**: 頭・目・口・髪・胴体・両腕・手・指などの境界を `project.json` に計測し、腕を動かした際に見える背面や袖の内側などの隠れた領域を補画して透明PNGのレイヤーに分割します。
* **標準リギングと物理演算生成**: 頭・目・口・体・呼吸にCubism標準のパラメータIDを割り当て、髪の揺れ（物理演算）や `.model3.json` の `LipSync`・`EyeBlink` グループを自動設定します。
* **豊富な表情・動作・演技・待機プリセット**: モデルが対応する範囲で、表情最大12種（`happy`、`surprise`、`thinking`、`sad`、`angry`、`excited`、`custom_eye_shadow` 等）、動作最大9種（手を振る `wave`、ピース `custom_peace`、指差し `point`、指ハート `custom_finger_heart`、サムズアップ `thumbs_up` 等）、演技最大12種（目を輝かせる、二度見する、吹き出して笑う等）、待機2種（話す時 `S`・聞く時 `L`）を自動生成します。
* **追加モーションと微調整の対話対応**: 納品後に「手を振る高さを少し下げて」「髪の揺れを弱く」「うなずき（`nod`）と首振り（`shake_head`）を追加して」といった自然言語の指示で再生成・再試写できます。
* **自動試写動画と品質検査ループ**: 顔だけの試写比較（`face/compare.html`）で角度や表情を確認してから全身を構築し、完成したモデルZIPから全動作・代表組み合わせの試写動画（`work/review-01/reel.mp4`、`pairs/`）を生成して自己検査を行います。
* **ブラウザ完結型ビューア（日英切替対応）**: `work/review-01/viewer.html` をダブルクリックで開くだけで、表情・動作・演技・待機ボタンやキーボード操作、パラメータスライダーでモデルを動かして確認できます（Live2D Cubism SDK for Webが必要）。
* **試作の自動整理（リテンション機能）**: キャラクターごとに目視確認済みの直近2版を保持し、整理対象として記録してから24時間経過した古い試作の中間ファイルを自動削除します。原画・PSD・モデルZIP・納品用試写は保護され、`retention.json` で無効化できます。
* **既存モデルの診断・修復**: `model_package.py` や `run_probe.py` を用いて、既存のモデルZIPや `.model3.json` の読み込みエラー、パラメータ範囲、メッシュ変化量を非破壊で診断し、別ZIPとして修正版を出力できます。
* **NoLang連携用ZIPエクスポート**: 元の `*-model.zip` を保持したまま、AI動画生成サービスNoLang向けの `*-nolang.zip` を別ファイルとして書き出せます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの「AIエージェント・スキル＋ネイティブ自動ビルドパイプライン」構成です。エージェント（Codex / Claude Code等）がスキル定義（`SKILL.md`）と多数のリファレンス文書（`references/*.md`）に従って工程を統括し、実処理はローカルPC上のPythonスクリプトとオンザフライでコンパイルされるC++17プログラム（Live2D Cubism SDK for Native連携）が担います。

```mermaid
flowchart TD
  subgraph InputLayer["入力・準備層"]
    SRC["立ち絵画像 (chara.png)"]
    ENV["画像生成 (Codex内蔵 / OpenAI / Gemini API)"]
    SDK_N["Live2D Cubism SDK for Native"]
    SDK_W["Live2D Cubism SDK for Web (任意)"]
  end

  subgraph AgentLayer["AIエージェント層 (SKILL.md)"]
    SHEETS["姿勢補正・見本画像5枚生成"]
    MEASURE["部位計測・project.json作成"]
    QA["目視検査・品質ゲート判定"]
  end

  subgraph BuildLayer["ローカル実行層 (~/.image-to-live2d)"]
    SPLIT["build_avatar.py<br>(パーツ分割・PSD生成)"]
    PRODUCE["produce.py<br>(リギング・モーション生成)"]
    CPP["C++17プローブ・レンダラ<br>(probe.cpp / render.cpp)"]
    PACK["model_package.py<br>(ZIP検証・梱包)"]
  end

  subgraph OutputLayer["成果物・外部連携"]
    ZIP["*-model.zip<br>(.moc3 / .model3.json / 物理 / モーション)"]
    VIEWER["viewer.html<br>(ブラウザ確認UI)"]
    REEL["試写動画・比較画像<br>(reel.mp4 / pairs/)"]
    NOLANG["*-nolang.zip<br>(NoLang動画生成用)"]
  end

  SRC --> SHEETS
  ENV --> SHEETS
  SHEETS --> MEASURE
  MEASURE --> SPLIT
  SPLIT --> PRODUCE
  SDK_N --> CPP
  PRODUCE --> CPP
  CPP --> QA
  QA -->|"崩れ検出時は修正再ビルド"| MEASURE
  QA --> PACK
  PACK --> ZIP
  PACK --> REEL
  SDK_W --> VIEWER
  ZIP --> VIEWER
  ZIP --> NOLANG
```

* **主要コンポーネントとデータフロー**:
  * **作業フォルダ構成**: ユーザーの立ち絵がある作業フォルダ配下に `work/input/`（原画・設定）、`work/ready/project.json`、`work/run-01/build/`（分割パーツ・PSD）、`work/delivery/*-model.zip`、`work/review-01/`（ビューア・試写動画）が生成されます。
  * **ツール専用フォルダ**: 既定では `~/.image-to-live2d`（`AGENT_LIVE2D_HOME` で変更可能）にPython仮想環境、NumPy・Pillow・ffmpeg、抽出したCubism SDK Native/Web資産、`config.json`、`retention.json` が配置されます。
  * **SDKライセンス分離設計**: Live2D Cubism SDKのCoreライブラリやFrameworkはリポジトリや配布ZIP、ビューアHTML内に同梱されません。利用者が公式ページで使用許諾に同意してダウンロードしたSDKからローカルに取り出し、実行時・コンパイル時にリンクおよび読み込みを行います。
* **特筆すべき要素技術**:
  * **オンザフライC++17ビルドとCore検証**: `run_probe.py` や `render.cpp`、`point_probe.cpp`、`extend_rear.cpp` などのC++17ツールをローカルでビルドし、OSに応じた共有ライブラリ（macOSは `.dylib`、Linux/WSL 2は `.so`、Windowsは `.dll`）を通じて実モデルのMOC整合性・パラメータ可動域・頂点移動量を高速検証します。
  * **段階的品質ゲート**: `face_audit.py`、`hair_audit.py`、`hand_sheet.py`、`pixel-qa.md` に基づく自動・目視検査を組み込み、同一の崩れが3回の再ビルドでも解消しない場合は無理に継続せず「試作」として箇所を明示して引き渡す設計になっています。
  * **自動リテンション管理**: `retention.py` により `--keep`（永久保護）と `--reviewed`（確認済み）を管理し、ディスク容量を圧迫しがちな中間ファイルの肥大化を抑制します。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**: macOS（Appleシリコンで動作確認済み）、Linux x86_64 glibc（動作確認済み）、Windows 11 x64（PowerShellでは準備と試写まで動作確認済み、またはWSL 2 Ubuntu）。Intel Mac・Linux arm64は準備のみ対応（未検証）、musl Linux（Alpine等）は非対応。
  * **AIエージェント**: Codex（GPT-6.3 Astra以上を推奨）またはClaude Codeなど。
  * **コンパイラ**: C++17対応コンパイラ（macOSはXcode Command Line Tools、Linuxは `build-essential` 等、Windows PowerShellはMSYS2 UCRT64。macOS/Linuxでは `--compiler zig` も利用可能）。
  * **その他**: Linux/WSL 2では `curl` または `wget`。Windows PowerShellではPython 3.12以上（x64）。
  * **必須SDK**: [Live2D Cubism SDK for Native](https://www.live2d.com/sdk/download/native/) のZIPまたは展開済みフォルダ（使用許諾への同意とダウンロードはユーザー自身が行う）。
  * **任意SDK**: ブラウザビューアを使う場合のみ [Live2D Cubism SDK for Web](https://www.live2d.com/sdk/download/web/)。
  * **画像生成環境**: Codex等の内蔵画像生成を使う場合は不要。他のエージェントではOpenAIまたはGeminiのAPIキー、または手持ちの画像生成AIで用意した見本画像。
* **インストール/導入**:

  ```bash
  # Claude Code の場合
  claude plugin install image-to-live2d --marketplace mvrks-inc/image-to-live2d

  # Codex CLI の場合
  codex plugin marketplace add mvrks-inc/image-to-live2d
  codex plugin add image-to-live2d@image-to-live2d

  # その他のエージェントの場合
  git clone https://github.com/mvrks-inc/image-to-live2d.git
  cd image-to-live2d
  sh install.sh --dest <スキルのフォルダ>
  ```

  インストール後はエージェントを再起動（Claude Codeなら `/reload-plugins` も可）します。Windows PowerShellではMSYS2 UCRT64で依存パッケージを入れた後、スキルフォルダ内で `venv` を作成して `scripts/setup.py` を手動実行します。

* **初期設定**:
  1. Live2D公式ダウンロードページで使用許諾に同意し、Cubism SDK for Native（ビューア利用時はSDK for Webも）をダウンロードして「ダウンロード」フォルダに置きます。
  2. ビューア用SDKの準備は `sh scripts/setup.sh --web-only` で実行できます（esbuildを約5 MBダウンロードし、FrameworkをJavaScriptへ組み立てます）。
  3. Codex以外のエージェントで画像生成APIを使う場合は、作業フォルダに `.env` を作成し、`OPENAI_API_KEY` または `GEMINI_API_KEY` を設定します（以下はプレースホルダー例）。

     ```dotenv
     OPENAI_API_KEY=<YOUR_OPENAI_API_KEY>
     # または
     GEMINI_API_KEY=<YOUR_GEMINI_API_KEY>
     GEMINI_IMAGE_MODEL=gemini-3.1-flash-image
     ```

* **クイックスタート**:
  立ち絵（例: `chara.png`）を置いた作業フォルダでエージェントを開き、次のように依頼します。

  ```text
  image-to-live2d のスキルで、`chara.png` を Live2D モデルにして。
  ```

  完了後、`work/delivery/*-model.zip` と `work/review-01/reel.mp4`、`work/review-01/viewer.html` が生成されます。

## **6. 特徴・強み (Pros)**

* **圧倒的な自動化範囲と一気通貫のワークフロー**: 立ち絵1枚からAポーズ補正、見本画像生成、パーツ分割、補画、リギング、物理演算、表情・動作・演技生成、試写検証、ビューア生成までをエージェントが途切れず実行します。
* **標準Live2D Cubism形式での出力**: 独自フォーマットではなく `.moc3`・`.model3.json`・`.exp3.json`・`.motion3.json` を含む標準ZIPとして出力されるため、Live2Dエコシステム内の既存ツールやビューア、NoLang等でそのまま活用できます。
* **高品質な検証・診断スクリプト群**: 単なる生成スクリプトではなく、C++17でSDKのCoreと直接リンクする `run_probe.py` や顔・髪・手の監査スクリプト、ピクセル単位のQA基準を備え、既存モデルの診断にも対応しています。
* **ライセンス境界の明確なOSS設計**: 本体コードはApache License 2.0で公開され、再配布が制限されるCubism SDK本体はローカルでユーザー取得のZIPから取り込むクリーンな設計になっています。
* **充実した日本語ドキュメントとNoLang連携**: README・はじめての1体・トラブルシューティング・ビューアUIがいずれも日本語に対応しており、NoLang用ZIPの書き出しによって動画制作までスムーズに接続できます。

## **7. 弱み・注意点 (Cons)**

* **プレビュー版ゆえの品質のばらつき**: 横向き・後ろ向き・座った姿勢、手が隠れた絵、長く垂れた袖、細かい装飾が多いイラストでは仕上がりが不安定になり、表情や動きに破綻が残ることがあります。
* **エージェント性能・実行環境の依存度が高い**: 公式ではGPT-6.3 Astra以上のCodexが推奨されており、他のエージェントでは品質が低下する可能性があると明記されています。またC++17コンパイラ、Live2D Cubism SDK、Python環境など初期準備のハードルがやや高めです。
* **APIコストと利用制限**: Codex以外のエージェントで画像生成APIを利用する場合、見本画像5枚＋必要時Aポーズ1枚（および描き直し分）ごとにOpenAIまたはGeminiのAPI料金が発生します。また公式に「お辞儀」モーションは崩れやすいため標準構成から除外されています。
* **日本語対応状況**: ドキュメント、トラブルシューティング、ビューアUIは日本語に完全対応しています。一方、`SKILL.md` や `references/*.md`、スクリプトの標準出力ログは英語で記述されています（エージェントがユーザーの使用言語に合わせて翻訳して報告する設計）。
* **再編集用データの管理が必要**: 衣装の色替えや細かな調整・動作追加を行うには `work/ready/project.json` と `work/run-01/build/`（分割パーツとPSD）を保管しておく必要があり、出力された `*-model.zip` だけからは元に戻せません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS本体（image-to-live2d）** | 無料 | Apache License 2.0。全スクリプト・スキル定義を無償利用・改変可能 |
| **AIエージェント利用料（外部）** | 各社料金に準拠 | Codex / Claude Code等の契約プラン・API利用料が必要 |
| **画像生成API利用料（任意・外部）** | 従量課金 | 内蔵画像生成を持たない場合、OpenAI / Gemini APIの画像生成料金が発生 |
| **Live2D Cubism SDK（外部）** | 利用条件による | 開発・個人・商用条件はLive2D公式の使用許諾契約に準拠 |

* **課金体系**: `image-to-live2d` 自体は完全無料のオープンソースソフトウェアです。実行時に必要なAIエージェント（Codex / Claude Code）および外部画像生成API（OpenAI / Gemini）には各提供元の料金が適用されます。
* **無料トライアル**: OSSのため期間制限なしで利用できます。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月15日に公開されたプレビュー版リポジトリのため、第三者企業の公式導入事例は公開されていません。開発元である株式会社Mavericks自身のAI動画生成サービス「NoLang」との連携デモが公式READMEで公開されています。
* **導入事例**: 公式READMEおよびドキュメントでは、1枚の立ち絵から作成したLive2DモデルをNoLangに登録し、「月の満ち欠けをテーマにしたクイズ動画」でセリフごとに指差しや笑顔を切り替える事例動画が紹介されています。
* **対象業界**: VTuber・バーチャルアバター制作、教育・解説系AI動画制作、インディーゲーム開発、個人クリエイターのコンテンツ制作分野での活用が想定されています。

## **10. サポート体制**

* **ドキュメント**: 日本語・英語の両方で [README](https://github.com/mvrks-inc/image-to-live2d/blob/main/README.md)、[はじめての1体](https://github.com/mvrks-inc/image-to-live2d/blob/main/docs/getting-started.md)、[うまくいかない時](https://github.com/mvrks-inc/image-to-live2d/blob/main/docs/troubleshooting.md)、[CONTRIBUTING.md](https://github.com/mvrks-inc/image-to-live2d/blob/main/CONTRIBUTING.md) が整備されています。さらに `skills/image-to-live2d/references/` 配下に30本以上の詳細な技術リファレンスが収録されています。
* **コミュニティ**: GitHubリポジトリのIssue・Pull Requestでのやり取りが中心です。公開直後（2026年12月22日時点でスター50、フォーク6、オープンIssue 0）のため、大規模な独自フォーラムやDiscord等は公式サイト上では案内されていません。
* **公式サポート**: 非公式スキル・プレビュー版のOSSとして公開されており、有償のSLA付き公式サポートや電話窓口等は公開されていません。不具合報告はGitHub Issues（SDKのビルド失敗時はSDKバージョンを添えて報告）で受け付けています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `image-to-live2d` 自体はREST APIを提供するSaaSではなく、AIエージェントスキルおよびローカルCLIスクリプト群（`build_avatar.py`、`produce.py`、`viewer.py`、`model_package.py`、`run_probe.py`、`nolang.py` 等）として機能します。
* **外部サービス連携**:
  * **Codex / Claude Code**: プラグインマーケットプレイス経由で直接インストール可能。
  * **OpenAI Image API / Gemini API**: 見本画像・Aポーズ画像生成のための外部API連携（`.env` で切替可能）。
  * **Live2D Cubism SDK for Native / Web**: モデル構築・検証およびブラウザビューア表示の中核SDK。
  * **NoLang / NoLang Skill**: 書き出した `*-nolang.zip` を登録し、テキストからLive2Dキャラクター出演動画を生成。
  * **MSYS2 / Zig / ffmpeg**: WindowsでのC++ビルド、macOS/Linuxでの代替コンパイラ、試写動画エンコード連携。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Codex (GPT-6.3 Astra以上)** | ◎ | 公式推奨環境。プラグイン登録でき、内蔵画像生成でAPIキー不要 | モデルの利用契約・制限に依存 |
| **Claude Code** | ◯ | プラグインコマンドで簡単導入でき、`/reload-plugins` に対応 | 別途画像生成APIキー（または手動画像）が必要。品質差の可能性あり |
| **NoLang (AI動画生成)** | ◎ | 専用ZIP書き出し（`nolang.py`）とNoLang Skillで動画化まで直結 | Web版登録や初回OAuth連携が必要 |
| **macOS (Appleシリコン) / Linux (x86_64 glibc)** | ◎ | 開発元の動作確認済み環境。`setup.sh` でPython等を自動導入 | Rosetta経由の端末では停止するためarm64ネイティブ実行が必要 |
| **Windows 11 (PowerShell / WSL 2)** | ◯ | WSL 2ならLinuxと同じ手順。PowerShellも準備と試写まで動作確認済み | PowerShellはMSYS2 UCRT64とPython 3.12+の手動準備・PATH設定が必要 |
| **musl Linux (Alpine等)** | × | 非対応 | Cubism SDK Coreライブラリ要件により動作不可 |

## **12. セキュリティとコンプライアンス**

* **認証**: 本ツール自体のアカウント登録やSSOは不要です。外部画像生成APIを使う場合のみ、ローカル作業フォルダの `.env` に `OPENAI_API_KEY` または `GEMINI_API_KEY` を保存して利用します（`.gitignore` への登録が案内されています）。
* **データ管理**: 立ち絵やPSD、生成されたモデルZIPはローカルの作業フォルダとツール用フォルダ（`~/.image-to-live2d`）に保存されます。外部送信が発生するのは、エージェント本体のLLM処理、および `.env` のAPIキーを使ってOpenAI/Geminiの画像生成APIへ立ち絵を送る場合のみです。エージェントはAPI送信前に課金・送信許可を確認するルールを `SKILL.md` に備えています。なお、出力された `viewer.html` にはモデルデータが含まれるため、第三者への再配布禁止が注意書きされています。
* **準拠規格**: 個人・開発者向けローカル実行のOSSスキルであるため、SOC2、ISO27001、ISMAP等のクラウドサービス向け認証は該当しません。また、著作権や利用規約の観点では、他者のイラストやキャラクターを使う場合は権利者の許可が必要であること、およびLive2D Cubism SDKの使用許諾契約を遵守することが明記されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 主な操作インターフェースはAIエージェントとの自然言語チャットです。ユーザーは「この立ち絵をLive2Dモデルにして」「もう少し笑顔の口角を上げて」といった言葉で指示でき、結果はダブルクリックで開ける日本語/英語対応の `viewer.html`（表情・動作ボタン、再生バー、パラメータスライダー付き）で確認できます。
* **学習コスト**: **中程度（環境構築のみやや高め）**。日々の操作や修正指示は自然言語だけで完結するため直感的ですが、初回導入ではLive2D Cubism SDKのダウンロード、C++17コンパイラの用意、Windows環境ではMSYS2のPATH設定など開発者向けの知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **元絵の条件を最適化する**: 正面に近い向き、全身が収まり腕を少し体から離して下ろした立ち絵、両目が開いていて背景が透明または単色の画像を使うと、少ない補画で高品質なモデルが得られます。
  * **最初のプロンプトでこだわりを伝える**: エージェントは途中で止まらず最後まで自動実行するため、「目の形と髪飾りは崩さない」「動きは控えめに」「うなずきも追加して」といった条件を最初の依頼時にまとめて指定します。
  * **制作データをバックアップする**: 再ビルドや衣装の色替え・修正に備え、`work/ready/project.json` と `work/run-01/build/`（分割パーツ・PSD）は削除せず保管し、重要な版は `retention.py --keep` で保護します。
* **陥りやすい罠 (Antipatterns)**:
  * **モデルZIPだけ残して作業データを消す**: `*-model.zip` からは分割パーツやPSDへ復元できないため、微調整や機能追加ができなくなります。
  * **`.env` をGit管理に含める**: 作業フォルダに作成した `.env`（APIキー記載）を誤ってコミットしないよう、`.gitignore` への除外設定を忘れないことが重要です。
  * **複雑なポーズ・装飾のまま期待しすぎる**: 座りポーズ・長い袖・背面が隠れた手などは品質低下の原因になりやすいため、可能であればAポーズに近い元絵を用意します。
  * **`viewer.html` をそのまま配布する**: ビューアHTMLにはモデルが含まれるため、他者へ配布・公開しないよう注意が必要です。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHubリポジトリ（[mvrks-inc/image-to-live2d](https://github.com/mvrks-inc/image-to-live2d)）、および国内の技術系・AI系Web記事におけるImage-to-Live2D手法全般の反応を調査しました。2026年12月15日公開の新規OSSツールのため、G2・Capterra・ITreviewに個別製品のレビュー登録はありません。
* **総合評価**: GitHubスター数 50 / フォーク数 6 / オープンIssue 0（2026年12月22日時点）。評価サイト上の数値スコアは未登録です。
* **ポジティブな評価**:
  * **制作ハードルの大幅な低下**: 立ち絵1枚からパーツ分け・補画・リギング・表情・動作・ビューア生成までをAIエージェントが自動実行できる点が高く評価されています。
  * **標準Cubism形式とNoLang連携の実用性**: `.moc3` や `.model3.json` を含む標準ZIPに加え、NoLang用ZIPの書き出しにより解説動画やクイズ動画へ直結する点がユニークと紹介されています。
  * **充実した日本語ガイド**: 導入からトラブルシューティング、トラブル時のエージェントへの頼み方例まで日本語で丁寧に用意されている点が好評です。
* **ネガティブな評価 / 改善要望**:
  * **立ち絵依存の品質差と微調整の必要性**: プレビュー版ということもあり、元絵のポーズや装飾によっては細部の崩れが残り、最終的に人の目で確認・修正依頼をする工程が不可欠と指摘されています。
  * **環境構築のハードル**: Live2D Cubism SDKの手動ダウンロードやC++17コンパイラ、WindowsでのMSYS2設定など、非エンジニアには少し重いセットアップが必要です。
  * **商用・配信利用時の権利確認**: 生成AIを挟むモデル制作では、利用するプラットフォームやマーケットプレイス（nizima等）の規約や原画の著作権確認が必須である点が注意点として挙げられています。
* **特徴的なユースケース**:
  * **既存Live2Dモデルの診断ツールとしての利用**: 新規生成だけでなく、既存のモデルZIPや `.model3.json` を渡して「表情が出ない原因を調べて」と非破壊で診断させる使い方が公式 `SKILL.md` でも推奨されています。
  * **AI動画（クイズ・解説）への即時投入**: 手作業でリギングする時間をかけず、キャラクターを動かした短尺動画・クイズ動画を量産するワークフローでの活用が想定されています。

## **16. 直近半年のアップデート情報**

* **2026-12-15**: READMEやドキュメント・プレビュー内のNoLang連携リンク（NoLang Skill・キャラ作成ページ等）を更新（コミット `6a9ce37` / PR #1）。
* **2026-12-15**: 笑顔で目を閉じた際やウインク時のまつ毛の陰影・先端の描画を保持するよう品質改善（コミット `245a20f`）。
* **2026-12-15**: 嬉しい表情の際に上まつ毛の位置を保ちつつ下まぶたを持ち上げる自然な表現に調整（コミット `6e87063`）。
* **2026-12-15**: 初回公開コミットを実施。1枚の立ち絵イラストからLive2Dモデルとモーション試写を構築するスキル一式、ドキュメント、ビューア、NoLang連携機能を提供開始（コミット `e51ef82`）。

（出典: [mvrks-inc/image-to-live2d GitHubリポジトリ（コミット履歴）](https://github.com/mvrks-inc/image-to-live2d/commits/main) / [GitHubリリース一覧](https://github.com/mvrks-inc/image-to-live2d/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | image-to-live2d | Live2D | Inochi2D | Mesh Avatar Studio |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 1枚絵からの自動生成 | ◎<br><small>分割・補画・リギングを自動化</small> | ×<br><small>PSD手動分割と手動設計が必要</small> | ×<br><small>PSD作成と手動リギングが必要</small> | ◎<br><small>AIエージェント連携で作成</small> |
| **基本機能** | Live2D形式(.moc3)出力 | ◎<br><small>標準CubismランタイムZIP出力</small> | ◎<br><small>公式エディタで完全対応</small> | ×<br><small>独自フォーマット(.inp)を使用</small> | ×<br><small>独自WebGLメッシュアバター</small> |
| **品質・表現** | 細部の精密手動編集 | △<br><small>対話修正中心・PSD出力あり</small> | ◎<br><small>業界標準のメッシュ・デフォーマ編集</small> | ◯<br><small>Inochi CreatorでGUI編集可能</small> | ◯<br><small>ローカルエディタで微調整可能</small> |
| **開発・運用** | オープンソース(OSS) | ◎<br><small>Apache License 2.0</small> | ×<br><small>プロプライエタリ（SDK等は規約あり）</small> | ◎<br><small>BSD 2-Clause</small> | ◎<br><small>OSS（GitHub公開）</small> |
| **連携・配信** | 既存VTuberアプリ連携 | ◯<br><small>標準.moc3形式・NoLang対応</small> | ◎<br><small>VTube Studio等と幅広く連携</small> | △<br><small>Inochi Session等専用アプリ中心</small> | △<br><small>WebGL用途が中心</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>ガイド・ビューアが日本語対応</small> | ◎<br><small>UI・マニュアル・サポート完全対応</small> | △<br><small>英語中心で日本語情報が少なめ</small> | ◯<br><small>日本語対応のドキュメント等</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **image-to-live2d** | 1枚の立ち絵からLive2Dモデルを自動生成するAIエージェントスキル | 分割・補画・リギング・表情/動作生成・NoLang連携まで一気通貫で自動化 | プレビュー版のため仕上がり差があり、SDKやC++環境の準備が必要 | 短時間で1枚絵から標準Live2DモデルやNoLang動画用アバターを作りたい場合 |
| **Live2D** | 2Dイラストを立体的に動かす業界標準ソフトウェア群（Cubism Editor / SDK） | 最高水準の表現力・精密な手動編集・VTuber配信やゲーム業界の圧倒的実績 | 学習コストが高く、本格利用は有料PROライセンス（¥15,708/年〜）が必要 | 商用VTuberやゲーム向けにプロ品質のモデルを細部まで作り込みたい場合 |
| **Inochi2D** | ロイヤリティフリーのOSS 2Dパペットアニメーションフレームワーク | 完全OSS（BSD 2-Clause）で商用ロイヤリティ不要、マルチテクスチャ対応 | Live2D形式(.moc3)非互換で、アプリ側のリリース更新が停滞気味 | Live2Dのライセンスコストを避けてOSSで2Dパペットを運用・組込したい場合 |
| **Mesh Avatar Studio** | AIエージェントとローカルエディタで1枚絵から2Dメッシュアバターを作成するOSS | ブラウザ・WebGLベースで軽量、作成後にローカルエディタで視覚的に微調整可能 | Live2D形式(.moc3)との互換性がなく、配信ソフト生態系とは別系統 | Webサービスやアプリに組み込む軽量な2Dメッシュアバターを手軽に作りたい場合 |

## **18. 総評**

* **総合的な評価**:
  * `image-to-live2d` は、これまで熟練のモデラーや長時間の作業に依存していたLive2Dモデル制作を、AIエージェント（Codex / Claude Code）とローカル自動ビルドパイプラインで一気通貫に自動化する革新的なOSSツールです。標準的なLive2D Cubismランタイム形式（`.moc3` / `.model3.json`）で出力され、検証プローブや日本語ビューア、NoLang連携まで備えている点は高く評価できます。一方で、2026年12月公開のプレビュー版であるため元絵による品質差や環境構築のハードルが残っており、本番用途では目視検査と対話修正を前提に活用すべきです。
* **推奨されるチームやプロジェクト**:
  * すでにCodexやClaude Codeを日常的に利用しており、立ち絵から素早くLive2Dモデルやプロトタイプを生成したい開発者・クリエイター。
  * NoLangを使ってオリジナルキャラクターが表情・ジェスチャー付きで喋る解説動画やクイズ動画を量産したいチーム。
  * 既存のLive2DモデルZIPをローカルで自動検証・診断したいエンジニア。
* **選択時のポイント**:
  * **「1枚絵からのスピードと自動化」**を重視し、標準の `.moc3` 形式やNoLang連携が必要であれば `image-to-live2d` が有力な選択肢です。一方、**商用配信・ゲーム向けの最高品質と精密な手動調整**を求める場合は **Live2D**、**ライセンス完全フリーのOSS基盤**を求める場合は **Inochi2D**、**WebGLベースの軽量な自作アバター**で十分であれば **Mesh Avatar Studio** を検討するのが合理的です。
