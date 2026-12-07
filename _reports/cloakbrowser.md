---
title: CloakBrowser 調査レポート
tool_name: CloakBrowser
tool_reading: クロークブラウザ
category: ヘッドレスブラウザ/ブラウザ基盤
developer: CloakHQ
official_site: https://cloakbrowser.dev/
date: '2026-12-07'
last_updated: '2026-12-07'
tags:
  - 自動化
  - オープンソース
  - 開発者ツール
  - エージェント
  - テスト自動化
description: C++ソースレベルで108箇所のフィンガープリントパッチを適用したステルスChromiumバイナリと、Playwright/Puppeteerドロップイン互換のラッパーを提供するブラウザ自動化ツール。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - スクレイピングエンジニア
    - AIエージェント開発者
  latest_highlight: 2026年12月にv0.8.0をリリースし、Chromium 158ベースへの移行と108のC++ソースレベルパッチ、.NET 8クライアントに対応
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 8
      reason: JavaScriptインジェクションではなくC++ソースレベルでの108箇所のパッチにより、Cloudflare TurnstileやreCAPTCHA v3（スコア0.9）などの高度なボット検知を高確率で回避できる
    - point: 5
      reason: Playwright・Puppeteerとドロップイン互換のAPI（Python、JavaScript/TypeScript、.NET）を提供し、既存コードのインポート行変更のみで導入可能
    - point: 4
      reason: humanize=TrueによるFittsの法則に基づくマウス移動・タイピング揺らぎ・スクロールの人間らしい振る舞いの自動模倣と、プロキシIPからのGeoIP自動設定に対応
    - point: 4
      reason: 2026年2月の公開からわずか10ヶ月でGitHubスター35,000超を獲得し、週次〜隔週ペースの活発なバイナリ・ラッパー更新が継続している
  minus_points:
    - point: -3
      reason: 公式ドキュメントやUI、サポートが英語のみであり、日本語の公式情報は提供されていない
    - point: -3
      reason: ラッパーはMITライセンスのOSSである一方、カスタムChromiumバイナリ自体はソース非公開のプロプライエタリライセンス（無料利用にもメール登録によるライセンスキーが必要）
  summary: C++ソースレベル改変による圧倒的なボット検知回避性能とPlaywright完全互換の使いやすさを両立したステルスブラウザ基盤。バイナリの透明性要件に留意しつつ、スクレイピングやAIエージェント実行環境として極めて有力な選択肢。
links:
  github: https://github.com/CloakHQ/CloakBrowser
relationships:
  related_tools:
    - Playwright
    - Browserbase
    - Selenium
    - Scrapling
    - Browser Harness
---

# **CloakBrowser 調査レポート**

## **1. 基本情報**

* **ツール名**: CloakBrowser
* **ツールの読み方**: クロークブラウザ
* **開発元**: CloakHQ
* **公式サイト**: [https://cloakbrowser.dev/](https://cloakbrowser.dev/)
* **関連リンク**:
  * GitHub: [https://github.com/CloakHQ/CloakBrowser](https://github.com/CloakHQ/CloakBrowser)
  * ドキュメント（CloakBrowser Manager）: [https://cloakbrowser.dev/manager](https://cloakbrowser.dev/manager)
  * レビューサイト: [Trustpilot](https://www.trustpilot.com/review/cloakbrowser.dev) | [Capterra](https://www.capterra.com/p/10035275/CloakBrowser/) | [SourceForge](https://sourceforge.net/projects/cloakbrowser.mirror/)
* **カテゴリ**: ブラウザ操作エージェント
* **概要**: CloakBrowserは、Webスクレイピング、QA自動化、AIブラウザエージェント向けに開発されたステルス仕様のChromiumベースブラウザ自動化ツールである。従来のJavaScriptインジェクションや起動フラグによる回避手法とは異なり、ChromiumのC++ソースコードレベルで108箇所のフィンガープリント改変パッチを適用してコンパイルされており、Cloudflare TurnstileやreCAPTCHA v3などの高度なボット検知を自然な通常ブラウザとして通過できる。また、Python・JavaScript/TypeScript・.NET向けのラッパーはPlaywrightおよびPuppeteerとドロップイン互換のAPIを備えており、既存コードのインポート行を書き換えるだけで導入できる。

## **2. 目的と主な利用シーン**

* **解決する課題**: 標準のPlaywrightやPuppeteer、あるいは`playwright-stealth`や`undetected-chromedriver`のようなJavaScript注入・設定フラグベースのステルスプラグインは、Chromiumのバージョンアップのたびに動作が破綻しやすく、またパッチ自体の痕跡（`navigator.webdriver`、CDPリーク、Canvas/WebGLの不整合、TLS/JA4フィンガープリントの不一致など）が最新のアンチボットシステムに見破られる課題を抱えている。CloakBrowserは、ブラウザバイナリ自体をC++レベルで再構築し、さらに人間らしい操作タイミングを再現することで、この根本課題を解決する。
* **想定利用者**: Webスクレイピング・データ収集エンジニア、AIブラウザエージェント開発者、E2Eテスト・QAエンジニア、複数アカウントのローカル隔離運用を行うマーケティング・ブランド検証担当者。
* **利用シーン**:
  * **高度なボット対策が施されたWebサイトからのデータ収集**: Cloudflare Turnstile、DataDome、FingerprintJS、reCAPTCHA v3などが導入された公開Webページからのマーケットインテリジェンス・価格監視データの取得。
  * **AIブラウザエージェントの実行基盤**: `browser-use`、`Crawl4AI`、`Scrapling`、`Stagehand`、`LangChain`などのAIエージェントフレームワークにCDP（Chrome DevTools Protocol）経由で接続し、自律的なWeb操作を実行。
  * **ローカル完結型のマルチプロファイル運用（CloakBrowser Manager）**: 各プロファイルごとに独立したフィンガープリント・GPUシグナル・プロキシ・Cookieを保持し、クラウド依存のない自己ホスト環境でのQA検証や複数セッション管理を実現。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者・自動化スクリプト"]
    A["cloakbrowserをインストールして起動"]
    F["抽出データ・操作結果を取得"]
  end
  subgraph Wrapper["CloakBrowserラッパー (Python/JS/.NET)"]
    B["ライセンスキー検証とバイナリ自動取得"]
    C["GeoIP判定とhumanize操作の注入"]
  end
  subgraph Binary["カスタムChromiumバイナリ (108個のC++パッチ)"]
    D["実ブラウザとしてアクセス・TLS通信"]
  end
  subgraph Target["対象Webサイト・アンチボット検知"]
    E["通常ブラウザと判定しページ応答"]
  end
  A --> B
  B -->|"Ed25519署名検証済みバイナリを起動"| C
  C -->|"人間の操作曲線・プロキシ適用"| D
  D -->|"正常なJA4・フィンガープリント"| E
  E -->|"ブロックなしでHTML返却"| F
```

* **代表的な流れ**: 開発者がPlaywright互換APIで `launch()` を呼び出すと、ラッパーがライセンスキーの検証と署名済みステルスChromiumバイナリの取得（初回のみ）を行い、必要に応じてGeoIPによるタイムゾーン・ロケール設定および `humanize` 操作ラッパーを適用してカスタムChromiumを起動する。バイナリはC++レベルの自然なフィンガープリントとTLS特性で対象サイトへアクセスするため、アンチボット検知を刺激せずにコンテンツを取得できる。

## **3. 主要機能**

* **108箇所のC++ソースレベル・フィンガープリントパッチ**: Canvas、WebGLレンダラー、WebGPUアダプター、AudioContext、フォント列挙・メトリクス、GPUベンダー/レンダラー、ハードウェア並行数、デバイスメモリ、Screenプロパティ、WebRTC IPマスキング、ネットワークタイミング、TLS（JA3/JA4/Akamai）、自動化シグナル（`navigator.webdriver` 等）をChromiumバイナリ内部でネイティブに改変する。
* **Playwright / Puppeteer ドロップイン互換API**: Python（同期・非同期）、JavaScript/TypeScript（Node.js 22.12+）、.NET 8（C#）向けに、既存のPlaywrightおよびPuppeteerと同一シグネチャの `launch()`、`launch_context()`、`launch_persistent_context()` などを提供する。
* **人間らしい操作エミュレーション（`humanize=True`）**: Fittsの法則に基づくベジェ曲線でのマウス移動（オーバーシュートと補正を含む）、思考ポーズや4%程度の自然なタイプミス・自己修正を含むキーボード入力、プラットフォームごとのマウスホイールノッチ単位のスクロール物理を1フラグで自動適用する。
* **プロキシ連携とGeoIP自動同期（`geoip=True`）**: HTTPプロキシ（インライン認証対応）およびSOCKS5プロキシ（QUIC/HTTP3のUDP ASSOCIATEトンネリング対応）をネイティブサポートし、出口IPからタイムゾーン・ロケール・言語・WebRTC ICE候補IPを自動一致させる。
* **永続化プロファイルと拡張機能ロード**: `launch_persistent_context()` によりCookieやlocalStorage、キャッシュを保持し、プロファイルごとの固定シード値（`.cloakbrowser-seed`）で同一性を維持しつつ、Chrome拡張機能（`extension_paths`）の読み込みにも対応する。
* **CDPサーバーモード（`cloakserve`）**: リモートからWebSocket/CDP経由で接続可能なサーバーモードを備え、Docker環境や `browser-use`・`Scrapling` などの外部AIエージェントフレームワークからの接続を容易にする。
* **CloakBrowser Manager（GUIマルチプロファイル管理）**: Windows・macOS・Linux（Docker）向けに、コード不要で無制限の隔離プロファイルを作成・管理できるセルフホスト型GUIアプリを提供する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの「軽量OSSラッパー ＋ カスタムコンパイル済みChromiumバイナリ」による2層構造（さらに管理用途として自己ホスト型GUIアプリやリモートCDPサーバー構成も選択可能）。利用者のインフラ（ローカルPC、VPS、Dockerコンテナ、AWS Lambda等）上で完結して動作するため、セッションデータやCookie、認証情報が第三者クラウドへ送信されない。

```mermaid
flowchart TB
  subgraph ClientApp["利用者アプリケーション / AIエージェント"]
    Code["Playwright / Puppeteer スクリプト"]
    Agent["AIエージェント (browser-use / Crawl4AI等)"]
  end
  subgraph WrapperLayer["CloakBrowser ラッパー層 (MIT OSS)"]
    API["互換API & humanizeエンジン"]
    CLI["CLI & バイナリ検証 (Ed25519署名チェック)"]
    Geo["GeoIP / WebRTC IP自動解決"]
  end
  subgraph EngineLayer["カスタムChromiumバイナリ (Proprietary)"]
    CDP["CDP入力・自動化リーク除去"]
    Patches["108箇所のC++パッチ (Canvas/WebGL/Audio/TLS)"]
  end
  Code --> API
  Agent -->|"WebSocket / CDP"| CDP
  API --> CLI
  API --> Geo
  API -->|"stealth起動フラグ注入"| CDP
  CDP --> Patches
  Patches -->|"通常ブラウザと同等の通信"| TargetSite["対象Webサイト"]
```

* **主要コンポーネントとデータフロー**:
  1. **ラッパーパッケージ（Python / JS / .NET）**: 起動時にライセンスキー（環境変数 `CLOAKBROWSER_LICENSE_KEY` または `~/.cloakbrowser/license.key`）を確認し、プラットフォームに対応する最新Stableバイナリ（約200MB）をダウンロードしてローカルにキャッシュする。
  2. **ステルスドライバ制御**: Playwright/Puppeteerとブラウザ間のCDP通信における自動化痕跡を除去し、`humanize=True` 指定時にはページ操作メソッド（`click`、`fill`、`type`、`select_option` 等）をフックして人間的なタイミングのCDPイベントへ変換する。
  3. **カスタムChromiumエンジン**: 起動時にランダム（または永続化された）フィンガープリントシードを読み込み、ハードウェア・グラフィックス・ネットワークスタックの応答を一貫した実機プロファイルとして生成する。
* **特筆すべき要素技術**:
  * **Ed25519署名検証とSigstore連携**: バイナリ展開前にピン留めされたEd25519公開鍵でチェックサム署名を検証し、GitHub AttestationやCosign（Dockerイメージ）によるサプライチェーン検証にも対応している。
  * **WindowsネイティブGPUパススルー**: v0.8.0以降、Windows環境ではGPU値を偽装するのではなく実ハードウェアの値を自然に通すことで整合性を高めている。
  * **プロキシシグナル除去**: ネットワーク層のDNS/接続/SSLタイミングのゼロ化や `Proxy-Connection` ヘッダリークの除去をバイナリレベルで実装している。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応OS**: Linux（x64 / ARM64）、Windows（x64）、macOS（Apple Silicon / Intel）
  * **ランタイム**: Python（`playwright>=1.53,<1.66`）、Node.js 22.12以上、.NET 8、または Docker
  * **アカウント・ライセンスキー**: 無料利用であっても起動にはライセンスキーが必要（クレジットカード登録は不要で、メールアドレス登録のみで即時発行可能）。
* **インストール/導入**:

  ```bash
  # Pythonの場合
  pip install cloakbrowser
  # GeoIP自動判定を使う場合
  pip install 'cloakbrowser[geoip]'

  # Node.js (Playwright) の場合
  npm install cloakbrowser playwright-core

  # Docker で動作確認する場合
  docker run --rm -it cloakhq/cloakbrowser cloaktest
  ```

* **初期設定**:
  1. ターミナルで `python -m cloakbrowser login`（または `npx cloakbrowser login`）を実行するか、[cloakbrowser.dev/free](https://cloakbrowser.dev/free) からメールアドレスで無料ライセンスキーを取得する。
  2. CI/CDやDockerなど非対話環境では、環境変数 `CLOAKBROWSER_LICENSE_KEY=<YOUR_LICENSE_KEY>` を設定する。
  3. `python -m cloakbrowser install` で事前に約200MBのバイナリをダウンロードし、`python -m cloakbrowser info` で依存ライブラリやフォント環境を診断する。
* **クイックスタート**:

  ```python
  from cloakbrowser import launch

  browser = launch(
      proxy="http://user:pass@residential-proxy:port",
      geoip=True,
      headless=False,
      humanize=True,
  )
  page = browser.new_page()
  page.goto("https://example.com")
  print(page.title())
  browser.close()
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なボット検知突破率**: 公式ベンチマーク（Chromium 158時点、50以上の検知サイトで検証）において、標準Playwrightがスコア0.1（ボット判定）となるreCAPTCHA v3で**0.9（人間レベル）**を記録し、Cloudflare Turnstile（非対話・マネージド）、FingerprintJS、BrowserScan（NORMAL 4/4）、deviceandbrowserinfo.com（24/24シグナル通過）をクリアしている。
* **Playwright / Puppeteer からの移行コストが極めて低い**: 専用の独自DSLを学ぶ必要がなく、既存の自動化コードのインポート文を `cloakbrowser` に差し替えるだけでステルス化できる。
* **インフラ主権とデータプライバシーの維持**: クラウド型アンチディテクトブラウザやSaaS型リモートブラウザと異なり、自社のローカル環境・VPS・Docker上で動作するため、機密性の高いCookieや認証情報が外部サーバーを経由しない。
* **OS・言語・AIフレームワークの幅広いサポート**: Linux/Windows/macOSに加え、Python/JS/.NETの3言語とDocker公式イメージを提供しており、`browser-use` や `Scrapling` など最新AIエージェントとも即座に統合できる。

## **7. 弱み・注意点 (Cons)**

* **カスタムChromiumバイナリがクローズドソース**: ラッパー部分はMITライセンスのOSSであるものの、中核である108箇所のC++パッチ済みバイナリ自体はソース非公開のプロプライエタリライセンスで配布されており、セキュリティ要件の厳しい環境ではバイナリ実行に対する透明性懸念が生じる場合がある（Reddit等でも議論されている）。
* **無料利用でもライセンスキーとオンライン認証が必須**: バイナリ起動時にライセンスチェックが行われるため、完全オフライン環境での利用や、登録なしでの使い捨て実行には制約がある（ライセンスチェックがプロキシ配下で失敗する場合はランチャー側へのプロキシ指定が必要）。
* **日本語情報の不足**: 公式サイト、GitHubドキュメント、エラーメッセージ、サポート窓口はいずれも英語のみであり、日本語の公式ドキュメントは提供されていない。
* **CAPTCHA自動解決サービスやプロキシ自体は非搭載**: あくまで「不自然なチャレンジを発生させない」ブラウザエンジンであり、住宅用（レジデンシャル）プロキシやプロキシローテーションは利用者側で用意する必要がある。

## **8. 料金プラン**

すべてのプランで最新のステルスChromiumバイナリ（v158系）と主要機能が利用可能であり、料金は**同時実行セッション数（Concurrency）**に応じて課金される体系となっている。

| プラン名 | 料金（プロモ価格 / 通常価格） | 同時実行セッション数 | 主な特徴 |
|---------|------|------|---------|
| **Free** | 無料 | 1セッション | 最新バイナリ利用可、メールアドレス登録のみ（クレカ不要） |
| **Solo** | $19/月（通常 $29/月） | 5セッション | Linux/Windows/macOS、Python/JS/.NET、`humanize=True`、サポート付帯 |
| **Team** | $49/月（通常 $79/月） | 20セッション | 最も人気のプラン。チーム向け中規模並列実行、ハンズオンサポート |
| **Business** | $199/月（通常 $249/月） | 200セッション | 大規模自動化・スクレイピング向け、優先サポート |
| **Scale** | $499/月（通常 $699/月） | 2,000セッション | 高並列フリート向け、優先サポート（追加キーで拡張可、Enterprise相談可） |

* **課金体系**: 月額サブスクリプション制（同時稼働セッション数による課金）。このほか、クラウドホスト型の「CloakBrowser Cloud」、従量制プリペイド時間パッケージ、第三者向けSaaS組込み用の「OEM/SaaSライセンス」も個別見積りで提供されている。
* **無料トライアル**: Freeプラン（1同時セッション）として恒久的に無料キーが発行される（期間制限なし。ただし1人1キー制限があり、複数無料キーの量産はアカウント停止対象）。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト上では、個人開発者（Solopreneurs）からスタートアップ、大企業まで幅広いプロジェクトで利用されていると記載されているが、具体的な導入企業名のケーススタディ公開は限定的である。コミュニティの声としては、プロキシサービスやデータ収集企業（ScrapeOpsによるAMA開催、Supersocksによる検証事例、rise.ai関係者やThreat-intel分野のエンジニアによる利用言及など）での活用が紹介されている。
* **導入事例**:
  * フランスの中古GPU出品ページ3,400件以上を数日間にわたり2周スクレイピングし、CAPTCHAチャレンジ発生ゼロで完了した事例。
  * LLMベースのAIエージェント（`browser-use`、AWS Lambda環境、CLIツール `snitchmd` 等）のステルス実行基盤としての組み込み事例。
* **対象業界**: Webスクレイピング・マーケットインテリジェンス、AIエージェント開発、デジタルマーケティング・ブランド保護検証、QA・セキュリティ調査分野。

## **10. サポート体制**

* **ドキュメント**: GitHubのREADME（APIリファレンス、Docker/CDP設定、トラブルシューティング、フレームワーク統合サンプル）および公式サイト（[https://cloakbrowser.dev/](https://cloakbrowser.dev/)）に英語で体系的に整備されている。
* **コミュニティ**: GitHub Issues（バグ報告・機能要望）、GitHubリポジトリ（スター数35,000超、活発なPR・コントリビューション）、XやReddit（r/webscraping等）での情報交換が行われている。
* **公式サポート**: メール窓口（`cloakhq@pm.me`）にて対応（英語）。有料プラン（Solo/Team）ではハンズオンサポート、Business/Scaleプランでは優先サポートが提供され、対象サイトの仕様変更に伴うバイナリ修正にも迅速に対応する方針を掲げている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: PlaywrightおよびPuppeteerの標準APIをそのまま公開するほか、CloakBrowser固有のCLI（`login`, `install`, `info`, `update`, `clear-cache`）およびCDPサーバーモード（`cloakserve`）を提供する。
* **外部サービス連携**:
  * **AIブラウザエージェント**: `browser-use`、`Crawl4AI`、`Stagehand`、`LangChain`、`agent-browser`、`Claude computer use`
  * **スクレイピング・自動化基盤**: `Playwright`、`Puppeteer`、`Selenium`、`Scrapling`（`StealthyFetcher`）
  * **インフラ・デプロイ**: Docker / Docker Compose、AWS Lambda（コールドスタート対策対応）、各種HTTP/SOCKS5レジデンシャルプロキシ

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python (Playwright)** | ◎ | 公式パッケージ（PyPI）提供、同期/非同期両対応、`geoip`拡張あり | Playwrightバージョン上限（`>=1.53,<1.66`）の確認が必要 |
| **Node.js / TypeScript** | ◎ | 公式npmパッケージ提供、Playwright/Puppeteer両対応、型定義完備 | v0.8.0以降はNode.js 22.12以上が必須（PuppeteerはreCAPTCHA EnterpriseでCDP制約あり） |
| **.NET / C#** | ◯ | NuGetパッケージ（`CloakBrowser`）として公式展開、`Humanize`等も対応 | Microsoft.Playwrightの特定バージョン範囲（`[1.64.1,1.65)`）に依存 |
| **Docker / Linux VPS** | ◎ | 公式Dockerイメージと`cloakserve`（CDPサーバーモード）を提供 | 高度なアンチボット突破にはXvfb等によるHeadedモード運用が必要な場合あり |

## **12. セキュリティとコンプライアンス**

* **認証**: バイナリ利用時のライセンスキー認証（環境変数またはローカルの `~/.cloakbrowser/license.key` に保存）。ラッパーコードはバイナリ取得時にピン留めされたEd25519署名によるチェックサム検証を自動実行し、GitHubリリースではGPG署名およびSigstore（`gh attestation verify` / `cosign verify`）によるサプライチェーン検証をサポートしている。
* **データ管理**: ブラウザの実行自体は利用者のローカル環境または自社インフラ内で完結するため、閲覧ページの内容・Cookie・認証情報がCloakHQのサーバーへ送信されることはない。ただし、プロキシ環境での `geoip=True` 利用時は、出口IP解決のために外部IP確認サービス（ipify.org等）へHTTPリクエストが行われる。
* **準拠規格**: 公式サイトおよびリポジトリにおいて、ISO27001やSOC2などの第三者認証取得に関する記載は公開されていない。確認が必要な場合は開発元へ直接問い合わせが必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 開発者向けライブラリとしては「インポート行を1行変更するだけ」という極めて直感的なDX（開発者体験）を実現している。また、非エンジニアやアカウント運用者向けにはGUIアプリの「CloakBrowser Manager」が用意されており、視覚的にプロファイルの作成・プロキシ設定・起動を完結できる。
* **学習コスト**: PlaywrightやPuppeteerの経験がある開発者であれば学習コストはほぼゼロに近い。一方で、DataDomeやKasada、Akamaiといった極めて厳しいアンチボットシステムを突破するには、レジデンシャルプロキシの選定、Headedモード（Xvfb）の構築、適切な待機処理など、ステルス自動化特有のノウハウが求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **レジデンシャルプロキシ＋`geoip=True`＋`humanize=True`の組み合わせ**: データセンターIPではなく住宅用プロキシを用い、IPアドレスとタイムゾーン・ロケール・WebRTC IPを自動同期させ、さらに人間らしいマウス・キーボード操作を有効化することで検知率を最小化する。
  * **`launch_persistent_context()` による信頼スコア育成**: 使い捨てセッションではなく、Cookieや閲覧履歴を蓄積させた永続プロファイル（`.cloakbrowser-seed` によりフィンガープリントも固定）を用いることで、初回訪問時の厳しいチャレンジを回避する。
  * **Headedモード（またはLinux上のXvfb）の活用**: ヘッドレス環境自体を検知する高度なサイトに対しては、`headless=False` で起動する。
* **陥りやすい罠 (Antipatterns)**:
  * **Playwrightの `page.request` / `context.request` の直接利用**: ブラウザに設定されたSOCKS5や認証付きHTTPプロキシを経由せず、実行マシンの実IPから直接リクエストが飛んでしまうため、APIリクエストも `page.evaluate("url => fetch(url)...")` のようにブラウザページ経由で行うべきである。
  * **同期Pythonスクリプトでの長い `time.sleep()`**: v0.7.3で改善されたものの、イベントループをブロックする待機処理はチャレンジページの検証タイムアウトを引き起こす原因となるため、短いステップでの非ブロッキング待機が推奨される。
  * **無料キーの複数取得（キーファーミング）**: 1人1キーの規約に違反すると、関連するすべての無料キーが失効される。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Trustpilot、Reddit（r/webscraping）、および公式サイト掲載のコミュニティフィードバック（X / LinkedIn / 技術ブログ）
* **総合評価**: 4.0 / 5.0（Trustpilot、レビュー母数は少数）
* **ポジティブな評価**:
  * 「表面的なJSインジェクションではなく、ChromiumをC++ソースレベルで改変しているため、本物のブラウザと同様に振る舞い、アンチボット検知を安定して通過できる」（LinkedIn・Redditより要約）
  * 「PlaywrightのAPIと完全に互換性があるため、既存のスクレイピングコードやAIエージェントへの組み込みに摩擦がない」（開発者レビューより要約）
  * 「これまでアンチディテクト対策に費やしていた時間を大幅に削減できた」（Xの投稿より要約）
* **ネガティブな評価 / 改善要望**:
  * 「ラッパーはOSSだが、カスタムChromiumバイナリ自体のパッチ内容が非公開（クローズドソース）であるため、本番環境での実行にはセキュリティ面の慎重な検証が必要」（Reddit `r/webscraping` より要約）
  * 「無料利用でもライセンスキー（メール登録）が必要になった点について、完全なキーレスOSS利用を望む声がある」（GitHub FAQおよびコミュニティ議論より要約）
  * 「長期稼働するAIエージェントでは、シード値やノイズ設定などデフォルトからの細かな調整が必要になるケースがある」（技術レビューより要約）
* **特徴的なユースケース**:
  * FirefoxベースのCamoufoxでは対応が難しい「Chromium + CDPネイティブ接続」を要求するAIエージェント（`browser-use` 等）の実行エンジンとしての採用。

## **16. 直近半年のアップデート情報**

* **2026-12-05**: **v0.8.0 リリース** — JSラッパーの必須要件をNode.js 22.12以上に引き上げ、`launch_context()` 等の `viewport` エミュレーションオプションを廃止してウィンドウ最大化追従をデフォルト化。`tar` 依存をv8へ更新しセキュリティ修正を適用。
* **2026-12-03**: **v0.7.4 リリース** — プロキシ認証情報に `%` を含む場合のGeoIP/WebRTC IP解決バグ修正、`clear-cache` が保存済みライセンスキーまで削除してしまう問題の修正、`cloakserve` の `--headless=false` および非プロキシ環境でのGeoIP動作を改善。
* **2026-11-30**: **Chromium 158.0.8127.36.1（Pro Stable）リリース** — Linux（x64/ARM64）、Windows（x64）、macOS（Apple Silicon/Intel）の全プラットフォームでChromium 158ベースへ移行し、108箇所のパッチを再構築。
* **2026-11-20**: **v0.7.3 リリース** — Playwright 1.65サポート追加、同期Pythonスクリプトでの `time.sleep()` によるページ検証ハング問題の解消。
* **2026-10-13**: **Chromium 154.0.8037.57.2（Linux Stable）リリース** — Linux環境でのCPU使用率を従来比3〜6分の1に削減するパフォーマンス最適化を実施。
* **2026-10-11**: **v0.6.1 リリース** — `input_value()` や `text_content()` などの要素読み取りメソッドのhumanize対応および `<select>` ドロップダウン選択の人間らしい高速化を実現。

(出典: [GitHub CHANGELOG.md](https://github.com/CloakHQ/CloakBrowser/blob/main/CHANGELOG.md) / [GitHub Releases](https://github.com/CloakHQ/CloakBrowser/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | CloakBrowser | Playwright | Browserbase | Selenium |
|:---:|:---|:---:|:---:|:---:|:---:|
| **ステルス性** | ボット検知回避 | ◎<br><small>108箇所のC++ソースパッチ</small> | ×<br><small>標準では自動化フラグ露出</small> | ◎<br><small>クラウド側でCAPTCHA・ステルス対応</small> | △<br><small>外部プラグイン依存で壊れやすい</small> |
| **ステルス性** | 人間操作の模倣 | ◎<br><small>humanize=Trueを標準搭載</small> | ×<br><small>自作または外部実装が必要</small> | ◯<br><small>API/エージェント経由で補助</small> | ×<br><small>標準機能なし</small> |
| **開発体験** | API互換・学習容易性 | ◎<br><small>Playwright/Puppeteer互換</small> | ◎<br><small>モダンAPIのデファクト標準</small> | ◯<br><small>Playwright/Stagehandで接続</small> | ◯<br><small>多言語対応だが記述が冗長</small> |
| **運用・拡張** | セルフホスト・データ主権 | ◎<br><small>ローカル/自社VPSで完結</small> | ◎<br><small>完全セルフホスト</small> | ×<br><small>クラウドSaaS前提</small> | ◎<br><small>完全セルフホスト</small> |
| **対応範囲** | クロスブラウザ対応 | △<br><small>Chromium専用</small> | ◎<br><small>Chromium / Firefox / WebKit</small> | △<br><small>Chromium中心</small> | ◎<br><small>全主要ブラウザ対応</small> |
| **透明性** | 完全OSS（バイナリ含む） | △<br><small>ラッパーMIT、バイナリ非公開</small> | ◎<br><small>Apache 2.0 完全OSS</small> | △<br><small>インフラはSaaS、StagehandはOSS</small> | ◎<br><small>Apache 2.0 完全OSS</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **CloakBrowser** | C++ソースレベル改変のステルスChromium＋Playwright互換ラッパー | 高い検知回避率、自社インフラ完結、無料キーで最新ビルドを試せる | バイナリが非公開、Chromium専用、日本語情報なし | - |
| **Playwright** | Microsoft製の汎用E2Eテスト・自動化フレームワーク | 完全OSS、高速・安定、クロスブラウザ対応、AIテスト機能充実 | 標準状態ではアンチボット検知に容易にブロックされる | 通常の自社WebアプリのE2Eテストや検知対策のないサイト操作 |
| **Browserbase** | AIエージェント向けのクラウド型ヘッドレスブラウザ基盤 | インフラ管理不要で大規模スケーリング可能、Stagehandとの親和性 | 従量課金コスト、データがクラウド経由になる | サーバー管理をせずクラウド上で即座にAIエージェントをスケールさせたい場合 |
| **Selenium** | 長い歴史を持つW3C WebDriver標準の自動化ツール | Java/Python/C#等あらゆる言語とレガシーブラウザに対応 | 実行速度やステルス性でモダンツールに劣る | 既存のSelenium資産の維持や、WebDriver規格準拠が必須のテスト環境 |

## **18. 総評**

* **総合的な評価**:
  * CloakBrowserは、従来のJavaScript注入型ステルスプラグインが抱えていた「Chromium更新による陳腐化」と「検知回避の不安定さ」を、C++ソースコードレベルでのバイナリ改変というアプローチで解決した実用性の高いツールである。PlaywrightおよびPuppeteerとドロップイン互換のAPIを維持しつつ、人間らしい操作エミュレーション（`humanize=True`）やGeoIP同期を標準装備している点が高く評価できる。一方で、中核となるカスタムバイナリがプロプライエタリライセンス（ソース非公開）である点と、無料利用時でもライセンスキー認証が求められる点については、導入組織のセキュリティポリシーと照らし合わせて事前評価を行う必要がある。
* **推奨されるチームやプロジェクト**:
  * Cloudflare TurnstileやreCAPTCHA v3などの高度なボット検知が導入されたサイトを対象とするデータ収集・マーケットインテリジェンスチーム。
  * `browser-use` や `Crawl4AI` などのAIブラウザエージェントを自社インフラ上で安定稼働させたい開発チーム。
  * クラウド型アンチディテクトブラウザのコストや情報外部送信を避け、ローカル環境で複数プロファイルを隔離管理したい運用チーム。
* **選択時のポイント**:
  * 自社管理アプリのE2Eテストには標準の **Playwright**、インフラ運用を完全に外部化したい場合は **Browserbase**、自社サーバー・ローカル環境で高度なボット検知回避とデータ主権を両立したい場合は **CloakBrowser** を選択するのが合理的である。
