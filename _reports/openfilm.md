---
title: OpenFilm 調査レポート
tool_name: OpenFilm
tool_reading: オープンフィルム
category: AI動画生成
developer: OpenFilm contributors
official_site: https://openfilm.dev/
date: '2027-01-01'
last_updated: '2027-01-01'
tags:
  - AI
  - オープンソース
  - エージェント
  - 動画編集
  - 開発者ツール
  - 自動化
description: Claude CodeやCodexなどのコーディングエージェントをAI動画エージェントに変え、標準のHTML/CSS/JSで動画を構成・編集できるMITライセンスのオープンソース基盤。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - AIエージェント
    - 動画クリエイター
  latest_highlight: 2026年12月31日にv0.6.4をリリース（字幕チェック機能・レイアウト横でのWebページ表示・プレイヘッド追従性改善）。直前にChat/Studio二モードや100以上の外部コネクタを追加
  update_frequency: 高
evaluation:
  score: 88
  base_score: 70
  plus_points:
    - point: 5
      reason: MITライセンスの完全OSSで、商用利用・改変の制限が極めて少ない
    - point: 5
      reason: film.htmlとwindow.film.frame(t)のシンプルな仕様により、Claude Code・Codex・Cursor等あらゆるコーディングエージェントから直接操作できる
    - point: 5
      reason: 手動編集をJSONのoverridesに分離して保存するため、エージェントによる再生成と人間の編集が衝突せず共存できる
    - point: 3
      reason: 2026年10月公開から約3ヶ月でGitHubスター12,700超と極めて活発に開発され、日本語サイト・READMEやデスクトップアプリも充実
  minus_points:
    - point: 0
      reason: ''
  summary: AIコーディングエージェントと人間の共同動画制作を標準Web技術とMITライセンスで実現し、急成長中の次世代AI動画エージェント基盤。
links:
  github: https://github.com/openfilm/openfilm
  documentation: https://openfilm.dev/docs/
videos:
  youtube: https://youtu.be/ooDwkr3QomI
  youtube_shorts: https://youtu.be/dRtHMoWi7EQ
relationships:
  related_tools:
    - HyperFrames
    - Remotion
    - video-use
    - OpenMontage
    - Moodreel
    - Cinetic
    - ffmpeg-skill
---

# **OpenFilm 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenFilm
* **ツールの読み方**: オープンフィルム
* **開発元**: OpenFilm contributors（オープンソースプロジェクト）
* **公式サイト**: [https://openfilm.dev/](https://openfilm.dev/)（日本語版: [https://openfilm.dev/ja/](https://openfilm.dev/ja/)）
* **関連リンク**:
  * GitHub: [https://github.com/openfilm/openfilm](https://github.com/openfilm/openfilm)
  * ドキュメント: [https://openfilm.dev/docs/](https://openfilm.dev/docs/)
  * 仕様書 (SPEC): [https://github.com/openfilm/openfilm/blob/main/plugins/film/SPEC.md](https://github.com/openfilm/openfilm/blob/main/plugins/film/SPEC.md)
* **カテゴリ**: AI動画生成
* **概要**: OpenFilmは、Claude Code、Codex、Cursorなどのコーディングエージェントを「AI動画エージェント」に変えるMITライセンスのオープンソース基盤です。動画を独自のタイムライン形式ではなく、標準的なWebページのフォルダ（`film.html`と各ショットのHTML）として扱い、ブラウザベースの統合エディタ「OpenFilm Studio」やデスクトップアプリ（macOS/Windows/Linux）で人間とエージェントが同じプロジェクトをリアルタイムに共同編集できます。2026年10月のリポジトリ公開から約3ヶ月でGitHubスター12,795件・フォーク1,331件（2027年1月1日時点）に到達するなど、急速に注目を集めています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のプログラマティック動画制作ではReact等の特定フレームワークや独自DSLの学習・ボイラープレートが必要であり、GUI編集ツールではAIエージェントとの共同編集やバージョン管理が困難でした。また、AIがコードを再生成すると人間の手動修正が上書きされてしまう問題がありました。OpenFilmはプレーンなWeb標準と`overrides`による編集分離でこの課題を解決します。
* **想定利用者**: コーディングエージェントを活用する開発者、ローンチ動画・解説動画を素早く制作したいスタートアップ、AIとGUIの両方で仕上げたい動画クリエイター
* **利用シーン**:
  * CLIやSaaS製品のローンチ動画・プロモーション動画を自然言語プロンプトから自動生成し、Studioで微調整してMP4書き出し
  * 既存動画のURLや素材フォルダをドロップし、字幕生成・カラーグレーディング・カット編集・BGMミックスを一貫実行
  * Final Cut Pro、Premiere Pro、DaVinci Resolveへのタイムライン受け渡し（OpenTimelineIO等）を前提としたAI粗編集ワークフロー
  * 音楽のビートに合わせたカット編集や、データ駆動のアニメーションチャート動画の生成

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["要件・素材フォルダを指示"]
    E["Studioで試写・手動修正"]
    F["MP4書き出し・他エディタ連携"]
  end
  subgraph Agent["コーディングエージェント"]
    B["OpenFilmスキル・マニュアルを参照"]
    C["film.htmlと各ショットHTMLを作成"]
  end
  subgraph Studio["OpenFilm Studio (ローカル)"]
    D["frame(t)で描画・プレビュー・overrides保存"]
  end
  subgraph Services["外部AIサービス (任意)"]
    G["音声・音楽・画像・動画素材を生成"]
  end
  A --> B
  B --> G
  G --> C
  B --> C
  C --> D
  D --> E
  E -->|"修正指示・再依頼"| C
  E --> F
```

* **代表的な流れ**: ユーザーが要件や素材をコーディングエージェント（または内蔵エージェント）に伝えると、エージェントがOpenFilmのスキル・仕様に従って`film.html`と各ショットのHTMLを作成し、必要に応じて外部サービスで音声・音楽・画像・動画を生成します。生成された動画はローカルのOpenFilm Studioでリアルタイムに試写・手動編集でき、手動変更は`overrides`に保存されるため、エージェントに追加修正を依頼しても人間の調整が失われません。

## **3. 主要機能**

* **Web標準ベースの動画フォーマット (`film.html`)**: タイムライン全体は1つの`film.html`として表現され、`<section>`がトラック、`<iframe>`・`<video>`・`<img>`・`<audio>`がクリップとして配置されます。CSSで位置・サイズ・フィルタ・キーフレームアニメーション・マスク・カラーグレーディング（`--of-lut`）を定義できます。
* **決定的な `frame(t)` プロトコル**: 各ショットは`window.film = { frame(t) { ... } }`を公開するHTMLページであり、同じ時刻`t`に対して常に同一のフレームを描画します。three.js、WebGL、Canvas 2D、SVG、GSAP、CSSアニメーションなどブラウザで描画できる技術なら何でも利用できます。
* **破壊されない手動編集 (`overrides`)**: Studio上でのテキスト書き換え・色やフォント変更・移動・拡大縮小・フェード調整などは、元のHTMLソースを直接書き換えず、`film.html`上の`overrides`属性（JSON）に保存されます。そのためエージェントがショットHTMLを書き直しても手動修正が維持されます。
* **4つの内蔵エディタ（ワークベンチ）**: 同一プロジェクトに対して「試写（Screening）」「編集（Edit / Cut）」「キャンバス（Canvas）」「カラー（Color）」の4つのエディタを切り替えて作業できます。エディタ自体もオープン標準のプラグインとして実装されています。
* **チャットモードとStudioモード**: v0.6.0以降、サイドバー上部で「Chat（会話中心で動画を自動制作）」と「Studio（全エディタを使った詳細編集）」の2モードをワンクリックで切り替えられます。
* **100以上の外部サービス・ツールコネクタ**: `plugins/`ディレクトリにElevenLabs、OpenAI、Google、fal、Kling、HeyGen、Descript、Blender、DaVinci Resolve、Premiere Pro、After Effects、Figma、Notion、GitHub、Unsplash、Pexels、Epidemic Soundなど多数のコネクタが用意されています。
* **高精度なカラーグレーディングとHDR対応**: OpenColorIO CTF（`.ctf`）、CLF（`.clf`）、`.cube` LUTに対応し、スコープ・カラーホイール・カーブ・複数レイヤーのカラー調整（`~2`〜`~9`）、iPhone HDR素材の適切な変換をサポートします。
* **プロ向けNLEへのエクスポート**: ローカルでのMP4・GIF・連番画像書き出しに加え、Final Cut Pro、Premiere Pro、DaVinci Resolve、OpenTimelineIO形式でのタイムライン書き出しに対応しています。
* **エージェントからの検証CLI (`openfilm film look`)**: コンタクトシート生成、特定フレームの確認、決定性チェック、音量・ラウドネス測定、さらに字幕の可読性やセパレーター漏れを検査する`--check`オプション（v0.6.4）を提供します。
* **MCPサーバー・プラグイン対応**: Claude DesktopなどのMCP対応クライアントから直接プロジェクトを開き、スキル参照・編集・フレーム確認・エクスポートを実行できます。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Client["操作レイヤー"]
    Desktop["デスクトップアプリ (macOS・Windows・Linux)"]
    BrowserUI["OpenFilm Studio (Web UI)"]
    AgentCLI["外部エージェント (Claude Code・Codex・Cursor等)"]
  end
  subgraph LocalCore["ローカル実行基盤 (127.0.0.1限定)"]
    StudioSrv["Studioローカルサーバー (認証キー付き)"]
    MCP["MCPサーバー (openfilm mcp)"]
    CLI["CLI (openfilm open・look・render)"]
    Headless["ヘッドレスChromium (frame(t)描画)"]
    FFmpeg["FFmpeg (エンコード・音声処理)"]
  end
  subgraph ProjectDir["プロジェクトフォルダ (プレーンファイル)"]
    FilmHTML["film.html (トラック・overrides・CSS)"]
    ShotHTML["ショットHTML (*.html)"]
    Assets["assets/・looks/ (素材・LUT・.ctf)"]
    Cache[".openfilm/cache/ (プレビュー・コンタクトシート)"]
  end
  subgraph Ext["外部サービス (任意)"]
    OpenFilmSvc["OpenFilmサービス (クレジット制)"]
    BYOK["ユーザーAPIキー連携 (OpenAI・ElevenLabs等)"]
  end
  Desktop --> StudioSrv
  BrowserUI --> StudioSrv
  AgentCLI --> CLI
  AgentCLI --> MCP
  MCP --> StudioSrv
  CLI --> StudioSrv
  StudioSrv --> ProjectDir
  StudioSrv --> Headless
  Headless -->|"フレームPNG・検査結果"| FFmpeg
  StudioSrv -.-> Ext
```

* **アーキテクチャ**: ローカルファーストのクライアント・サーバー構成です。Studioサーバーは`127.0.0.1`のみで待ち受け、起動時に生成した認証キーでCLIやUIと通信します。アカウント登録やクラウドへの動画アップロードは不要で、プロジェクトはすべてローカルディスク上の通常ファイルとして管理されます。
* **主要コンポーネントとデータフロー**:
  * **プロジェクトフォルダ**: `film.html`が編集情報（トラック構造・クリップ配置・CSS・`overrides`）を保持し、各ショットHTMLが描画ロジックを保持します。素材ファイルはコピーではなくリンク参照にも対応しています。
  * **描画・検証パイプライン**: `openfilm film look`やエクスポート時には、OpenFilmが自動ダウンロードするヘッドレスブラウザ（Chromium、約100MB）で各時刻`t`の`window.film.frame(t)`を呼び出し、FFmpegで音声ミックス・動画エンコードを行います。
  * **プラグイン・コミュニティ構造**: エディタ（`screening`, `cut`, `canvas`, `color`）および外部コネクタはすべて共通のプラグイン仕様（`plugin.json`の`extensions["dev.openfilm"]`）に従い、ネットワークアクセス先ホストを宣言・制御する仕組みを備えています。
* **特筆すべき要素技術**:
  * **CSS Custom Propertiesによるキーフレーム制御**: `--clip-length`、`--fx-blur`等のエフェクト変数、`--mask-x`/`--mask-y`等のマスク変数、`--color-exposure`等のグレーディング変数をブラウザの`@keyframes`で補間しつつ、時刻`t`に対して決定的に評価します（履歴に依存するCSS `transition`は禁止）。
  * **モノレポ構成**: `packages/openfilm`（CLI・フォーマット・Studio）、`apps/desktop`（Electronベースのデスクトップアプリ）、`plugins/`（エディタ・外部コネクタ）で構成され、パッケージマネージャーは`pnpm`を採用しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * デスクトップアプリの場合: macOS（Apple Silicon等）、Windows、Linux対応。内蔵エージェント・依存ランタイムが同梱されているため事前準備不要。
  * CLI・外部エージェント連携の場合: Node.js 22.18+（README表記では22.2+）、`ffmpeg`。初回実行時に描画用ヘッドレスブラウザ（約100MB）を自動ダウンロード。
  * アカウント登録: 不要（ローカル制作・編集・書き出しは無料・アカウント不要）。
* **インストール/導入**:

  ```bash
  # コーディングエージェントにOpenFilmスキルを追加
  npx skills add openfilm/openfilm

  # またはCLIをグローバルインストール
  npm i -g openfilm

  # Codexプラグインとして追加する場合
  codex plugin marketplace add openfilm/openfilm
  codex plugin add openfilm@openfilm
  ```

  MCPサーバーとしてClaude Desktop等に登録する設定例：

  ```json
  {
    "mcpServers": {
      "openfilm": {
        "command": "npx",
        "args": ["-y", "openfilm@latest", "mcp"]
      }
    }
  }
  ```

* **初期設定**:
  * 音声合成・画像生成・動画生成などの外部AIサービスを利用する場合は、Studioの設定画面から各サービスのAPIキー（環境変数や`~/.openfilm/providers.json`で管理）を登録するか、任意のOpenFilmアカウントでログインします。
* **クイックスタート**:
  * 作業ディレクトリで以下を実行してStudioを起動するか、スキル追加済みのエージェントに自然言語で依頼します。

  ```bash
  # 新規または既存フォルダをOpenFilm Studioで開く
  npx openfilm open

  # 動画のコンタクトシートと決定性をチェック
  npx openfilm film look

  # MP4として書き出し
  npx openfilm film render
  ```

## **6. 特徴・強み (Pros)**

* **MITライセンスの完全オープンソース**: 商用利用やチーム規模によるライセンス制限（Remotionのような4人以上有料など）がなく、企業プロダクトや社内ツールへ安心して組み込めます。
* **フレームワーク非依存のシンプルさ**: `film.html`と`frame(t)`だけで完結するため、LLMが得意とする素のHTML/CSS/JSで確実に動画を生成でき、Reactや独自ビルドパイプラインのオーバーヘッドがありません。
* **AIと人間の共同編集を阻害しない`overrides`設計**: 人間がGUIで調整した位置・色・テキスト・フェードをJSONの`overrides`に隔離するため、エージェントによる再編集と人間の仕上げが衝突しません。
* **非常に充実したエコシステムと開発速度**: 2026年10月公開からわずか3ヶ月でv0.6.4に到達し、100超の外部コネクタ、4つの内蔵エディタ、デスクトップアプリ、日本語を含む多言語ドキュメントが整備されています。
* **プライバシー重視のローカルファースト設計**: アナリティクスやテレメトリの送信がなく、動画・素材・プロジェクトがローカルディスクに留まるため機密素材を扱いやすい構成です。

## **7. 弱み・注意点 (Cons)**

* **開発初期フェーズならではの変更頻度**: v0.6.x系（2026年12月末時点）で仕様（SPECは0.1 draft）やUI・機能が数日単位で大きく進化しており、アップデートに伴う挙動変化やマイグレーションへの追従が必要です。
* **npx利用時のAPIキー保管リスク**: デスクトップアプリではOSキーチェーンでAPIキーを保護（macOS）しますが、`npx openfilm`単体で実行する場合は`~/.openfilm/providers.json`に平文保存されるため、同一ユーザー権限の他プロセスから読み取り可能です。
* **生成メディアには別途コストが必要**: 動画編集・合成・レンダリング自体は無料ですが、AI音声・音楽・画像・動画生成を伴う場合は各外部プロバイダのAPI利用料、またはOpenFilmサービスのクレジット課金が発生します。
* **日本語対応状況**: 公式サイト（`/ja/`）およびGitHub README（`README.ja.md`）は日本語に対応していますが、技術仕様書（`SPEC.md`）や詳細ドキュメント・CLI出力は英語が中心です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OpenFilm OSS / デスクトップアプリ** | 無料 | MITライセンス。ローカルでの動画作成・Studio編集・MP4書き出し・全エディタ機能が無料・アカウント不要。 |
| **外部サービス連携 (BYOK)** | 無料（各社へ直接支払い） | 自身のAPIキー（OpenAI、ElevenLabs、Google等）を登録して利用。OpenFilm側の手数料は不要。 |
| **OpenFilmサービス** | クレジット従量課金 | アカウント登録（任意）で各モデルを一括利用。各モデルの料金は公式価格と並べて表示され、実行失敗時は課金なし。 |

* **課金体系**: オープンソース本体・ローカル実行は完全無料。クラウド生成モデルをOpenFilmサービス経由で利用する場合のみクレジット従量課金です。
* **無料トライアル**: 本体自体が無料・アカウント不要のためトライアル制限はありません。

## **9. 導入実績・事例**

* **導入企業**: 2026年10月公開の新規OSSプロジェクトのため、公式に公開されている大手企業の導入事例はまだ限られています。
* **導入事例**: コミュニティおよびYouTube/GitHub Discussionsを中心に、個人開発者やスタートアップによるCLIツール・SaaS製品のローンチ動画、SNS向けショート動画、解説動画の制作事例が多数共有されています。
* **対象業界**: ソフトウェア開発、SaaSマーケティング、個人クリエイター、動画制作自動化パイプライン

## **10. サポート体制**

* **ドキュメント**: 公式サイト（[openfilm.dev/docs/](https://openfilm.dev/docs/)）にIntroduction、Quickstart、Studio、CLI、Agent manual、Communityガイドが体系的に整備され、GitHubリポジトリに詳細な`SPEC.md`および多言語READMEがあります。
* **コミュニティ**: 公式Discordサーバー（`https://discord.gg/a462Rs88hF`）、GitHub Issues/PR、アプリ内のCommunityウィンドウ（プラグイン・スキル・アセット・サンプル共有）が活発に運営されています。
* **公式サポート**: 商用エンタープライズ向けSLA窓口の公開は確認されていません。不具合報告はGitHub Issues、セキュリティ報告やコミュニティ通報は`support@openfilm.dev`（英語）で受け付けています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**: 外部から直接操作するためのCLI（`openfilm`）、MCPサーバー（`openfilm mcp`）、ローカルHTTPサーバー（Studio API）、オープンなプラグイン仕様（`plugin.json`）を提供しています。
* **外部サービス連携**: `plugins/`配下に100以上のコネクタが存在し、代表例として以下に対応しています。
  * **AIモデル/生成**: OpenAI, Google, ElevenLabs, fal, Kling, HeyGen, Groq, OpenRouter, Hugging Face, Cartesia, Fish Audio, Descript
  * **動画/3D/デザイン**: DaVinci Resolve, Premiere Pro, After Effects, Blender, Unity, Unreal Engine, Godot, Figma, Canva, Excalidraw, LottieFiles
  * **素材ライブラリ**: Unsplash, Pexels, Pixabay, Epidemic Sound, Shutterstock, Storyblocks, Wikimedia Commons
  * **生産性/連携**: GitHub, Notion, Linear, Slack/Lark/Feishu, Airtable, Zapier, Make, Dropbox, Frame.io

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **HTML / CSS / Vanilla JS** | ◎ | プロトコル標準の記述形式。ビルドレスで即座に描画・検証が可能 | 複雑な状態管理は明示的に`t`から計算する必要がある |
| **Three.js / WebGL / Canvas / GSAP** | ◎ | ブラウザ描画技術をそのままショットHTMLに組み込める | 決定性（同じ`t`で同じ画面）を保つ設計が必要 |
| **Claude Code / Codex / Cursor** | ◎ | 公式スキル・MCPサーバー・エージェントマニュアルを完備 | 外部API連携時はキー管理に注意 |
| **Node.js (22+)** | ◎ | CLIおよびモノレポの標準ランタイム | Node.js 22未満は非対応 |
| **React / TypeScript** | ◯ | 組み込みやプラグイン開発は可能だが、ショット記述には必須ではない | React前提の既存Remotion資産は直接流用できない |

## **12. セキュリティとコンプライアンス**

* **認証**: Studioローカルサーバーは`127.0.0.1`のみにバインドされ、起動ごとに生成されるランダム認証キーでアクセスを制限します。エージェント用には設定・サービス変更権限を持たない専用キーを発行します。アカウントログインは任意（OpenFilmサービス利用時のみ）です。
* **データ管理**: プロジェクトファイル・動画素材・会話履歴・APIキーはすべてローカルディスクに保存されます。デスクトップアプリではmacOSキーチェーン等でAPIキーを暗号化保護します（Windows DPAPIは同一ユーザープロセスからの復号が可能、`npx`単体実行時は`~/.openfilm/providers.json`に平文保存）。OpenFilmサービスへ送信された生成データは結果回収のために最大7日間保持された後に削除され、アプリからのアナリティクス・テレメトリ・クラッシュレポート送信はありません。コミュニティアイテムのインストール件数統計のみ`OPENFILM_NO_STATS=1`で無効化可能です。
* **準拠規格**: SOC 2やISO 27001などのエンタープライズ第三者認証は公式サイトで公開されていません。脆弱性報告プロセス（GitHub Private Reportingおよび`support@openfilm.dev`）と悪意あるコミュニティアイテムを24時間以内に停止・撤回するポリシーが[SECURITY.md](https://github.com/openfilm/openfilm/blob/main/SECURITY.md)に明記されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 「試写」「編集」「キャンバス」「カラー」の4つのワークベンチが整理されており、画面上の要素やタイムライン区間を直接クリック・囲み指定してエージェントに指示できるインタラクティブな操作性が特徴です。v0.6.0のChatモード追加により、非エンジニアでも会話だけで動画作成を始められます。
* **学習コスト**: コーディングエージェント経由の試用は非常に低く、`npx skills add openfilm/openfilm`から数分で開始できます。一方、高品質なカスタムショットHTMLを自作する場合やカラーグレーディング（`.ctf`/`.cube` LUT）を使いこなすにはWebフロントエンドや映像制作の基礎知識があると有利です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * ショットの描画ロジックでは`Math.random()`やCSS `transition`などの時刻非決定的な処理を排し、必ず時刻`t`のみから状態を一意に算出する純粋な`frame(t)`を実装する。
  * エージェントに修正を依頼する前に、人間が手作業で確定させたトラックには`locked`属性を付与し、細かい見た目調整はStudioの`overrides`機能に委ねる。
  * 書き出し前には`openfilm film look --check`を実行し、決定性エラー・音量ラウドネス・字幕の視認性を機械的に検証する。
* **陥りやすい罠 (Antipatterns)**:
  * 外部APIキーを`npx openfilm`単体環境の平文設定で長期間共有マシンに放置する（デスクトップアプリまたは環境変数運用を推奨）。
  * `overrides`を無視してショットHTML側とGUI側の両方で同じスタイルを何度も書き換え、意図しない上書きやデバッグ難を招く。
  * ブランドカラーやタイポグラフィ規則を一切与えずに曖昧なプロンプトだけで動画を生成する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、Hacker News、技術系キュレーションメディア（AlphaSignal、OpenSourceAlternatives等）、GitHubスター・コミュニティ動向（※G2、Capterra、ITreviewへの登録なし）
* **総合評価**: 公開から約3ヶ月でGitHubスター12,795件・フォーク1,331件を獲得しており、開発者コミュニティからの注目度は非常に高い水準です。
* **ポジティブな評価**:
  * 「Remotionのような重いReactフレームワークや商用ライセンス制約なしに、素のHTML/JSで動画を組み立てられるシンプルさがAIエージェントに最適」と評価されている（AlphaSignal / 技術コミュニティ）。
  * 「Claude CodeやCodexからそのまま扱いやすく、生成後にブラウザ上のStudioで手動調整できる点が実用的」と好評（OpenSourceAlternatives等）。
  * 「MITライセンスで完全ローカル実行でき、DaVinci ResolveやFinal Cut Proへタイムラインを書き出せる」点がクリエイター寄りの開発者から支持されている。
* **ネガティブな評価 / 改善要望**:
  * 「コード駆動の動画生成全般に共通するが、曖昧なプロンプトだけではデザイン品質にばらつきが出るため、ブランドガイドや具体的な指示が必要」との指摘がある（Reddit / Hacker News）。
  * 開発スピードが非常に速く、新機能追加に伴う仕様変更やWindows/Linux環境でのビルド・エンコード周りのエッジケース改善が継続的に行われている段階である。
  * 大規模なエンタープライズ事例やサードパーティレビューサイトでの実績がまだ少ない。
* **特徴的なユースケース**:
  * 開発リポジトリ内でコーディングエージェントにCLIツールやSaaSのローンチ動画を直接作らせ、Gitで動画ソース（`film.html`）をバージョン管理する「Video as Code」ワークフローでの活用が目立つ。

## **16. 直近半年のアップデート情報**

* **2026-12-31**: **v0.6.4** — `openfilm film look --check`による字幕セパレーター漏れ・可読性チェック、レイアウト横でのWebページ表示、プレイヘッド追従性の改善をリリース。
* **2026-12-31**: **v0.6.3** — New Year Film Festivalの開催、Chat/Studioを紹介するウェルカム画面、字幕のキーワード・インプレイス編集、カラー操作の追従性向上、長尺動画の書き出し高速化（v0.6.2の内容も統合）。
* **2026-12-29**: **v0.6.1** — エージェントへの音声入力と作業中リクエストのキュー機能、クリップへの複数レイヤーカラー適用、Macでの書き出し大幅高速化、Claude Code/Codex等からのOpenFilm制御強化。
* **2026-12-26**: **v0.6.0** — 会話中心の「Chat」モードと全エディタ搭載の「Studio」モードの2モード切替を追加。アバターエディタ、URLからの動画リメイク、統合アセットライブラリ、100超の外部コネクタ、速度カーブ・自動カラー・描画マスクを実装。
* **2026-12-18**: **v0.5.8** — Cutに手ブレ補正・ブラーフィル・クリップカラーラベル・顔補正プリセットを追加。書き出し中断からのレジューム機能、Apple SiliconでのMetal合成対応。
* **2026-12-14**: **v0.5.7** — 選択クリップの個別ソース書き出し、Windows書き出し時のメモリガード・ハードウェアエンコーダ拡充、Linux/Windowsでの途中経過保持を改善。
* **2026-12-08**: **v0.5.4** — 複数エージェントと人間の同時共同編集、Blender・DaVinci Resolve Studio等の25コネクタ追加、OpenTimelineIO含む編集プロジェクト書き出し対応。
* **2026-11-30**: **v0.5.0** — OpenFilm全体をオン/オフ可能なプラグイン構造へ刷新し、アプリ内Communityウィンドウおよび`openfilm.dev`からの自動アップデート配信を開始。

（出典: [GitHub Releases](https://github.com/openfilm/openfilm/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenFilm | HyperFrames | Remotion | video-use |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本設計** | ライセンス / OSS | ◎<br><small>MITライセンス完全OSS</small> | ◎<br><small>Apache 2.0 OSS</small> | △<br><small>独自ライセンス(4人以上有料)</small> | ◎<br><small>MIT系OSS</small> |
| **基本設計** | 記述ベース | ◎<br><small>素のHTML/CSS/JS (ビルドレス)</small> | ◎<br><small>HTML/CSS/GSAP (ビルドレス)</small> | ◯<br><small>React / TypeScript</small> | ◯<br><small>自然言語 + スクリプト</small> |
| **編集体験** | GUIエディタ (手動微調整) | ◎<br><small>4内蔵エディタ+overrides分離</small> | ◎<br><small>HyperFrames Studio提供</small> | ◎<br><small>Remotion Studio / Timeline</small> | △<br><small>チャット中心・GUIなし</small> |
| **AI連携** | コーディングエージェント統合 | ◎<br><small>Skills / MCP / 検証CLI</small> | ◎<br><small>Skills / ホステッドMCP</small> | ◯<br><small>Agent Skills / WebMCP対応</small> | ◎<br><small>Claude Code / Codex前提</small> |
| **映像処理** | カラーグレーディング / LUT | ◎<br><small>CTF・CLF・.cube LUT・スコープ</small> | ◯<br><small>基本フィルタ対応</small> | ◯<br><small>WebGPU / CSSフィルタ</small> | ◯<br><small>FFmpegフィルタ自動適用</small> |
| **連携** | 外部コネクタ / NLE書き出し | ◎<br><small>100+コネクタ・OTIO/FCP/PR/DR</small> | ◯<br><small>タイムラインインポート対応</small> | ◯<br><small>AWS Lambda・エコシステム豊富</small> | △<br><small>FFmpeg/ElevenLabs中心</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>公式サイト・README日本語対応</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenFilm** | `film.html`と`frame(t)`を核としたMITライセンスAI動画エージェント基盤 | 4つの内蔵エディタ、`overrides`による非破壊手動編集、100超のコネクタ、NLE書き出し、MITライセンス | 公開から日が浅く仕様・UIの更新が非常に速い | コーディングエージェントとGUI編集を併用し、ライセンス制限なく動画を共同制作したい場合 |
| **HyperFrames** | HeyGen発のApache 2.0 HTMLベース動画フレームワーク | GitHubスター10.5万超の巨大コミュニティ、StudioアプリとホステッドMCPの成熟度 | Studio UIの情報量が多く初期習得コストがやや高い | 実績の多いHTMLベースAI動画エンジンやHeyGenエコシステムとの連携を重視する場合 |
| **Remotion** | React/TypeScriptで動画を構築する老舗プログラマブル動画フレームワーク | React資産の流用性、AWS Lambdaによる大規模動的レンダリング、高い安定性 | 4人以上の商用利用に有料ライセンスが必要、ビルドレスではない | 既存のReactチームや大規模パーソナライズ動画の自動バッチ生成を行いたい場合 |
| **video-use** | Browser Use発の自然言語ベース動画編集OSS | トーキングヘッド動画のフィラーカットや字幕焼き付けなど自動編集に特化 | GUIエディタがなく微調整がチャット依存 | 収録済み映像のカット・テロップ入れを完全に自動化する軽量パイプラインを求める場合 |

## **18. 総評**

* **総合的な評価**:
  * OpenFilmは「AIエージェントが得意なWeb標準コード」と「人間が直感的に触れられるプロ品質のGUIエディタ」を`film.html`と`overrides`で美しく両立した、極めて完成度の高いオープンソースAI動画エージェント基盤です。2026年10月の公開から約3ヶ月でスター12,795件・v0.6.4到達という勢いと、MITライセンス・ローカルファースト・100超のコネクタという実務適性の高さが大きな魅力です。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex・Cursorなどのコーディングエージェントを日常的に利用している開発チーム
  * 商用ライセンスの制約なくローンチ動画・解説動画・SNS動画を内製したいスタートアップ
  * AIで粗編集したタイムラインをDaVinci ResolveやPremiere Proに持ち込んで仕上げたいクリエイター
* **選択時のポイント**:
  * 既存React資産と大規模クラウド並列レンダリングを最優先する場合は**Remotion**、大規模コミュニティと安定したApache 2.0エンジンを重視する場合は**HyperFrames**、収録済みトーク動画の自動カットに特化する場合は**video-use**が有力です。一方で、「MITライセンス・ビルドレスHTML・非破壊GUI共同編集・プロ向けカラー/NLE連携」のすべてを1つで満たしたい場合、**OpenFilm**は現時点で最も有力な選択肢です。
