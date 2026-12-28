---
title: Agent Sprite Forge 調査レポート
tool_name: Agent Sprite Forge
tool_reading: エージェント・スプライト・フォージ
category: エージェントスキル集
developer: 0x0funky
official_site: https://github.com/0x0funky/agent-sprite-forge
date: '2026-12-28'
last_updated: '2026-12-28'
tags:
  - AI
  - オープンソース
  - 生成AI
  - エージェント
  - 開発者ツール
  - Python
description: Claude Code・Codex・Grok・Antigravityから2Dゲームのキャラクター、アニメーション、マップ、ブラウザで遊べるゲームを一貫生成するエージェントスキル集とPython処理パイプライン
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - ゲーム開発者
    - インディー開発者
    - 開発者
  latest_highlight: 2026年12月28日公開のv1.1.2で各AI（Codex/Grok/Antigravity/Claude Code）の比較検証と動画から手描きクリーン化を行うフローを整備
  update_frequency: 高
evaluation:
  score: 78
  base_score: 70
  plus_points:
    - point: 8
      reason: 画像・動画生成から品質ゲート、パレット量子化、Blender/WebGL連携、エンジン向け出力まで一貫した決定論的パイプラインを提供
    - point: 5
      reason: MITライセンスのOSSとして無料利用可能で、Claude Code/Codex/Grok/Antigravityの既存サブスクリプションのみでAPIキー不要運用が可能
    - point: 4
      reason: 日本語READMEを含む5言語対応に加え、直近のリリース頻度が極めて高く実測結果・既知の制限も透明に公開
  minus_points:
    - point: -4
      reason: Windows環境中心の検証で、Linux/macOS・Safari/iOS・各ゲームエンジン実機インポートの検証が未完了
    - point: -3
      reason: 手・顔・武器の整合性など視覚的品質は自動QAで保証されず、人間による目視確認や再描画が必要
    - point: -2
      reason: ffmpegやBlender等の依存要件が多く、Claude Code単独では描画不可のため他AIとの併用や初期セットアップ負荷がある
  summary: AIによる2Dゲーム素材生成の最大の課題であるフレーム間の崩れ・サイズ不統一を決定論的Pythonツールで解決する意欲的なOSSスキル集。実機検証や手動QAの余地は残るが、APIキー不要で導入できる点は大きな強み。
links:
  github: https://github.com/0x0funky/agent-sprite-forge
videos:
  youtube: https://youtu.be/us5VvKgTacE
  youtube_shorts: https://youtu.be/GwNBYC7nHqE
relationships:
  related_tools:
    - Claude Code
    - OpenAI Codex CLI
    - Grok CLI
    - Antigravity CLI
    - Agent Skills
    - Kenney
---

# **Agent Sprite Forge 調査レポート**

## **1. 基本情報**

* **ツール名**: Agent Sprite Forge
* **ツールの読み方**: エージェント・スプライト・フォージ（略称: ASF）
* **開発元**: 0x0funky（GitHub個人/チームプロジェクト）
* **公式サイト**: [https://github.com/0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
* **関連リンク**:
  * GitHub: [https://github.com/0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
  * ドキュメント: [https://github.com/0x0funky/agent-sprite-forge/blob/main/README.ja.md](https://github.com/0x0funky/agent-sprite-forge/blob/main/README.ja.md)
* **カテゴリ**: エージェントスキル集
* **概要**: Agent Sprite Forge（ASF）は、自然言語の依頼を2Dゲームのキャラクター、モーション、マップ、さらにはブラウザで遊べる単一HTMLゲームへと変換するオープンソースのAIエージェントスキル集です。Claude Code、Codex、Grok、AntigravityといったAIコーディングエージェント上で動作し、AIの描画能力と決定論的なPython画像処理パイプラインを組み合わせることで、フレーム間の揺らぎやサイズ不統一を抑えたゲーム投入可能なアセットを生成します。MITライセンスで公開されており、2026年12月時点でGitHubスター数約8,897を獲得している注目プロジェクトです。

## **2. 目的と主な利用シーン**

* **解決する課題**: 汎用的な画像生成・動画生成AIは「1枚の見栄えの良い静止画」を作るのは得意ですが、連続フレームでキャラクターの頭身・配色・位置が崩れる、背景の透過処理が甘い、ドット絵のグリッドが揃わないといった問題から、そのままゲームエンジンに組み込むことが困難でした。ASFは「AIが創造的な描画と演出判断を担当し、決定論的なPythonスクリプトが計測・補正・パッケージングを担当する」役割分担によってこの課題を解決します。
* **想定利用者**: 個人・小規模チームのインディーゲーム開発者、プロトタイプを高速に制作したいゲームデザイナー、AIコーディングエージェントを活用するWeb/フロントエンド開発者。
* **利用シーン**:
  * 1枚の承認済みマスター静止画（`master.png`）から、待機・歩行・走行・攻撃・ジャンプ・被弾などのスプライトセットを一括作成し、Godot 4やAseprite向けに書き出す
  * 動画生成モデルなし（画像モデルのみ）でキーフレームを描画し、中割りや脚の左右整合性・パレット統一を行ってピクセルアートのモーションを作る
  * 1枚のイラストから32方向へ回転し、光源に反応して破片に分解できるオブジェクト（荷車・井戸・像など）や8方向歩行キャラを生成する
  * 衝突判定・ナビゲーション付きのトップダウン/サイドスクロールマップを生成し、Tiled/LDtk/Godot 4向けに出力する、あるいは単一HTMLのプレイアブル試作（HD-2Dボス戦・横スクロール・生きたマップ）をブラウザで動作確認する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["依頼・要件を入力"]
    D["マスター静止画・キーフレームを確認"]
    G["出力アセット・HTMLゲームを検証"]
  end
  subgraph Agent["AIエージェント (Claude Code等)"]
    B["仕様設計・スキル選択・プロンプト作成"]
    E["品質レポート確認・不良コマの再生成指示"]
  end
  subgraph Provider["画像・動画ルート (CLI / API)"]
    C["マスター静止画・動画・差分を描画"]
  end
  subgraph Pipeline["決定論的Pythonパイプライン"]
    F["背景透過・グリッドスナップ・登録・出力"]
  end
  A --> B
  B --> C
  C --> D
  D -->|"承認後"| E
  E --> C
  C --> F
  F --> E
  F --> G
```

* **代表的な流れ**: ユーザーが作りたいキャラクターやシーンを伝えると、AIエージェントが適切なスキル（`generate2dsprite` / `video2dsprite` / `generate2dmap` 等）を選んで生成ルートへ依頼します。ユーザーによるマスター静止画の承認後、決定論的Pythonパイプラインが背景透過・グリッド整列・パレット量子化・品質ゲート（QA）を実行し、不良コマのみを再描画してエンジン向けファイルや単一HTMLゲームとして納品します。

## **3. 主要機能**

* **マスター静止画管理 (`generate2dsprite` / `master_still.py`)**: 1キャラクターにつき1枚の承認済みマスター静止画（`master.json`）を作成し、複数案の比較生成（`--takes N`）、編集、パディング、承認フローを管理します。
* **動画からスプライトセット生成 (`video2dsprite` / `sprite_set.py`)**: 承認済みマスター静止画から行動別の動画クリップを生成し、ソフトマット透過・レジストレーション・ループ検出・リタイミング・破綻コマのみ再描画する流れで `animation.json 3.0` やWebM/MP4/PNGを出力します。
* **言葉からのキーフレーム描画モーション (`painted_motion.py`)**: v1.1.0で追加された機能で、動画生成モデルを使わずに画像モデルがキーポーズを描画し、中割り生成・均等ステップ化・左右反転・部分修正・ドットグリッドへの適合まで一貫処理します。
* **32方向回転・被破壊オブジェクト & 8方向歩行 (`solid_forms.py`, `eight_ways.py`)**: 1枚の設計図から32側面と破片パーツを持つ立体的なオブジェクト（光源反応対応）や、見下ろしマップ向けの8方向待機・歩行スプライトを生成します。
* **ピクセルスタイル変換・グリッド復元 (`pixel_look.py`, `pixel_reduce.py`, `palette_tool.py`)**: AI画像から真の1xドット絵グリッドを検出し、OKLab色空間によるパレット管理・色固定・フリッカー抑制量子化を行います。
* **2Dマップ生成とエンジン書き出し (`generate2dmap`)**: トップダウン・横スクロールマップ、タイルセット、プロップパック、視差レイヤーを生成し、衝突判定・到達性チェックを伴う `map_bundle.v2` やTiled/Godot 4/LDtk向けエクスポートを提供します。
* **単一HTMLのプレイアブルゲーム生成 (`hd2d_page.py`, `side_view.py`, `top_down.py`)**: Blender 4.2+によるライティング計算（HD-2Dバトル・横スクロール）やWebGL 2合成、ブラウザ完結の風・水・草揺れ・夜間照明を持つマップを単一HTMLファイルとしてビルドし、自動テスト（`play`）と動画記録（`film`）を行います。
* **メディア経路の自動解決・コスト管理 (`generate2dmedia` / `route_media.py`)**: APIキー（OpenAI/Gemini/xAI/BytePlus/fal.ai）→ ローカルCLI（Codex/Antigravity/Grok）→ コード描画（`codeart2d`）の優先順位で生成ルートを自動選択し、`<project>/.forge/ledger.jsonl` に証跡と推定コストを記録します。
* **コード描画フォールバック (`codeart2d`)**: 外部画像ルートが利用できない場合（`no-route`）や明示指定時に、PixelSpec・SVG・FK/2ボーンIKリグ・6種FXプリセット・シーム検証済みオートタイルをコードから直接生成します。
* **品質ゲート・シート検証 (`sheet_qc.py`, `export_engine.py`)**: セル境界越え（spill）、同一性、手前脚/奥脚の交互動作、ドリフト、足滑りを数値検証したうえで、Aseprite JSON・Godot `SpriteFrames` / `AnimatedSprite3D` 形式で出力します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの「AIエージェント指揮 ＋ 外部/ローカル生成ルート ＋ 決定論的Python信号処理パイプライン」によるハイブリッド構成です。リポジトリ自体は5つの密結合スキル群（`generate2dsprite`, `video2dsprite`, `generate2dmap`, `generate2dmedia`, `codeart2d`）と共通モジュール（`shared/`）で構成され、すべてのスクリプトは新規出力ディレクトリへ結果を書き出し、既存フォルダを上書きしません。

```mermaid
flowchart TB
  subgraph Host["ホストAIエージェント環境"]
    Agent["Claude Code / Codex / Grok / Antigravity"]
  end
  subgraph Skills["Agent Sprite Forge スキル群"]
    S1["generate2dsprite"]
    S2["video2dsprite"]
    S3["generate2dmap"]
    S4["codeart2d (フォールバック)"]
    RM["generate2dmedia (route_media.py)"]
  end
  subgraph Routes["生成ルート (優先順)"]
    R1["API: OpenAI / Gemini / xAI / BytePlus / fal.ai"]
    R2["ローカルCLI: Codex / Antigravity / Grok"]
  end
  subgraph Core["決定論的処理・外部ツール"]
    Py["Python (numpy / Pillow / scipy)"]
    FF["ffmpeg 5.1+ (動画・透過WebM)"]
    BL["Blender 4.2+ (HD-2D・奥行ライティング)"]
    BR["Chromium系ブラウザ (WebGL 2・play/film)"]
  end
  subgraph Out["成果物・ゲームエンジン"]
    O1["スプライト / Aseprite / Godot 4"]
    O2["マップ / Tiled / LDtk"]
    O3["単一HTMLプレイアブルゲーム"]
  end
  Agent --> S1
  Agent --> S2
  Agent --> S3
  Agent --> S4
  S1 --> RM
  S2 --> RM
  S3 --> RM
  RM --> R1
  RM --> R2
  S1 --> Py
  S2 --> FF
  S2 --> Py
  S3 --> BL
  S3 --> BR
  Py --> O1
  Py --> O2
  BR --> O3
```

* **主要コンポーネントとデータフロー**:
  * **ルート解決と台帳管理**: すべての画像・動画生成要求は `generate2dmedia/scripts/route_media.py` を経由し、`capabilities.json` でモデル制約（参照枚数、動画長、最終フレーム固定可否など）を事前検査します。各呼び出しは `.forge/ledger.jsonl` と出力フォルダ内の `job.json` にハッシュ付きで記録されます。
  * **生成と計測の分離**: 出力された画像・動画は `forge_pixelgrid` によるグリッド検出、ソフトマット透過、OKLabパレット量子化、足位置ロックなどの決定論的処理を通過します。すべてのツールは標準出力へ1行のJSONを返し、終了コードで状態を通知します（`0`: 成功、`1`: 失敗、`3`: ルートなし、`4`: QA不合格だが検査用に公開）。
  * **複数AI分業パターン（推奨構成）**: 公式検証では「Claude Codeが指揮・検査」「Grok動画が自然な動き（髪・布・重心移動）を提示」「Codexが全フレームをスプライト固有のドットへクリーン描画」する3者連携が最良の結果とされています。
* **特筆すべき要素技術**:
  * **ソフトマット透過 & デスピル**: マゼンタ/グリーン/ブルー等のキーカラー背景をフレームごとの縁のにじみ（ring spill）率と合わせて除去します。
  * **Blender + WebGL 2 ハイブリッド描画**: `hd2d_page.py` はBlenderでランプ別・オブジェクト別の光量を事前計測し、ブラウザ上のプレーンなWebGL 2（外部ライブラリなし）で毎秒60フレームのリアルタイム合成を行います。
  * **共有モジュール同期 (`tools/vendor_sync.py`)**: 5スキルが相互参照するため、`shared/` の正規モジュールを各スキルへベンダリングし、整合性を自動維持します。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.10以降（`numpy>=1.26`, `Pillow>=10.1`, `scipy>=1.11`）
  * AIアカウントまたはAPIキーのいずれか（サインイン済みCodex / Grok / Antigravity CLI、またはOpenAI / Gemini / xAI / BytePlus / fal.ai のAPIキー）
  * 動画処理・スプライトセット作成時は `ffmpeg` 5.1以降（`libvpx-vp9` および `libx264` 対応）
  * HD-2Dバトルや奥行付き横スクロール生成時は Blender 4.2以降（無料）および Chrome / Edge / Chromium
  * `codeart2d` のSVG描画時は `resvg-py` または `resvg-js` / Chromium系ブラウザ
* **インストール/導入**:

  Claude Code のプラグインとして導入する場合:

  ```bash
  claude plugin marketplace add 0x0funky/agent-sprite-forge --sparse .claude-plugin skills
  claude plugin install agent-sprite-forge@agent-sprite-forge
  python -m pip install "numpy>=1.26" "Pillow>=10.1" "scipy>=1.11"
  ```

  Codex / Grok / Antigravity で導入する場合:

  ```bash
  git clone https://github.com/0x0funky/agent-sprite-forge.git
  cd agent-sprite-forge
  python -m pip install -r requirements.txt
  python tools/install_skills.py --apply --host codex    # Grok: --host grok / Antigravity: --host agents
  ```

* **初期設定**:
  * APIキーを使用しない場合は、ローカルでCodex・Antigravity・GrokのいずれかのCLIにサインインしておくだけで利用可能です。
  * APIキーを使う場合は、環境変数またはユーザー設定ファイル（macOS/Linux: `~/.config/agent-sprite-forge/config.json`、Windows: `%APPDATA%\agent-sprite-forge\config.json`）に `<OPENAI_API_KEY>`、`<GEMINI_API_KEY>`、`<XAI_API_KEY>`、`<ARK_API_KEY>`、`<FAL_KEY>` 等を設定します。`providers.order` で優先順位を指定できます。
  * `python "<generate2dmedia>/scripts/forge_doctor.py"` を実行すると、認識されているキーの有無（値は非表示）と解決される生成ルート順を確認できます。
* **クイックスタート**:
  * 新しいエージェントセッションを開き、以下のように自然言語で依頼します。

  ```text
  Use $generate2dsprite to make a master still of [キャラクター説明] for a 2D [ゲーム種別], side view, facing right. Show me three takes. Then use $video2dsprite to turn the one I approve into idle, run, attack and hurt, and export it for Godot.
  ```

## **6. 特徴・強み (Pros)**

* **APIキー不要で既存サブスクリプションを活用可能**: Codex・Grok・AntigravityのローカルCLI連携を備えているため、従量課金APIキーを発行しなくても、普段契約しているAIサブスクリプションの枠内で制作を開始できます。
* **AI生成の弱点を補う決定論的後処理パイプライン**: 単なるプロンプト集にとどまらず、グリッド検出・OKLabパレット統一・脚の交互検出・足滑り補正・品質ゲート（QAエンベロープ）を備えた実用的なPythonツール群を同梱しています。
* **「固有の画風を押し付けない」設計思想**: v1.0.0以降、ガイドライン内の例示表現が生成結果に混入する問題（均質化）を防ぐため、ツールは中立な昼光・白UIから開始し、構築前に3〜4つの異なる画風案をユーザーへ提示する仕組みを採用しています。
* **透明性の高い実測検証と既知の制限公開**: `docs/validation-2026-12-27.md` や `docs/which-ai.md`、`docs/known-limitations.md` で失敗例・やり直し回数・所要時間まで包み隠さず公開しており、導入前の期待値調整が容易です。
* **豊富な出力フォーマットと日本語対応**: 5言語のREADME（日本語含む）に加え、PNGシート・WebM透過・Aseprite・Godot 4・Tiled・LDtk・単一HTMLゲームまで幅広い納品形式をサポートしています。

## **7. 弱み・注意点 (Cons)**

* **Windows環境中心の検証状況**: 開発と全実測はWindows 11（Python 3.13 / ffmpeg 8.0.1等）で行われており、Linux・macOS・Safari・iPhoneおよびPillow 10.1 / numpy 1.26下限バージョンでの動作検証は未実施です。
* **自動QAは視覚的・美学的品質を保証しない**: 数値検証でサイズ誤差や足滑り、色のにじみは検出できますが、「手が武器を正しく握っているか」「顔が崩れていないか」「動きが自然か」は判定できず、最終的な目視確認と再生成指示が不可欠です。
* **AIごとの得手不得手とセットアップ負荷**: Claude Codeは指揮・修正に優れるものの単体では画像を描画できず、Codex/Grok/AntigravityやAPIキーとの併用が必要です。またAntigravity CLIは画像生成枠が早く消費された事例も報告されており、Grok単独では32方向回転・8方向歩行ツール（`solid_forms.py`, `eight_ways.py`）が非推奨です。
* **ゲームエンジン実機インポートの未検証箇所**: Godot 4.5.1でのヘッドレス読み込み（フレーム数・時間・ループ）は検証済みですが、Godotエディタ上でのシーン表示、Tiled/LDtk GUI、Aseprite/Unity/Phaser/PixiJSでの実機インポートはパースレベル確認にとどまっています。
* **日本語対応の制約**: トップレベルの `README.ja.md` と `docs/ja/more.md` は用意されていますが、詳細なリファレンス群やスキル内部ガイドの最新正文は主に英語（および繁体字中国語）です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS本体（Agent Sprite Forge）** | 無料（MITライセンス） | 全5スキル・Pythonツール群・ドキュメントを商用/非商用問わず利用可能 |
| **ローカルCLI運用** | 契約中AIプラン料金のみ | Codex / Grok / Antigravity のサブスクリプション枠を使用（APIキー不要） |
| **有料API運用（任意）** | 各プロバイダー従量課金 | OpenAI / Gemini / xAI / BytePlus / fal.ai のAPIキー設定時のみ発生 |
| **ブラウザ版（検討中）** | 未定 | 公式サイトでニーズ調査（3問アンケート）を実施中。現時点では未提供 |
| **商用カスタマイズ・保守** | 個別見積もり | 製品組み込み向けの調整・保守相談を `hello@suixu.ai` / X で受付 |

* **課金体系**: ツール本体は完全無料（MITライセンス）。AI生成部分のコストは利用するローカルCLIのサブスクリプションまたは各APIプロバイダーの従量課金に依存します。生成AI出力物の利用権・商用利用可否は各モデル提供元の規約に従う必要があります。
* **無料トライアル**: OSSのため期間制限なしで利用可能です。また、外部APIを使わない `codeart2d` のPixelSpec描画であればAI課金ゼロで動作確認できます。

## **9. 導入実績・事例**

* **導入企業**: 公式リポジトリ上での具体的な企業導入事例は公開されていません（2026年時点のOSSツールであり、商用導入向けの個別相談窓口のみ案内されています）。
* **導入事例**:
  * **HD-2Dボス戦（公式デモ）**: 狐の女剣士が石灯籠の巨人と戦う単一HTMLゲーム。巨人の腕が柱ごと折れて行動パターンが変化する部位破壊ギミックを実装。
  * **雨の夜の港町・横スクロール（公式デモ）**: 傘を持った少年配達人がカエルや提灯のお化けと戦う、深度マップ・ライトマップ付きの横スクロールアクション。
  * **生きた見下ろしマップ（公式デモ）**: 麦わら帽子の絵描きが草原・橋・夜の森を歩き、風で草が揺れ、通過時に草が左右へ分かれ、ランタンの花を灯すブラウザゲーム。
  * **AIモデル比較ベンチマーク（v1.1.2）**: 同じ格闘家スプライト（51×90px）の飛び蹴りと走行をCodex（6枚/13分）、Grok（3クリップ/22分）、Claude+Codex（12枚/101分）、Claude+Codex+Grok（13枚+2クリップ/65分）で生成した実測事例。
* **対象業界**: インディーゲーム開発、Webゲーム・プロトタイプ制作、個人開発、教育・クリエイティブ実験分野での利用が報告されています。

## **10. サポート体制**

* **ドキュメント**: 多言語README（英語・繁体字/簡体字中国語・日本語・韓国語）、目的別の詳細ドキュメント（`docs/`）、各スキルの `SKILL.md`・`references/`、検証レポート・既知の制限がGitHub上で体系的に整備されています。
* **コミュニティ**: [GitHub Issues / Releases](https://github.com/0x0funky/agent-sprite-forge/releases) を中心に活発な開発・更新が行われています。
* **公式サポート**: 無償OSSのためSLA付き公式サポートはありませんが、製品への組み込み・カスタマイズ・保守については開発元のメール（`hello@suixu.ai`）および [X (`@0x0funky`)](https://x.com/0x0funky) で問い合わせを受け付けています。対応言語は英語・中国語が中心です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Agent Sprite Forge自体はローカルCLIツール群として動作し、外部向けSaaS APIは提供していません。一方で内部の `generate2dmedia` レイヤーが複数AIプロバイダーのAPIを統一インターフェースでラップしています。
* **外部サービス連携**:
  * **ホストAIエージェント**: Claude Code（公式プラグイン対応）、OpenAI Codex CLI、Grok CLI、Antigravity CLI（1.5.16以降）
  * **画像・動画生成API**: OpenAI、Google Gemini、xAI、BytePlus ModelArk（Seedream / Seedance）、fal.ai（Kling v3、Veo 3.1、Luma Ray 3.2、MiniMax H3、Wan 3.0、Vidu Q3、LTX-2.5 など）
  * **外部ツール・エンジン**: Blender 4.2+、ffmpeg 5.1+、Godot 4、Aseprite、Tiled、LDtk、[pixelfx](https://github.com/patch-gg/pixelfx)（オプションのHibit VFXルート）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Godot 4** | ◎ | `SpriteFrames` / `AnimatedSprite3D` 出力とマップ出力に対応 | 一部プロパティやシーン上での実機表示は未検証 |
| **Webブラウザ (HTML / WebGL 2)** | ◎ | 外部ライブラリ不要の単一HTMLゲームやWebM透過出力を標準サポート | Safari / iPhoneや一部GPU環境での検証が限定的 |
| **Tiled / LDtk / Aseprite** | ◯ | JSON・マップバンドル・フレームメタデータの書き出しに対応 | 各GUIエディタ上での実機インポート確認は未実施 |
| **Unity / Phaser / PixiJS** | △ | PNGスプライトシートと汎用JSON（`animation.json 3.0`）経由で利用可能 | 専用エクスポート確認はパースレベルのみで個別調整が必要 |
| **Python 3.10+ 開発環境** | ◎ | コアツール群がPython標準＋numpy/Pillow/scipyのみで動作 | 一部依存やパス処理はWindows 11中心で検証されている |

## **12. セキュリティとコンプライアンス**

* **認証**: 外部SaaSアカウントや独自認証基盤は存在しません。APIキーを利用する場合は環境変数またはユーザープロファイル配下の `config.json`（プロジェクトディレクトリ外）からインプロセスでのみ読み込み、ログ出力・コマンドライン引数・子プロセスへの受け渡しを行わない設計です。
* **データ管理**: コードと決定論的処理はすべてローカルマシン上で完結します。画像・動画の生成時のみ、選択したローカルCLIまたはAPIプロバイダーへプロンプトと参照画像が送信されます。各プロバイダーのプライバシーポリシー・データ保持規約に従う必要があり、コストとSHA-256証跡はローカルの `.forge/ledger.jsonl` に保存されます。また、他者の著作権あるキャラクター・人物をトレース・生成しないようライセンス案内で明記されています。
* **準拠規格**: OSSツールのため、SOC2・ISO27001・ISMAP等のエンタープライズ向け認証は取得していません。macOS/LinuxでAPIキー設定ファイルを使う場合は `chmod 600` での権限保護が推奨されています。また、エージェントのサンドボックス環境（管理者権限なしのWindows版Codex等）では子プロセス・ブラウザ起動が制限される場合があり、ツール側はシングルプロセス実行へのフォールバックを備えています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 専用のGUIエディタはなく、Claude Codeなどのチャット／CLIから自然言語と `$generate2dsprite`・`$video2dsprite`・`$generate2dmap` といったスキル呼び出しで操作します。生成結果の確認用にコンタクトシート、プレビューHTML、比較動画（MP4/WebM）を自動出力するため、ビジュアル確認のワークフローは洗練されています。
* **学習コスト**: 「まず1枚作って遊ぶ」だけであれば定型プロンプト（`docs/prompts.md`）をコピーして数分で始められますが、品質を安定させるには `ffmpeg` / `Blender` の環境構築、マスター静止画の設計（頭身や腕・武器の位置関係の言語化）、不良コマの目視レビューと再描画指示といったゲームアート制作の基礎知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * ヒーローキャラクターなど重要アセットには「Grokで動きの参考クリップ生成 → Claude Codeでコマ選定と脚色分け → Codexで全コマをクリーン描画」の3者連携を採用し、モブや試作にはCodexまたはGrokの単一サブスクリプションで高速に回す
  * モーション生成前に「腕の本数・各手が何を握っているか・頭身比率」を言語化し、特に奥の脚は手前より1段暗く描くことで、AIによる手足の取り違えを防ぐ
  * コスト予期を防ぐため、`forge_doctor.py` でルート順を事前確認し、必要に応じて `--budget-usd` や `--max-calls`、`FORGE_MAX_PAID_REQUESTS` で上限を設ける
  * Pixelfx連携を使う場合は生成される `CREDITS.txt` をアセットと一緒に保持し、クレジット表記を忘れない
* **陥りやすい罠 (Antipatterns)**:
  * 数値QA（exit 0）だけを見てアニメーションを採用し、手・顔・武器の破綻や不要なフレームを見落とすこと
  * APIキー設定ファイル（`config.json`）をGitリポジトリ内のプロジェクトディレクトリへ配置して誤ってコミットすること
  * スキルフォルダの一部だけをコピーして導入すること（スクリプト同士が相対パスで呼び合うため、5スキルを必ずセットで配置する必要がある）
  * HD-2Dや横スクロールのプロンプトで画風を指定せず、ガイドの例示と同じ見た目に寄せてしまうこと

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHubリポジトリ（スター数・Trendshift掲載状況・Issues/検証ログ）、OSS紹介サイト（opensourceprojects.dev / alphasignal.ai）、Reddit関連スレッドの公開情報。なお、G2・Capterra・ITreviewには本OSSツールのレビュー登録なし。
* **総合評価**: 第三者レビューサイト上の平均スコアなし（参考指標: GitHub約8,897スター / Trendshift掲載、2026年12月28日時点）。
* **ポジティブな評価**:
  * AIが「綺麗な静止画は作れるのにアニメーションにすると崩れる」という現場の切実な課題に対し、決定論的Pythonパイプラインで正面から解決している点が評価されている（opensourceprojects.dev / Redditでの議論）
  * 「APIキー不要で手持ちのAIサブスクリプション（Codex / Grok / Antigravity / Claude Code）だけで動かせる」という導入障壁の低さが好評
  * 実際の生成失敗例（腕が3本になった、脚が長すぎた、Grokのコマ数が少なすぎた等）や所要時間を公式ドキュメントに正直に記録している誠実さが開発者から信頼を得ている
* **ネガティブな評価 / 改善要望**:
  * 検証環境がWindows 11中心のため、Linux/macOSやSafari/iPhone環境での動作保証・実機検証の拡充が望まれている
  * 複雑なアクション（落下・登坂・飛行・100行超の大型キャラ・2キャラ接触）はまだ生成が難しく、手や顔の破綻チェックが人手依存のまま
  * Godot・Tiled・LDtk・Unity等での実機インポート検証が未完了の部分があり、本番プロジェクト投入前に個別の調整コストが発生する
* **特徴的なユースケース**:
  * 個人開発者がゲームジャムやプロトタイプ段階で、単一の依頼文から「遊べるHD-2Dボス戦HTML」まで一気に組み上げ、ゲームデザイン検証を短縮する用途
  * 既存のピクセルアート（`hero.png`）に対して新しい技モーションだけを追加する拡張パイプラインとしての利用

## **16. 直近半年のアップデート情報**

* **2026-12-28**: **v1.1.2** — 1,490行に達していたREADMEを再構成し、5言語で1ページに集約（詳細は `docs/` へ分割）。`docs/which-ai.md` でCodex・Grok・Antigravity・Claude Codeの同一課題比較を公開し、動画クリップの動きを元に全コマをクリーン描画する手順（`painted-motion.md` section 7）を追加。
* **2026-12-27**: **v1.1.1** — Grok単独契約ユーザーでも動画ツール経由で一貫したモーションを作れるガイドを整備。動かす前の「腕・手・武器の読み解き」手順、落下・飛び蹴り時のプロンプト調整指針を追加。
* **2026-12-27**: **v1.1.0** — 動画クリップ不要で画像モデルがキーポーズと中割りを描く `painted_motion.py`、1枚絵から32方向回転・破片分解を行う `solid_forms.py`、8方向歩行生成の `eight_ways.py` を大幅追加。
* **2026-12-26**: **v1.0.2** — iPhone等の環境で建物が黒く描画される不具合を修正（リリースノート公開）。
* **2026-12-25**: **v1.0.1** — 背景キーイングでピンク色が残留する問題を修正。
* **2026-12-24**: **v1.0.0** — 「1人のヒーローから遊べるゲームへ」を掲げたメジャーアップデート。HD-2Dバトル（`hd2d_page.py`）、深度/ライトマップ付き横スクロール（`side_view.py`）、生きた見下ろしマップ（`top_down.py`）、部位破壊（`breakable_parts.py`）、セル単位修正（`pixel_edit.py`）、Antigravity CLI対応を追加。
* **2026-12-07**: **v0.8.0** — ピクセルプロップシートを固有グリッドで切り出す `snap_prop_sheet.py`、前後方向（上/下）歩行クリップと動画なし4拍歩行（`walk4`）を追加。
* **2026-12-05**: **v0.7.0** — AI画像から真の1xドット絵スプライトを抽出する精度を大幅改善。

(出典: [GitHub Releases](https://github.com/0x0funky/agent-sprite-forge/releases) / [CHANGELOG.md](https://github.com/0x0funky/agent-sprite-forge/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Agent Sprite Forge | Kenney | Rive | Blender |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | AIによる2Dスプライト・動作生成 | ◎<br><small>動画/キーフレーム両対応</small> | ×<br><small>静的配布アセットのみ</small> | ×<br><small>手描き・リグ制作中心</small> | △<br><small>3D制作中心（外部連携要）</small> |
| **品質制御** | ピクセルグリッド整列・透過・QA | ◎<br><small>決定論的Python処理</small> | ◯<br><small>配布時点で整形済み</small> | ◯<br><small>ベクター主体のため鮮明</small> | ◯<br><small>レンダリング設定で制御</small> |
| **ゲーム制作** | マップ・単一HTMLゲーム生成 | ◎<br><small>HD-2D/横スクロール/TD</small> | △<br><small>素材のみ提供</small> | △<br><small>UI/インタラクティブ特化</small> | △<br><small>3Dシーン構築のみ</small> |
| **表現自由度** | 手動の微細リギング・アニメーション | △<br><small>AI再描画とセル編集中心</small> | ×<br><small>アニメーション素材なし</small> | ◎<br><small>ステートマシン完備</small> | ◎<br><small>プロ水準の3D/2Dリグ</small> |
| **運用性** | 導入コスト・無料利用 | ◎<br><small>MITライセンスOSS</small> | ◎<br><small>CC0無料素材多数</small> | ◯<br><small>無料枠あり（Pro有料）</small> | ◎<br><small>完全無料OSS</small> |
| **非機能要件** | 日本語ドキュメント対応 | ◯<br><small>README/一部ガイド対応</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | ◎<br><small>UI/情報ともに充実</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Agent Sprite Forge** | AIエージェント向けの2Dゲームアート生成スキル集＋Pythonパイプライン | APIキー不要で既存AI枠から一貫したスプライト・マップ・HTML試作まで作れる | 環境構築負荷と目視QAが残り、Windows以外・実機インポート検証が発展途上 | - |
| **Kenney** | CC0ライセンスを中心とした2D/3Dゲーム素材ライブラリ | ダウンロード即利用でき著作権リスクゼロ・品質が安定 | 独自キャラや固有の世界観に合わせた動きの生成は不可 | 試作速度や確実な権利クリアを最優先し、汎用素材で問題ない場合 |
| **Rive** | リアルタイムインタラクティブ・ベクターアニメーションツール | ランタイム軽量でステートマシンによる滑らかなUI/2D動作制御が可能 | ドット絵自動生成やマップ生成機能はない | モバイル/Webアプリやベクター基調ゲームで精密なアニメーション制御が必要な場合 |
| **Blender** | 総合3D制作・レンダリングOSS | 業界標準のモデリング・リギング・ライティング能力（ASFの内部連携先でもある） | 学習コストが高く、2Dドット絵スプライト専用ではない | 3Dモデルの本格制作や、ASFのHD-2Dライティング基盤として直接細かく調整したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Agent Sprite Forgeは、「AIで2Dゲーム素材を量産するときの最大の実務ボトルネック（フレーム崩れ・グリッド不一致・透過処理・エンジン連携）」に対し、AIエージェントの判断力と決定論的なPythonツール群を明確に分離して解決する非常に完成度の高いOSSプロジェクトです。2026年12月だけでv0.7.0からv1.1.2まで怒涛のアップデートが続いており、実験結果や失敗例まで公開する透明性も高く評価できます。一方で、検証環境がWindows 11中心であること、視覚的品質の最終確認が人手依存であること、依存ツールの多さなど、発展途上ゆえの制約も明確です。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・Grok・Antigravityをすでに契約しており、インディーゲームやWebゲームのプロトタイプ、独自キャラのピクセルアート・マップ制作を高速化したい個人開発者・小規模チームに強く推奨できます。
  * 一方で、厳密なブランドガイドラインに基づく商用タイトルの本番量産や、macOS/Linux環境で完全自動の無検閲パイプラインを求めるチームは、事前検証を挟んでからの採用が適切です。
* **選択時のポイント**:
  * 「汎用素材で構わない」ならKenney、「滑らかなベクターUI/リグ制御」ならRiveが適しています。「独自のキャラクターや世界観で、AIの生成力を使いつつもドット絵・スプライトシート・プレイアブル試作まで一貫した品質で仕上げたい」という要件において、Agent Sprite Forgeは現時点で極めて有力な選択肢です。
