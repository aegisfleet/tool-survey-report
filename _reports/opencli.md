---
title: OpenCLI 調査レポート
tool_name: OpenCLI
tool_reading: オープンシーエルアイ
category: ブラウザ操作エージェント
developer: jackwener (オープンソースコミュニティ)
official_site: https://opencli.info/
date: '2026-12-07'
last_updated: '2026-12-07'
tags:
  - オープンソース
  - エージェント
  - 開発者ツール
  - 自動化
  - CLI
description: ログイン済みのChromeセッションを再利用し、あらゆるWebサイトをAIエージェント向けの決定論的CLIや汎用ブラウザ操作コマンドへ変換するオープンソースツール
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - AIエージェント開発者
    - 自動化エンジニア
  latest_highlight: 2026年11月にv2.0.3をリリースし、ループバック接続の改善やネイティブキーボード入力・アイドルウィンドウ復旧を強化
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 8
      reason: 汎用ブラウザ操作プリミティブと100以上の決定論的サイトアダプターを両立し、AIエージェントのトークン消費を大幅に削減
    - point: 5
      reason: Apache-2.0ライセンスの完全無料OSSであり、ツール自体にLLM推論を内蔵せずAPIコストゼロで動作
    - point: 5
      reason: 2026年3月の公開以降v2.0.3まで急速に進化し、GitHubスター31,900超を獲得する活発な開発体制
    - point: 3
      reason: 既存のChromeログインセッションをそのまま再利用でき、認証設定やボット検知回避の負担を軽減
  minus_points:
    - point: -4
      reason: 公式ドキュメントやUI・エラー出力が英語・中国語中心であり、日本語対応が限定的
    - point: -3
      reason: ローカルデーモン（ポート19825）に組み込み認証がなく、ネットワーク公開時のセキュリティ管理に注意が必要
    - point: -2
      reason: 対象サイトのDOM/API変更に伴うアダプターのメンテナンス依存と、Chrome拡張機能の事前導入が必要
  summary: ログイン済みChromeの再利用と決定論的CLIの両立により、AIエージェントのWeb操作を高速かつ低コストに実現する有力なオープンソース基盤
links:
  github: https://github.com/jackwener/opencli
relationships:
  related_tools:
    - Playwright CLI
    - Browser Harness
    - Claude for Chrome
    - CLI-Anything
---

# **OpenCLI 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenCLI
* **ツールの読み方**: オープンシーエルアイ
* **開発元**: jackwener（オープンソースコミュニティ、Apache-2.0ライセンス）
* **公式サイト**: [https://opencli.info/](https://opencli.info/)
* **関連リンク**:
  * GitHub: [https://github.com/jackwener/opencli](https://github.com/jackwener/opencli)
  * リリース一覧: [https://github.com/jackwener/opencli/releases](https://github.com/jackwener/opencli/releases)
  * デスクトップアプリ（OpenCLIApp）: [https://opencli.info/download](https://opencli.info/download)
* **カテゴリ**: ブラウザ操作エージェント
* **概要**: OpenCLIは、ログイン済みのGoogle Chrome/Chromiumセッションを再利用し、AIエージェントや開発者がWebサイトをコマンドラインから操作できるようにするオープンソースのブラウザ自動化CLIです。Twitter/X、Reddit、Hacker News、Bilibili、YouTube、LinkedInなど多数のサイト向け決定論的アダプター（`opencli <site> <command>`）に加え、アダプター不要で任意のWebページを操作できる汎用ブラウザプリミティブ（`opencli browser`）を提供します。Claude CodeやCursorなどのAIコーディングエージェント向けスキルも標準配布されており、スクリーンショットやLLM推論ループに頼らず構造化JSONで高速・低コストにWeb操作を実行できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のAIブラウザエージェント（Browser Use等）は毎ステップでスクリーンショット解析とLLM推論を行うため実行時間が長くトークンコストが高いうえ、ログイン必須サイトでは認証情報の管理やボット検知が障壁となっていました。OpenCLIは「既存のログイン済みChromeセッションの再利用」と「構造化JSONを返す決定論的CLIコマンド」を組み合わせることで、認証の手間とLLMのトークン浪費を同時に解消します。
* **想定利用者**: AIコーディングエージェント（Claude Code、Cursor等）を活用する開発者、Webデータ収集やSNS・業務ツールの定型自動化を構築するエンジニア、独自サイト向けCLIアダプターを開発するコミュニティ開発者。
* **利用シーン**:
  * AIエージェントがユーザーに代わってログイン済みWebサービス（SNS投稿、ニュース収集、ブックマーク取得、フォーム入力など）を自然言語指示から自動操作する
  * cronやCIパイプラインから `opencli hackernews top -f json` や `opencli reddit hot -f json` などの決定論的コマンドを定期実行し、LLMコストゼロで構造化データを取得する
  * 未知のWebサイトを `opencli browser` プリミティブで探索・ネットワーク解析（`network --static`）し、反復利用する操作をカスタムアダプターやプラグインとして再利用可能にする

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["Chromeで対象サイトへログイン"]
    B["AIエージェントまたはCLIへ指示"]
    F["構造化JSONの結果を確認"]
  end
  subgraph Agent["AIエージェント (Claude Code等)"]
    C["スキルを参照しopencliコマンドを実行"]
  end
  subgraph OpenCLI["OpenCLI CLI・ローカルデーモン"]
    D["セッション解決・コマンド実行"]
  end
  subgraph Chrome["Browser Bridge拡張機能・Chrome"]
    E["ログイン済みタブでDOM/API操作を実行"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> D
  D --> C
  C --> F
```

* **代表的な流れ**: ユーザーがあらかじめChromeで対象サイトにログインした状態でAIエージェント（またはターミナル）から指示を出すと、エージェントは `opencli-browser` 等のスキルを参照して `opencli` コマンドを呼び出します。コマンドはローカルデーモン（`localhost:19825`）およびBrowser Bridge拡張機能経由でChrome上のログイン済みタブを操作し、結果を標準化されたJSON（`{"ok": true, "data": ...}`）として返却します。

## **3. 主要機能**

* **ビルトインサイトアダプター**: Twitter/X、Reddit、Hacker News、LinkedIn、YouTube、Claude、Gemini、Gemini Notebook（旧NotebookLM）、Amazon、Bilibili、知乎（Zhihu）、小紅書（Xiaohongshu）など多数のWebサービス向けに事前定義されたコマンドを提供し、1コマンドで構造化データを取得・操作可能。
* **汎用ブラウザプリミティブ（`opencli browser`）**: アダプターが存在しない任意のWebサイトに対しても、`open`、`state`、`click`、`type`、`fill`、`select`、`keys`、`wait`、`extract`、`screenshot`、`network` などのプリミティブで「観察 → 操作 → 観察」のループを実行可能。
* **Chromeログインセッションのリアルタイム再利用**: Browser Bridge拡張機能を通じてローカルChromeのCookie・認証状態をそのまま利用するため、APIキー発行や認証ファイルの保存なしでログイン必須サイトを操作可能。マルチプロファイル（`opencli profile`）の切り替えにも対応。
* **AIエージェント向けスキル統合**: `npx skills add jackwener/opencli` により、`opencli-browser`（汎用操作）、`opencli-adapter-author`（アダプター自動作成）、`opencli-autofix`（破損アダプター修復）、`opencli-usage`（コマンド参照）の各スキルをClaude CodeやCursorへ導入可能。
* **契約ベースJSON出力と終了コード**: すべてのコマンドが標準で `{"ok": true, "data": ...}` 形式（失敗時はエラーコードとヒント付きJSON）を出力し、`-f` オプションで `json` / `table` / `yaml` / `md` / `csv` へ切り替え可能。Unix `sysexits.h` 準拠の終了コード（`0`, `66`, `69`, `75`, `77`, `78`等）によりスクリプトやCIでの分岐が容易。
* **APIディスカバリーとAST静的解析（`network --static`）**: ブラウザで観測したネットワーク通信のキャプチャに加え、読み込まれたJavaScriptをAcorn ASTスキャナーで静的解析し、バックエンドAPIエンドポイントやパラメータ候補を抽出してアダプター開発を支援。
* **プラグイン・カスタムアダプター機構**: `opencli adapter init/check/test` で `~/.opencli/clis/` 配下に独自アダプターを作成できるほか、`opencli plugin install github:user/repo` でコミュニティ製プラグインの導入・管理が可能。
* **ネイティブChrome管理とメディアダウンロード**: `opencli browser chrome call` によるタブ・タブグループ・ウィンドウの直接制御や、X/Bilibili/小紅書/知乎/Pixivなどからのメディア・記事Markdownダウンロード機能（一部動画は `yt-dlp` 連携）を搭載。
* **デスクトップ管理アプリ（OpenCLIApp）**: macOS/Windows向けにOpenCLIランタイムとシステムトレイUIを同梱したデスクトップアプリを提供し、ワンクリック導入・接続診断・セッションキープアライブ・Web→Markdown変換を実現。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのクライアント・デーモン・ブラウザ拡張連携型アーキテクチャ。CLIプロセス（Node.js / Bun）、自動起動するローカルマイクロデーモン（`127.0.0.1:19825`）、Chrome拡張機能（Browser Bridge）、およびリモート/ヘッドレス環境向けのダイレクトCDP（Chrome DevTools Protocol）モードの4層で構成される。

```mermaid
flowchart LR
  subgraph ClientLayer["クライアント・エージェント層"]
    AI["AIエージェント / ユーザー"]
    CLI["opencli CLI (Node.js / Bun)"]
    AI -->|"コマンド実行"| CLI
  end
  subgraph RuntimeLayer["ローカルランタイム層"]
    Daemon["マイクロデーモン (localhost:19825)"]
    Registry["コマンドレジストリ (ビルトイン / プラグイン)"]
    Pipeline["パイプラインエンジン (fetch / browser / intercept)"]
    CLI -->|"レジストリ解決"| Registry
    CLI -->|"パイプライン実行"| Pipeline
    CLI -->|"WebSocket通信"| Daemon
  end
  subgraph BrowserLayer["ブラウザ実行層"]
    Ext["Browser Bridge Chrome拡張機能"]
    Chrome["ログイン済み Chrome / Chromium"]
    DirectCDP["ダイレクトCDP (OPENCLI_CDP_ENDPOINT)"]
    Daemon -->|"WebSocket / Chrome API"| Ext
    Ext -->|"Cookie / DOM / ネットワーク操作"| Chrome
    Pipeline -.->|"ヘッドレス・リモート接続"| DirectCDP
  end
```

* **主要コンポーネントとデータフロー**:
  * **コマンド発見・レジストリ（`src/discovery.ts`, `src/registry.ts`）**: ビルトインアダプター（`clis/`）、ユーザー生成アダプター（`~/.opencli/clis/`）、コミュニティプラグイン（`~/.opencli/plugins/`）を単一のコマンドツリーへ統合し、`opencli list` で公開します。
  * **マイクロデーモン（`src/daemon.ts`）**: 初回のブラウザコマンド実行時にバックグラウンドで自動起動し、`127.0.0.1:19825` でCLIとChrome拡張機能間のWebSocket通信を仲介・維持します。
  * **Browser Bridgeとタブリース管理**: 拡張機能は `OpenCLI Browser` / `OpenCLI Adapter` タブグループを自動化コンテナとして管理し、`--session <name>` ごとにタブリースを割り当てます（アイドル10分で自動解放、または `OPENCLI_CLOSE_OWNED_TAB=1` で即時クローズ）。
  * **4つのアクセス戦略（`public` / `cookie` / `intercept` / `ui`）**: ログイン不要の公開APIはNode.jsからの直接fetch（`public`）で高速処理し、認証や動的描画が必要なサイトはChromeのCookie再利用（`cookie`）、通信インターセプト（`intercept`）、DOM/アクセシビリティツリー操作（`ui`）を使い分けます。
* **特筆すべき要素技術**:
  * **TypeScript + Commander + WebSocket（`ws`） / `undici`**: CLI基盤にCommander、通信に `ws` と `undici` を採用し、軽量・高速なコマンド起動を実現。
  * **コンテンツ抽出・AST解析（`@mozilla/readability`, `turndown`, `acorn`）**: Webページの本文抽出とMarkdown変換にReadabilityとTurndownを、APIディスカバリーのJavaScript静的解析にAcorn ASTパーサーを採用。
  * **SSHリバーストンネルによるリモート実行**: サーバーやCI環境からローカルPCのChromeを安全に操作するため、デーモンを外部公開せず `ssh -R 19825:127.0.0.1:19825` で接続する構成を公式推奨。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**: macOS、Windows、Linux
  * **ランタイム**: Node.js >= 20.18.1（公式インストールガイドではNode.js >= 21.0.0 または Bun >= 1.0 を推奨）
  * **ブラウザ**: Google Chrome または Chromium（対象サイトにログイン済みの状態）
  * **アカウント登録**: OpenCLI自体のアカウント登録・クレジットカード登録は不要
* **インストール/導入**:
  * デスクトップ用途（macOS / Windows）では [opencli.info/download](https://opencli.info/download) から **OpenCLIApp** をダウンロードする方法が推奨されています。CLI単体・サーバー・CI用途ではnpmでインストールします。

  ```bash
  # 1. OpenCLIのグローバルインストール
  npm install -g @jackwener/opencli

  # 2. AIエージェント向けスキルの導入（Claude Code / Cursor等）
  npx skills add jackwener/opencli
  ```

* **初期設定**:
  1. [Chrome Web Store](https://chromewebstore.google.com/detail/opencli/ildkmabpimmkaediidaifkhjpohdnifk) から **OpenCLI** 拡張機能（Browser Bridge）をインストールして有効化します（GitHub Releasesのzipから手動読み込みも可能）。
  2. 複数のChromeプロファイルを使用している場合は、`opencli profile list` と `opencli profile use <alias>` で接続先プロファイルを設定します。
* **クイックスタート**:

  ```bash
  # 接続状態・環境診断
  opencli doctor

  # 利用可能なコマンド一覧の確認
  opencli list --site hackernews

  # ビルトインアダプターの実行例（JSON出力）
  opencli hackernews top --limit 5

  # アダプターなしの汎用ブラウザ操作ループ
  opencli browser --session research open https://example.com
  opencli browser --session research state
  opencli browser --session research extract
  opencli browser --session research close
  ```

## **6. 特徴・強み (Pros)**

* **既存Chromeセッションのシームレスな再利用**: 普段利用しているChromeのログイン状態をそのまま引き継げるため、OAuth設定・APIキー取得・Cookie手動抽出が不要で、2FAやボット検知のあるサイトでも安定して動作しやすいです。
* **汎用操作と決定論的アダプターのハイブリッド**: 未知のサイトには `opencli browser` プリミティブで即座に対応し、定型化したワークフローはJS/YAMLアダプターとしてパッケージ化できるため、探索性と本番運用の信頼性を両立できます。
* **圧倒的なトークン効率と実行速度**: ビルトインアダプターはLLM推論を一切介さず数秒で構造化JSONを返すため、スクリーンショットベースの自律ブラウザエージェントと比較してトークン消費とレイテンシを大幅に削減できます。
* **AIエージェントとの高い親和性**: 標準化されたJSONエンベロープ、Unix準拠の終了コード、専用スキル群（`opencli-browser`、`opencli-adapter-author` 等）により、Claude CodeやCursorなどのコーディングエージェントから直感的に組み込めます。
* **活発なOSSエコシステム**: Apache-2.0ライセンスで公開されており、GitHubスター31,900超・多数のコミュニティプラグイン・デスクトップアプリ（OpenCLIApp）までエコシステムが急速に拡大しています。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の不足**: 公式ドキュメント・CLIヘルプ・エラーメッセージは英語および中国語が中心で、日本語UIや日本語公式ドキュメントは提供されていません。またビルトインアダプターもグローバル系（X/Reddit/HN等）と中国系プラットフォーム（Bilibili/小紅書/知乎等）が中心です。
* **ローカルデーモン（ポート19825）のセキュリティ管理**: デーモンのWebSocketプロトコルには組み込み認証がないため、誤って外部ネットワークへポート公開するとログイン済みセッションのCookieやタブ操作権限が第三者に渡るリスクがあります（必ずローカルホスト限定またはSSHリバーストンネルでの運用が必要）。
* **サイト変更によるアダプターの破損リスク**: 対象WebサイトのDOM構造や内部API仕様が変更されるとビルトインアダプターが動作しなくなる場合があり、コミュニティの修正や `opencli-autofix` による修復が必要になります。
* **事前セットアップとバックグラウンドタブの制約**: Chrome拡張機能の導入とChrome起動が前提となるほか、ネイティブクリック/キー入力アクションは対象タブが可視状態（`visibilityState === 'visible'`）である必要があり、最小化・背面ウィンドウでは失敗する制約があります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OpenCLI（OSS / npm / OpenCLIApp）** | 無料 | Apache-2.0ライセンス。全ビルトインアダプター、汎用ブラウザ操作、プラグイン機能、OpenCLIAppを制限なく利用可能 |

* **課金体系**: 完全無料のオープンソースソフトウェア（ツール自体の利用料・実行回数制限・API課金は一切なし）。ただし、OpenCLIを呼び出す外部のAIエージェント（Claude CodeやCursor等）を利用する場合は、そのAIモデル側のAPI・サブスクリプション費用が別途発生します。
* **無料トライアル**: 全機能が恒久的に無料のためトライアル制限はありません。

## **9. 導入実績・事例**

* **導入企業**: 特定の商用導入企業名の公式公開事例はありませんが、オープンソース開発者やAIエージェント構築コミュニティを中心に広く採用されています。
* **導入事例**: Claude CodeやCursorと連携したSNS情報収集・投稿自動化、EC・トレンドサイトからの定期データパイプライン構築、OpenClaw等の自律エージェント基盤のブラウザ実行バックエンドとしての活用が報告されています。コミュニティからも `opencli-plugin-albato` や `opencli-plugin-x-article-publisher` などの実用プラグインが多数公開されています。
* **対象業界**: ソフトウェア開発、AIエージェント開発、マーケティング/SNS運用、データエンジニアリング分野の個人開発者〜テックチーム。

## **10. サポート体制**

* **ドキュメント**: 公式サイト（[https://opencli.info/](https://opencli.info/)）およびGitHubリポジトリ内の `docs/` 配下にVitePress製の英語・中国語ドキュメント（Quick Start、Browser Bridge、Comparison、Architecture、Remote Orchestration、Plugins等）が充実しています。日本語ドキュメントは未提供です。
* **コミュニティ**: GitHub Issues / Discussions / Pull Requests（[https://github.com/jackwener/opencli](https://github.com/jackwener/opencli)）を中心に非常に活発なコミュニティが形成されており、アダプターの追加・修復やプラグイン公開が行われています。
* **公式サポート**: オープンソースプロジェクトのため有償のエンタープライズ公式サポート窓口（電話・SLA付きチャット等）は提供されておらず、GitHubを通じたコミュニティベースのサポート（英語・中国語）となります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / SDK**: Node.js / TypeScript向けのプログラマブルエクスポート（`@jackwener/opencli/registry`, `pipeline`, `browser/cdp`, `browser/page` 等）およびCLIのJSON出力契約（`{"ok": true, "data": ...}`）を提供。
* **外部サービス連携**:
  * **AIコーディングエージェント**: Claude Code、Cursor、OpenClaw等（`skills` パッケージ経由で統合）
  * **ビルトイン対応プラットフォーム**: Twitter/X、Reddit、Hacker News、LinkedIn、YouTube、Amazon、Upwork、Claude、Gemini、Gemini Notebook、Midjourney、Bilibili、知乎、小紅書、豆瓣、Pixiv等
  * **コミュニティプラグイン**: Albato、GitHub Trending、高徳地図（Amap）、Taobao、VK、X Article Publisher等
  * **メディア処理**: `yt-dlp`（動画ダウンロード連携）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Node.js / TypeScript** | ◎ | ネイティブランタイム（Node >= 20.18.1）であり、パッケージのエクスポートやJS/TSアダプターを直接利用可能 | 古いNode.jsバージョンでは起動不可 |
| **Claude Code / Cursor等のAIエージェント** | ◎ | 公式スキル（`npx skills add jackwener/opencli`）が用意されており、即座にブラウザ操作能力を付与可能 | エージェント側のコンテキストにスキル読み込みが必要 |
| **Python / シェルスクリプト / CI** | ◯ | JSON出力（`-f json`）とUnix `sysexits.h` 準拠の終了コードにより `subprocess` やパイプラインから容易に呼び出し可能 | Node.js環境とChrome/CDP接続の用意が必要 |
| **Docker / ヘッドレスサーバー環境** | △ | `OPENCLI_CDP_ENDPOINT` やSSHリバーストンネル（`-R 19825`）でリモートChromeと連携可能 | ローカルChromeセッション再利用が前提のため構成に工夫が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: OpenCLI自体はパスワードやAPIトークンを独自に保存・送信せず、ユーザーのローカルChrome内の既存ログインセッション（Cookie）をBrowser Bridge拡張機能経由でリアルタイムに利用します。ただし、ローカルマイクロデーモン（`127.0.0.1:19825`）のWebSocketプロトコルには組み込みの認証機構が存在しないため、ローカルループバックアドレス以外にバインド・公開しない運用が必須です。
* **データ管理**: すべての処理はローカルマシン上のCLI、デーモン、Chrome拡張機能間で完結し、OpenCLIの外部クラウドサーバーへ閲覧データや認証情報が送信されることはありません。サイト解析のメタデータはローカルの `~/.opencli/sites/` に保存されます。
* **準拠規格**: オープンソースのローカルCLIツール（Apache-2.0ライセンス）であるため、クラウドSaaS向けのSOC2・ISO27001・ISMAP等の第三者認証は取得していません。企業環境で利用する場合は、各社のOSS利用ポリシーおよび対象Webサイトの利用規約に照らし合わせた評価が必要です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: CLIツールとしては一貫したサブコマンド体系（`opencli <site> <cmd>`、`opencli browser --session <name> <action>`）と標準化されたJSON出力を持ち、人間向けには `-f table` や `-f md` による整形表示、デスクトップユーザー向けにはシステムトレイUIを備えた **OpenCLIApp** が用意されています。
* **学習コスト**: 基本的なビルトインコマンドの実行やAIエージェントへのスキル導入は数分で完了し、学習コストは低いです。一方、新規サイトアダプターの開発（`network --static` によるAPI解析やセッションライフサイクル管理）や、リモートオーケストレーション（SSHリバーストンネル）の構築には中級程度のWeb・ネットワーク知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 定型作業は `opencli browser` で毎回探索せず、まずビルトインアダプターの有無を `opencli list` で確認し、なければ `opencli-adapter-author` スキルで再利用可能なアダプター化する。
  * 複数のタスクを並行実行する場合は `--session <name>` を明示的に分離し、処理完了後は `opencli browser close --session <name>` または `OPENCLI_CLOSE_OWNED_TAB=1` で一時タブをクリーンアップする。
  * レート制限やリスク管理が厳しいサイトでは、`OPENCLI_SITE_SLOTS`（例: `site:1:1500-3000`）を設定して単一スロットかつジッター付き遅延で安全に実行する。
* **陥りやすい罠 (Antipatterns)**:
  * **ポート19825の外部公開**: リモート環境から使う際にデーモンを `frp` 等でパブリックネットワークへ直接公開すると、認証なしで全ログインセッションを操作される重大なセキュリティリスクになるため、必ず `ssh -R 19825:127.0.0.1:19825` 等の安全なトンネルを使う。
  * **古いスナップショット参照の使い回し**: `opencli browser state` で取得した要素番号は画面遷移や再レンダリングで無効になるため、操作後は必ず再度 `state` を取得して最新の参照番号を使う。
  * **非表示タブへのネイティブ入力**: 最小化されたウィンドウや背面タブに対して `click` や `keys` を送ると `COMMAND_EXEC` エラーになるため、必要に応じて `--window foreground` や `tab select` で可視状態にする。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub（`jackwener/opencli`）、Hacker News（Y Combinator）、技術メディア・コミュニティレビュー記事（G2、Capterra、ITreviewにはOSSのCLIツールという性質上、製品ページの登録なし）。
* **総合評価**: 定量的なレビューサイトスコアは未掲載（GitHubスター数: 31,900超、フォーク数: 3,100超と極めて高いコミュニティ支持を獲得）。
* **ポジティブな評価**:
  * 「CLIはAIエージェントにとっての新しい共通言語であり、既存のログイン済みブラウザをそのまま扱える設計が実用的」（Hacker Newsのコメントより要約）
  * 「LLMに毎ステップ画面を読ませるアプローチと比べ、決定論的なCLI契約によってトークン消費と実行時間を劇的に抑えられる」（技術レビュー記事より要約）
  * 「認証の壁やボット対策を乗り越えやすく、Claude CodeやCursorにスキルとして組み込むだけですぐにWeb操作を自動化できる」（コミュニティ評価より要約）
* **ネガティブな評価 / 改善要望**:
  * 「対象サイトのUIやAPIが変わるとアダプターが壊れる可能性があり、継続的なメンテナンスが不可欠」（技術レビュー記事より要約）
  * 「Chrome拡張機能の事前セットアップとChrome起動が必要なため、完全なサーバーレス・ゼロ依存環境には向かない」（コミュニティ指摘より要約）
  * 「アダプターが存在しない複雑なSPAサイト（カスタムドロップダウン等）では、汎用ブラウザ操作の安定性向上がまだ課題になることがある」（公式設計ドキュメント・Issue報告より要約）
* **特徴的なユースケース**:
  * リモートサーバー上の自律エージェント（OpenClaw等）からSSHリバーストンネル経由でローカルPCのChromeを操作し、データセンターIPによるブロックを回避しつつSNS収集やフォーム操作を実行する構成。

## **16. 直近半年のアップデート情報**

* **2026-11-07**: **v2.0.3** リリース — Chrome拡張機能 1.0.27を同梱。Pinduoduo検索やTwitterリストメンバー取得コマンドの追加、ループバックアドレス接続の安定化、要素のオクルージョン検出・完全なネイティブキーボードイベント送信・再起動後のアイドルウィンドウ復旧機能を強化。
* **2026-10-20**: **v2.0.2** リリース — OIDCを用いた検証済みnpmパブリッシュ（Provenance）の修正・安定化。
* **2026-10-19**: **v2.0.1** リリース — Chrome拡張機能 1.0.26を同梱。Douyin単一コンテンツ詳細リーダーを追加し、タブリース作成時の重複ナビゲーション抑止や非表示ページでのネイティブ入力拒否などを修正。
* **2026-10-17**: **v2.0.0** メジャーリリース — エージェント体験を刷新。`--session` オプションの明示化、標準JSONエンベロープ（`{"ok": true, "data": ...}`）への統一、`opencli adapter init/check/test` コマンド群への再編、ネイティブChrome API（`browser chrome`）対応を実施（拡張機能 1.0.25同梱）。
* **2026-08-30**: **v1.8.8** リリース — `undici` の脆弱性対応アップグレード（CVE-2026-13697）およびBilibili固定コメント取得（`--top`）・小紅書スクロール収集の改善。
* **2026-08-23**: **v1.8.7** リリース — 全プラットフォームでのヘッドレスAXスモークテスト・デーモン通信E2Eテストの整備、ログインウォール検出やTwitter記事API処理の堅牢化。
* **2026-07-03**: **v1.8.6** リリース — 各種サイトアダプターの安定性向上とバグ修正。

(出典: [GitHub Releases](https://github.com/jackwener/opencli/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenCLI | Playwright CLI | Browser Harness | Claude for Chrome | CLI-Anything |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 既存Chromeログイン再利用 | ◎<br><small>Browser Bridge拡張機能で直接再利用</small> | △<br><small>プロファイル指定で対応可</small> | △<br><small>CDP接続で対応可</small> | ◎<br><small>Chrome拡張としてログイン共有</small> | ×<br><small>デスクトップアプリCLI化が主</small> |
| **基本機能** | 汎用ブラウザ操作 | ◯<br><small>opencli browserプリミティブ提供</small> | ◎<br><small>Playwright基盤で高精度操作</small> | ◎<br><small>自己修復機能付き軽量CDP操作</small> | ◯<br><small>自然言語指示による自律操作</small> | ×<br><small>ブラウザ特化ではない</small> |
| **独自強み** | 決定論的サイトアダプター | ◎<br><small>100以上のサイト用コマンド内蔵</small> | ×<br><small>汎用コマンド中心</small> | ×<br><small>LLM駆動が前提</small> | ×<br><small>アダプター機構なし</small> | ◯<br><small>ローカルアプリをCLI化</small> |
| **AI連携** | トークン消費効率 | ◎<br><small>アダプター実行時はLLM不要</small> | ◎<br><small>軽量スナップショットで高効率</small> | ◯<br><small>軽量CDPハーネスで最適化</small> | △<br><small>毎ステップAI推論を実行</small> | ◎<br><small>CLI化後は低コスト実行</small> |
| **運用・拡張** | プラグイン・拡張性 | ◎<br><small>JS/YAMLアダプター＆プラグイン</small> | ◯<br><small>スクリプト拡張可</small> | ◯<br><small>Pythonコードで柔軟に拡張</small> | ×<br><small>拡張機能単体完結</small> | ◎<br><small>任意ソフトのハーネス生成</small> |
| **ライセンス・料金** | 無料利用・OSS | ◎<br><small>Apache-2.0完全無料</small> | ◎<br><small>OSS完全無料</small> | ◎<br><small>OSS完全無料</small> | ×<br><small>有料プラン($20/月〜)必須</small> | ◎<br><small>OSS完全無料</small> |
| **非機能要件** | 日本語対応 | △<br><small>英語・中国語中心</small> | ◯<br><small>公式ドキュメント等一部対応</small> | △<br><small>英語中心</small> | ◎<br><small>日本語プロンプト完全対応</small> | △<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenCLI** | ログイン済みChromeを再利用する汎用ブラウザCLI＋決定論的サイトアダプター | 認証不要の即時利用、100以上のサイトアダプターによる高速・ゼロトークン実行 | 日本語ドキュメント不足、デーモン認証なし、サイト変更への追従が必要 | - |
| **Playwright CLI** | Microsoft製のAIコーディングエージェント向け軽量ブラウザ操作CLI | Playwrightの堅牢なブラウザ制御エンジン、E2Eテスト資産との親和性 | サイト固有の定型アダプターを持たない | テスト自動化や高度なSPA操作の正確性を最優先する場合 |
| **Browser Harness** | Browser Use Teamによる自己修復機能付き軽量CDPハーネス | PythonエコシステムでのLLM駆動ブラウザ制御、高い柔軟性 | 毎回LLM推論を伴うため定型バッチ処理ではコスト・速度面で不利 | Pythonベースで未知の複雑なWebフローを自律探索させたい場合 |
| **Claude for Chrome** | Anthropic公式のChrome拡張機能型ブラウザ操作エージェント | セットアップが極めて容易で日本語の自然言語指示に高精度で対応 | 有料プラン（$20/月〜）必須、CLIやCIパイプラインへの組み込み不可 | 非エンジニアがGUI上で手軽に対話形式でWeb作業を自動化したい場合 |
| **CLI-Anything** | 任意のデスクトップソフトウェアをAI操作可能なCLIへ変換するツール | GIMPやBlender、OfficeなどWeb以外のローカルソフトをCLI化可能 | Webブラウザの認証セッション再利用やWeb特化機能は対象外 | WebサイトではなくローカルのGUIアプリケーションをAIから操作したい場合 |

## **18. 総評**

* **総合的な評価**:
  * OpenCLIは、「AIエージェントにWebをどう操作させるか」という課題に対し、毎ステップLLMで画面を解釈する重いアプローチではなく、**既存のログイン済みChromeの再利用**と**決定論的CLIアダプター＋汎用ブラウザプリミティブのハイブリッド**という極めて実践的な解を提示しています。2026年10月のv2.0系メジャーアップデートによりJSON出力契約やセッション管理が洗練され、開発者・AIエージェント双方にとって信頼性の高い基盤へと成長しています。
* **推奨されるチームやプロジェクト**:
  * Claude CodeやCursorなどのAIコーディングエージェントに、ログイン必須のWebサービス操作や情報収集能力を低コストで組み込みたい開発者・スタートアップ。
  * SNS、ニュースサイト、業務Webツールからの定期的なデータ抽出を、LLMトークンを消費せずにcronやCIで安定稼働させたい自動化エンジニア。
* **選択時のポイント**:
  * **定型Web操作・ログイン済みサイトの自動化**であればOpenCLIが最有力候補となります。一方、**厳密なE2Eテストや複雑なSPA操作の安定性**を重視する場合は `Playwright CLI`、**GUI上で非エンジニアが手軽に使う用途**であれば `Claude for Chrome`、**デスクトップアプリのCLI化**であれば `CLI-Anything` を選択するのが適切です。
