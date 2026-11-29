---
title: "Moodreel 調査レポート"
tool_name: "Moodreel"
tool_reading: "ムードリール"
category: "AI動画生成"
developer: "gnipbao"
official_site: "https://github.com/gnipbao/moodreel"
date: "2026-11-29"
last_updated: "2026-11-29"
tags:
  - "AI"
  - "オープンソース"
  - "エージェント"
  - "開発者ツール"
  - "動画生成"
description: "参考映像やムードボードから色彩・質感・イージング・カメラ軌道などの視覚およびモーションスタイルを定量計測してコードへ蒸留し、決定論的なJavaScript描画によって新しい映像をフレーム単位でレンダリングするオープンソースツール。"
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料（MIT License）"
  target_users:
    - "開発者"
    - "AIエージェント"
    - "モーションデザイナー"
  latest_highlight: "2026年11月に3DCodeVerse由来のルックエンジン（kit/3dcv）移植、時刻ベース比較精度改善、実写比較ショーケースを追加"
  update_frequency: "高"
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 5
      reason: "参照映像のタイミング・イージング・カメラ動きをCV計測し、再現可能なコードとSTYLE.mdに蒸留できる独自性"
    - point: 4
      reason: "AIコーディングエージェント向けのDirector Skill（SKILL.md）と決定論的レンダリング契約を標準装備"
    - point: 3
      reason: "完全ローカル・APIキー不要・MITライセンスで無料利用でき、HyperFramesやRemotionへのエクスポートも可能"
    - point: 3
      reason: "2D Canvas、Three.js 3D、SDFキャラクター、音楽ビート同期など表現プリミティブ（kit/）が豊富"
  minus_points:
    - point: -3
      reason: "v0.1.0（pre-alpha）段階であり、実写リファレンスでの校正やUI整備は発展途上（学習コストも高め）"
  summary: "AI動画生成の「動きの予測不能さ」を計測とコード描画で克服する革新的なOSSツール。pre-alphaながら技術的完成度が高い。"
links:
  github: "https://github.com/gnipbao/moodreel"
relationships:
  related_tools:
    - "HyperFrames"
    - "Remotion"
    - "ffmpeg-skill"
---

# **Moodreel 調査レポート**

## **1. 基本情報**

* **ツール名**: Moodreel
* **ツールの読み方**: ムードリール
* **開発元**: gnipbao（個人開発者・OSSプロジェクト）
* **公式サイト**: [https://github.com/gnipbao/moodreel](https://github.com/gnipbao/moodreel)
* **関連リンク**:
  * GitHub: [https://github.com/gnipbao/moodreel](https://github.com/gnipbao/moodreel)
  * ドキュメント（ワークフローガイド）: [https://github.com/gnipbao/moodreel/blob/main/docs/workflows.md](https://github.com/gnipbao/moodreel/blob/main/docs/workflows.md)
* **カテゴリ**: AI動画生成
* **概要**: Moodreelは、「Moodboard in, reel out」をコンセプトに、参考画像やリファレンス動画から視覚的特徴（カラーパレット、質感、タイポグラフィ、レイアウト）とモーション特性（イージング曲線、スタッガー、カメラ移動、カット割り）を定量計測し、再利用可能なスタイルパック（`STYLE.md`・証拠台帳 `LEDGER.md`・JavaScript描画キット）へ蒸留するオープンソースツールです。生成AI（拡散モデル）に頼らず、`window.render(t)` による決定論的なコード描画でフレーム単位の映像をレンダリングするため、AIコーディングエージェントと組み合わせて再現性の高いモーショングラフィックスや3D/2D映像を制作できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の動画生成AIは「見た目」は模倣できても、カットのタイミング、イージング曲線、カメラ軌道といったモーションのニュアンスを制御・再現することが困難でした。また、VLM（視覚言語モデル）に映像を見せてコードを書かせても、時間軸の精度が低いという課題があります。Moodreelはコンピュータビジョンによる定量計測と決定論的レンダリングを組み合わせることで、このギャップを解消します。
* **想定利用者**: プログラマブル動画制作を行う開発者、AIコーディングエージェント（Claude Code等）を活用するクリエイター、リファレンス映像の演出を正確に再現・応用したいモーションデザイナー。
* **利用シーン**:
  * **スタイル蒸留（Distill）**: 既存のブランド動画やデザイン画像から色彩・質感・動きのルールを抽出し、自社専用のスタイルパック（`STYLE.md` + `kit/`）を作成する。
  * **エージェント主導の動画制作（Produce）**: 同梱の `skills/moodreel/SKILL.md` をAIエージェントに読み込ませ、企画（`TREATMENT.md`）からコード描画、黒フレーム検査、MP4納品までを一貫して自動実行する。
  * **リメイクの定量検証（Compare）**: リファレンス動画と制作したリメイク動画をフレーム・ウィンドウ単位で比較し、カットのズレやモーション速度の差異を数値で特定して修正する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー / デザイナー"]
    A[参考映像や制作指示を入力]
    F[スタイルフレーム・完成映像を確認]
  end
  subgraph Agent["AIコーディングエージェント"]
    B[計測結果と証拠を読み解く]
    D[STYLE.mdと描画コードを作成]
  end
  subgraph CLI["Moodreel CLI (Python / CV)"]
    C[色彩・質感・モーションを定量計測]
    E[黒フレーム・時間整合性を検証]
  end
  subgraph Renderer["レンダラー (Node.js / Chrome / FrameVelo)"]
    G[window.render(t)をフレーム単位でMP4出力]
  end
  A --> B
  B --> C
  C --> D
  D --> G
  G --> E
  E --> F
```

* **代表的な流れ**: ユーザーが参考映像や制作テーマを提示すると、AIコーディングエージェントがMoodreel CLIを用いてリファレンスの色彩・動きを定量計測します。計測結果に基づきエージェントがスタイル定義と決定論的なJavaScript描画コードを記述し、レンダラーが静止画（スタイルフレーム）やMP4を生成、CLIが品質チェックを行ったうえでユーザーに提示します。

## **3. 主要機能**

* **参照映像の定量計測（`intake` / `measure` / `motion`）**: 画像・動画から背景色・インク色・アクセント色、粒子・表面質感、フォントサイズ比、レイアウト密度、イージング曲線（`power3.out` 等）、スタッガー間隔、カメラワークを自動計測し、`MEASURE.md` として出力します。
* **スタイルパック蒸留と証拠台帳（`kit` / `scaffold` / `pack`）**: 計測値をもとに `kit/tokens.js` や `kit/motion.js` を自動生成し、11セクションの `STYLE.md` と根拠を記録する `LEDGER.md` を組み合わせた再利用可能なスタイルパックを構築します（`--strict` 指定で根拠のない値をエラー化）。
* **決定論的コード描画プリミティブ（`kit/` ライブラリ）**: 2D Canvas、WebGL/Three.js向けのトゥーン調シェーディング（`look3d.js`）・ポストプロセス（`post3d.js`）・GPUシェーダー層（`gl.js`）、ドット絵（`pixel.js`）、筆致・水彩表現（`brush.js`）、フォント輪郭解析（`outline.js`）などの無依存ESモジュールを提供します。
* **AIエージェント向けディレクタースキル（`skills/moodreel/SKILL.md`）**: コーディングエージェントが「監督」として振る舞うための詳細な手順書と検証ゲートを備え、`uv run moodreel` コマンド群を自律的に呼び出して映像制作を進められます。
* **リメイク比較・ショット解析（`compare` / `diff` / `origin` / `dossier` / `pose`）**: リファレンスとリメイクを時刻ベースでサンプリング比較し、差異が大きい時間窓のランキング、カットのフレーム単位のズレ、3Dカメラのピッチ・ヨー・ロール・距離の推定を行います。
* **音楽・ナレーション同期と自動品質検査（`music` / `score` / `sync` / `voice` / `film check`）**: 楽曲のビート・ドラムヒット・歌詞タイミングを解析した `music-data.js` による音ハメ演出、-14 LUFSへの音声正規化、黒フレーム検出やテキスト読了時間の自動チェックを実行します。
* **外部フレームワーク出力とソーシャルウォール（`export` / `wall`）**: 制作した映像を `HyperFrames` や `Remotion` 形式のコンポジションへエクスポートできるほか、YouTubeやBilibiliの公開投稿を収集して4Kの口コミウォール動画を生成する機能も備えています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Python製のコンピュータビジョン計測・CLIオーケストレーション層と、Node.js（Puppeteer / Chrome または FrameVelo）＋ブラウザCanvas/WebGLによる決定論的フレームレンダリング層を組み合わせた、**完全ローカル完結型のクライアント処理構成**です。

```mermaid
flowchart LR
  subgraph Input["入力・リファレンス"]
    Ref["参考画像・動画 (PNG / MP4)"]
    Spec["制作指示・TREATMENT.md"]
  end

  subgraph PythonCore["計測・管理層 (Python / OpenCV / SciPy)"]
    Measure["measure / dossier / sync\n(色彩・イージング・カメラ・ビート解析)"]
    Check["frame-check / motion-check / film check\n(品質・再現性検証)"]
  end

  subgraph CodeGen["スタイル・映像コード (JavaScript ES Modules)"]
    Tokens["STYLE.md / tokens.js / motion.js"]
    MainJS["main.js: window.render(t)"]
    Kit["kit/ (stage, gl, look3d, pixel, brush)"]
  end

  subgraph RenderEngine["レンダリング層 (Node.js / render.mjs)"]
    Chrome["Headless Chrome + x264\n(ビット単位の完全再現)"]
    FrameVelo["FrameVelo + WebCodecs\n(macOS GPU高速エンコード)"]
    FFmpeg["FFmpeg / FFprobe\n(音声ミックス・-14 LUFS正規化)"]
  end

  Ref --> Measure
  Measure --> Tokens
  Spec --> MainJS
  Tokens --> MainJS
  Kit --> MainJS
  MainJS --> Chrome
  MainJS --> FrameVelo
  Chrome --> FFmpeg
  FrameVelo --> FFmpeg
  FFmpeg --> Check
```

* **主要コンポーネントとデータフロー**:
  1. **計測パイプライン（Python）**: `opencv-python-headless`、`numpy`、`scipy`、`pillow` を用い、リファレンス映像からフレームごとの特徴量を抽出します。オプションで CSD（Contrastive Style Descriptor）埋め込みモデル（約2.4GBダウンロード）によるスタイル類似度評価も利用可能です。
  2. **ページ契約（Page Contract）**: すべての映像は `index.html` と `main.js` で構成され、`window.DUR`（総尺）、`window.READY`（フォント・画像読込完了）、`window.render(t)`（時刻 `t` のみから描画する純粋関数）を公開します。過去フレームの状態を持ち越さないため、並列ワーカーによる分割レンダリングや任意フレームの即時シークが可能です。
  3. **デュアルレンダリングエンジン**:
     * **Chromeエンジン**: 各ワーカーが独立した Headless Chrome プロセスを起動し、vsync待機を無効化してフレームごとにスクリーンショット（8〜18ms/フレーム程度）を撮影・結合します。2D Canvas をソフトウェア描画に固定することで、GPU差異による1〜2レベルのピクセル揺らぎを排除し、ベンチマーク等で求められる**ビット単位の再現性**を保証します。
     * **FrameVeloエンジン**: macOS環境で `--engine auto` 時に優先選択される高速エンジンです。Canvas を GPU 上の `VideoFrame` として直接 WebCodecs ハードウェア H.264 エンコーダへ渡し、Node.js や x264 を経由せず高速に動画を生成します。
* **特筆すべき要素技術**:
  * **SDFキャラクターモデリング（`moodreel model`）**: 符号付き距離場（Signed Distance Fields）で定義したキャラクターをメッシュ化・リグ付けし、閉じたパーツや浮遊・貫通（ペネトレーション）を自動検査する機能を備えています。
  * **モーション測定ベンチマーク**: 12本のコード描画テスト映像を用いたベンチマーク（`bench/motion/REPORT.md`）において、クリーン環境で99個のターゲット特性中95個を検出し、誤検出率を制御した定量的精度検証が行われています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.11以上および `uv`
  * Node.js 22.18以上（`package.json` 上の `engines` 指定は `>=20`）および `npm`
  * `ffmpeg` および `ffprobe` がパスに通っていること
  * アカウント登録・クレジットカード登録・外部APIキーは不要（ローカルのみで動作）
* **インストール/導入**:

  ```bash
  git clone https://github.com/gnipbao/moodreel.git
  cd moodreel
  uv sync --locked
  npm ci
  ```

  ※初回インストール時に依存関係と Puppeteer 用の Chrome がダウンロードされます。AIエージェントから直接 `moodreel` を呼び出す場合は `uv tool install --editable .` の実行が推奨されています。

* **初期設定**:
  * 基本利用にあたって設定ファイルや環境変数の作成は不要です。
  * スタイル埋め込み比較を使う場合は `uv run moodreel csd setup`（約2.4GB）、オーケストラ音源を使う場合は `uv run moodreel samples fetch`（約272MB、CC0）を任意で実行します。

* **クイックスタート**:
  同梱のサンプル *First Light*（12秒のリソグラフ風サンライズ映像）をレンダリングし、そのまま計測ツールへ入力して動作確認できます。

  ```bash
  # 1. サンプル映像のレンダリング
  uv run moodreel render video examples/first-light --size 1280x720 --fps 24 --engine chrome --out out/first-light.mp4

  # 2. レンダリングした映像の取り込みと定量計測（out/print-study/MEASURE.md が生成される）
  uv run moodreel intake out/print-study out/first-light.mp4
  uv run moodreel measure out/print-study
  ```

## **6. 特徴・強み (Pros)**

* **「感覚」ではなく「数値とコード」でスタイルを再現**: リファレンス映像のイージング曲線、フレーム単位のカット位置、色彩比率、カメラのパン・ズーム量を定量計測し、証拠台帳（`LEDGER.md`）付きのコードへ落とし込めるため、制作の再現性と修正容易性が極めて高いです。
* **AIコーディングエージェントとの親和性**: `SKILL.md` によるディレクター指示体系と、`window.render(t)` のステートレスな設計、`film check` などの自己検証コマンドにより、AIエージェントが人間の手戻りを減らしつつ自律的に映像を仕上げられます。
* **豊富な組み込みスタイルと表現力**: 59種類のインポート済みスタイルガイドと3種類の蒸留済みスタイルパック（Ink Chronicle、Signal Plates、ASCII Glitch Launch）を同梱し、2DグラフィックスからThree.jsを用いたイラスト調3D、ピクセルアートまで幅広く対応します。
* **既存エコシステムへの出口戦略**: `moodreel export hyperframes` や `moodreel export remotion` を備えており、Moodreelで設計・描画したアニメーションを他ツールへ橋渡しできます。

## **7. 弱み・注意点 (Cons)**

* **pre-alpha（v0.1.0）段階の開発途上ツール**: 実世界の実写リファレンスに対する計測校正や人間による主観評価ベンチマークは進行中であり、複雑な実写映像からのスタイル抽出には人間の目視確認や微調整が必要です。
* **環境構築と学習コストの高さ**: Python（`uv`）、Node.js、Puppeteer（Chrome）、FFmpeg を組み合わせたローカル開発環境が前提であり、一般的なGUI動画編集ソフトやブラウザ型SaaSと比べると導入・習得のハードルが高めです。
* **日本語UI・ドキュメントの未整備**: READMEおよびワークフローガイドは英語と簡体字中国語のみで提供されており、日本語ドキュメントや日本語GUIは存在しません（テキスト描画時の日本語改行処理 `wrap` 等は `kit/text.js` で一部対応）。
* **オプション機能（`kit/3dcv/`）のライセンス境界**: `--with 3dcv` オプションで3DCodeVerse由来のルックエンジンを組み込んだ場合、その部分のライセンスが **CC BY-NC-SA 4.0（非商用・同一条件継承）** となるため、商用案件では利用できません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版（MIT License）** | 無料 | 全CLIコマンド、計測機能、2D/3D描画キット、59種以上のスタイルガイドを無制限に利用可能（商用利用可） |
| **3DCodeVerse移植キット（`--with 3dcv`）** | 無料（非商用のみ） | CC BY-NC-SA 4.0 に基づき利用可能。商用利用不可・クレジット表記および同一条件での共有が必須 |

* **課金体系**: 完全無料のオープンソースソフトウェア（API課金なし、ローカルリソースのみで動作）。
* **無料トライアル**: 該当なし（全機能を無料で即時利用可能）。

## **9. 導入実績・事例**

* **導入企業**: 公開企業事例なし（2026年10月公開の個人OSSプロジェクトのため）。ただし、リポジトリ内のリメイク比較ショーケースにおいて、実在のローンチ映像やSNS上のモーショングラフィックス（*Artistic Butterflies*、*Skillry → Knackly → Tidepool*、*Scarlet Sheath → Ember Rift*）をターゲットとした高精度なスタイル再現・フレーム一致事例が公開されています。
* **導入事例**: *Skillry* のローンチ映像からアイコン表示時間（5〜6フレーム）やタイピング速度（秒間約36文字）を計測し、架空のAPI *Tidepool* のローンチ映像へ同じリズムを移植した事例などがあります。
* **対象業界**: ソフトウェア・SaaSの製品ローンチ動画制作、テクニカルマーケティング、インディーズゲームやクリエイティブコーディング分野。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の [README.md](https://github.com/gnipbao/moodreel/blob/main/README.md)（英語・簡体字中国語）、[docs/workflows.md](https://github.com/gnipbao/moodreel/blob/main/docs/workflows.md)、[kit/README.md](https://github.com/gnipbao/moodreel/blob/main/kit/README.md)、および `skills/moodreel/references/` 配下の詳細リファレンス群が充実しています。
* **コミュニティ**: [GitHub Issues](https://github.com/gnipbao/moodreel/issues) および Pull Requests を中心に運営されています（DiscordやSlack等の専用チャットコミュニティは未公開）。
* **公式サポート**: 商用エンタープライズサポート窓口はなく、GitHub Issues でのバグ報告・質問対応が基本となります（対応言語：英語・中国語）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Web API / REST API は提供されていませんが、Python CLI（`moodreel`）および Node.js レンダラー（`render/render.mjs`）をサブプロセスとして呼び出すプログラマティックな利用、ならびに `window.render(t)` ページ契約による連携が可能です。
* **外部サービス連携**:
  * **HyperFrames / Remotion**: `moodreel export` コマンドによるコンポジション出力に対応。
  * **FrameVelo**: macOS環境でのGPUダイレクト動画エンコード連携。
  * **YouTube / Bilibili**: `moodreel wall` コマンドによる公開投稿の検索・録画・4K口コミウォール生成。
  * **Claude Code / Cursor等のコーディングエージェント**: `skills/moodreel/SKILL.md` を通じたエージェント統合。
  * **Three.js / WebGL**: `kit/three.js`、`kit/look3d.js`、`kit/post3d.js` による3D描画連携。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **JavaScript (ES Modules) / Canvas / WebGL** | ◎ | 映像描画のネイティブ言語であり、`kit/` プリミティブが直接利用可能 | React等のJSXフレームワークとは設計思想が異なる |
| **Python 3.11+ (`uv` / OpenCV)** | ◎ | 計測・比較・CLIパイプラインの基盤であり、拡張や独自解析スクリプトの追加が容易 | 映像描画自体はJS側で行うため両言語の環境が必要 |
| **AIコーディングエージェント (Claude Code等)** | ◎ | `SKILL.md` と自己検証コマンドが完備されており自律制作に最適 | エージェントのトークン消費量が多くなる傾向 |
| **macOS (Apple Silicon等)** | ◎ | FrameVeloによる高速GPUエンコードと `moodreel voice` ナレーション生成に対応 | Linux/WindowsではChromeエンジン主体となる |
| **React / Remotion** | ◯ | `export remotion` で成果物を移行可能 | 双方向のリアルタイム編集には向かない |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル実行型CLIツールのため、アカウント認証・SSO・2段階認証の仕組みはありません。
* **データ管理**: すべての映像処理・計測・レンダリングはユーザーのローカル環境内で完結し、外部クラウドサーバーへ素材や制作データが送信されることはありません（オプションのCSDモデルやオーケストラ音源の初回ダウンロード、および `wall` コマンドでの公開SNS取得を除く）。
* **準拠規格**: OSSライブラリのため、ISO27001やSOC2などの企業向けコンプライアンス認証は取得していません（公式サイト・リポジトリで該当認証の公開なし）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: GUIタイムラインエディタは持たず、すべてコマンドライン（CLI）とコード（JavaScript / Markdown）で操作します。一方で、`review`、`sheet`、`frame-check` などのコマンドがコンタクトシート画像や比較動画を自動生成するため、視覚的な確認作業は体系化されています。
* **学習コスト**: 導入時には `uv`・Node.js・FFmpeg の知識が求められ、映像制作には時間関数 `window.render(t)` やイージング、スタイル台帳の概念を理解する必要があるため、学習コストは中〜高めです。ただし、AIコーディングエージェントに `SKILL.md` を渡して操作を委任することで、人間側のコーディング負荷を大幅に下げることができます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **計測→検証→本制作のステップを厳守する**: いきなり本番映像を描画せず、`measure` → `frame-check`（静止画）→ `sketch` + `motion-check`（無彩色図形での動き検証）の順で段階的に精度を固めるのが推奨されます。
  * **決定論的描画の徹底**: 乱数には `kit/core.js` のシード付き `rng` を使い、`Date.now()` やフレーム間の状態保持を完全に排除することで、マルチワーカー並列レンダリングとモーションブラー（`--samples`）が破綻なく動作します。
  * **再現性比較時は `--engine chrome` を指定する**: 開発中の高速プレビューには FrameVelo を使いつつ、ベンチマークやリメイク比較の厳密な検証では `--engine chrome` を使用してビット単位の一致を担保します。
* **陥りやすい罠 (Antipatterns)**:
  * **リファレンスの構図・固有名詞の丸コピー**: `scene-check` で警告される通り、スタイル（色彩・動きの文法）ではなくリファレンス固有のレイアウトやロゴをそのまま流用すると著作権や独自性の問題が生じます。
  * **非商用キットの誤用**: 商用プロジェクトで `moodreel film new ... --with 3dcv` を実行すると、CC BY-NC-SA 4.0 の制約が成果物全体に及ぶため注意が必要です。
  * **VLMの「目視」だけでタイミングを決めること**: 視覚言語モデルは見た目の再現度は高いものの時間計測が苦手なため、必ず `moodreel measure` や `compare` の数値を根拠にパラメータを設定します。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub リポジトリ（Stars / Issues / コミット動向）、技術メディア紹介記事（Sina等の開発者向け解説記事）
* **総合評価**: 公開レビューサイト（G2 / Capterra / ITreview）への掲載はまだありません（GitHubスター数：220、フォーク数：28 ※2026年11月時点）。
* **ポジティブな評価**:
  * 「生成AIにプロンプトを投げて動きを『運任せ』にするのではなく、リファレンスのリズムやイージングを計測してコードに落とし込むアプローチがエンジニアにとって非常に合理的」
  * 「`compare` や `diff` により、『何秒目が何倍遅いか』『何フレームズレているか』を客観的に特定できる点が実用的」
  * 「MITライセンスのコアに59種類のスタイルガイドやThree.js・SDFキャラクターの仕組みまで揃っており、検証用サンドボックスとして充実している」
* **ネガティブな評価 / 改善要望**:
  * 「pre-alpha（v0.1.0）であるため、ドキュメントや内部コマンドの仕様変更が頻繁に発生している」
  * 「実写映像など複雑なリファレンスに対する計測の自動校正はまだ研究・改善段階にある」
  * 「日本語の公式ドキュメントやGUIエディタがなく、非エンジニアには導入が難しい」
* **特徴的なユースケース**:
  * 既存SaaSの製品紹介動画（*Skillry* など）のタイピング速度やカメラ軌道をリバースエンジニアリングし、自社API（*Tidepool*）のプロモーション動画を短時間で制作するワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-11-27**: ドキュメントを大幅刷新し、バイリンガルREADME（英語・簡体字中国語）に3つの実写・コードリメイク比較ショーケース（*Artistic Butterflies*、*Skillry → Knackly*、*Scarlet Sheath → Ember Rift*）を追加。
* **2026-11-11**: `moodreel pack` においてデモの `kit` リンクと `three.js` 依存関係を保持しつつビルド残骸を除外する修正を実施。
* **2026-11-09**: `moodreel compare` および `measure` のショット読み取りをFFmpegのシーク依存から時刻ベースサンプリング（`t0 + k / 30`）へ変更し、全隣接フレームペアでのモーション計測により再現性を大幅に向上。
* **2026-11-08**: 3DCodeVerseのルックエンジンを `kit/3dcv/`（CC BY-NC-SA 4.0、オプトイン `--with 3dcv`）として移植し、Three.js向けイラスト調シェーディング（`kit/look3d.js`）、ポストプロセス（`kit/post3d.js`）、SDFキャラクター構築（`moodreel model`）を追加。
* **2026-10-25**: リファレンスとソースコードの差分分析研究（`VISION-TO-CODE.md`）に基づき、`moodreel dossier`、`moodreel pose --track`、`moodreel sync`（ビート同期指紋計測）を導入。
* **2026-10-23**: GitHubにてリポジトリ初回公開（v0.1.0 pre-alpha）。

（出典: [GitHub リポジトリ（CHANGELOG.md / コミット履歴）](https://github.com/gnipbao/moodreel/blob/main/CHANGELOG.md)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Moodreel | HyperFrames | Remotion | ffmpeg-skill |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | コードによる動画生成 | ◎<br><small>JS (window.render(t))</small> | ◎<br><small>HTML/CSSネイティブ</small> | ◎<br><small>React / TypeScript</small> | △<br><small>FFmpegコマンド生成中心</small> |
| **独自強み** | スタイル計測・蒸留 | ◎<br><small>色彩・動き・カメラをCV計測</small> | ×<br><small>手動設計・プロンプト依存</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **AI連携** | エージェント向けスキル | ◎<br><small>SKILL.md & 自己検証完備</small> | ◎<br><small>エージェント主導に特化</small> | ◯<br><small>Agent Skills / WebMCP</small> | ◎<br><small>MCP / Agent Skill提供</small> |
| **プレビュー・UI** | GUI Studio / 編集画面 | △<br><small>CLI・静止画比較中心</small> | ◯<br><small>Studio UI搭載</small> | ◎<br><small>高機能Remotion Studio</small> | ×<br><small>CLI / エージェント対話のみ</small> |
| **エンタープライズ** | クラウド・スケール出力 | △<br><small>ローカル並列・外部エクスポート</small> | ◯<br><small>CLIローカル完結中心</small> | ◎<br><small>Lambda / WebGPU対応</small> | △<br><small>ローカル実行中心</small> |
| **ライセンス・料金** | 無料商用利用のしやすさ | ◎<br><small>MIT（3dcv除く）</small> | ◎<br><small>オープンソース</small> | ◯<br><small>個人/小規模は無料・企業有償</small> | ◎<br><small>オープンソース</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Moodreel** | 参照映像の定量計測とスタイル蒸留に特化したコード動画ツール | 動きや色彩を数値根拠付きで再現・比較でき、2D/3D表現キットが豊富 | pre-alpha段階でUIがCLI中心、環境構築がやや重い | リファレンス映像の演出を正確に再現・応用したい場合や、AIエージェントにスタイルを一貫させたい場合 |
| **HyperFrames** | HTML/CSSをそのままMP4化するエージェント向けOSSフレームワーク | バンドラー不要のシンプルなHTML構成とStudio UI | スタイル抽出や高度な3D・モーション解析機能はない | Web標準のHTML/CSS知識だけでAIエージェントに動画を量産させたい場合 |
| **Remotion** | React/TypeScriptで動画を構築する成熟したプログラマブル動画基盤 | WebGPU対応、AWS Lambda分散レンダリング、充実したStudioとエコシステム | 大規模商用利用は有償ライセンスが必要、スタイル逆算機能はない | 本番プロダクトへの組み込みや大量のデータ駆動型動画生成を行う場合 |
| **ffmpeg-skill** | AIエージェントにローカルのFFmpeg動画・音声編集を提供するMCP/スキル | 既存動画のカット・結合・エンコードなどの編集作業が手軽 | ゼロからモーショングラフィックスを描画・設計する用途には不向き | 既存の動画素材をAIエージェント経由で素早く加工・変換したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Moodreelは、AI時代の動画制作における「プロンプト任せで動きの再現性がない」という根本的な課題に対し、「コンピュータビジョンによる定量計測＋証拠台帳＋決定論的コード描画」という極めてエンジニアリング志向の解決策を提示した意欲的なオープンソースツールです。まだv0.1.0（pre-alpha）ながら、テストベンチマークや詳細なリメイク比較ツール群を備えており、技術的な完成度と独自性は非常に高く評価できます。
* **推奨されるチームやプロジェクト**:
  * AIコーディングエージェントを活用して品質の安定した製品ローンチ動画や解説動画を制作したい開発者・スタートアップ。
  * 既存のブランドガイドラインや参考モーショングラフィックスの「リズムと質感」をコード資産として体系化・再利用したいクリエイティブチーム。
* **選択時のポイント**:
  * 本番サービスでのクラウド分散レンダリングやGUIでの細かな編集を重視する場合は **Remotion**、シンプルなHTMLベースで素早くエージェント連携したい場合は **HyperFrames** が適しています。一方で、「手本となる映像のスタイルや動きを分解・計測し、AIエージェントと協力して高精度なコード描画映像を作り込む」というワークフローを求めるなら、**Moodreel** が最も強力な選択肢となります。
