---
title: Cinetic 調査レポート
tool_name: Cinetic
tool_reading: シネティック
category: エージェントスキル集
developer: Leonxlnx (Leon Lin)
official_site: https://github.com/Leonxlnx/cinetic
date: '2026-12-21'
last_updated: '2026-12-21'
tags:
  - AI
  - エージェント
  - オープンソース
  - 開発者ツール
  - 自動化
  - 動画生成
description: コーディングエージェントがコードから製品ローンチ映像・機能デモ・モーションデザインを演出・合成・音楽同期・検証して出力できるオープンソースのエージェントスキル（Cinetic Studio / Cinetic 2 Remotionキット）。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - スタートアップ
    - マーケター
  latest_highlight: 2026年12月16日にCinetic v3（v3.0.0）を公開。レンダラー非依存のCinetic Studio、8種の合成エフェクトツール、Codex CLIおよびClaude Codeプラグインに対応
  update_frequency: 高
evaluation:
  score: 79
  base_score: 70
  plus_points:
    - point: 6
      reason: コード駆動の高品質モーション設計・8種の合成エフェクト・音楽同期・脚本リハーサルなど独自のディレクション機能が豊富
    - point: 5
      reason: MITライセンスの完全無料OSSで、Codex CLI・Claude Code・スタンドアロンCLIなど複数エージェントに標準対応
    - point: 4
      reason: 2026年9月の公開から約3ヶ月でv3.0.0に到達し、GitHubスター6,700超と極めて活発に開発・更新されている
    - point: 3
      reason: フレーム単位の書き出し検証・ラウドネスを揃えた試聴室・テンポ計測（tempo.py）など実務的な品質検証ツールを同梱
  minus_points:
    - point: -4
      reason: ドキュメントおよび公式UIツールは英語中心で、日本語での公式サポートや国内事例がまだ限定的
    - point: -3
      reason: ローカルで全機能を使うにはPython 3.10+、FFmpeg（libx264/ffprobe）、Skia・OpenCV・HarfBuzz等の依存環境構築が必要
    - point: -2
      reason: 2026年9月公開の新しいプロジェクトであり、G2・Capterra・ITreview等の第三者レビューサイトへの登録がまだない
  summary: コーディングエージェントに映画的な演出・合成・音響設計・品質検証の専門手法を与える革新的なMITライセンスOSSスキルだが、英語中心かつローカル環境構築のハードルがある。
links:
  github: https://github.com/Leonxlnx/cinetic
videos:
  youtube: https://youtu.be/tMbGfGClZP4
  youtube_shorts: https://youtu.be/60nvg5utowo
relationships:
  related_tools:
    - Remotion
    - HyperFrames
    - Manim
    - ffmpeg-skill
    - FFmpeg
    - Anthropic Agent Skills
---

# **Cinetic 調査レポート**

## **1. 基本情報**

* **ツール名**: Cinetic（Cinetic v3 / Cinetic Studio）
* **ツールの読み方**: シネティック
* **開発元**: Leonxlnx（Leon Lin / 個人オープンソース開発者）
* **公式サイト**: [https://github.com/Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
* **関連リンク**:
  * GitHub: [https://github.com/Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
  * ドキュメント: [Studio field guide (`docs/studio.md`)](https://github.com/Leonxlnx/cinetic/blob/main/docs/studio.md)
* **カテゴリ**: エージェントスキル集
* **概要**: Cineticは、コーディングエージェント（Claude Code、Codex CLI等）に組み込むことで、コードベースから製品ローンチ映像・機能デモ・アップデート動画・解説ムービー・キネティックタイポグラフィを制作できるオープンソースのモーションデザインスキルです。最新版のCinetic v3（Cinetic Studio）はレンダラー非依存のポータブルなスキルパッケージとして設計されており、脚本リハーサル、8種のコンポジティングエフェクト、音楽・効果音との同期、書き出しファイルの技術検証までを一貫して支援し、完成動画と編集可能なソースコードの両方を出力します。

## **2. 目的と主な利用シーン**

* **解決する課題**: After EffectsなどのGUI動画編集ソフトに依存せず、かつ「テンプレートを並べただけの単調なコード生成動画」に陥ることなく、プロのモーションディレクター水準のテンポ・カット繋ぎ・タイポグラフィ・音響設計をAIコーディングエージェントから再現可能にすること。
* **想定利用者**: プロダクト開発者、スタートアップのファウンダー・グロース担当、デザインエンジニア、AIコーディングエージェントを活用してリリース告知や技術解説動画を内製したいチーム。
* **利用シーン**:
  * 新製品・新機能のローンチフィルム（22〜32秒程度の1080p/60fps動画）および製品アップデート紹介動画（20〜28秒）の制作
  * 実際のUI操作や状態遷移を伴う機能デモ・ウォークスルー映像の生成
  * 「なぜ日食は毎月起きないのか」といった技術・科学テーマのビジュアル解説記事（25〜38秒）の制作
  * Webサイト向けのシームレスな4秒ループアニメーション、ロゴリビール、キネティックタイポグラフィのコード生成

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["ブリーフ・要件を入力<br>(長さ・形式・目的)"]
    F["完成動画とソースを確認<br>(1語編集・再レンダー)"]
  end
  subgraph Agent["コーディングエージェント"]
    B["Cinetic Studioを読込<br>(演出・脚本を設計)"]
    D["合成・タイポグラフィ実装<br>(フレーム単位で調整)"]
  end
  subgraph LocalTools["ローカル検証ツール群"]
    C["fx.py / lettering.py<br>(8種の合成・組版)"]
    E["listen.py / review.py<br>(試聴比較・テンポ計測・検証)"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがブリーフ（例：20秒の機能紹介動画）を渡すと、コーディングエージェントがCinetic Studioの演出ガイドを読み込んで脚本・カット構成を設計し、ローカルの合成・組版スクリプト（`fx.py`・`lettering.py`）を用いて映像を構築します。書き出し前に `listen.py` や `review.py`・`tempo.py` で音量比較・テンポ評価・技術検証を行い、ユーザーは完成動画と編集可能なソースコードを受け取ります。

## **3. 主要機能**

* **Cinetic Studio（ポータブル・モーションデザインスキル）**: レンダラーに依存しない単一フォルダ（`skills/cinetic-studio`）として配布され、Python/Skia、Remotion、WebGL、ネイティブエディタなど任意の描画環境と組み合わせて、ブリーフから脚本・演出・合成・音楽同期・検証までを導きます。
* **8種のコンポジティングエフェクト（`fx.py`）**: 解像度カット（Resolution cut）、前進マット（Advancing matte）、シーム開閉（Open a seam）、移動バンド（Moving bands）、インク転送（Ink transfer）、フォーカス移動（Focus）、通過イメージ（Passing images）、接触光（Light on contact）の8種類の合成処理をNumPy・OpenCVで提供します。
* **キネティックタイポグラフィ・文字組み検証（`lettering.py` / `kinetic.py`）**: HarfBuzz（`uharfbuzz`）とSkia（`skia-python`）を用い、実際のフォントアウトライン・ベースライン・カーニング・重なりクリアランスを計測し、カットを跨いで共通フレーズやベースラインを安定維持するアニメーションを実現します。
* **脚本リハーサルとタイムライン制御**: 映像を作る前にセリフ・コピーだけを予定ペースで再生し、無音状態（ミュート）でもプロダクトの価値が伝わるかを検証するリハーサル機能を備えます。
* **音響設計・ローカル試聴室（`sound.py` / `rhythm.py` / `listen.py`）**: 楽曲・効果音の出典カタログ（`catalog.json`）から候補を検索し、音の立ち上がり（アタック）を映像の切り替わりに同期させます。さらに `listen.py` で複数BGMを同一ラウドネス（Web向け目安：-15〜-14 LUFS、-1 dBTP未満）で比較試聴し、モノラル小スピーカー再現や効果音単独チェックが可能です。
* **ペース計測・比較レビュー（`tempo.py` / `study.py` / `review.py`）**: 粗編集のMP4から動きが停滞している区間を定量検出し、リファレンス映像とのフレーム単位・並列比較HTMLプレーヤーを生成します。また、Rec.709カラータグ、デコード済みフレーム数、タイムスタンプ、音声有無などの書き出し品質を自動点検します。
* **ステージ管理・カメラワーク制御（`stage.py` / `motion.py`）**: カメラ移動のマッチング、レイヤーマスクの部分表示、ステレオ定位の追従、中断可能なセグメントレンダーとパイプ出力によるFFmpegエンコードをサポートします。
* **Cinetic 2 Remotionキットの同梱**: 既存のReact/Remotionプロジェクト向けに、従来の `cinetic` スキル（11ステップのディレクション手順、指数・対数空間のイージング規約、ハウスシーン構成など）も同一プラグイン内に継続同梱されています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの「エージェントスキル＋Python CLIツール群＋任意レンダラー」構成です。クラウド上の独自レンダリングサーバーやSaaSアカウントには依存せず、コーディングエージェントが `SKILL.md` と `references/*.md` の演出規範を参照しながら、ローカル環境のPythonスクリプトとFFmpegを実行して動画を生成・検証します。
* **主要コンポーネントとデータフロー**:
  * **演出知識層（`skills/cinetic-studio/SKILL.md`, `references/`）**: 案件タイプ別のディレクション指針（`launch.md`, `directing.md`）、8種の合成レシピ（`effects.md`）、タイポグラフィ・VFX規範（`type-and-vfx.md`）、ツール利用手順（`tools.md`）、外部音源参照カタログ（`catalog.json`）を格納しています。
  * **映像・合成・組版層（`scripts/fx.py`, `fx_preview.py`, `lettering.py`, `kinetic.py`, `motion.py`, `stage.py`）**: NumPy `uint8` RGB／プリマルチプライドRGBA配列上で合成処理や距離場計算を行い、Skia・HarfBuzzで文字を描画します。
  * **音響・検証層（`scripts/sound.py`, `rhythm.py`, `listen.py`, `study.py`, `tempo.py`, `review.py`）**: 波形アタック解析、ラウドネス一致比較HTML、フレーム並列比較プレーヤー、Rec.709・フレーム数・ペース検証レポート（JSON/HTML）を出力し、最終MP4をFFmpeg（`libx264`）で書き出します。
  * **従来互換層（`skills/cinetic/`）**: React/TypeScriptベースのRemotionキットを継続提供し、既存プロジェクトの保守に対応します。

```mermaid
flowchart TB
  subgraph InputLayer["入力・ディレクション層"]
    Brief["ブリーフ・要件<br>(目的・尺・参考動画)"]
    Skill["Cinetic Studioスキル<br>(SKILL.md / references)"]
  end

  subgraph RenderLayer["映像合成・描画層"]
    FX["合成エンジン<br>(fx.py / OpenCV / SciPy)"]
    Type["組版・文字アニメーション<br>(lettering.py / Skia / HarfBuzz)"]
    Renderer["レンダラー<br>(Python・Skia / Remotion / WebGL)"]
  end

  subgraph AudioLayer["音響・同期層"]
    Catalog["音源カタログ参照<br>(catalog.json / sound.py)"]
    Rhythm["アタック検出・同期<br>(rhythm.py / listen.py)"]
  end

  subgraph VerifyLayer["検証・出力層"]
    Review["テンポ・並列比較検証<br>(tempo.py / study.py / review.py)"]
    FFmpeg["FFmpegエンコード<br>(libx264 / ffprobe)"]
    Output["完成MP4と編集可能ソース"]
  end

  Brief --> Skill
  Skill --> FX
  Skill --> Type
  Skill --> Catalog
  FX --> Renderer
  Type --> Renderer
  Catalog --> Rhythm
  Rhythm --> Renderer
  Renderer --> FFmpeg
  FFmpeg --> Review
  Review -->|"修正フィードバック"| Skill
  Review -->|"検証合格"| Output
```

* **特筆すべき要素技術**:
  * **プリマルチプライドRGBAとリニア光処理**: `fx.py` の `spill` 等ではsRGBプレートからリニア光空間で光の拡散を計算し、テキストやUI要素を歪ませずに合成後へ重ねる設計を徹底しています。
  * **指数・対数空間イージング**: 等速（リニア）モーションや突然の停止を排し、ズームは対数空間、到達・離脱は指数カーブで設計することで滑らかな動きを実現します。
  * **Rec.709カラータグ整合性チェック**: FFmpeg 9系でのBT.601誤認など、色空間メタデータの不整合を事前に検証する仕組みを持ちます。
  * **自己隔離テストスイート（`evals/studio.py`）**: 合成、組版、音声比較、エンコード、書き出しレビューの一連を分離環境で自動テスト可能です。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: macOS、Linux、Windows（Ubuntu最小構成の場合は `libgl1`, `libegl1`, `libfontconfig1` とローカルサンセリフフォントを追加）
  * ランタイム・ツール: Python 3.10以上、FFmpeg（`libx264` および `ffprobe` を含む）
  * 対応エージェント: Claude Code、Codex CLI、または `npx skills` 互換のコーディングエージェント
  * アカウント登録・クレジットカード登録: 不要（MITライセンスのOSS）
* **インストール/導入**:

  ```bash
  # 方法1: スタンドアロン・スキルとして導入（推奨）
  npx skills add Leonxlnx/cinetic --skill cinetic-studio

  # 方法2: Codex CLI プラグインとして導入
  codex plugin marketplace add Leonxlnx/cinetic
  codex plugin add cinetic@cinetic

  # 方法3: ローカル描画・合成ツール用のPython依存パッケージをインストール
  python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless
  ```

  Claude Code内からプラグインとして導入する場合は、次のコマンドを1行ずつ実行します。

  ```text
  /plugin marketplace add Leonxlnx/cinetic
  /plugin install cinetic@cinetic
  ```

* **初期設定**:
  * 特別なAPIキーや必須設定ファイルは不要です。任意のプロジェクトディレクトリを用意し、スキルフォルダ名と中身を保持したまま配置します。
  * 音源カタログ（`catalog.json`）には外部音源へのリンクのみが含まれ、録音ファイルやブランドアセット自体は同梱されないため、利用時は各音源のライセンスを確認します。
* **クイックスタート**:
  * エフェクト動作の無音テストとコンタクトシート生成（リポジトリルートで実行）:

    ```bash
    python skills/cinetic-studio/scripts/fx_preview.py --sheet out/FX.png --movie out/FX.mp4
    python skills/cinetic-studio/scripts/tempo.py out/FX.mp4 --out out/pace.json --tail 1
    ```

  * エージェントへブリーフを渡すプロンプト例:

    ```text
    Use $cinetic-studio to make a 20-second feature film for our translator.
    Show how the same invitation changes when you write to a friend instead of a new client.
    Deliver the movie with music, sound effects, credits and editable source.
    ```

## **6. 特徴・強み (Pros)**

* **「演出のメソッド」までパッケージ化されたコード駆動動画制作**: 単純な描画APIではなく、ストーリー構成・脚本リハーサル・カットの繋ぎ方・無音でも伝わる情報設計・光学的中心でのロゴ固定までを体系化しており、テンプレート感の薄い映像を目指せます。
* **完成動画と「編集可能なソースコード」の両方が手に入る**: 例えば公式サンプル `examples/jump` ではコード内の1単語（`ink = "Cobalt"` → `"Coral"`）を変更するだけで映像全体の配色を切り替えて再レンダーでき、生成AI動画ツールにありがちな「1箇所だけ直せない」弱点を解消しています。
* **レンダラー非依存かつポータブルな設計**: Cinetic v3のStudioスキルは特定の動画フレームワークに縛られず、Python/SkiaでもRemotionでもWebGLでも活用できます。既存のRemotion資産も `cinetic` スキルで継続運用可能です。
* **実務水準の検証・音響ツール群を同梱**: 音量レベルを揃えてBGMや効果音を聴き比べる `listen.py`、動きの鈍い区間を検出する `tempo.py`、フレーム単位の並列比較プレーヤー `study.py`、カラータグ・フレーム数チェックを行う `review.py` など、映像制作の品質保証をローカルで完結できます。
* **完全無料・MITライセンス・活発な開発**: 商用利用しやすいMITライセンスで提供されており、2026年9月末の初公開から約3ヶ月でv3.0.0へ進化し、GitHubスター6,749・フォーク450（2026年12月時点）と大きな注目を集めています。

## **7. 弱み・注意点 (Cons)**

* **日本語対応・国内ドキュメントの不足**: README、スキル定義（`SKILL.md`）、リファレンス、CLI出力は英語のみで提供されており、日本語での公式ドキュメントやサポートはありません。また、日本語フォントをSkia/HarfBuzzで扱う場合はローカルフォント配置や文字組みの検証をユーザー側で行う必要があります。
* **ローカル環境構築のハードル**: 演出ガイド自体はツール非依存で読めますが、8種の合成エフェクトや組版・比較ツールをフル活用するにはPython 3.10+、FFmpeg（`libx264`/`ffprobe`）、`numpy`・`scipy`・`skia-python`・`uharfbuzz`・`opencv-python-headless` の導入が必要です。
* **外部音源・アセットのライセンス管理は利用者責任**: 音源カタログ（`catalog.json`）は外部レコーディングへの参照リンクのみで構成されており、楽曲・効果音の著作権・クレジット表記要件は各案件ごとに利用者が確認する必要があります。
* **計算リソースの消費**: 1920×1080 / 60fps のフルHDレンダリングやシャッターブラー・複数セグメント書き出しはCPU/メモリ/ストレージを消費するため、共有マシンや低スペック環境ではプロキシ解像度での事前検証と処理の直列化が推奨されます。
* **プロジェクトの成熟度**: 2026年9月28日に作成された比較的新しいリポジトリのため、長期的なAPI安定性やエンタープライズ向けの運用事例、G2等の第三者レビューはまだ十分に蓄積されていません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版（MITライセンス）** | 無料 | Cinetic Studio（v3）、Cinetic 2 Remotionキット、全スクリプト・ドキュメント・サンプルコードを利用可能。商用利用・改変・再配布可 |
| **GitHub Sponsors（任意支援）** | 任意 | 開発者（Leonxlnx）への継続開発支援。追加の商用制限や限定機能ロックの記載はない |

* **課金体系**: 完全無料のオープンソースソフトウェア（MITライセンス）。ただし、利用するコーディングエージェント（Claude Code、Codex CLI等）のAPI利用料やサブスクリプション費用、および外部から取得する楽曲・素材の利用料は別途発生します。
* **無料トライアル**: 全機能が最初から無料・制限なしで利用可能です。

## **9. 導入実績・事例**

* **導入企業**: 企業単位の公開導入事例一覧は公式サイト・リポジトリ上では公開されていない。
* **導入事例**: 公式リポジトリ内の [examples/jump](https://github.com/Leonxlnx/cinetic/tree/main/examples/jump)（1単語のコード変更で配色を切り替える例）、[examples/launch](https://github.com/Leonxlnx/cinetic/tree/main/examples/launch)（60秒の1080p/60fpsローンチフィルムの編集マップ・音声キュー）、および別リポジトリ [Leonxlnx/cinetic-films](https://github.com/Leonxlnx/cinetic-films/releases/tag/volume-six) での10本の45秒デモ映像（Cursor、Descript、Slack Huddles等の再構成デモを含む）が公開されている。
* **対象業界**: ソフトウェア開発、SaaS/スタートアップのプロダクトマーケティング、クリエイティブ・デザインエンジニアリング、技術教育・ビジュアル解説メディア分野での利用が報告されている。

## **10. サポート体制**

* **ドキュメント**: 公式GitHubリポジトリに詳細な `README.md`、`CHANGELOG.md`、`docs/studio.md`（フィールドガイド）、`docs/setup.md`、`docs/evaluation.md`、および `skills/cinetic-studio/references/` 配下の6つの専門リファレンスが整備されています。URL: [https://github.com/Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
* **コミュニティ**: [GitHub Issues](https://github.com/Leonxlnx/cinetic/issues) を中心にバグ報告やコントリビューション（PR）が行われています。GitHub Discussionsは現時点で無効化されています。
* **公式サポート**: 商用SLA付きのメール・チャット・電話サポート窓口は提供されておらず、GitHub上でのOSSコミュニティ対応（英語のみ）となります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST APIやWebクラウドサービスではなく、コーディングエージェントが読み込むスキルファイル（`SKILL.md`）およびローカルCLI/Pythonモジュール（`fx.py`, `lettering.py`, `listen.py`, `review.py`, `study.py`, `tempo.py`, `sound.py` 等）として提供されます。
* **外部サービス連携**:
  * **Claude Code**: 公式プラグイン（`/plugin marketplace add` / `/plugin install`）としてネイティブ対応
  * **Codex CLI**: 公式プラグイン（`codex plugin marketplace add` / `codex plugin add`）としてネイティブ対応
  * **汎用スキル管理（`skills` CLI）**: `npx skills add` によるスタンドアロン導入に対応
  * **Remotion**: Cinetic 2のReact/TypeScriptベースRemotionキットを継続同梱
  * **FFmpeg / ffprobe**: エンコード、色空間メタデータ検証、音声処理の中核として連携
  * **Python科学計算・描画エコシステム**: NumPy、SciPy、Skia（`skia-python`）、HarfBuzz（`uharfbuzz`）、OpenCV（`opencv-python-headless`）と連携
  * **TypingMind等のエージェント互換環境**: スキルフォルダ（`SKILL.md`）を読み込めるLLMクライアントからの活用事例が報告されている

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python 3.10+ (Skia / OpenCV / NumPy)** | ◎ | Studioの全ローカルツール（合成・組版・音響比較・検証）をファーストクラスで利用可能 | Linux最小環境では `libgl1` やフォント等のシステムパッケージ導入が必要 |
| **React / TypeScript (Remotion)** | ◎ | 同梱のCinetic 2 Remotionキットとシームレスに統合でき、既存プロジェクト資産を活かせる | 新規案件はStudio（v3）中心の構成が推奨されている |
| **Claude Code / Codex CLI** | ◎ | プラグインマーケットプレイス経由の公式インストール手順が整備されている | エージェント側のモデル品質とトークン消費に制作精度・コストが依存する |
| **HTML / CSS / GSAP / WebGL** | ◯ | 演出ガイド・タイミング規範・レビューツール（`review.py` / `tempo.py`）はレンダラー非依存でそのまま適用可能 | `fx.py` の直接呼び出しではなく、出力動画に対する解析・構成設計中心の連携となる |
| **Adobe After Effects 等のGUI編集ソフト** | △ | 構成・脚本・テンポ確認・音源試聴の補助ツールとして利用可能 | タイムラインやプロジェクトファイルの直接双方向連携は非対応 |

## **12. セキュリティとコンプライアンス**

* **認証**: Cinetic自体はローカル動作のOSSスキル・スクリプト群であり、SSO・2段階認証・アカウントログイン機能は存在しない（必要に応じたGitHubアカウント認証や各コーディングエージェント側の認証に従う）。
* **データ管理**: 動画の合成・文字組み・波形解析・試聴比較・エンコードはすべてユーザーのローカル環境で実行され、Cinetic固有のクラウドサーバーへプロジェクトデータや動画素材を送信しない設計となっている。なお、コーディングエージェントへ渡すブリーフやコードは利用中エージェント（Anthropic、OpenAI等）のデータ取扱いポリシーに準拠する。`SKILL.md` でも「アカウント情報・シークレット・個人情報をフレーム内に映り込ませないこと」「第三者ソースファイルを再配布パッケージから分離すること」を明記している。
* **準拠規格**: 個人開発のMITライセンスOSSのため、ISO27001・SOC2・GDPR・ISMAPなどの企業向け第三者認証は取得していない（公式サイト・リポジトリ上での認証記載なし）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Cinetic自体はCLIとエージェント対話（自然言語のブリーフ）をインターフェースとするためGUI動画編集画面はありませんが、`listen.py` や `study.py`、`review.py` が生成するローカルHTMLプレーヤーは実用性が高く、キーボード操作でBGMの切り替えや特定フレームの前後比較、領域単位の動き量比較（`D`キー）を直感的に行えます。
* **学習コスト**: 「エージェントにブリーフを投げて初稿を作る」までの導入ハードルは低い一方、Python・FFmpeg依存環境の構築、Skia/OpenCVベースのカスタム合成調整、英語ドキュメントの読解、そして「無音でも伝わるか」「どのカットが弱いか」をディレクター視点でフィードバックするスキルを活かすには中程度の学習コストがかかります。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **ストーリーボードや絵コンテ前に `effects.md` を参照し、最初の2秒に具体的な変化を置く**: 単なる説明文から始めず、プロダクト固有の素材が変化する瞬間から切り出し、短い動きの検証（proof）を先に作成する。
  * **本レンダー前にプロキシでテンポと色空間を確認する**: `tempo.py` で動きが停滞している秒数を定量的にあぶり出し、Rec.709タグの整合性を短いテスト動画で確認してからフルHD/60fpsの本書き出しを行う。
  * **脚本だけ・無音・スマホ幅の3段階レビュー**: セリフ単体のリハーサル、ミュート状態での視認性確認、小スピーカー帯域制限での音声チェックを組み合わせる。
  * **編集可能なパラメータとソース記録の保持**: 配色や文言を定数・設定として分離し、音源ライセンスとクレジット表記をプロジェクトに同梱する。
* **陥りやすい罠 (Antipatterns)**:
  * **リニア（等速）アニメーションや無意味なフェードの多用**: カメラや要素が一定速度で動いたり、単なるクロスフェードでカットを繋いだりすると、典型的なテンプレート動画に見えてしまう。
  * **意味のない装飾エフェクトの詰め込み**: ブリーフのテーマと無関係な8種のエフェクトをすべて詰め込むと、視聴者がプロダクトの価値を理解できなくなる。
  * **未確認の外部音源や実在の機密情報を画面に映す**: 録音ファイルの著作権表記漏れや、デモ画面へのAPIキー・個人情報の映り込みは避ける。
  * **共有マシンでの無制限な並列レンダー**: メモリやCPUの空き容量を確認せずに重いセグメントを同時実行すると、プロセス失敗やファイル破損の原因になる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreview、GitHub、外部キュレーション・ディレクトリサイト（TypingMind / Colaos / Skill Leaderboard等）
* **総合評価**: G2、Capterra、ITreviewにレビューの登録なし（2026年12月時点）。GitHubリポジトリ上ではスター数 6,749・フォーク数 450（2026年12月時点）と非常に高い関心と支持を獲得している。
* **ポジティブな評価**:
  * 「従来のタイムライン編集ソフトではなく、コードから映画的なローンチ映像やUIウォークスルーを生成できる点が画期的」（GitHub / 外部ディレクトリ紹介記事より要約）
  * 「単なるランダムエフェクトの寄せ集めではなく、脚本優先・0.8〜2.2秒ごとのビート・連続カメラワークといったディレクターの手法を組み込んでいる」（Colaos / Skill Leaderboard等の解説より要約）
  * 「完成動画だけでなく編集可能なコードも出力されるため、微調整や配色変更がしやすい」（GitHub README・コミュニティ評価より要約）
* **ネガティブな評価 / 改善要望**:
  * 「フル機能を活用するためのPython周辺依存パッケージ（Skia、HarfBuzz、OpenCV等）とFFmpegの準備が必要で、導入時の手間がかかる」（技術解説・READMEの要件に基づく指摘）
  * 「音源ファイル自体は同梱されず外部リンクのライセンス確認を利用者が行う必要があり、完全ワンクリックで商用BGMまで揃うわけではない」（リポジトリ仕様・README記載に基づく制約）
  * 「英語中心のドキュメント・ワークフローのため、日本語プロンプトや日本語タイポグラフィの扱いはユーザー側で調整が必要」（リポジトリ構成に基づく制約）
* **特徴的なユースケース**:
  * ソフトウェアの新リリースノートから短尺アップデート動画を自動構成し、PRやSNS告知にそのまま活用するワークフロー
  * 技術記事・科学解説を「無音でスマホ幅でも理解できるビジュアル記事（Explainer）」としてコード化する用途

## **16. 直近半年のアップデート情報**

* **2026-12-19**: リポジトリにGitHub Sponsorsのサポート導線を追加（PR #30）。
* **2026-12-16**: **v3.0.0（Cinetic v3）** をリリース。レンダラー非依存のポータブルスキル「Cinetic Studio」、8種のコンポジティングエフェクト（`fx.py`）、HarfBuzz/Skiaベースの文字組み検証、同一ラウドネス試聴室（`listen.py`）、テンポ計測（`tempo.py`）、並列比較・書き出し検証（`study.py` / `review.py`）、およびCodex CLI・Claude Code両対応プラグインを公開。
* **2026-11-29**: **v2.0.0** をリリース。従来のテンプレート寄り構成から刷新し、9つの品質基準と11ステップのディレクターズプレイブック（`SKILL.md`）、指数・対数空間イージング、ストーリー優先の構成、Remotionキットを再設計。
* **2026-11-04**: **v1.5.1** をリリース。FFmpeg 9環境でのBT.709カラータグ誤認修正（PR #3）、`--variant-accept-fast` オプションのバリアント伝播、`Words` の行分割制御（`breaks`）、プロダクトUI表現・書体アクセントに関するスタイル規約を追加（PR #4, #8）。
* **2026-11-04**: **v1.5.0** をリリース。34種のハウスシーンバンク、ランダム選出機能、リニアモーションをエラー検出する静的チェック（`linear-motion`）、実録音効果音ルールを導入。
* **2026-10-18**: **v1.1.0** をリリース。
* **2026-10-04**: **v1.0.0** を正式リリース。

(出典: [GitHub Releases](https://github.com/Leonxlnx/cinetic/releases) / [CHANGELOG.md](https://github.com/Leonxlnx/cinetic/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Cinetic | Remotion | HyperFrames | Manim | ffmpeg-skill |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | コード駆動の動画生成 | ◎<br><small>演出規範・8種の合成・組版まで包括</small> | ◎<br><small>React/TSで高自由度に構築</small> | ◎<br><small>HTML/CSS/JSをMP4へ変換</small> | ◎<br><small>Pythonで数式・幾何アニメ生成</small> | △<br><small>既存動画の編集・変換が中心</small> |
| **エージェント連携** | エージェントスキル対応 | ◎<br><small>Codex/Claude Codeプラグイン対応</small> | ◯<br><small>AIエージェント連携に対応</small> | ◎<br><small>StudioアプリとMCP連携対応</small> | ×<br><small>公式スキルは未提供</small> | ◎<br><small>Agent Skill・MCPサーバー提供</small> |
| **演出・品質** | 音響同期・書き出し検証 | ◎<br><small>試聴室・テンポ計測・色空間検証</small> | ◯<br><small>Whisper連携やMotion Blur対応</small> | ◯<br><small>非同期プレビュー・MOV/WebM</small> | △<br><small>映像出力中心</small> | ◯<br><small>FFmpegによる処理結果検証</small> |
| **ライセンス** | オープンソース・無料利用 | ◎<br><small>MITライセンス完全無料</small> | △<br><small>個人/小規模無料・企業は有料</small> | ◎<br><small>完全無料のOSS</small> | ◎<br><small>完全無料のOSS</small> | ◎<br><small>完全無料のOSS</small> |
| **専門領域** | 数学・科学図解 | ◯<br><small>ビジュアル記事として構成可能</small> | ◯<br><small>SVG/Canvasで柔軟に描画</small> | ◯<br><small>HTML/Canvasベースで描画</small> | ◎<br><small>LaTeX数式・幾何モーフィング最強</small> | ×<br><small>非対応</small> |
| **非機能要件** | 日本語対応 | △<br><small>ドキュメント英語中心</small> | ◯<br><small>日本語記事・コミュニティ豊富</small> | △<br><small>英語中心</small> | ◯<br><small>日本語情報・解説が豊富</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Cinetic** | コーディングエージェント向けのモーションデザイン・ディレクションスキル | 演出手法・8種の合成・組版・音響試聴室・テンポ計測までを一貫提供、レンダラー非依存 | 英語中心、ローカルPython/FFmpeg環境構築が必要、新規プロジェクト | - |
| **Remotion** | React/TypeScriptで動画をプログラム生成する代表的フレームワーク | 成熟したエコシステム、Motion BlurやStudio機能、日本語知見の豊富さ | 商用規模によってはライセンス課金（$25/月〜）が必要 | 既存のReact資産やチーム体制を活かしてデータ駆動動画を量産したい場合 |
| **HyperFrames** | HTML/CSS/JSアニメーションを確定的なMP4へ変換するOSS環境 | Web標準技術との親和性、HyperFrames StudioアプリとMCP連携 | 演出ディレクション専門スクリプトはCineticの方が豊富 | HTML/CSSベースのアニメーションをGUI StudioとMCPで直感的に扱いたい場合 |
| **Manim** | Pythonで数式・幾何学アニメーションを生成するOSSフレームワーク | LaTeX数式レンダリングと幾何図形モーフィングの精度が圧倒的 | プロダクトローンチ映像やUIデモ、音響設計には向かない | 数学・物理・アルゴリズムなど学術・教育系の解説動画を作る場合 |
| **ffmpeg-skill** | AIエージェントにローカル動画・音声編集機能を与えるSkill/MCPサーバー | 既存素材のトリム・結合・変換・エンコードをMCP経由で手軽に自動化 | ゼロからのモーショングラフィックス設計や合成演出は対象外 | 録画済み動画や音声ファイルの定型編集をエージェントに任せたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Cinetic（Cinetic v3 / Cinetic Studio）は、「AIエージェントに動画を作らせるとテンプレートっぽくなる」という本質的な課題に対し、レンダリング基盤だけでなく「ディレクションの原則」「8種の合成処理」「文字組み検証」「ラウドネス一致の試聴室」「テンポ計測」までをポータブルなスキルに落とし込んだ極めて完成度の高いOSSプロジェクトです。2026年9月の公開からわずか3ヶ月でv3.0.0・6,700スター超へと成長した勢いもあり、コード駆動動画生成の分野で注目すべき存在と言えます。一方で、英語中心のドキュメントやローカルPython/FFmpeg環境構築の手間は導入前に考慮する必要があります。
* **推奨されるチームやプロジェクト**:
  * Claude CodeやCodex CLIを日常的に活用しており、新製品ローンチ映像やリリースアップデート動画、UIデモを「後から1語単位で修正できるコード資産」として内製したい開発チームやスタートアップに強く推奨されます。
* **選択時のポイント**:
  * ゼロからの演出・映像構成・音楽同期・品質検証までをエージェントに任せたい場合はCineticが有力です。一方、Reactベースの大規模なテンプレート動画量産であればRemotion、HTML/CSSとGUI Studioの併用ならHyperFrames、数学・科学の精密図解ならManim、既存動画のカット編集自動化ならffmpeg-skillとの使い分け（または併用）が最適です。
