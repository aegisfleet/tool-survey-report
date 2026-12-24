---
title: earshot 調査レポート
tool_name: earshot
tool_reading: イヤーショット
category: MCPサーバー
developer: Leon Lin (Leonxlnx)
official_site: https://leonxlnx.github.io/earshot-site/
date: '2026-12-23'
last_updated: '2026-12-23'
tags:
  - AI
  - オープンソース
  - 開発者ツール
  - エージェント
  - ローカルAI
description: コーディングエージェント向けに自然言語から922種類の効果音をCPUのみでコード合成し、CLAP・AudioSet ASTモデルで聴覚検証も提供するOSSツール兼MCPサーバー。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - ゲーム制作者
    - 動画制作者
  latest_highlight: 2026年11月にv1.0.0をリリースし、922種類の効果音カタログ生成（make）とパーツ合成（build）を追加
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 8
      reason: CPUのみ・完全ローカル・生成モデル不要で922種類の効果音を即時合成でき、商用利用もクレジット不要で自由
    - point: 6
      reason: CLAPとAudioSet ASTによる聴覚フィードバック（listen）とパーツ合成（build）で、コーディングエージェントに音声検証ループを提供
    - point: 4
      reason: MCPサーバー（20ツール）・Claude Codeプラグイン・CLI・Python API・Agent Skillsを統合提供
    - point: 3
      reason: MITライセンスのオープンソースで、2026年10月の初版から約1ヶ月でv1.0.0・7,700スター超と極めて活発
  minus_points:
    - point: -4
      reason: リクエスト言語は英語とドイツ語のみ対応し、日本語プロンプトや日本語UIには非対応
    - point: -3
      reason: 聴覚機能（listen）は初回に約1.1GB（展開後約2.2GB）のモデル取得が必要で、CLI呼び出しごとのコールドスタートが20〜40秒かかる
    - point: -2
      reason: 音楽・歌声・会話の生成には非対応で、macOSでの動作検証も未実施
  summary: コーディングエージェントの「耳」と「効果音生成」をCPU完結・ローカル・無料で実現する独創的なOSSツールだが、日本語プロンプト非対応と聴覚モデルの起動負荷には留意が必要。
links:
  github: https://github.com/Leonxlnx/earshot
  documentation: https://github.com/Leonxlnx/earshot/blob/main/docs/MAKE.md
videos:
  youtube: https://youtu.be/GbzEY2Uh5Z4
  youtube_shorts: https://youtu.be/kWatMjdynVA
relationships:
  related_tools:
    - Audio Studio MCP
    - ElevenLabs
    - Suno MCP
    - Claude Code
---

# **earshot 調査レポート**

## **1. 基本情報**

* **ツール名**: earshot
* **ツールの読み方**: イヤーショット
* **開発元**: Leon Lin ([@Leonxlnx](https://github.com/Leonxlnx))
* **公式サイト**: [https://leonxlnx.github.io/earshot-site/](https://leonxlnx.github.io/earshot-site/)
* **関連リンク**:
  * GitHub: [https://github.com/Leonxlnx/earshot](https://github.com/Leonxlnx/earshot)
  * ドキュメント: [https://github.com/Leonxlnx/earshot/blob/main/docs/MAKE.md](https://github.com/Leonxlnx/earshot/blob/main/docs/MAKE.md)
* **カテゴリ**: MCPサーバー
* **概要**: earshotは、音を聴くことができないコーディングエージェント（Claude Codeなど）に対して「効果音の生成（声）」と「音声の聴取・評価（耳）」を提供するオープンソースツール（MITライセンス）である。922種類の効果音デザインをCPUのみ・ネットワーク不要・生成AIモデル不要のコード合成でレンダリングでき、必要に応じてオープンな聴覚モデル（CLAP・AudioSet AST）で音声を言葉や数値に変換してエージェントへフィードバックする。CLI、Pythonパッケージ、20ツールを備えたMCPサーバー、Claude Codeプラグイン、および2つのAgent Skillsとして利用できる。

## **2. 目的と主な利用シーン**

* **解決する課題**: コーディングエージェントはUI・ゲーム・プロダクト紹介動画をコードで生成できるようになった一方で、音声を聴けないためファイル名だけで効果音を推測して割り当てたり、無音・クリッピング・映像とのズレを見落としたりする課題があった。earshotは、自然言語からの決定論的な効果音生成と客観的な聴覚計測のフィードバックループを提供し、この「盲目的な音声実装」を解消する。
* **想定利用者**: Claude Code等のAIコーディングエージェントを活用するWeb/アプリ開発者、インディーゲーム制作者、コードベースでローンチ動画・モーション映像を制作するクリエイター
* **利用シーン**:
  * Webアプリ・SaaSのUI操作音（タップ、ホバー、トグル、成功、エラーなど17種）を`--set ui`で一括生成し、howler.js互換のオーディオスプライトとマニフェストを書き出す。
  * ゲームやプロトタイプ向けに、足音・ドア・環境音・8-bit効果音などを英語またはドイツ語の自然言語指示で複数バリエーション生成する。
  * 既存の効果音ライブラリや動画の音声トラックを検証し、記述に最も合う音源のランキング、映像カットとの同期精度チェック、合成音らしさ（realness）の判定を行う。
  * カタログに存在しない複合音（例: 馬の暴走、キャンプファイヤーなど）を、`earshot build`で複数の録音パーツからJSONレシピとして自動構築・聴覚チューニングする。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["音声要件・用途を指示"]
    F["生成音声と検証結果を確認"]
  end
  subgraph Agent["コーディングエージェント"]
    B["MCPツール・CLIで要件を送信"]
    E["アプリ・ゲーム・動画へ組み込み"]
  end
  subgraph EarshotCore["earshot 生成・カタログ層"]
    C["言語解析とカタログ・レシピ合成"]
  end
  subgraph EarshotListen["earshot 聴覚・検証層"]
    D["品質監査とCLAP/ASTモデル評価"]
  end
  A --> B
  B --> C
  C -->|"音声とメタデータを返却"| D
  D -->|"評価・改善点を返却"| B
  B --> E
  E --> F
```

* **代表的な流れ**: ユーザーがエージェントに欲しい効果音や動画検証を指示すると、エージェントがMCPまたはCLI経由でearshotへリクエストを送る。生成層がCPU上で新しいテイクを合成し、品質監査や聴覚モデル（`listen`エクストラ導入時）で適合度や音量を評価した結果をエージェントへ返却することで、自動調整と実装・確認のループを完結させる。

## **3. 主要機能**

* **自然言語からの効果音生成 (`earshot make`)**: 922種類のデザイン（384ファミリー）を収録したカタログから、もの・動作・素材・表面（例: `"rain on a tarp"`）・感情の8軸（bright, hard, ring, size, space, width, energy, motion）・否定表現・長さ・キー・回数などを解析し、生成モデル不使用で新しいテイクを合成する。
* **パブリックドメイン録音ベースのコード再合成**: 922デザインのうち309デザインは692件のパブリックドメイン録音から数値特徴量のみを抽出し、リポジトリに音声ファイルを含めずにリクエスト時にコードで再合成する仕組みを採用している。
* **未収録音のパーツ合成・自動チューニング (`earshot build` / レシピ)**: カタログにない音は最大12レイヤーのJSONレシピ（`scatter`, `level`, `bend`, `pan`, `pass`, `spin`, `stretch`対応）として構築できる。99種類のクックブックレシピ（うち59種は単独応答可）が同梱され、`listen`エクストラ導入時は聴覚モデルによる反復チューニングが行われる。
* **アプリ・ゲーム・映像向け一括セット生成 (`earshot make --set`)**: `ui`（17音）、`game`（22音）、`arcade`（16音）、`film`（17音）のプリセットセットや独自JSON仕様（`--spec`）から、音量バランスを揃えた音源群・`manifest.json`・howler.js互換スプライト（`--sprite`）を一括出力する。
* **音声の聴取・記述・適合評価 (`describe` / `match` / `rank` / `find`)**: `listen`エクストラを導入すると、CLAPとAudioSet ASTモデルにより音声ファイルの内容を較正タグや数値で説明し、クエリへの適合度判定（strong / plausible / weak / no match）、候補ファイルの順位付け、長尺録音からの最適区間抽出を行える。
* **動画サウンドトラックの解析・批評 (`timeline` / `sheet` / `critique`)**: 映像と音声のカット同期、イベントごとの時刻・音量・タグ、ビートグリッドを抽出し、画像読取対応エージェント向けの注釈付きシート（PNG）やローンチ動画7作品を基準としたスコアカード（タイムスタンプ付き改善案）を出力する。
* **実録 vs 合成音の判定 (`realness`) と音響計測 (`measure`)**: モデル不要の`measure`でLUFS・トゥルーピーク・LRA・スペクトル・テンポ等を計測するほか、`realness`で「実録／プロ制作」か「単純なコード合成音」かを根拠付きで判定する。
* **映像向けバンク・キット・逆合成 (`sfx` / `kit` / `forge` / `fit`)**: 252種類のコード化効果音バンク、役割別プリセット（`calm`, `crisp`, `minimal`, `launch`）、聴覚批評を伴う進化探索で合成コードを生成する`forge`、既存録音を合成コードへ変換・モーフィングする`fit`を備える。
* **自動品質監査（モデル不要）**: 生成したすべてのテイクに対し、クリックノイズ、尾切れ、クリッピング、DCオフセット、コムリング、意図しないピッチ上昇などを自動検証し、失敗時は別シードで最大3回リトライする。
* **マルチフォーマット出力とMCPサーバー統合**: WAV/FLACを直接出力し、ffmpeg経由でOGG/WebM/M4A/MP3（Safari 18.4以前のWeb互換を意識した`webm,mp3`指定も可）を書き出す。MCPサーバーとして20ツール（`make`, `make_set`, `sounds`, `build`, `measure`, `describe`, `match`, `rank`, `find`, `compare`, `ab`, `realness`, `timeline`, `sheet`, `critique`, `doctor`, `llm_critique`, `sfx_list`, `sfx_render`, `kit_render`）を提供する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 完全ローカル・CPU完結型のPythonパッケージ兼MCPサーバー構成である。ベースインストールは`numpy`, `scipy`, `soundfile`, `soxr`, `numba`のみで動作し、外部APIやGPU、生成AIモデルは一切使用しない。聴覚機能（`listen`エクストラ）を使う場合のみ、初回にHugging Faceから固定リビジョンのsafetensorsモデルを取得してローカルキャッシュ（`.cache/hf`または`~/.cache/earshot/hf`、`EARSHOT_HOME`で変更可）へ保存し、以降はオフラインで推論する。

```mermaid
flowchart TD
  subgraph Client["クライアント・エージェント層"]
    CLI["CLI (earshot)"]
    PY["Python API"]
    MCP["MCPクライアント (Claude Code等)"]
  end

  subgraph Core["earshot コアエンジン (CPU・モデル不要)"]
    BRIEF["brief.py: 自然言語パーサー"]
    CAT["sounds/: 922デザイン・カタログ"]
    RECIPE["recipe.py: JSONレシピ合成"]
    SYNTH["synth/: 再合成・物理・ドラム・チップ音源"]
    AUDIT["forge.sfx.check: 品質監査・正規化"]
  end

  subgraph Listen["聴覚エクストラ (earshot[listen])"]
    CLAP["CLAP (テキスト・音声埋め込み)"]
    AST["AudioSet AST (音響タギング)"]
    BUILD["build.py: 反復チューニング"]
  end

  subgraph Output["出力・外部連携"]
    FILES["音声ファイル (WAV/FLAC/OGG/WebM/MP3)"]
    SPRITE["manifest.json / howler.js スプライト"]
    SHEET["sheet PNG / JSON評価レポート"]
  end

  CLI --> BRIEF
  PY --> BRIEF
  MCP --> BRIEF
  BRIEF --> CAT
  BRIEF --> RECIPE
  CAT --> SYNTH
  RECIPE --> SYNTH
  SYNTH --> AUDIT
  AUDIT --> FILES
  AUDIT --> SPRITE
  AUDIT -->|"listen有効時"| CLAP
  AUDIT -->|"listen有効時"| AST
  CLAP --> BUILD
  AST --> BUILD
  BUILD -->|"パラメータ調整"| RECIPE
  CLAP --> SHEET
  AST --> SHEET
```

* **主要コンポーネントとデータフロー**:
  * **リクエスト解析 (`earshot/brief.py`, `earshot/sounds/lexicon.py`)**: ニューラルモデルを使わず、辞書とルールで対象物・用途・表面・感情の8軸オフセット・数値パラメータ・否定表現を抽出し、カタログ内のデザインをランキングする。英語に加え、約400語のテーブルによるドイツ語入力にも対応している。
  * **音声データ表現 (`earshot/data/`)**: `resyn/`（学習済み効果音）、`textures/`（環境音テクスチャ）、`drums/`（ドラム打撃）、`notes/`（楽器音）、`recipes/`（クックブック）はいずれも数値パラメータやJSONとして保持され、元の音声・動画ファイルは同梱されない。
  * **モデル管理と決定論性**: 聴覚モデルは`laion/larger_clap_general`（リビジョン`16c8cc3`、Apache-2.0）と`MIT/ast-finetuned-audioset-10-10-0.4593`（リビジョン`f826b80`、BSD-3-Clause）の2つをsafetensors形式で固定使用する。同一の引数・シードであれば毎回同一サンプルを出力する。
* **特筆すべき要素技術**:
  * **Numba JITコンパイル**: 音声合成のホットループをNumbaで高速化する。初回実行時のみコンパイルが走り、以降はディスクキャッシュから即座に起動する。
  * **オフライン保護とスレッド制御**: `EARSHOT_OFFLINE=1`（および`HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`）に対応し、意図しないダウンロードを抑止できる。`EARSHOT_THREADS`でPyTorchおよびOpenBLASのスレッド数を制限できる。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: WindowsおよびLinuxで動作確認済み（macOSは未検証）。
  * ランタイム: Python 3.10以上、CPUのみ（GPU不要）。
  * 任意依存: OGG/MP3/M4A/WebMの出力および動画の読み込みには`PATH`上の`ffmpeg`が必要（WAV/FLACは不要）。
  * アカウント作成・クレジットカード登録: 不要。
* **インストール/導入**:
  PyPI上の同名パッケージ（`earshot`）は別プロジェクトのため、必ずGitHubから直接インストールする。

  ```bash
  # 効果音生成のみ（軽量ベースインストール・約350MB・モデルなし）
  pip install "earshot @ git+https://github.com/Leonxlnx/earshot"

  # 聴覚機能・MCPサーバー込みで導入（LinuxではCPU版torchの先行導入を推奨）
  pip install torch --index-url https://download.pytorch.org/whl/cpu
  pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"

  # uv tool として導入する場合（uvはtorchをCPUインデックスから自動取得）
  uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"
  ```

* **初期設定**:
  * 聴覚モデルを事前取得する場合は`earshot doctor --fetch`を実行する（ダウンロード約1.1GB、ディスク上約2.2GB）。
  * Claude CodeからMCPサーバーとして登録する場合、以下を実行する（`EARSHOT_THREADS=3`でCPU負荷を調整可能）。

  ```bash
  claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- earshot mcp
  ```

  * Claude Codeプラグインとして導入する場合は、ツール本体（`mcp`エクストラ付き）をインストールした上で以下を実行する。

  ```text
  /plugin marketplace add Leonxlnx/earshot
  /plugin install earshot@earshot
  ```

  * Agent Skills（`skills/earshot/`, `skills/real-sound/`）のみを追加する場合は`npx skills add Leonxlnx/earshot`（pnpm環境では`pnpm dlx skills add Leonxlnx/earshot`）を利用する。
  * 任意のGemini批評コマンド（`earshot llm` / MCP `llm_critique`）を使う場合のみ、環境変数`GEMINI_API_KEY`を設定する（ファイルへの直書きは非推奨）。
* **クイックスタート**:

  ```bash
  # 単発の効果音を生成
  earshot make "a soft success sound for a finance app" -o success.wav

  # 複数バリエーションの生成（ffmpegがある場合はogg/webm/mp3も指定可）
  earshot make "three variations of a footstep on gravel" -o step.ogg

  # アプリ用UI効果音セットとhowler.js互換スプライトを一括生成
  earshot make --set ui -o public/sounds --format webm,mp3 --sprite sprite
  ```

## **6. 特徴・強み (Pros)**

* **完全ローカル・CPU完結・無料で生成できる**: クラウドAPIキー、GPU、従量課金が不要で、ベースインストール（約350MB）のみで922種類の効果音を即座に生成できる。ネットワークに音声やプロンプトを送信しないためプライバシー面でも安心できる。
* **生成結果の権利関係が極めてクリア**: コードはMITライセンスであり、`make`・`sfx`・`kit`・`forge`で生成したすべての音声はクレジット表記なしで商用利用を含め自由に利用できる。学習元もCC0／パブリックドメイン録音のみに限定し、`CREDITS.md`で出典を記録している。
* **「作る」と「聴く」を統合したエージェント向けループ**: 単純な音声生成ツールと異なり、品質監査・音量正規化・CLAP/ASTによる適合度評価・動画カット同期検証・`build`による反復チューニングまでを単一ツールとMCPサーバーで完結できる。
* **正直なフォールバックと説明可能性**: カタログにない音を要求された場合、無関係な音を黙って返すのではなく「`earshot makes no X; Y is only the nearest sound it has`」と明示し、代替候補や`earshot build`のコマンド例を提示する設計がエージェント運用と相性が良い。
* **Web・ゲーム開発向けの即時利用性**: `--set ui|game|arcade|film`による統一された音量バランス（最大差2.5dB以内）の一括出力、howler.js形式のスプライト生成、シームレスループ出力、同一シードでの再現性を標準で備えている。

## **7. 弱み・注意点 (Cons)**

* **日本語プロンプトおよび日本語UIに非対応**: 自然言語パーサーが対応しているのは英語とドイツ語のみであり、日本語などの他言語を入力すると英語での記述を促される。公式ドキュメント・CLI出力もすべて英語である。
* **音楽・歌声・会話の生成は対象外**: あくまで効果音（SFX）・環境音・短いジングル向けのツールであり、3種類の短いメニュー用ループを除いて楽曲・メロディ・音声合成（TTS）・歌唱は生成できない。また、聴覚モデルも文字起こし（STT）には非対応である。
* **聴覚機能の初回導入サイズとコールドスタート**: `listen`エクストラでは約1.1GB（展開後約2.2GB）のモデルをダウンロードする必要がある。CLIから聴覚コマンドを都度実行すると毎回20〜40秒のモデルロードが発生するため、連続利用にはモデルを常駐させるMCPサーバーかPython APIの使用が必須となる。
* **カタログ外のリアル音やステレオ移動の限界**: `make`単体ではパンニング（左右移動）を指定できず、パブリックドメイン録音が存在しない現実の音は物理モデル合成にフォールバックするためリアリティが落ちる。また、`build`は群集・足音・脈動音には有効だが、声・純音・通過車両などは苦手で1回の構築に約1分を要する。
* **macOS未検証・人間による聴覚評価の網羅性**: 公式ドキュメントにてWindowsとLinuxでテスト済みだがmacOSでは未検証と明記されている。また、一部の新規カタログ音やレシピはコードによる計測・監査のみで、人間の耳によるブラインド評価は未完了である。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース（MITライセンス）** | 無料 | 全機能（CLI、Python API、MCPサーバー、Claude Codeプラグイン、922デザインカタログ、`listen`エクストラ）を無償で利用可能。生成した音声は商用利用可・クレジット不要。 |
| **任意: Gemini音声批評（BYOK）** | 従量課金（Google側） | `earshot llm` / MCP `llm_critique`で自身の`GEMINI_API_KEY`を使用する場合のみ、Google Gemini APIの料金が発生。 |
| **GitHub Sponsors（任意支援）** | 任意 | 開発者（Leon Lin）への支援用スポンサーシップ。機能制限なし。 |

* **課金体系**: 完全無料（MITライセンスのOSS）。オプションで外部LLM批評を使う場合のみユーザー自身のAPIキーによる従量課金。
* **無料トライアル**: 該当なし（全機能が恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業**: 企業単位の公式導入事例は公式サイトおよびGitHubリポジトリ上では公開されていない。
* **導入事例**: 開発者自身によるローンチ動画（v0.4リリース映像）のサウンド制作や、同社が公開しているCineticスキルとの連携事例がドキュメントで紹介されている。また、AI駆動のUI/ゲーム/動画生成パイプラインを構築する個人開発者やスタートアップによる検証・活用がRedditや技術ブログで報告されている。
* **対象業界**: ソフトウェア開発（SaaS/Webアプリ）、インディーゲーム開発、動画・モーションデザイン制作、AIエージェント開発コミュニティ。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内に非常に充実した技術ドキュメント（`README.md`、`docs/MAKE.md`、`docs/BUILD.md`、`docs/VALIDATION.md`、`docs/LIMITS.md`、`docs/SFX.md`、`docs/FORGE_V2.md`、`docs/FIT.md`、`CHANGELOG.md`）が整備されている。公式サイト（[earshot site](https://leonxlnx.github.io/earshot-site/)）では全922種類の効果音をブラウザ上で試聴できる。
* **コミュニティ**: [GitHub Issues](https://github.com/Leonxlnx/earshot/issues)でバグ報告・機能要望・質問が受け付けられており、コミュニティからのPRによる修正も取り込まれている。専用のDiscord/Slackの案内は公開されていない。
* **公式サポート**: 個人開発のOSSプロジェクトであるため、有償SLA付きのメール・チャット・電話サポートは提供されていない。対応言語は英語が中心。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Python API（`earshot.make`, `earshot.build`, `earshot.api`）、CLI、およびModel Context Protocol（MCP）サーバー（20ツール）を提供。
* **外部サービス連携**:
  * **Claude Code**: 公式プラグイン（`/plugin marketplace add Leonxlnx/earshot`）、専用コマンド（`/earshot:make`, `/earshot:make-set`）、MCPサーバー連携。
  * **MCP対応クライアント**: Claude Desktop、Cursorなど`.mcp.json`でローカルMCPサーバーを登録可能なクライアント全般。
  * **Agent Skills**: `npx skills add Leonxlnx/earshot`による`earshot`・`real-sound`スキルの導入。
  * **howler.js**: `--sprite`出力がhowler.js互換のオーディオスプライトJSONマップを生成。
  * **ffmpeg**: OGG/WebM/M4A/MP3形式の書き出しおよび動画トラック解析に連携。
  * **Hugging Face Hub**: `listen`エクストラ初回利用時にCLAP・AudioSet ASTモデルを取得（以降はローカルキャッシュのみ）。
  * **Google Gemini API（任意）**: `earshot llm`実行時、明示的な同意フラグ（`--yes-upload`）と`GEMINI_API_KEY`を用いて音声の追加批評が可能。
  * **Cineticスキル**: 同一作者の映像制作スキルと連携し、`kit.json`および`kit.lock.json`経由でカット同期済み効果音を配置可能。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python 3.10+ (Linux / Windows)** | ◎ | ネイティブPythonパッケージおよびAPIを提供し、ベース導入も軽量 | Linuxでは`torch`導入時にCUDA版を避けるためCPUインデックス指定を推奨 |
| **Claude Code / MCP対応エージェント** | ◎ | プラグイン・20ツールMCP・2つのSkillsが公式同梱され、モデル常駐で高速 | 起動の遅い環境では`MCP_TIMEOUT=60000`の指定が推奨される |
| **Webフロントエンド (howler.js / React等)** | ◯ | `webm,mp3`同時出力とhowler.js互換スプライトでSafari互換も含め即導入可能 | 実行時ライブラリではなくビルド時／開発時のアセット生成ツールとして利用 |
| **ゲーム開発 (Web/インディー)** | ◯ | `game`・`arcade`セット、8-bit音源、複数テイク・シームレスループを簡単に出力 | 本格的な長尺BGM・楽曲制作には別ツール（Audio Studio MCP等）が必要 |
| **macOS環境** | △ | Python依存自体はクロスプラットフォーム構成 | 公式README・LIMITSで「macOSは未テスト」と明記されている |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル実行ツールの為、ユーザー認証・SSO・2段階認証の仕組みは不要。MCPサーバーはローカルの標準入出力（STDIO）で動作する。オプションのGemini批評（`earshot llm`）のみ、環境変数`GEMINI_API_KEY`を参照する。
* **データ管理**: 効果音生成および聴覚解析はすべてローカルPC上で完結し、外部サーバーへのデータ送信は発生しない。聴覚モデルは固定リビジョンかつ安全な`safetensors`形式で管理され（旧0.2.1以前のpickle形式は新規ダウンロードされない）、`EARSHOT_OFFLINE=1`で完全オフライン動作を強制できる。唯一の例外である`earshot llm`も、`--yes-upload`による明示的同意がない限り音声を外部送信しない。
* **準拠規格**: 個人開発のOSSであり、SOC 2・ISO 27001・ISMAP等のエンタープライズ認証は取得していない。ただし、ライセンス・出典コンプライアンスの面では、すべての学習元録音をパブリックドメイン／CC0に限定し、`CREDITS.md`に個別記録を保持する徹底した管理を行っている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ツール本体はGUIを持たないCLI／MCP／Python APIファーストの設計だが、コマンド出力は人間・LLM双方に読みやすい簡潔な自然言語サマリーが先頭に表示され、`--json`で構造化データも取得できる。また、公式サイト上で全922種類の効果音をブラウザ試聴できるため、人間による選定・確認もしやすい。
* **学習コスト**: ベースインストールからの効果音生成（`earshot make "a soft click"`）は数分で習得できる。一方、`earshot build`のパート指定文法やJSONレシピ、`forge`・`fit`、聴覚評価スコア（`z`スコアや`p_real`）の限界を正しく使いこなすには、公式ドキュメント（特に`docs/LIMITS.md`と`docs/MAKE.md`）の理解が必要になる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **MCPサーバーで常駐利用する**: 聴覚モデル（CLAP・AST）を併用する場合は、毎回プロセスが立ち上がるCLIではなくMCPサーバーまたは単一Pythonスクリプト経由で実行し、20〜40秒のコールドスタートを回避する。
  * **「もの・用途・音」を先頭に英語で書く**: 雰囲気の形容詞より先に音源や役割（例: `"a soft success sound for a finance app"`、`"footsteps on gravel"`）を明記し、微調整は`--bright`等の8軸や`--dur`・`--lufs`オプションで行う。
  * **Web向け出力は`webm,mp3`と`--sprite`を使う**: Safari 18.4以前はOgg Vorbisに非対応のため、`--format webm,mp3`を指定する。一方、シームレスループ用途ではギャップが生じやすいMP3/M4Aを避け、OGG/WebM/WAV/FLACを使用する。
  * **エージェントに`docs/LIMITS.md`の基準を前提にさせる**: 計測値（LUFS・ピーク・タイミング）は信頼し、混み合ったミックス内のタグや「感情・美しさ」の判定は人間が最終確認する運用にする。
* **陥りやすい罠 (Antipatterns)**:
  * **PyPIから直接`pip install earshot`を実行する**: PyPI上の`earshot`は別プロジェクトであるため、必ず`git+https://github.com/Leonxlnx/earshot`からインストールする。
  * **単一打撃音に長尺指定を期待する**: タップやヒット音に2秒などを指定しても自然減衰の長さでしか鳴らないため、伸ばしたい場合はwhoosh・figure・ambienceベッド等を選ぶ。
  * **聴覚モデルのスコアだけで最終品質を保証する**: `forge`の探索や`build`の適合度はearshot自身のモデルを最適化した結果に過ぎず、人間の聴覚評価とは一致しない場合があるため、必ずスペクトログラムや実聴で最終確認する。
  * **APIキーを設定ファイルに直書きする**: `GEMINI_API_KEY`を`.mcp.json`等へハードコードせず、環境変数から渡す。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、技術ブログ（GitTested、The Menon Lab）、GitHubリポジトリ（Stars/Issues/PR状況） ※G2、Capterra、ITreviewにはレビューの登録なし。
* **総合評価**: 専門レビューサイトの平均スコアは未登録だが、GitHubでは公開から約2ヶ月で7,700スター超・634フォークを獲得しており、開発者コミュニティで非常に高い注目を集めている。
* **ポジティブな評価**:
  * これまで「視覚（スクリーンショット・UI）」ばかり進んでいたコーディングエージェントに対し、「耳」という欠落していた感覚と音声フィードバックループをもたらした独創性が高く評価されている（Reddit / The Menon Labより要約）。
  * エージェントがファイル名だけで効果音を盲目的に割り当てる従来の運用と比べ、文脈に沿ったクリック音や動画カット同期音を高い確率で選べるようになる実用性が報告されている（GitTestedより要約）。
  * CPU完結・ローカル動作・無料・商用利用自由で、外部API課金や権利関係の不安なく試せる点が好意的に受け止められている（Redditより要約）。
* **ネガティブな評価 / 改善要望**:
  * 生成結果や自動選定の結果をそのまま本番出荷するのではなく、最終的には人間による試聴確認が必要であるという指摘がある（GitTestedより要約）。
  * 初期バージョンではWindows環境やBOM付きUTF-16 JSONファイル、キャッシュ破損、メモリ使用量などのエッジケース修正がコミュニティからPR・Issueで寄せられ、v0.4.1〜v1.0.0で順次改善された（GitHub Releasesより要約）。
  * 聴覚機能（`listen`）のCLI起動が重い点や、日本語などの多言語プロンプト未対応、macOS検証不足は今後の改善余地として挙げられる。
* **特徴的なユースケース**:
  * AIエージェントにプロダクト紹介動画（ローンチフィルム）のコード生成と音響同期・批評までを一貫実行させるパイプライン。
  * ブラウザ上で動作するUIプロトタイプやミニゲームに対し、エージェント自身に統一感のある効果音セットとスプライトを自動生成・組み込ませるワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-19**: ドキュメントを更新し、開発支援用のGitHub Sponsorsリンクを追加（PR #56）。
* **2026-11-20**: **v1.0.0** をリリース。「聴く」ツールから「作って聴く」ツールへ大幅進化し、922デザインの効果音カタログ生成（`earshot make`）、パーツ合成・自動チューニング（`earshot build` / 99種のレシピ）、セット一括出力（`--set ui|game|arcade|film`）、20ツール構成のMCPサーバー、Claude Codeプラグインを追加。ベースインストールを軽量化し、聴覚系（torch等）を`listen`エクストラへ分離。生成物の商用利用可・クレジット不要も明文化。
* **2026-11-06**: **v0.4.1** をリリース。コミュニティからの修正を反映。
* **2026-10-22**: **v0.4.0** をリリース。音楽主導のローンチ動画向け効果音51種と`launch`キットプリセットをバンクに追加し、`earshot fit`をプロ向け効果音に対して再設計。
* **2026-10-16**: **v0.2.0** をリリース。音声から合成コードを生成する`earshot fit`と、進化探索で効果音コードを作る`forge v2`を追加。
* **2026-10-15**: **v0.1.0** を初版リリース。聴覚解析ツール群、初期版`forge`、MCPサーバー、2つのAgent Skillsを公開。

（出典: [GitHub Releases](https://github.com/Leonxlnx/earshot/releases) / [CHANGELOG.md](https://github.com/Leonxlnx/earshot/blob/main/CHANGELOG.md)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | earshot | Audio Studio MCP | ElevenLabs | Suno MCP |
|:---:|:---|:---:|:---:|:---:|:---:|
| **生成対象** | 効果音（SFX）・環境音 | ◎<br><small>922種カタログ＋レシピ合成</small> | ◎<br><small>Stable Audio 3で生成</small> | ◎<br><small>高精度なテキスト→SFX生成</small> | ×<br><small>楽曲・BGM特化</small> |
| **生成対象** | 楽曲・BGM・ボーカル | ×<br><small>短尺ループ3種のみ</small> | ◎<br><small>ループBGM・延長・編集可</small> | ◎<br><small>TTS・音声・音楽生成対応</small> | ◎<br><small>フル楽曲・リミックス対応</small> |
| **音声解析** | 聴覚検証・動画同期批評 | ◎<br><small>CLAP/AST・シート・批評</small> | ×<br><small>生成・音声処理に特化</small> | ×<br><small>生成プラットフォーム中心</small> | △<br><small>BPM・歌詞タイミング解析等</small> |
| **実行環境** | CPUのみ・ローカル完結 | ◎<br><small>GPU不要・ベース350MB</small> | △<br><small>ローカルだがGPU推奨</small> | ×<br><small>クラウドAPI必須</small> | ×<br><small>クラウドMCP必須</small> |
| **連携** | MCPサーバー公式提供 | ◎<br><small>20ツール＋CCプラグイン</small> | ◯<br><small>ローカルMCP提供</small> | ◯<br><small>リモートMCP提供</small> | ◯<br><small>公式リモートMCP (β)</small> |
| **コスト** | 無料で商用利用可能 | ◎<br><small>MIT・クレジット不要</small> | ◎<br><small>OSS・ローカル無料</small> | △<br><small>無料枠あり・有料$5/月〜</small> | △<br><small>無料プランあり・制限あり</small> |
| **非機能要件** | 日本語プロンプト・UI | ×<br><small>英語・ドイツ語のみ</small> | ◯<br><small>自然言語を自動最適化</small> | ◎<br><small>高品質な日本語TTS等対応</small> | ◯<br><small>日本語プロンプト利用可</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **earshot** | コーディングエージェント向けのCPU完結SFX合成＆聴覚検証MCP | 922種を即時合成、聴覚評価・動画同期批評、完全無料・権利クリア | 音楽・声は非対応、日本語プロンプト非対応、macOS未検証 | GPUやクラウド課金なしでUI/ゲーム/動画の効果音生成と検証ループを回したい場合 |
| **Audio Studio MCP** | Stable Audio 3をローカルで動かすMCPサウンドスタジオ | BGM・効果音の双方に対応し、インペイント・延長編集も可能 | Apple Silicon/NVIDIA GPU前提で、聴覚批評機能は持たない | GPU搭載マシンで効果音だけでなくBGM生成・編集までローカル完結させたい場合 |
| **ElevenLabs** | 音声合成・ボイスクローン・SFX・音楽を網羅するクラウド基盤 | 業界最高水準の音声品質と多言語対応、大規模な商用実績 | クラウド依存、クレジット制のコスト管理が必要 | 最高品質のナレーション・歌声・リアルなSFXをクラウドAPI/MCPで手軽に得たい場合 |
| **Suno MCP** | AI音楽生成プラットフォームSunoの公式リモートMCPサーバー | OAuthのみで接続でき、チャット文脈からフル楽曲・リミックスを生成 | 効果音（SFX）生成やローカル完結用途には不向き | 動画やゲームの本格的なBGM・ボーカル楽曲をAIアシスタントから直接制作したい場合 |

## **18. 総評**

* **総合的な評価**:
  * earshotは、AIコーディングエージェントのワークフローにおいて長らく盲点だった「音を作る・聴いて確かめる」という工程を、CPU完結・完全ローカル・MITライセンスという極めて導入しやすい形態で解決した画期的なOSSツールである。v1.0.0で922種類の効果音カタログ生成とパーツ合成（`build`）が加わり、単なる音声解析ツールから実用的な効果音制作＆検証プラットフォームへと大きく進化した。一方、日本語プロンプト非対応、音楽・会話非対応、聴覚モデルの初回容量とコールドスタート、macOS未検証といった明確な制約もあるため、用途を見極めて採用するのが適切である。
* **推奨されるチームやプロジェクト**:
  * Claude CodeやCursor等を活用してWebアプリ・UIプロトタイプ・インディーゲーム・コード製ローンチ動画を開発しており、クラウド課金やライセンスリスクを抑えつつ統一感のある効果音セットと自動品質チェックを組み込みたい個人開発者・小〜中規模チーム。
* **選択時のポイント**:
  * 「UI/ゲーム/動画の効果音と聴覚検証」をGPU・課金なしでエージェントに任せたいならearshotが最有力となる。一方、本格的なBGM・音楽やナレーション（TTS）も必要な場合はAudio Studio MCP（ローカルGPU環境）、ElevenLabs、Suno MCP（クラウド環境）と役割分担して併用するのが最も効果的である。
