---
title: Popost 調査レポート
tool_name: Popost
tool_reading: ポポスト
category: AI動画生成
developer: CLIPCAT AI LTD
official_site: https://popost.ai
date: '2026-12-22'
last_updated: '2026-12-22'
tags:
  - AI
  - オープンソース
  - エージェント
  - 動画生成
  - 自動化
description: TikTok・Instagram・YouTubeなど10以上のSNSリンクからバズ動画や画像カルーセルを編集可能なHTML/キャンバスプロジェクトへ変換・リメイクするAIエージェント向けオープンソースツール
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - コンテンツクリエイター
    - マーケター
  latest_highlight: 2026年12月19日にv4.6.31をリリースし、Xiaohongshu共有リンク対応や無料カタログボイスのタイミング計測・クレジット不足時のガイダンスを改善
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: 動画と画像カルーセルの双方を「Post to Code」で編集可能なHTML/キャンバスプロジェクトへ変換でき、20以上のAIエージェント・200以上のテンプレート・10以上のSNSリンクに対応
    - point: 4
      reason: ローカル実行は無料で、FFmpegとChrome/Chromiumがあればオフライン編集・書き出しが可能。セルフホストや社内・クライアントワークの商用利用も許諾
    - point: 4
      reason: 2026年11月の公開から約1ヶ月でGitHubスター8,000超を獲得し、数日おきの高頻度なリリースとCIによる品質管理が行われている
    - point: 2
      reason: 生成物の権利はすべてユーザーに帰属し、CapCut/剪映やPSD・SVG・PDFなど実務に即したエクスポート形式をサポート
  minus_points:
    - point: -2
      reason: 日本語UI・公式ドキュメントの専用ローカライズは現時点で限定的（主に英語・簡体字中国語）
    - point: -2
      reason: ソース公開型だが純粋なApache 2.0ではなく、SaaS提供や商用再配布には書面許諾が必要な独自追加条項付きライセンス（Popost License）
  summary: SNSのバズ投稿をAIエージェント経由で再現・編集可能なコードプロジェクトへ落とし込む革新的なツールで、開発者やクリエイターの制作効率を大きく高める一方、ライセンス条項と外部モデル費用には注意が必要
links:
  github: https://github.com/PopostAI/popost
  deepwiki: https://deepwiki.com/PopostAI/popost
videos:
  youtube: https://youtu.be/im08EIaLGzo
  youtube_shorts: https://youtu.be/vWTrWfNU3sw
relationships:
  related_tools:
    - Canva
    - HyperFrames
    - OpenMontage
    - Remotion
    - OpenHiggsfield AI
    - FFmpeg
    - Agent Skills
---

# **Popost 調査レポート**

## **1. 基本情報**

* **ツール名**: Popost
* **ツールの読み方**: ポポスト
* **開発元**: CLIPCAT AI LTD
* **公式サイト**: [https://popost.ai](https://popost.ai)
* **関連リンク**:
  * GitHub: [https://github.com/PopostAI/popost](https://github.com/PopostAI/popost)
  * DeepWiki: [https://deepwiki.com/PopostAI/popost](https://deepwiki.com/PopostAI/popost)
  * npm: [https://www.npmjs.com/package/popost](https://www.npmjs.com/package/popost)
* **カテゴリ**: AI動画生成
* **概要**: Popostは、Instagram・TikTok・YouTube・X・Douyin・Xiaohongshuなど10以上のSNS投稿リンクをもとに、バズ動画や画像カルーセルを編集可能なHTML/キャンバスプロジェクトへ変換・リメイクするオープンソースのAIエージェントスキルおよびCLIツールです。「Post to Code」というアプローチにより、再生成を繰り返さずにテキスト・レイヤー・タイムラインをコードや専用エディタ上で自在に編集できます。2026年11月に公開され、20以上のAIコーディングエージェントと200以上のテンプレートに対応し、GitHubスター8,000超（2026年12月時点）と急速に注目を集めています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の動画・画像制作では、CanvaやCapCutなどのクローズドなエディタで白紙からタイムラインやレイアウトを組む手間がかかり、AI生成ツールでも細部の修正のために何度も再生成が必要でした。Popostは実績のあるバズ投稿の「構成・フック・リズム」を解析して編集可能なコードプロジェクトへ変換することで、制作の立ち上げと微調整のコストを大幅に削減します。
* **想定利用者**: マーケティング担当者、SNS運用チーム、個人クリエイター、AIエージェントを活用してコンテンツ制作を自動化したい開発者・代理店。
* **利用シーン**:
  * **AIプレゼンター・ショート動画のリメイク**: 参考動画のフックやカット割りを維持しつつ、登場人物や台本、言語を自社ブランド向けに差し替えた縦型ショート動画を制作する。
  * **モーショングラフィックス・解説動画の自動生成**: 動画生成モデルを使わず、HTML/GSAPベースのアニメーションとナレーションで解説動画や人物伝記動画などを低コストに制作する。
  * **EC・商品紹介カルーセル投稿の量産**: TikTok ShopやInstagram、Xiaohongshuなどの人気画像投稿の構成をテンプレート化し、自社商品写真とコピーに差し替えて一括作成する。
  * **インスピレーションの収集と再利用**: 気になるSNS投稿リンクを「My Inspirations」へ保存し、次のキャンペーン企画時にAIエージェントへ渡してすぐ制作を開始する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["参考リンクと企画を入力"]
    F["エディタで微調整・確認"]
  end
  subgraph Agent["AIエージェント"]
    B["Popost Skillを起動・構成計画"]
    D["HTML・タイムラインを生成"]
  end
  subgraph Popost_CLI["Popost CLI・ローカルエンジン"]
    C["参考投稿の解析・素材準備"]
    E["FFmpegとChromiumで描画"]
  end
  subgraph External["外部サービス・API"]
    G["リンク解析・画像や動画モデル実行"]
  end
  A --> B
  B --> C
  C --> G
  G --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがAIエージェントに参考SNSリンクと変更したい内容（商品・台本・ターゲット言語など）を指示すると、Popost Skillが構成を計画し、CLIが外部のリンク解析や画像・動画・音声モデルを呼び出しながら素材を揃えます。生成されたHTML/キャンバスプロジェクトをローカルのFFmpegとChromiumでMP4や画像へ書き出し、ユーザーは内蔵のキャンバスエディタまたはVideo Studioでテキスト・レイヤー・タイムラインを手動で微調整できます。

## **3. 主要機能**

* **動画リメイク（Video Remake）**: モーショングラフィックス、解説動画、商品紹介（Shoppable Video）、ブランドCM、アニメーション、AIプレゼンター動画など多様なフォーマットの参考動画から、フック・リズム・動きを再現して新しいコンテンツを生成します。
* **画像投稿・カルーセルリメイク（Image Post / Carousel Remake）**: Instagram投稿やTikTok Shopカルーセル、X・LinkedIn・Xiaohongshu・Douyinなどの画像投稿を1クリック感覚で構造化し、自社のコピーや商品画像へ差し替えて再構成します。
* **Post to Code アーキテクチャ**: すべての動画・画像投稿を編集可能なHTML、GSAPアニメーション、JSONタイムライン、キャンバスプロジェクトとして出力します。AIで再生成しなくても、特定のテキスト・フォント・ショットだけをピンポイントで編集可能です。
* **10以上の主要SNSプラットフォーム対応**: Instagram、TikTok、YouTube、X、Threads、LinkedIn、Reddit、Lemon8、Xiaohongshu（小紅書）、Douyin（抖音）、WeChat（微信）、Weibo（微博）、Bilibili、Kuaishou（快手）のリンク解析に対応しています。
* **20以上のAIエージェント統合**: Codex、Claude Code、WorkBuddy、DSH、Gemini CLI、Cursor、OpenCode、Qwen Code、Kimi Code、Copilot CLI、Kiro、Trae、Qoder、Antigravity、Hermesなどのスキル・CLI実行に対応し、自動検出してインストールできます。
* **200以上のテンプレートライブラリ**: 参考リンクがない場合でも、ブリーフや200以上の実績ベーステンプレートから即座に動画・画像投稿の作成を開始できます。
* **内蔵キャンバスエディタ & Video Studio**: ブラウザ上でレイヤー、テキスト、フォント、タイムラインを直感的に編集できる自研エディタ（`packages/canvas-editor`）および動画向けStudioシェルを備えています。
* **柔軟なプロバイダ・BYOK構成**: Popost公式のホステッドモデル（HappyWanなど）に加え、ユーザー自身のAPIキー（BYOK）やホストエージェント側のモデル、無料カタログボイスを組み合わせて利用できます。
* **多彩なエクスポート形式**: 画像はPNG・JPG・HTML（有料プランで高解像度・SVG・PSD・PDF）、動画はMP4（有料プランで1080p超）およびCapCut/剪映互換の書き出しに対応します。
* **クラウド同期（My Inspirations・プロジェクト保存）**: popost.aiアカウントと接続することで、完成作品や編集中のプロジェクトをクラウドへ自動同期し、Webアプリ版とシームレスに連携できます（`--cloud off`で無効化可能）。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの「Agent Skill + CLI + 内蔵Webエディタ」構成を基本とし、リンク解析・画像/動画生成モデル・クラウド同期など一部機能のみ公開OpenAPI（`https://popost.ai/api/open/v1`）経由でSaaSバックエンド（`popost-server`）や外部プロバイダとHTTPS通信します。オープンソースリポジトリ側にはアカウント・課金・クラウド保存基盤を含めず、メソッドとエディタの単一ソースとして設計されています。

```mermaid
flowchart TB
  subgraph Local_Env["ローカル環境 (Node.js 20.19+/22.12+)"]
    Agent["AIコーディングエージェント<br>(Claude Code / Codex 等)"]
    Skill["Popost Skill & CLI<br>(skills/popost)"]
    Editor["Canvas Editor / Video Studio<br>(React 19 + Vite 8 + CodeMirror)"]
    VideoEngine["動画エンジン<br>(GSAP + Three.js + Playwright)"]
    Render["ローカル描画・エンコード<br>(Chrome/Chromium + FFmpeg)"]
    Store["ローカル保存<br>(プロジェクトHTML / JSON / credentials.json)"]
  end

  subgraph Cloud_Services["外部・クラウドサービス"]
    PopostAPI["popost.ai OpenAPI<br>(リンク解析 / ホステッドモデル / クラウド同期)"]
    BYOK["外部モデルAPI<br>(ユーザー独自のAPIキー)"]
  end

  Agent -->|"Skill実行・CLI呼出"| Skill
  Skill -->|"HTTPS (API Key / デバイス認可)"| PopostAPI
  Skill -->|"HTTPS (BYOK)"| BYOK
  Skill -->|"プロジェクト読込・更新"| Store
  Skill -->|"HTML/タイムライン構築"| VideoEngine
  VideoEngine -->|"フレーム描画・音声合成"| Render
  Editor -->|"ローカルサーバー経由で編集"| Store
  Editor -->|"編集結果を書出要求"| Render
  Store -->|"完了時自動同期 (任意)"| PopostAPI
```

* **主要コンポーネントとデータフロー**:
  * **Popost Skill & CLI（`skills/popost/`）**: TypeScript製のnpmパッケージ（`popost`）。`SKILL.md` をエントリポイントとし、リファレンス指示書（`references/`）、テンプレート、プロバイダアダプタ、動画エンジン（`src/video/`）を内包します。
  * **Canvas Editor（`packages/canvas-editor/`）**: React 19・Vite 8・CodeMirror 5・parse5・ag-psd・pdf-lib・html-to-image・JSZipで構成される自研エディタ。Webホスト版へも同じビルド成果物が埋め込み配信されます。
  * **動画エンジンと描画パイプライン**: GSAP（3.15.1）とHTML/CSS（オプションでThree.js）を用いて任意のフレームを描画できるページを生成し、`playwright-core` 経由のChrome/ChromiumとFFmpegでMP4へレンダリングします。
  * **ローカル認証とクラウド同期境界**: 資格情報は環境変数 `POPOST_API_KEY` または `~/.popost/credentials.json`（`POPOST_HOME`で変更可）に保存されます。クラウド同期はアカウント設定または `--cloud off` フラグで制御できます。
* **特筆すべき要素技術**:
  * **ネイティブ音声・タイミング計測**: AI生成動画ではモデルネイティブの音声・効果音を基本とし、`popost video speech-check` によって発話タイミングを計測して字幕・カット割りを合わせ込みます。
  * **見積もり・冪等キー制御**: `POST /images/quote` による事前見積もり、リアルタイム再検証、`idempotencyKey` と `maxCredits` による二重課金・上限超過防止の仕組みをCLI側で実装しています。
  * **非同期タスク管理（`--no-wait`）**: 時間のかかる画像生成ではタスクIDを受け取ってローカル台帳（`production/tasks/`）に記録し、他作業と並列で進めながら後から結果を取得できます。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js `^20.19.0 || >=22.12.0`
  * npm（インストール・アップデート用）
  * 動画制作・PNG描画時は **FFmpeg** および **Chrome / Chromium** が必要（エージェントが事前チェックを実施）
  * ローカル編集・書き出し自体はPopostアカウント不要。ホステッドのリンク解析・生成モデル・クラウド同期を使う場合はアカウント連携が必要。
* **インストール/導入**:

  ```bash
  npm install -g popost && popost install
  ```

  対応しているAIエージェント（Codex、Claude Code、Cursor、Gemini CLI等）にそのまま「`npm install -g popost && popost install` — Popostのインストールとバズコンテンツのリメイクを手伝って」と依頼することも可能です。認識されないエージェントの場合は共有ディレクトリ `~/.agents/skills` にインストールされ、`popost install --dir <skills directory>` で任意の場所へ配置できます。

* **初期設定**:
  * 標準のnpmインストールはバックグラウンドで自動更新を確認します（手動実行は `popost update`、無効化は `POPOST_NO_AUTO_UPDATE=1`）。
  * popost.aiのホステッド機能を使う場合は、ブラウザのデバイス認可フロー（`popost auth login`）で接続するか、環境変数 `POPOST_API_KEY` に `<YOUR_API_KEY>` を設定します。
  * 外部の独自画像・動画・TTSサービスを使う場合は、APIドキュメントとキー情報をエージェントへ渡してカスタムプロバイダを設定します。
* **クイックスタート**:
  1. AIエージェントのチャットに参考投稿のリンクと制作内容を送信します。

     ```text
     Reference video: https://www.douyin.com/video/7698566047506517258
     Use Popost to remake this viral video, following its style, structure, and hook.
     My content: Replace the biographical subject with your own topic, keeping the exact same narrative flow.
     ```

  2. エージェントが構成計画・見積もりを提示した後に承認すると、HTML/キャンバスプロジェクトと完成メディアが生成されます。
  3. 細かい修正はエージェントへの再指示、またはローカルで開くCanvas Editor / Video Studio上で行います。

## **6. 特徴・強み (Pros)**

* **動画と画像カルーセルの両対応**: 動画専用または画像専用のツールが多い中、SNSで成果が出やすいショート動画と画像カルーセルの双方を単一のSkill・CLI・エディタ基盤で扱えます。
* **「Post to Code」による高い編集自由度**: 生成結果を完成動画ファイルとして固定せず、HTML・GSAP・JSONタイムラインとして保持するため、テキスト修正やデザイン変更のためにAIへ再課金・再生成する必要がありません。
* **既存AIエージェントへの圧倒的な組み込みやすさ**: 20以上の主要コーディングエージェントを自動検出してスキルとして組み込め、普段の開発・作業環境からシームレスにSNSクリエイティブを制作できます。
* **動画モデル不要の低コスト制作も可能**: モーショングラフィックスや解説動画であればHTML/アニメーションベースで構成でき、外部動画生成モデルの課金なし（制作コスト$0）で仕上げられます。
* **幅広いSNSプラットフォームとテンプレート資産**: グローバル（Instagram/TikTok/YouTube/X等）から中華圏（Douyin/Xiaohongshu/Bilibili等）まで10以上のリンク解析と200以上のテンプレートを備えています。

## **7. 弱み・注意点 (Cons)**

* **独自追加条項付きのライセンス（Popost License）**: ソースコードは公開されていますが純粋なOSSライセンスではなく、自社・社内・クライアントワークでの利用は無料である一方、外部向けSaaS・マネージドサービスとしての提供や商用再配布にはCLIPCAT AI LTDの書面許諾が必要です。
* **日本語ローカライズは発展途上**: READMEおよび公式ドキュメントは主に英語と簡体字中国語で提供されており、日本語専用のUIガイドやサポート体制は現時点で確認されていません。コンテンツ自体は日本語で生成できますが、導入・運用には英語または中国語のドキュメント読解が必要です。
* **外部依存ツールとモデル費用**: ローカル実行にはNode.jsに加えてFFmpeg・Chrome/Chromiumの準備が必要で、AIプレゼンター動画や画像生成モデルを利用する場合はPopostクレジットまたは外部APIの従量課金が別途発生します。
* **完全再現には素材編集が必要な場合がある**: 既存の映像に焼き込まれた人物の顔やパッケージ印刷など、一部の要素はHTML編集だけでは差し替えできず、素材自体の編集や再生成が必要になります。
* **公開直後の新興プロジェクト**: 2026年11月公開と日が浅く、リリースサイクルが極めて速いため（v4.6系で高頻度更新）、破壊的変更や仕様変更に追随する運用が求められます。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS / ローカル実行** | 無料 | Popost Skill・CLI・Canvas Editorをローカル環境で無料利用。基本エクスポートやセルフホストに対応（自身のAPIキーやエージェント費用は別途） |
| **Freeプラン (Web版)** | $0/月 | リンク解析5回、動画・画像投稿リメイク、標準エクスポート（PNG / JPG / HTML） |
| **Basicプラン (Web版)** | 約$7.30/月 | 月950クレジット、20GBアセットストレージ、カスタムボイス1件、キャラクター最大3件（第三者まとめサイトの公開情報に基づく） |

※上位プランや最新のクレジット単価・高解像度エクスポート（1×超・SVG/PSD/PDF・1080p超）の詳細な価格表は、公式サイト（[https://popost.ai/en/pricing](https://popost.ai/en/pricing)）またはアプリ内プラン画面で確認が必要です。

* **課金体系**: ローカルツール本体は無料。クラウド版・ホステッドモデル利用時は、月額サブスクリプションおよび処理量（リンク解析・画像/動画生成等）に応じたクレジット従量課金。
* **無料トライアル**: ローカル版は無期限無料。Web版もFreeプラン（リンク解析5回まで）から試用可能です。

## **9. 導入実績・事例**

* **導入企業**: 2026年11月公開の新興プロジェクトのため、公式サイト上での法人導入企業リストは現時点で公開されていません。ただし、GitHub READMEではTrendshift HTMLリポジトリ日次ランキング1位の獲得や、X（旧Twitter）・Douyin・TikTokのバイラル投稿を題材にした多数のリメイク事例が公開されています。
* **導入事例**:
  * **クリエイティブCM（CeraVe → Colgate）**: Xで約245万回再生された動画のフックと構成を流用し、歯科ブランド向けの短編CMへリメイク。
  * **プロダクトプロモーション（Claude promo → Popost紹介）**: Xで約534万回再生されたプロモーション動画の構成を再現し、自社プロダクト紹介動画を制作。
  * **モーショングラフィックス（Li Baiの伝記解説）**: Douyinの17万いいね超の解説動画を、動画生成モデル不使用（$0）で別テーマへリメイク。
  * **EC・ショップpable動画**: TikTokの約1,394万回再生されたカフェ動画を、別キャラクター・商品訴求の動画へ差し替えて再現。
* **対象業界**: SNSマーケティング、D2C・EC、スタートアップのプロダクトプロモーション、個人クリエイター、動画制作代行・エージェンシー。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の `README.md`（英語）、`README.zh-CN.md`（簡体字中国語）、`skills/popost/SKILL.md`、および40本以上の詳細なリファレンス文書（`skills/popost/references/`）が公開されています。動画エンジンの開発ガイド（`docs/video/DEVELOPMENT.md`）も整備されています。
* **コミュニティ**: GitHub Issues（[https://github.com/PopostAI/popost/issues](https://github.com/PopostAI/popost/issues)）、X公式アカウント（`@Popostai`）、パートナーシップコミュニティ（LINUX DO）、および中国語向けWeChatフィードバックグループが運営されています。
* **公式サポート**: アカウント・課金・Web版に関する問い合わせ窓口として公式サイトのContactページ（[https://popost.ai/en/contact](https://popost.ai/en/contact)）が提供されています。日本語での個別サポートや電話窓口については公式サイト上で案内されていません。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `https://popost.ai/api/open/v1` として公開HTTP OpenAPIが提供されており、画像生成・見積もり（`/images/quote`、`/images/generations`、`/images/tasks`）、プロジェクト同期（`/projects/sync`）、ファイルアップロード（`/uploads`）、アカウント情報取得（`/me`）などが利用できます。認証はデバイス認可またはAPIキー（`POPOST_API_KEY`）を使用します。
* **外部サービス連携**:
  * **対応SNS（参照・リンク解析）**: Instagram、TikTok、YouTube、X、Threads、LinkedIn、Reddit、Lemon8、Xiaohongshu、Douyin、WeChat、Weibo、Bilibili、Kuaishou
  * **対応AIエージェント**: Codex、Claude Code、WorkBuddy、DSH、Gemini CLI、Cursor、OpenCode、Qwen Code、Kimi Code、Copilot CLI、Kiro、Trae、Qoder、Antigravity、Hermes など20以上
  * **生成モデル・音声**: Popostホステッドモデル（HappyWan等）、外部画像・動画・TTS API（BYOK）、無料カタログボイス
  * **編集ツール連携**: CapCut / 剪映互換エクスポート、PSD（`ag-psd`）・SVG・PDF・PNG・JPG・HTML・MP4出力

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Node.js / TypeScript** | ◎ | 本体の開発言語であり、npmパッケージ・CLI・型定義がファーストクラスで提供されている | Node.js `^20.19.0 \|\| >=22.12.0` が必須 |
| **React / Vite (HTML・CSS)** | ◎ | 内蔵キャンバスエディタがReact 19 + Vite 8ベースで、「Post to Code」出力もHTML/CSS/GSAPが標準 | ブラウザ描画の再現性維持のためChromiumが必要 |
| **AIコーディングエージェント (Claude Code / Codex等)** | ◎ | `SKILL.md` と `popost install` による自動検出・セットアップに対応 | エージェントごとのモデル利用料・コンテキスト上限に依存 |
| **Python / FFmpeg環境** | ◯ | 動画レンダリングでFFmpegをネイティブ利用し、補助スクリプトもPython併用が可能 | CLI自体はNode.jsランタイムが必要 |
| **外部エンタープライズSaaS連携** | △ | 公開OpenAPIとBYOKに対応し個別スクリプトからの呼び出しは可能 | Slack/Salesforce/CRM等の標準コネクタは未提供 |

## **12. セキュリティとコンプライアンス**

* **認証**: popost.aiとの連携にはブラウザ経由のデバイス認可（`popost auth login`）を推奨しており、エージェントのチャット画面へ長期APIキーを直接貼り付けずに接続できます。APIキー方式を使う場合は環境変数 `POPOST_API_KEY` または `~/.popost/credentials.json` に保存されます。SSO（SAML等）や組織向け2要素認証の詳細は公式サイトで公開されていないため、個別問い合わせが必要です。
* **データ管理**: ローカルファースト設計のため、プロジェクトのHTML・JSON・編集結果・出力メディアはローカル環境で管理できます。クラウド同期はHTTPS経由のOpenAPIで通信され、アカウント設定の「クラウド同期」スイッチまたはCLIの `--cloud off` オプションで停止可能です。なお、ローカルAPIキーやトークンがエディタのレスポンスやログに出力されないよう設計されています。
* **準拠規格**: SOC 2、ISO 27001、GDPR等の第三者認証取得状況は公式サイトで公開されていない。法人導入でコンプライアンス要件の確認が必要な場合は、公式サイトの問い合わせ窓口（[https://popost.ai/en/contact](https://popost.ai/en/contact)）へ確認が必要です。また、第三者モデルを利用する場合は各プロバイダの利用規約・データ取扱方針も適用されます。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 「参考リンクを貼って指示を出すだけ」という会話型ワークフローと、生成後にブラウザで開いてテキスト・レイヤー・タイムラインを直接いじれるCanvas Editor / Video StudioのハイブリッドUXが特徴です。ゼロから複雑な動画編集ソフトを操作する必要がないため、初期の心理的ハードルが低く抑えられています。
* **学習コスト**: AIエージェント（Claude CodeやCodex等）を既に使い慣れている開発者・マーケターであれば、インストールから最初の生成まで数十分程度で習得可能です。一方で、Node.js・FFmpeg・Chromiumの環境構築や、BYOKでの外部モデル設定、HTML/GSAPベースの微調整を行う場合は一定の技術知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **まずは動画モデル不要のフォーマットから試す**: モーショングラフィックスや解説系のリメイクはHTML/GSAPだけで高品質かつ低コストに仕上がるため、最初にワークフローと品質基準を確立するのに最適です。
  * **生成後の細部修正はコード／エディタで行う**: AI動画モデルの再生成はクレジットと時間を消費するため、テロップ・フォント・レイアウト・カット長の調整は「Post to Code」の強みを活かしてエディタやエージェントの直接編集で完結させます。
  * **事前見積もりと `--no-wait` の活用**: 複数画像を並列生成する際は `--no-wait` モードを使い、台本・HTML構築と並行して進めることで制作時間を短縮できます。
  * **権利確認を徹底する**: リファレンスとして使うSNS投稿の著作権・肖像権や、自社商品写真の権利処理は利用者の責任となるため、構成・フックのみを参考にし、オリジナル素材へ確実に差し替えます。
* **陥りやすい罠 (Antipatterns)**:
  * **ポップアップやチャット欄へ長期APIキーを貼る**: 推奨されるデバイス認可（`popost auth login`）や環境変数を避けてチャットにAPIキーを直接渡すと、漏えいリスクが高まります。
  * **商用SaaSとして無断再配布・提供してしまう**: Popost Licenseは社内利用やクライアントワークを許可していますが、外部ユーザー向けにマルチテナントSaaSとして提供することは禁止されています。
  * **環境チェックをスキップしてレンダリング失敗**: FFmpegやChrome/Chromiumのパス・バージョンが未整備のまま動画生成を進めると後段で失敗するため、必ず最初のセットアップ時に確認します。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub（Issues・Stars推移）、YouTube解説動画、テック系メディアまとめ記事（Newswav / AIKII / OpenBeat等）。なお、2026年11月公開の新規ツールの為、G2・Capterra・ITreviewには現時点でレビューの登録はありません。
* **総合評価**: 正式なレビューサイト上のスコアは未掲載（GitHub Stars: 8,085 / 2026年12月22日時点、Trendshift #1 HTML Repository of the Day 獲得）。
* **ポジティブな評価**:
  * 「CapCutやCanvaのように白紙のタイムラインから始める手間がなく、実績のあるバズ投稿の構成を出発点にできる点が実用的」（YouTube解説・テックメディア要約）
  * 「閉じたSaaSレンダラーに閉じ込められず、HTML/GSAPタイムラインやJSONとしてローカルで編集・書き出しできるPost to Code設計が開発者に好まれている」（コミュニティ議論要約）
  * 「Claude CodeやCodexなど普段使っているAIエージェントにスキルとして即座に組み込める手軽さが評価されている」（テック系記事要約）
* **ネガティブな評価 / 改善要望**:
  * 「本体はオープンソースでも、本格的なAI動画リメイクや音声・文字起こしにはNode.js・FFmpeg環境と外部モデルのAPIクレジットが別途必要になる点に注意」（レビュー・解説要約）
  * 「Apache 2.0ベースの独自追加条項ライセンスのため、商用利用や再配布の境界を事前に確認する必要がある」（コミュニティ解説要約）
  * 「公開直後でアップデートが非常に速く、日本語向けの解説リソースがまだ少ない」（調査時点の所感・公開情報）
* **特徴的なユースケース**:
  * 10Mフォロワー級クリエイターの冒頭フックや展開を学習・再現し、自社SaaSやプロダクトのプロモーション動画へ転用するケース。
  * DouyinやXiaohongshuで伸びている解説・カルーセル形式を抽出し、英語や多言語のSNSアカウント向けにローカライズ量産するケース。

## **16. 直近半年のアップデート情報**

* **2026-12-20**: Trendshift #1 HTML Repository of the Day 獲得バッジをREADMEに追加し、`README.zh-CN.md` のフィードバックグループ案内を更新。
* **2026-12-19**: `v4.6.31` リリース。Xiaohongshuのモバイル/Web共有リンク対応、画像サービス未選択時のホステッド画像優先、デフォルト無料カタログボイスの単語単位タイミング計測、クレジット不足時のユーザー向けガイダンス改善を実施。
* **2026-12-19**: `v4.6.30` リリース（PR #51 を `main` ブランチへマージし、動画音声・フィードバック処理等を改善）。
* **2026-12-17**: `v4.6.29` リリース（PR #50 を `main` ブランチへマージ）。
* **2026-12-14**: `v4.6.25` リリース（PR #43 を `main` ブランチへマージ）。
* **2026-12-13**: `v4.6.23` およびショーケースメディアセット（`readme-media-20261214`）を公開。
* **2026-12-02**: アカウント単位のクラウド同期と、ローカルエディタにおける有料エクスポート（高解像度・SVG/PSD/PDF・1080p超）のエンタイトルメント判定を導入。
* **2026-11-19**: Popost リポジトリ（`PopostAI/popost`）を公開。

（出典: [Popost GitHub Releases / Tags](https://github.com/PopostAI/popost/releases) および [Popost GitHub Commits](https://github.com/PopostAI/popost/commits/main)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Popost | Canva | HyperFrames | OpenMontage | Remotion |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 動画生成・編集 | ◎<br><small>リメイク＋HTMLタイムライン</small> | ◯<br><small>テンプレート中心のGUI編集</small> | ◎<br><small>HTMLベース動画生成</small> | ◎<br><small>エージェント型動画制作</small> | ◎<br><small>Reactコード動画生成</small> |
| **基本機能** | 画像カルーセル対応 | ◎<br><small>リンクから編集可能化</small> | ◎<br><small>豊富なテンプレート</small> | ×<br><small>動画特化</small> | △<br><small>動画主体</small> | △<br><small>静止画出力可だが手動実装</small> |
| **AI連携** | SNSリンクからのリメイク | ◎<br><small>10以上のSNS対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> | △<br><small>参照素材ベース中心</small> | ×<br><small>非対応</small> |
| **AI連携** | AIエージェント統合 | ◎<br><small>20+エージェント自動導入</small> | △<br><small>内蔵Magic機能中心</small> | ◎<br><small>エージェント連携対応</small> | ◎<br><small>自律型エージェント主導</small> | ◯<br><small>開発エージェントと併用可</small> |
| **構成・運用** | ソース公開・ローカル実行 | ◎<br><small>ローカル実行無料</small> | ×<br><small>クローズドSaaS</small> | ◎<br><small>OSS</small> | ◎<br><small>OSS</small> | ◯<br><small>ソース公開（商用条件あり）</small> |
| **エンタープライズ** | SSO・組織管理認証 | △<br><small>公開情報なし</small> | ◎<br><small>エンタープライズ標準対応</small> | ×<br><small>OSS中心</small> | ×<br><small>OSS中心</small> | ◯<br><small>企業向けライセンスあり</small> |
| **非機能要件** | 日本語対応 | △<br><small>英/中中心（生成物は可）</small> | ◎<br><small>完全日本語対応</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Popost** | SNSリンクから動画・画像投稿をHTMLコード化してリメイクするエージェントスキル | 動画＋カルーセル両対応、10+SNS解析、20+エージェント連携、内蔵エディタ | 独自ライセンス条項、日本語ドキュメント不足、外部モデル費用 | - |
| **Canva** | 非エンジニアでも直感的に使えるクラウドデザインプラットフォーム | 完全日本語対応、圧倒的な素材数、エンタープライズ管理機能 | コード編集やSNSリンク自動リメイクは不可、クローズド | チーム全体でGUI中心に安全・手軽にデザイン制作したい場合 |
| **HyperFrames** | HTMLから動画を生成するOSSフレームワーク／ツール | HTMLベースの高い柔軟性とAIエージェント親和性 | 画像カルーセルやSNSリンク解析は対象外 | 純粋なHTML動画生成ワークフローに集中したい場合 |
| **OpenMontage** | AIエージェントで動画を構成・制作するオープンソースツール | ローカル実行ベースのエージェント型動画制作 | SNSリンク起点のカルーセル複製や専用キャンバスは非主軸 | 長尺・構成重視のエージェント動画制作パイプラインを組む場合 |
| **Remotion** | React/TypeScriptで動画をプログラマティックに生成する定番フレームワーク | 成熟したエコシステム、高い描画精度とスケーラビリティ | 学習コストが高め、非エンジニア向けGUIやSNS解析なし | エンジニアチームが自前システムへ高品質な動画自動生成を組み込む場合 |

## **18. 総評**

* **総合的な評価**:
  * Popostは「バズったSNS投稿の構造をAIエージェントで抽出し、編集可能なコードとキャンバスへ変換する（Post to Code）」という明確なコンセプトを持つ注目ツールです。2026年11月の公開直後からGitHubスター8,000超を獲得し、動画と画像カルーセルの双方を20以上のAIエージェントと統合できる実用性の高さが強みです。一方で、日本語ドキュメントの整備状況や独自の商業ライセンス条項、外部モデル課金コストの管理は導入前に確認すべきポイントです。
* **推奨されるチームやプロジェクト**:
  * Claude CodeやCodexなどのAIエージェントを日常的に利用している開発者・グロースハッカー。
  * TikTok・Instagram・YouTube・Xiaohongshu・Douyinなどのトレンド形式を素早く自社商材へ展開したいSNSマーケティングチームやD2C事業者。
  * 生成後の微調整コスト（再生成課金）を抑え、HTML/エディタで確実に仕上げたい制作現場。
* **選択時のポイント**:
  * 非エンジニア中心で日本語UIとエンタープライズ統制を重視するなら **Canva**、エンジニア主導で成熟したReact動画基盤に組み込むなら **Remotion**、純粋なHTML動画生成に絞るなら **HyperFrames** が有力です。SNS投稿のリンクを起点に動画とカルーセルの両方をAIエージェント経由で素早くリメイク・編集したい場合には、**Popost** が非常に強力な選択肢となります。
