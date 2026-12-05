---
title: Manga Downloader 調査レポート
tool_name: Manga Downloader
tool_reading: マンガダウンローダー
category: メディアクライアント
developer: Òscar Casajuana Alonso (elboletaire)
official_site: https://mangadownloader.cat/
date: '2026-12-05'
last_updated: '2026-12-05'
tags:
  - オープンソース
  - Go
  - 自動化
  - コンテナ
  - 開発者ツール
description: MangaDexほか595サイトから漫画・コミックをダウンロードし、電子書籍リーダー向けのCBZ・CBR・EPUB・PDFへ変換・ライブラリ管理できるGo製の無料OSSデスクトップアプリおよびCLIツール
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 電子書籍リーダー利用者
    - ローカルライブラリ管理ユーザー
    - 開発者・セルフホスター
  latest_highlight: 2026年12月にv28.0.0をリリースし、話・巻の個別リンク直接指定に対応（対応サイト595サイトへ拡大）
  update_frequency: 高
evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 6
      reason: 595サイト対応とCBZ/CBR/EPUB/PDF出力、AVIF/WebP自動変換による高い電子書籍リーダー親和性
    - point: 5
      reason: 単一バイナリCLI・Docker・Wails製デスクトップアプリの両対応とseries.yamlによるライブラリ差分更新
    - point: 4
      reason: 公式サイトの日本語対応およびGo 1.26ベースの極めて活発な開発・リリース頻度
    - point: 3
      reason: 完全無料・オープンソース（AGPL-3.0）で広告やアカウント登録が不要
  minus_points:
    - point: -2
      reason: Windows版デスクトップビルドにコード署名がなく、初回起動時にSmartScreen警告が表示される
    - point: -2
      reason: 一部サイト（Cloudflare保護等）の取得にはローカルへのChromium系ブラウザ導入が必要
  summary: 595サイト対応とCBZ/EPUB/PDF生成、CLI・GUI両対応のライブラリ自動更新を兼ね備えた、電子書籍リーダー向けの完成度の高いOSS漫画ダウンローダー
links:
  github: https://github.com/elboletaire/manga-downloader
  documentation: https://mangadownloader.cat/docs/cli/
---

# **Manga Downloader 調査レポート**

## **1. 基本情報**

* **ツール名**: Manga Downloader（manga downloader）
* **ツールの読み方**: マンガダウンローダー
* **開発元**: Òscar Casajuana Alonso（GitHub: `elboletaire`）
* **公式サイト**: [https://mangadownloader.cat/](https://mangadownloader.cat/) （日本語ページ: [https://mangadownloader.cat/ja/](https://mangadownloader.cat/ja/)）
* **関連リンク**:
  * GitHub: [https://github.com/elboletaire/manga-downloader](https://github.com/elboletaire/manga-downloader)
  * ドキュメント: [CLIガイド](https://mangadownloader.cat/docs/cli/) | [デスクトップアプリガイド](https://mangadownloader.cat/docs/app/)
  * Docker Hub: [https://hub.docker.com/r/elboletaire/manga-downloader](https://hub.docker.com/r/elboletaire/manga-downloader)
* **カテゴリ**: メディアクライアント
* **概要**: Manga Downloaderは、MangaDexをはじめとする595のオンライン漫画・コミック配信サイトから作品をダウンロードし、電子書籍リーダーやコミックアプリで閲覧可能なCBZ・CBR・EPUB・PDF・生画像フォルダへ変換して保存できる無料のオープンソースツール（AGPL-3.0）です。Go言語で開発された依存関係のない単一バイナリCLIおよびDockerイメージに加え、Wails v2とReact 19を用いたクロスプラットフォームのデスクトップアプリ（Windows / macOS / Linux）を提供しており、`series.yaml` を共有して新着話のみを自動取得するライブラリ管理機能を備えています。

## **2. 目的と主な利用シーン**

* **解決する課題**: オンライン漫画サイト上の広告の多さやオフライン閲覧の難しさ、さらに近年増加しているAVIF・WebP形式の画像がKindle・Kobo・KOReaderなどの電子書籍リーダーで白紙表示になる互換性問題を解消し、複数サイトにまたがる作品の収集・形式変換・新着追従を一元化する。
* **想定利用者**: E-Ink電子書籍リーダー（Kindle、Kobo、BOOX等）やタブレットで漫画をオフライン読書したい個人ユーザー、KomgaやKavitaなどのセルフホスト型コミックサーバー運用者、cronやDockerで新着話を自動収集したい開発者。
* **利用シーン**:
  * **電子書籍リーダー向け最適化アーカイブ**: Web上の作品をAVIF/WebPからJPEGへ自動変換しつつ、巻単位や話単位のEPUB・CBZ・PDFとしてまとめて端末へ転送する。
  * **定期バッチによる新着自動取得**: フォロー中の作品URLと出力設定を `series.yaml` に登録し、cronやDockerコンテナから `manga-downloader library` を定期実行して未取得の新着話のみを自動ダウンロードする。
  * **特定話・複数言語のピンポイント取得**: 話番号の範囲指定（`1-10,12`）や単一チャプターURLの貼り付け、言語・翻訳グループ（scanlator）のフィルタリングにより、必要な話・版だけを取得する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["作品URL・話範囲を指定 (GUI/CLI)"]
    E["出力ファイルを閲覧・端末転送"]
  end
  subgraph App["Manga Downloader"]
    B["作品情報・話一覧を取得"]
    D["画像変換・アーカイブ生成 (CBZ/EPUB/PDF)"]
  end
  subgraph Browser["ローカルブラウザ (CDP)"]
    C1["JS実行・Cloudflare認証を通過"]
  end
  subgraph SourceSite["配信サイト (595サイト)"]
    C2["話一覧・画像データを返却"]
  end
  A --> B
  B -->|"通常サイト (HTTP)"| C2
  B -->|"JS/保護サイト"| C1
  C1 -->|"認証済みリクエスト"| C2
  C2 --> D
  D -->|"既存チェック後に保存"| E
```

* **代表的な流れ**: ユーザーがGUIアプリまたはCLIで作品のインデックスURL（または特定話のURL）と範囲を指定すると、Manga Downloaderが対象サイト用のグラバーを選択して話一覧を取得します。CloudflareやJavaScriptレンダリングが必要なサイトの場合はローカルのChromium系ブラウザをCDP経由で自動制御して通過し、取得したページ画像を必要に応じてJPEG変換・不要ページ除外したうえでCBZ/CBR/EPUB/PDFとしてローカルフォルダへ保存します。

## **3. 主要機能**

* **595サイト対応のマルチサイトグラバー**: MangaDexなどの大手アグリゲーターから各国の翻訳グループサイト・日本語サイト（Comici系等）まで、595以上のオンライン漫画・コミックサイトに対応しています（2026年12月時点）。
* **多様な出力フォーマットとまとめ方**: CBZ、CBR、EPUB、PDF、および生画像フォルダ（`raw`）での出力に対応し、1話ごと・分割パート結合（`--volumes parts`）・巻ごと（`--volumes auto` や手動範囲指定）・1ファイル統合（`--bundle`）を柔軟に選択できます。
* **電子書籍リーダー向け画像最適化**: KoboやKOReader、Calibre等で表示崩れの原因となるAVIF画像をデフォルトでJPEGへ自動変換し、必要に応じてWebPのJPEG変換やページ圧縮（サイズ縮小が見込める場合のみJPEG再圧縮）も行えます。
* **ライブラリ機能（`series.yaml` 共有）**: GUIの「ライブラリ」タブとCLIの `manga-downloader library` サブコマンドが同一の `series.yaml` を共有し、共通のデフォルト設定と作品ごとの個別設定（言語・形式・出力先）を保持したまま、ボタン1つまたはコマンド1つで全作品の新着話だけを差分取得できます。
* **話範囲・言語・翻訳グループの精密フィルタ**: `1-10,12` や `1000-` といった柔軟な範囲指定、GUIでのShift+クリック選択に加え、複数言語や複数翻訳グループが混在するサイトでも実在する選択肢のみを抽出してフィルタリングでき、有料・会員限定のロック済み話は自動スキップされます。
* **不要ページスキップと重複回避**: クレジットページや広告ページなどを位置指定（例: `--skip-pages 2,-1` で2ページ目と最終ページを除外）で自動削除でき、`--skip-existing` により保存済みファイルをネットワーク取得前にスキップします。
* **カスタムファイル名テンプレート**: {% raw %}`{{.Series}} {{.Number}}`{% endraw %} のようなGoテンプレート構文で出力ファイル名を自由にカスタマイズでき、同名ファイルが存在する場合は自動的にバージョン接尾辞を付与して上書きを防止します。
* **Chromium連携によるCloudflare・JS対策**: `chromedp` を用いてユーザー環境にインストール済みのChrome、Chromium、Brave、Edgeを自動制御し、JavaScript必須サイトやCloudflareの「人間であることを確認」チェックを通過してダウンロードを継続できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファーストのスタンドアロンCLI／ハイブリッドデスクトップアプリ構成**です。外部の仲介サーバーやクラウドAPIを持たず、ユーザーのローカルマシン（またはセルフホストDockerコンテナ）から対象配信サイトへ直接通信し、取得・変換・保存までをすべてローカルで完結させます。

```mermaid
flowchart LR
  subgraph Entry["エントリーポイント"]
    CLI["CLI / TUI (Cobra + Bubble Tea v2)"]
    GUI["デスクトップGUI (Wails v2 + React 19)"]
  end
  subgraph Core["Go コアエンジン"]
    Lib["ライブラリ管理 (series.yaml)"]
    Grab["サイト別グラバー (grabber / goquery)"]
    CDP["ブラウザ制御 (chromedp / CDP)"]
    DL["並列ダウンローダー (downloader)"]
    Pack["画像変換・パッカー (packer / avif / go-rar)"]
  end
  subgraph Local["ローカル環境"]
    Chrome["Chromium系ブラウザ"]
    FS["ローカルストレージ (CBZ / CBR / EPUB / PDF)"]
  end
  CLI --> Lib
  GUI --> Lib
  CLI --> Grab
  GUI --> Grab
  Lib --> Grab
  Grab -->|"通常取得"| DL
  Grab -->|"JS / Cloudflare保護サイト"| CDP
  CDP <-->|"DevTools Protocol"| Chrome
  CDP --> DL
  DL --> Pack
  Pack --> FS
```

* **主要コンポーネントとデータフロー**:
  * **CLI・TUI層（`cmd`）**: `spf13/cobra` でサブコマンド（`list`, `library` 等）とフラグを解析し、進捗表示や対話プロンプトには Charmbracelet の `bubbletea/v2`・`bubbles/v2`・`lipgloss/v2` を使用します。`list --json` によりJSON形式での標準出力も可能です。
  * **デスクトップGUI層（`gui`）**: Goのコアパッケージを直接インポートする Wails v2（`v2.17.0`）アプリケーションとして実装されており、フロントエンドは React 19 + TypeScript + Vite で構築され、OSネイティブのWebView（WindowsはWebView2、macOSはWKWebView、LinuxはWebKitGTK 4.1）上で動作します。
  * **グラバー・ブラウザ層（`grabber`, `browser`）**: `goquery` によるHTML解析およびサイト固有APIの呼び出しでメタデータと画像URLを抽出します。ブラウザが必要なサイト（31サイト前後）では `chromedp` を介してローカルのChromium系ブラウザをHeadlessまたは可視ウィンドウで起動し、Cookieやページ内容を取得します。
  * **ダウンロード・パッケージング層（`downloader`, `packer`, `pagecheck`）**: 並列ワーカーによる画像ダウンロードとリトライを実行し、`gen2brain/avif` や `golang.org/x/image` で画像形式を変換した上で、ZIP（CBZ/EPUB）、RAR（`elboletaire/go-rar` によるCBR）、またはPDFコンテナへ書き出します。
* **特筆すべき要素技術**:
  * **依存関係ゼロのシングルバイナリ**: Go 1.26でコンパイルされたCLIは外部ランタイム（PythonやNode.js等）を一切必要とせず、Dockerイメージも通常版（軽量）とブラウザ＋仮想ディスプレイ（Xvfb）同梱の `:browser` タグ版の2系統を提供しています。
  * **開発・検証基盤**: リポジトリにはAIコーディングエージェント向けの `AGENTS.md` やスキル定義が同梱されており、各サイトのグラバー変更時には実際のダウンロード結果・アーカイブ整合性を検証する `verify-cbz` によるテストが行われています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応OS**: Windows（x64 / ARM64 / 32bit legacy）、macOS（Universal DMG / Apple Silicon / Intel）、Linux（x64 / ARM64 / 32bit）
  * **アカウント・クレカ**: 不要（完全無料・登録なし）
  * **追加要件**:
    * Linux版デスクトップアプリは `WebKitGTK 4.1`（Debian/Ubuntuでは `libwebkit2gtk-4.1-0`）が必要
    * ブラウザ必須サイトを利用する場合は Chrome / Chromium / Brave / Edge のいずれかが必要（Docker `:browser` イメージには同梱）
* **インストール/導入**:
  * **デスクトップアプリ**: [公式サイト](https://mangadownloader.cat/ja/) または [GitHub Releases](https://github.com/elboletaire/manga-downloader/releases) からインストーラー / DMG / tar.gz を取得します。macOSはHomebrew Caskでも導入できます。

  ```bash
  # macOS (デスクトップアプリ)
  brew install --cask elboletaire/tap/manga-downloader-app

  # macOS / Linux (CLI)
  brew install elboletaire/tap/manga-downloader
  ```

  ```powershell
  # Windows PowerShell (CLI自動インストール・更新、管理者権限不要)
  irm https://raw.githubusercontent.com/elboletaire/manga-downloader/master/install.ps1 | iex
  ```

  ```bash
  # Docker (CLI通常版 / ブラウザ同梱版は :browser タグを使用)
  docker run --rm -it -v "$PWD:/downloads" elboletaire/manga-downloader [url] [chapters]
  ```

* **初期設定**:
  * 単発ダウンロードでは設定ファイルは不要です。
  * ライブラリ自動更新を使う場合は、GUIのライブラリタブから作品を追加するか、ホーム/作業ディレクトリに `series.yaml` を配置します。
* **クイックスタート**:
  * 作品URLを指定して1〜10話をEPUB形式でダウンロードし、AVIF/WebPをJPEG変換する例です。

  ```bash
  # 1〜10話をダウンロードし、EPUB形式で出力（AVIF/WebPをJPEG変換）
  manga-downloader --format epub --convert-images avif,webp https://mangadownloader.cat/ 1-10

  # 実際には作品ページのURLを指定して実行（例: MangaDex）
  manga-downloader --language en --bundle https://mangadex.org/title/a1c7c817-4e59-43b7-9365-09675a149a6f/one-piece 1-8

  # series.yaml に登録済みの全シリーズを差分更新
  manga-downloader library
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的な出力フォーマットと電子書籍リーダー親和性**: CBZ・CBR・EPUB・PDF・画像フォルダのすべてを単体ツールでネイティブ生成でき、さらにAVIF/WebPのJPEG自動変換やページ除外機能を備えているため、Kindle・Kobo・KOReader等への投入に前処理が不要です。
* **GUIとCLIの完全なシームレス連携**: 初心者でも直感的に使えるWails製デスクトップアプリと、サーバー・cron・Docker自動化に最適な単一バイナリCLIが同じ `series.yaml` と同じグラバー基盤を共有しており、用途に応じた使い分けや移行が容易です。
* **極めて高い開発スピードと保守性**: 2026年11月〜12月だけでも多数の新サイト対応・ドメイン移転追従・PDF対応・ライブラリモード追加が連続してリリースされており、サイト仕様変更への追従が非常に迅速です。
* **日本語を含む多言語公式サイトと低環境負荷**: 公式サイトとFAQが日本語に対応しているほか、Wails採用によりElectron製アプリと比べてバイナリサイズとメモリ消費量が小さく抑えられています。

## **7. 弱み・注意点 (Cons)**

* **Windows版のコード署名未付与**: macOS版（v26.1.0以降）はApple Developer IDによる署名・公証に対応済みですが、Windows版インストーラーおよび実行ファイルにはコード署名がないため、初回起動時にWindows SmartScreenの警告が表示されます（「詳細情報」→「実行」で回避可能）。
* **日本語UIおよび日本語サイト数の状況**: 公式サイトとFAQは日本語化されているものの、CLIメッセージやデスクトップアプリ内のUI・ドキュメントは英語が中心です。また、対応サイト595件のうち多くは英語・スペイン語・フランス語・インドネシア語等の海外サイトであり、日本の商用連載サイト（無料話のみ対象、ロック済み有料話は取得不可）は一部（Comici系など）に限られます。
* **ブラウザ依存サイトの制約**: Cloudflare等の保護がある一部サイト（約31サイト）ではローカルのChromium系ブラウザが自動起動し、サイトによっては手動パズル認証（制限時間5分など）を求められる場合があります。
* **著作権・利用規約への配慮が必要**: ツールの性質上、各配信サイトの利用規約や各国の著作権法に則った個人利用の範囲での運用が求められます。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（AGPL-3.0）** | 無料 | デスクトップアプリ（Windows/macOS/Linux）、CLI、Dockerイメージの全機能が利用可能。広告・機能制限・アカウント登録なし |

* **課金体系**: 完全無料（有料プランやライセンス課金は存在しません）。
* **無料トライアル**: 全機能が恒久的に無料のため該当なし。

## **9. 導入実績・事例**

* **導入企業**: 個人利用およびセルフホスト向けのオープンソースプロジェクトであるため、企業単位での公式導入事例は公開されていません。
* **利用規模・実績**: 2026年12月時点でGitHubスター数850超、デスクトップアプリ・CLI累計ダウンロード数21,000以上、Docker Hubプル数57,000以上を記録しています。
* **活用シーンの例**: Reddit等のコミュニティでは、Kobo・Kindle・KOReaderユーザーによるオフライン読書用EPUB/CBZ生成や、Dockerコンテナで `manga-downloader library` を定期実行してKomgaやKavitaなどのセルフホスト漫画サーバーへ自動取り込みする運用事例が多数報告されています。

## **10. サポート体制**

* **ドキュメント**: 公式サイト上に詳細な [CLIマニュアル](https://mangadownloader.cat/docs/cli/)、[デスクトップアプリマニュアル](https://mangadownloader.cat/docs/app/)、および日本語対応の [FAQ・トラブルシューティング](https://mangadownloader.cat/ja/#faq) が整備されています（詳細マニュアル本文は英語）。
* **コミュニティ**: GitHub Issuesでのバグ報告・新サイトリクエスト・機能提案が非常に活発にやり取りされており、Reddit（`r/mangapiracy`, `r/foss`, `r/coolgithubprojects` 等）でも開発者自身がスレッドに参加してフィードバックを収集しています。
* **公式サポート**: 商用サポート窓口（電話・チャット・SLA等）はありません。GitHub Issuesを通じたコミュニティベースの無償サポートのみとなります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部公開Web APIはありませんが、CLIに `manga-downloader list --json <url>` が用意されており、作品タイトルや話一覧・言語・巻情報をJSON形式で標準出力へ渡すことでシェルスクリプトや外部ツールと連携できます。
* **外部サービス連携**:
  * **コンテナー・オーケストレーション**: Docker / Docker Compose（`elboletaire/manga-downloader` および `:browser` イメージ）
  * **パッケージマネージャー**: Homebrew（macOS / Linux）、PowerShellインストーラー（Windows）
  * **電子書籍・コミック管理エコシステム**: Calibre、KOReader、Kindle、Kobo、Komga、Kavita（標準CBZ/CBR/EPUB/PDF出力および `--convert-images` による互換出力）
  * **ローカルブラウザ連携**: Google Chrome、Chromium、Brave、Microsoft Edge（CDP経由）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Docker / Linuxサーバー (cron)** | ◎ | 公式Dockerイメージと `series.yaml` により自動差分更新パイプラインを容易に構築可能 | 保護サイト向けには `:browser` タグ（大容量）が必要 |
| **電子書籍リーダー (Kobo / Kindle / KOReader)** | ◎ | AVIF/WebPのJPEG自動変換、EPUB/CBZ/PDF直接出力、見開き・読む方向指定に対応 | 大容量の `--bundle` 出力は低スペック端末で読み込みが重くなる場合がある |
| **セルフホストメディアサーバー (Komga / Kavita)** | ◎ | 作品フォルダ分け、`--volumes auto`、CBZ出力との親和性が極めて高い | メタデータXML（ComicInfo.xml等）の自動生成機能は限定的 |
| **Go / シェルスクリプト連携** | ◯ | `list --json` と非対話フラグ（`all`, `--skip-existing`）でスクリプト組込みが容易 | ライブラリ（SDK）としての外部インポート用途は主目的ではない |
| **モバイル端末 (Android / iOS)** | × | ネイティブモバイルアプリは未提供 | PC・サーバーで生成したファイルを転送して読む運用が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ユーザーアカウント登録や外部認証（SSO・2段階認証等）は不要です。対象サイトの会員限定・有料チャプターは取得せずスキップする仕様となっています。
* **データ管理**: すべての処理はユーザーのローカル環境または自己管理のDockerコンテナ内で完結し、利用状況のトラッキングや外部テレメトリサーバーへのデータ送信はありません。ブラウザ連携時はローカルにインストールされたChromium系ブラウザをCDP経由で操作します。
* **準拠規格**: ISO27001やSOC2などの企業向け第三者認証は個人開発OSSのため取得していません（ライセンスはAGPL-3.0）。また、macOS版バイナリはv26.1.0よりApple Developer IDによるコード署名・公証（Notarization）を通過していますが、Windows版にはコード署名が付与されていません。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: デスクトップアプリは初回起動時にロゴとURL入力欄だけのシンプルなスタート画面を表示し、URLを貼り付けると自動的に作品情報・表紙・話一覧を読み込む直感的な設計です。OSのライト/ダークテーマに自動追従し、ライブラリタブから全作品の更新状況（保存済み話数・最新話・エラー再試行）を一画面で把握できます。
* **学習コスト**: GUIアプリのみを使う場合はURLを貼って話と形式を選ぶだけのため学習コストは極めて低いです。CLIや `series.yaml` を用いた自動運用も、フラグ体系が整理されており公式ドキュメントの例をそのまま流用できるため、一般的なコマンドライン操作に慣れたユーザーであれば短時間で習得できます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **電子書籍リーダー向け標準設定の活用**: E-Ink端末で白紙ページを防ぐため、`--convert-images avif,webp` と `--volumes auto`（または `--format epub`）を組み合わせて巻単位で管理する。
  * **`series.yaml` によるCLI・GUIハイブリッド運用**: 普段の追加・確認はGUIのライブラリタブで行い、実際の定期更新は同じ `series.yaml` を参照するDockerコンテナやcronの `manga-downloader library` に任せる。
  * **`--skip-pages` と `--skip-existing` の併用**: 翻訳グループのクレジットページや末尾広告が多いサイトでは `--skip-pages` で位置を除外し、`--skip-existing` を有効化して再実行コストを抑える。
* **陥りやすい罠 (Antipatterns)**:
  * **非対話環境で話範囲を省略する**: cronやDockerで話範囲（`all` 等）を指定せずに実行すると、全話ダウンロードの確認プロンプトでデフォルト「no」となり何もダウンロードされずに終了する。
  * **通常Dockerイメージでブラウザ必須サイトを実行する**: `:browser` タグではない通常イメージにはChromiumと仮想ディスプレイが含まれないため、ブラウザ必須サイトの取得に失敗する。
  * **Windows版をシステムフォルダへ無確認で展開する**: 管理者権限やSmartScreenの仕組みを理解せずに実行するとブロックやパス問題が起きやすいため、CLIは `install.ps1`、GUIはユーザー領域インストーラーまたはポータブル版を利用するのが安全。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/coolgithubprojects`, `r/mangapiracy`, `r/foss`, `r/BestGitHubRepos`）および GitHub Releases / Issues（なお、個人向けOSSツールの特性上、G2・Capterra・ITreview等のBtoBレビューサイトには未掲載）
* **総合評価**: コミュニティ（RedditおよびGitHubスター850+）において高い評価を獲得
* **ポジティブな評価**:
  * 「広告だらけのサイトを避け、軽量な単一バイナリまたはクリーンなGUIで電子書籍リーダー向けのEPUB/CBZをすぐ作れる点が優れている」（Redditより要約）
  * 「AVIF/WebPを自動でJPEGに変換してくれるため、KoboやKOReaderでページが真っ白になる問題から解放された」（Redditより要約）
  * 「開発者（elboletaire）の対応が極めて速く、PDF出力対応やサイトの仕様変更修正の要望が数日以内にリリースへ反映される」（Redditより要約）
* **ネガティブな評価 / 改善要望**:
  * 「Windows版にコード署名がないため、初回起動時にSmartScreenの警告画面が出るのが少し不安に感じられる」（GitHub / 公式FAQより要約）
  * 「Cloudflareや独自パズル認証が厳しいサイトではローカルブラウザが立ち上がり、手動対応や `:browser` コンテナが必要になる点に手間がかかる」（リリースノート / コミュニティより要約）
  * 「アプリ内のUI言語や詳細マニュアルが英語中心のため、日本語UIの充実を望む声もある」（ドキュメント構成より分析）
* **特徴的なユースケース**:
  * Docker上で `series.yaml` を使ったライブラリ定期更新を動かし、新着話だけを自動取得してKomga/KavitaやKOReaderと連携させる完全自動アーカイブパイプラインの構築。

## **16. 直近半年のアップデート情報**

* **2026-12-02**: **v28.0.0 ("Volume 28: Bookmarked")** — 単一チャプター（話）URLの直接指定に対応（CLIでは範囲未指定時にその話のみ即ダウンロード、GUIでは該当話を選択・スクロール表示）。`readcomicsonline.ru` 対応追加、MangaFire修正により対応サイトが**595サイト**へ到達。
* **2026-12-01**: **v27.1.0** — アメコミ系大手ライブラリ `batcave.biz` に対応（594サイト）。
* **2026-12-01**: **v27.0.0 ("Volume 27: Tsundoku Mode")** — **ライブラリ機能**を正式リリース。`series.yaml` をGUIの「ライブラリ」タブとCLIの `manga-downloader library` で共有し、登録作品の未取得話のみを一括差分更新できるようになった。
* **2026-11-29**: **v26.1.0** — macOS版デスクトップアプリおよびCLIバイナリのApple Developer ID署名・公証（Notarization）に対応し、DMG形式での配布を開始。
* **2026-11-28**: **v26.0.0 ("Volume 26: The Tankōbon Arc")** — 出力フォーマットとして **PDF出力**（`--format pdf`）を正式サポート。MangaFireの巻URLからの一括取得にも対応。
* **2026-11-18**: **v25.3.0** — サイト側の巻情報に基づく自動巻まとめ機能などのボリューム管理を強化。
* **2026-11-11**: **v25.2.0** — 25の新規サイトを一括追加し、MangaHubミラーの暗号化復号やCloudflare保護サイトの取得処理を改善。

（出典: [GitHub Releases - elboletaire/manga-downloader](https://github.com/elboletaire/manga-downloader/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Manga Downloader | HakuNeko | Mihon | Suwayomi |
|:---:|:---|:---:|:---:|:---:|:---:|
| **対応環境** | デスクトップ (Win/Mac/Linux) | ◎<br><small>ネイティブGUI + 単一CLI</small> | ◎<br><small>ElectronベースGUI</small> | ×<br><small>Android専用</small> | ◯<br><small>ローカルサーバー + Web UI</small> |
| **自動化** | CLI / Docker自動更新 | ◎<br><small>series.yaml・軽量Docker対応</small> | △<br><small>CLI非中心</small> | ×<br><small>モバイルアプリ内定期更新のみ</small> | ◯<br><small>Dockerサーバー常駐・自動更新</small> |
| **出力形式** | 電子書籍変換 (EPUB/PDF/CBZ) | ◎<br><small>CBZ/CBR/EPUB/PDF + AVIF変換</small> | ◯<br><small>CBZ/EPUB/PDF/画像</small> | △<br><small>CBZ / 画像フォルダ中心</small> | △<br><small>CBZ / 画像フォルダ中心</small> |
| **閲覧体験** | アプリ内リーダー機能 | ×<br><small>ダウンロード・変換特化</small> | △<br><small>簡易プレビューのみ</small> | ◎<br><small>高度なモバイルリーダー</small> | ◎<br><small>Webリーダー + OPDS配信</small> |
| **日本語** | 公式サイト・UI日本語対応 | △<br><small>公式サイト日本語、UI英語中心</small> | ◯<br><small>コミュニティ翻訳あり</small> | ◎<br><small>UI日本語完全対応</small> | ◯<br><small>Web UI多言語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Manga Downloader** | Go + Wails製のCLI/GUI漫画ダウンローダー | 単一バイナリCLIとDocker、AVIF→JPEG変換、EPUB/PDF/CBZ生成、595サイト組み込み | アプリ内リーダー機能なし、Windows版未署名 | 電子書籍リーダー用に綺麗なEPUB/CBZ/PDFを作りたい場合、CLIやDockerで自動収集したい場合 |
| **HakuNeko** | 歴史あるオープンソースのデスクトップ漫画・アニメダウンローダー | 1,200以上の豊富な組み込みコネクタ、動画サイトにも対応 | Electronベースでやや重い、CLI/自動バッチ運用には不向き | よりマイナーなサイトを含め、GUIから手軽にローカル保存したい場合 |
| **Mihon** | Tachiyomiの後継となるAndroid向け定番漫画リーダー | 最高のモバイル閲覧UX、進捗トラッキング（AniList等）、拡張リポジトリ対応 | Android専用でPC/CLI運用やEPUB変換には非対応 | Androidスマホ・タブレットでそのまま快適に漫画を読みたい場合 |
| **Suwayomi** | Mihon互換拡張をPC/サーバー上で動かすWebサーバー型クライアント | Mihonバックアップ互換、ブラウザ閲覧、OPDSによる端末連携 | 常駐サーバー構成が必要でセットアップがやや複雑、大量DL時の負荷 | PCブラウザで読みたい場合や、AndroidのMihonライブラリと同期したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Manga Downloaderは、「Web上の漫画・コミックをオフラインで快適に読むためのファイル（CBZ/CBR/EPUB/PDF）へ確実に変換・管理する」という目的に特化した、極めて完成度の高いオープンソースツールです。Go言語による軽量な単一バイナリとWails製デスクトップアプリの両立、AVIF/WebPのJPEG自動変換による電子書籍リーダー互換性の確保、そして `series.yaml` を共有するライブラリ差分更新機能により、従来のダウンローダーが抱えていた「設定の煩雑さ」「E-Ink端末での表示不具合」「自動化のしにくさ」を見事に解決しています。
* **推奨されるチームやプロジェクト**:
  * Kindle・Kobo・KOReaderなどの電子書籍リーダーで漫画をオフライン管理したい個人ユーザー、KomgaやKavitaなどのセルフホスト型コミックライブラリをDockerで自動更新したいエンジニア・ホビイストに強く推奨できます。
* **選択時のポイント**:
  * 「スマホ上でそのまま読む」のが主目的であれば **Mihon**、「PCブラウザ上でサーバー型のライブラリとして読む」なら **Suwayomi** が適しています。一方、**「電子書籍リーダーに最適なEPUB/PDF/CBZを生成したい」「CLIやDockerで新着話だけを軽量に自動収集したい」** という要件においては、Manga Downloaderが最有力かつ最もモダンな選択肢となります。
