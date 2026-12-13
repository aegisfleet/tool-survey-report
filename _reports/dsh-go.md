---
title: DSH Go 調査レポート
tool_name: DSH Go
tool_reading: ディーエスエイチ・ゴー
category: 自律型AIエージェント
developer: ccch1mneyyy (コミュニティ製)
official_site: https://go.chimneys.ai
date: '2026-12-14'
last_updated: '2026-12-14'
tags:
  - オープンソース
  - AI
  - エージェント
  - 自律型
  - ローカルAI
  - 開発者ツール
description: DeepSeek Harnessをスマートフォン上でネイティブ実行（オンデバイスUbuntu/Node.js）およびリモート操作でき、画面自動操作やMCP管理も備えたOSSモバイルAIエージェントクライアント
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料 (API利用料は別途)
  target_users:
    - 開発者
    - AIエージェント研究者
    - パワーユーザー
  latest_highlight: 2026年12月にv1.9.0〜v1.9.2をリリースし、DSH 0.3.0-rc.1エンジンへの完全対応、タイムライン過程介入、アプリ内MCP・7大公式コネクタ管理、ネットワーク切替時の自動再接続を実現
  update_frequency: 高
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 6
      reason: RootやTermux不要でスマートフォン内にUbuntu・Node.js・DSH環境を完結させ、SSH/RelayによるリモートPC操作ともシームレスに切り替えられる独自の二面性
    - point: 5
      reason: GitHubスター5.1万超の圧倒的コミュニティ支持と、ほぼ毎日〜数日おきの極めて活発な開発・リリース頻度
    - point: 4
      reason: SafetyGate・確認モード・30分同意制限など多層的な安全機構を備えたAndroid/iOSスマートフォン画面自動操作（Phone Control）
    - point: 4
      reason: タイムライン介入、ネイティブMCP管理、7大公式コネクタ、3D空間やTavern・コンパニオンなど充実した機能群
  minus_points:
    - point: -3
      reason: UIおよび公式ドキュメントは中国語・英語のみであり、日本語の公式UI・サポートには未対応
    - point: -3
      reason: 公式配布はAndroid APKのサイドローディング中心（iOS/HarmonyOSは開発・テスト中）で、オンデバイス実行には約1GBの空き容量が必要
    - point: -2
      reason: 非公式コミュニティ製（DeepSeek公式ではない）であり、エンタープライズ向けのSLAやSOC2等の認証は存在しない
  summary: DeepSeek Harnessの強力なエージェント実行基盤をRoot不要でモバイル端末に持ち込み、リモート操作やスマホ画面自動操作まで統合した革新的なOSSクライアント。日本語未対応とiOS版の未公開が課題。
links:
  github: https://github.com/ccch1mneyyy/dsh-Go
  documentation: https://github.com/ccch1mneyyy/dsh-Go/tree/main/docs/guide/en
relationships:
  parent: DeepSeek Harness
  related_tools:
    - dsh-superagent-prototype
    - Phone Harness
    - OpenClaw
    - Hermes Agent
    - Android Use
---

# **DSH Go 調査レポート**

## **1. 基本情報**

* **ツール名**: DSH Go（リポジトリ表記: `dsh-Go` / `dsh-go`）
* **ツールの読み方**: ディーエスエイチ・ゴー
* **開発元**: ccch1mneyyy（オープンソースコミュニティ製・DeepSeek非公式クライアント）
* **公式サイト**: [https://go.chimneys.ai](https://go.chimneys.ai)
* **関連リンク**:
  * GitHub: [https://github.com/ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
  * ドキュメント: [ユーザーガイド (English)](https://github.com/ccch1mneyyy/dsh-Go/tree/main/docs/guide/en)
  * アーキテクチャ解説: [Architecture Map](https://github.com/ccch1mneyyy/dsh-Go/blob/main/docs/architecture.md)
* **カテゴリ**: 自律型AIエージェント
* **概要**: DSH Goは、オープンソースのエージェント基盤「DeepSeek Harness（DSH）」をスマートフォン上で動作させるために開発されたコミュニティ製のモバイルクライアント兼実行環境である。Root権限や別途Termuxをインストールすることなく、アプリ内蔵のLinux（Ubuntu）およびNode.js環境でDSHエンジンをオンデバイス実行できるほか、SSHやDSH Remote経由でPC・サーバー上のDSHを遠隔操作する機能も備える。2026年10月の公開以来急速に注目を集め、GitHubスター数51,000超を獲得している（AGPL-3.0ライセンス、`sdk/`および`examples/`はMITライセンス）。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * **モバイル環境での本格的AIエージェント実行の障壁**: 従来、自律型コーディングエージェントやプラグイン駆動型ハーネスをスマートフォンで動かすには、Termuxの手動構築やSSHクライアントの併用など高度な設定が必要だった。DSH Goは環境構築をアプリ内にカプセル化し、ワンタップで即座に利用可能にする。
  * **外出先からのPC作業・長尺タスクの監視と介入**: PCやサーバー上で実行中のDSHタスクに対し、移動中でもタイムライン進捗の確認、一時停止・優先度変更・追加指示（Steer）を行えるようにする。
  * **スマートフォン実機の操作自動化**: スマホ内のアプリ横断操作やシステム操作を、承認ゲート（SafetyGate）付きでAIエージェントに委任できるようにする。
* **想定利用者**: ソフトウェア開発者、AIエージェント研究者、モバイル環境でAIワークフローやリモート開発を活用したいパワーユーザー。
* **利用シーン**:
  * **オンデバイスでのコーディング・スクリプト実行**: 通勤中や出先で、スマートフォン内蔵のUbuntu環境上でコード生成、ファイル操作、Git作業、スケジュールタスクを実行する。
  * **自宅PC・サーバー上のDSHリモート操作**: SSHやDSH Remote（WebRTC/Noise暗号化トンネル）で自宅やクラウドのDSHホストに接続し、手元のスマホからプロジェクトの作業を継続・監視する。
  * **スマートフォン画面の自動操作（Phone Control）**: AndroidのアクセシビリティサービスやShizuku/ADB連携を通じ、他アプリの操作や情報検索を安全確認付きでAIに代行させる。
  * **コンパニオン・ロールプレイ（Tavern）活用**: 仕事モード（Work）だけでなく、SillyTavern互換の「酒館（Tavern）」モードや、クロスデバイスで交流する「パートナー小屋（Companion Cabin / Porch）」機能を利用する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["チャットでタスクや指示を入力"]
    E["承認カード確認・タイムライン介入"]
    G["実行結果・インタラクティブカード確認"]
  end
  subgraph App["DSH Go アプリ (Flutter)"]
    B["ホスト選択 (本機 / SSH / Relay)"]
    D["承認リクエスト表示・SafetyGate判定"]
  end
  subgraph Engine["DSH エンジン (本機またはリモート)"]
    C["タスク計画・プラグイン/MCP呼び出し"]
    F["ファイル編集・シェル・画面操作実行"]
  end
  subgraph Provider["外部LLM・連携サービス"]
    P["モデル推論 (DeepSeek / OpenAI / Anthropic等)"]
  end
  A --> B
  B -->|"HTTP/WS または暗号化トンネル"| C
  C -->|"推論リクエスト"| P
  P -->|"ツール実行・応答生成"| C
  C -->|"承認要求・進捗ストリーム"| D
  D --> E
  E -->|"許可・指示送信"| F
  F -->|"実行結果・プレビュー"| G
```

* **代表的な流れ**: ユーザーがFlutter製UIからプロンプトを入力すると、選択中のホスト（本機内蔵エンジン、SSH先、またはRelay経由のPC）へ送信され、外部LLMプロバイダーと連携してDSHエンジンがタスクを計画する。ファイル変更やスマホ操作などの機微なツール呼び出し時にはアプリ側の承認カードとSafetyGateが介入し、ユーザーの許可後に実行結果やHTMLミニアプリ・タイムライン進捗がリアルタイムに返却される。

## **3. 主要機能**

* **オンデバイス実行環境（Root・Termux不要）**: Android端末内にUbuntu rootfs、Node.js（v24.22.3）、Termux PRoot（およびDirect起動オプション）、DSHエンジン（`0.3.0-rc.1`）を一括導入し、スマートフォン単体でエージェントやLinuxコマンドを実行できる（約1GBの空き容量が必要）。
* **マルチホスト接続（SSH / DSH Remote）**: ローカルエンジンだけでなく、PCやサーバー上で稼働するDSHへSSH（`dartssh2`）またはDSH Remote（Cloudflare WorkerのRelay WS + WebRTC + Noise IK暗号化トンネル）で接続し、ワンタップでホストや実行先ディレクトリを切り替えられる。
* **タイムラインと「時間脈絡（Activity Stream）」過程介入**: 複数ステップのタスク実行中、入力欄上部に常駐するタイムラインバーからタスクツリーや段階レポートを時系列で閲覧でき、個別のタスクや全体計画の一時停止・再開、優先度変更、安全チェックポイントでのコメント送信が行える。
* **ネイティブMCPサーバー管理と7大公式コネクタ**: アプリ内「プラグイン → コネクタとMCP」画面からカスタムMCPサーバーの追加・編集・接続テスト・Codex/Claude Code設定からのインポートが可能。さらにFeishu（飛書）、WeCom（企業微信）、DingTalk（釘釘）、Tencent Meeting、Notion、Tencent Docs、Linearの7公式コネクタをネイティブ管理できる。
* **スマートフォン画面自動操作（Phone Control）**: Androidではアクセシビリティサービス（＋OCR）およびShizuku/Self-ADBによるバックグラウンド仮想画面操作や`android_shell`実行に対応。iOS版でもCoreDeviceおよびXCTest（PhoneRunner）を用いた操作基盤を開発中である。
* **ネイティブプラグインUIとHTMLミニアプリ**: Cordisベースのプラグインをアプリ内のネイティブカードやフォームとして描画するほか、チャット応答内の計算機・関数グラフ・クイズ・タイマー・チェックリスト等のインタラクティブカードや、```` ```html ```` コードブロックのインラインミニアプリ実行に対応する。
* **Web UIシームレス切替とDeepSeek履歴インポート**: ネイティブUIとDSH公式WebUIを同一チャット上でワンタップ切り替え可能。また、DeepSeek公式アカウントまたはエクスポートZIPから過去のチャット履歴をワークスペースへ取り込める。
* **3モード構成（Work / Companion / Tavern）と精簡モード**: コーディング・業務用の「Work」、記憶と3D盒庭（Whale Island）や他端末との非同期交流（Porch）を備えた「Companion」、SillyTavern互換の「Tavern」の3モードを搭載し、不要モジュールを隠せる「精簡モード（Slim Mode）」も備える。
* **E2EE会話共有・リプレイ**: 暗号鍵を共有URLフラグメントにのみ保持するエンドツーエンド暗号化（E2EE）方式で、会話ログや3:4ポスター形式の共有カードをブラウザ上でリプレイ可能なリンクとして共有できる。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph FlutterLayer["Flutter 共有層 (Dart)"]
    UI["UI・3モードシェル (Work / Companion / Tavern)"]
    State["状態管理 (Riverpod Notifier / Transcript)"]
    Client["通信パッケージ (dsh_client / dsh_remote / dsh_tavern)"]
    UI --> State --> Client
  end

  subgraph NativeHost["ネイティブ宿主層 (Platform Channels)"]
    Android["Android (Kotlin): PRoot/Direct実行, アクセシビリティ, Shizuku/ADB"]
    iOS["iOS (Swift): 同プロセスNodeMobile, CoreDevice (開発中)"]
    OHOS["HarmonyOS (ArkTS): N-API Node, 仮想プロセス (開発中)"]
  end

  subgraph EngineLayer["DSH エンジンランタイム (ローカル / リモート)"]
    DSH["上流 DSH エンジン + runtime/patches"]
    Bridge["dsh-go-bridge (/dsh-go/v1/* HTTP/WSブリッジ)"]
    Media["dsh-media (メディア生成プラグイン)"]
    DSH --- Bridge
    DSH --- Media
  end

  subgraph CloudEco["外部クラウド・エコシステム"]
    LLM["外部LLM API (DeepSeek / OpenAI / Anthropic等)"]
    Worker["Cloudflare Worker (共有 / 市場 / Relay / 盲信箱)"]
  end

  State <-->|"dsh/* MethodChannel"| NativeHost
  Android -->|"ローカルプロセス起動"| EngineLayer
  Client <-->|"HTTP+WS / SSH / Noise IKトンネル"| EngineLayer
  EngineLayer <-->|"APIリクエスト"| LLM
  Client <-->|"HTTPS / WebSocket"| Worker
```

* **アーキテクチャ**: **ハイブリッド・ローカルファースト＆リモートトンネル構成**。UIと状態管理はFlutter（Dart）で共通化され、ネイティブ宿主層（AndroidはKotlin、iOSはSwift、HarmonyOSはArkTS）がオンデバイスランタイムやOS固有の権限・画面操作を制御する。
* **主要コンポーネントとデータフロー**:
  * **純Dart通信スタック（`packages/`）**: `dsh_client` が `/api/session/prompt`（Unary RPC）と `/api/remote.mux`（WebSocket多重化イベントストリーム）を処理し、`dsh_remote` がSSH（`dartssh2`）およびRelay WS + WebRTC + Noise IKによるエンドツーエンド暗号化トンネルを提供する。
  * **エンジンブリッジ（`runtime/bridge/dsh-go-bridge`）**: DSHエンジンとアプリ間の専用API（`/dsh-go/v1/*`）を提供し、プラグインのUIコントリビューション、音声（TTS/ASR）、セッション安全削除、実行ホスト橋渡し、コンパニオン記憶管理を担う。
  * **階層型アップデート機構**: Android版では `RuntimeInstaller.kt` と `EngineUpgrade.kt` がユーザーデータ（`/root` 等）を保持したまま、アプリ管理下のエンジン・Node.js・ブリッジ層のみをトランザクション置換する。
* **特筆すべき要素技術**:
  * **PRoot / Direct ユーザー空間Linux実行**: Android上でRoot権限なしにUbuntu環境とNode.jsを実行するためTermux PRoot（v5.1.107.105）を標準採用し、開発者オプションとしてDirect起動も用意。
  * **SafetyGate（Phone Control認可ゲート）**: MCP経由のスマホ操作要求に対し、アプリ設定の許可モード（毎回確認 / このタスク内 / 常にスキップ）や機微画面保護（パスワード・決済・システム設定の自動ブロック、銀行カード・ID番号のマスキング）をネイティブ側で強制する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応OS**: Android 8.0（API 26）以上（`arm64-v8a` 実機、または `x86_64` エミュレータ）。※iOS版はMacでの自己署名ビルドによる開発・実機テスト段階、HarmonyOS版も開発中。
  * **ストレージ容量**: オンデバイス実行時は内蔵Linux環境のため **約1GBの空き容量** が必要（リモート接続専用またはTavern専用モードでは不要）。
  * **アカウント/APIキー**: DeepSeekアカウントまたはAPIキー、あるいはOpenAI/Anthropic互換APIキー（ChatGPT/Claudeサブスクリプションのブラウザ認証にも対応）。
* **インストール/導入**:
  * Google Playストアでは配布されておらず、[GitHub Releases](https://github.com/ccch1mneyyy/dsh-Go/releases) または公式サイト（[go.chimneys.ai](https://go.chimneys.ai/download)）から `dsh-go-<version>-arm64.apk` をダウンロードしてサイドローディングする。
  * ソースからビルドする場合（Linux x86_64環境、Flutter 3.47.7 / Dart ^3.13.4 / JDK 17）：

  ```bash
  git clone https://github.com/ccch1mneyyy/dsh-Go.git
  cd dsh-Go
  bash tooling/setup-toolchain.sh
  source tooling/env.sh
  bash runtime/build-runtime.sh arm64-v8a
  DSH_BETA_TOKEN_FILE= bash tooling/build-apk.sh -f arm64 --keep-daemon
  ```

* **初期設定**:
  * 初回起動時に運用モード（「本機で実行」「リモートホスト」「Tavernのみ」）および「精簡モード」の有無を選択する。
  * `Settings → Models` からDeepSeekアカウントへのログイン、またはAPIキー（`<YOUR_API_KEY>`）・カスタムプロバイダー（Base URLとプロトコル種別）を設定する。
  * リモート接続を使う場合はSSH接続情報またはDSH Remoteのアカウント設定を行う。
* **クイックスタート**:
  * 本機ランタイムの展開完了後、チャット画面からプロンプトを送信すると、内蔵DSHエンジンが起動して応答やツール実行を開始する。スマホ操作を試す場合は `Settings → Phone control` でアクセシビリティサービスと通知を許可した上で指示を出す。

## **6. 特徴・強み (Pros)**

* **1アプリで完結するオンデバイス＆リモート二刀流**: スマートフォン単体でのLinux+Node.js+DSH完結実行と、PC・サーバー上のDSH遠隔操作を同一UI・同一操作感でシームレスに切り替えられる。
* **極めて高い開発速度と機能網羅性**: 2026年10月の公開後わずか約2ヶ月でGitHubスター5.1万超を達成し、ほぼ連日リリースが続く圧倒的な開発スピードを持つ。タイムライン介入、MCP管理、3Dコンパニオンなど先進機能の実装が非常に速い。
* **実用性を重視したスマホ操作の安全設計**: 誤操作やプロンプトインジェクションを防ぐため、毎回確認モード・30分同意期限・機微情報マスキング・決済/パスワード画面でのユーザー引き渡し（Your turn）・フローティングバーからの1秒長押し緊急停止など、実運用に耐える制御を備える。
* **完全オープンソースかつベンダーロックインなし**: 本体はAGPL-3.0で公開されており、DeepSeekだけでなくOpenAI・Anthropic・各種カスタム互換API・ChatGPT/Claudeサブスク連携まで幅広くサポートする。

## **7. 弱み・注意点 (Cons)**

* **日本語UIおよび日本語ドキュメントの未対応**: アプリUIのロケールビルドは中国語（簡体字）と英語の2言語のみが有効化されており、日本語UIは未実装（ビルドスクリプト上のロケール定義候補には存在するがリリース対象外）。ドキュメントやコミュニティも中国語・英語中心である。
* **配布チャネルとプラットフォームの制約**: Android版はGoogle Play非対応のAPKサイドローディング配布であり、端末メーカー（Xiaomi, Huawei, vivo, OPPO等）特有のバックグラウンド制限や制限付き設定の解除をユーザー自身で行う必要がある。iOS版・HarmonyOS版は一般向けパッケージが未公開。
* **オンデバイス実行のリソース消費と注意点**: ローカルエンジン展開に約1GBの空き容量と一定のメモリを要するため、低スペック端末ではリモート接続が推奨される。また「ローカル実行」であってもモデル推論リクエスト自体は外部APIプロバイダーへ送信されるためオフライン完結ではない。
* **非公式プロジェクトゆえのサポート・ライセンス制約**: DeepSeek公式アプリではなく個人・コミュニティ主導のためSLAや商用保証はない。またフォークや再配布時にはAGPL-3.0の義務に加え、ブランド名・ロゴ・マスコット（Deepy / Whale girl）の著作権表記（`ASSETS.md`）への配慮が必要。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版 (AGPL-3.0)** | 無料 | GitHub Releases等からAPKをダウンロードして全機能を利用可能。セルフビルドも無料。 |
| **外部LLM API / サブスク利用** | 従量課金 / 各社プラン準拠 | DSH Go自体の利用料は無料だが、DeepSeek・OpenAI・Anthropic等のAPI利用料または既存サブスクリプション契約が別途必要。 |

* **課金体系**: アプリ本体は完全無料（OSS）。コストは接続先LLMプロバイダーのトークン従量課金または各社サブスクリプションのみに依存する。
* **無料トライアル**: オープンソースのため試用期限や機能制限プランは存在しない。

## **9. 導入実績・事例**

* **導入企業**: 個人・コミュニティ主導のオープンソースプロジェクトであり、特定の企業における公式な商用導入事例は公開されていない。
* **導入事例**: 公開後間もない2026年10月30日にTrendshiftの全言語デイリーランキングで1位を獲得し、GitHubスター数は51,700超に到達している。開発者やAI愛好家の間で、外出先でのコーディングエージェント運用、セルフホストサーバーの遠隔操作、Android端末の業務・日常タスク自動化ツールとして広く利用されている。
* **対象業界**: ソフトウェア開発、AI研究・検証、個人生産性向上・モバイル自動化領域。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の `docs/guide/`（中国語・英語）および `docs/architecture.md`、`docs/plugins/` に詳細なユーザーガイド・トラブルシューティング・プラグイン開発者向けSDK解説が整備されている。
* **コミュニティ**: 専用のコミュニティフォーラム（`forum.chimneys.ai`）、QQグループ（`1132118290`）、WeChatグループ、およびGitHub Issues/Discussionsが活発に機能している。
* **公式サポート**: 商用ベンダーによる有償サポート窓口（メール・電話等）は存在せず、バグ報告や質問はGitHub Issues（英語・中国語）やコミュニティフォーラム経由のベストエフォート対応となる。脆弱性報告はGitHub Security Advisoriesでの非公開報告に対応。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: アプリ・エンジン間の内部通信は `/dsh-go/v1/*`（`dsh-go-bridge`）およびDSH標準の `/api/*`（HTTP + WebSocket）で構造化されており、プラグイン開発者向けに `sdk/plugin-kit/`（スキーマ定義・バリデータ・E2Eテスト宿主）とサンプル群が公開されている。
* **外部サービス連携**:
  * **LLMプロバイダー**: DeepSeek（公式ログイン/APIキー）、OpenAI（API/ChatGPTログイン）、Anthropic（API/Claudeログイン）、各種OpenAI/Anthropic互換カスタムプロバイダー。
  * **公式コネクタ（7種）**: Feishu（飛書）、WeCom（企業微信）、DingTalk（釘釘）、Tencent Meeting、Notion、Tencent Docs、Linear。
  * **MCP（Model Context Protocol）**: カスタムMCPサーバーの追加管理、Codex / Claude CodeからのMCP設定インポート。
  * **リモート転送・姉妹プロジェクト**: DSHarness Remote（`ds-harness-remote`）、SSHサーバー、姉妹TUIツール「DSH-TUI」（`ccch1mneyyy/dsh-TUI`）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **DeepSeek Harness (DSH 0.3 / 0.2)** | ◎ | 公式上流エンジンと完全連携し、0.3新機能・プラグイン・WebUIをフル活用可能 | 0.3.0-rc.1ベースのためアップグレード時の設定移行に注意 |
| **Node.js / TypeScript (Cordis)** | ◎ | オンデバイス環境にNode 24が同梱され、`sdk/plugin-kit` でプラグイン開発が容易 | 一部ネイティブ拡張はNodeメジャー更新時に再ビルドが必要 |
| **MCP / Claude Code / Codex設定** | ◎ | アプリUIからMCPサーバーを追加でき、Claude Code/Codex設定のワンタップ取込に対応 | 高度なカスタム環境変数はリモートホスト側設定が推奨される場合あり |
| **Flutter / Dart** | ◯ | アプリ本体がFlutter製であり、OSSとしてフォークや機能拡張がしやすい | ビルドには特定バージョンのFlutter・Android NDK・Python環境が必要 |
| **Python** | △ | オンデバイスUbuntu内やiOSのAlpine環境に導入してエージェントから利用可能 | 初期状態では最小構成のため、`apt`/`apk` での追加インストールが必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: リモート接続時にはSSH鍵・パスワード認証のほか、DSH RemoteにおけるNoise IKプロトコルによる鍵交換・暗号化トンネルおよびアカウント認証を使用する。ローカルWebUIはアプリ自身からのloopback通信にのみ応答する設計。
* **データ管理**:
  * チャット履歴やワークスペースは実行先ホスト（本機またはリモートPC）に保存される。
  * 共有リンク（Share link）機能はエンドツーエンド暗号化（E2EE）を採用しており、復号鍵はURLのフラグメント内にのみ存在しサーバー側は内容を閲覧できない。
  * Phone Control利用時、画面テキストやスクリーンショットは設定した外部LLMプロバイダーへ送信されるが、銀行カード番号やID番号の自動マスキング機能を備える。また「匿名使用統計の送信」はデフォルト有効だが設定からオフにできる。
  * 脆弱性報告ポリシーは `SECURITY.en.md` で明確に規定されている。
* **準拠規格**: コミュニティ製OSSプロジェクトであるため、SOC2、ISO27001、ISMAP等のエンタープライズ向け第三者認証は取得していない。公式サイトでも医療・法務・投資判断への依存や、保護解除時のリスクについて免責事項が明記されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: モバイル向けに徹底的に最適化されたネイティブFlutter UIを備え、タブレット・横画面対応、6種のアクセントカラー（壁紙連動含む）、文字サイズ調整（8〜32）、音声入力（長押し録音）、フローティング進捗バー、ライブテーマプレビューなど完成度が非常に高い。
* **学習コスト**:
  * 「本機モード」または「Tavernモード」で通常のチャット・エージェントを使うだけなら直感的で学習コストは低い。
  * 一方、SSH/DSH Remoteのホスト構築、Androidの「制限付き設定」解除やShizuku/Self-ADB連携、MCPサーバーやCordisプラグインの構築まで踏み込む場合は一定の技術知識を要する。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **用途に応じたホストの使い分け**: 軽微な調査やスクリプト実行はスマホ本機で完結させ、大規模リポジトリのビルドや重い開発タスクは自宅PC・クラウドサーバーを「リモートホスト」として登録し、DSH Goからタイムライン介入で監督する。
  * **精簡モード（Slim Mode）の活用**: 業務・開発用途のみで利用する場合は、初回導入時または設定からコンパニオン・Tavern・桌寵（デスクトップペット）等をオフにし、UIをシンプルに保つ。
  * **「実行在（Runs on）」の切り替え**: 会話ごとにツールやファイルI/Oの実行先を保存済みSSHコンピュータへ指定し、複数マシンを横断した作業を行う。
* **陥りやすい罠 (Antipatterns)**:
  * **Phone Controlの保護解除（Lift limits）の安易な有効化**: パスワードや決済画面での停止保護を解除したまま金融アプリや機密データの入った端末で自律操作させると、誤操作や悪意あるテキストによるプロンプトインジェクションの被害リスクが高まる。
  * **非公式配布サイトからのAPK導入**: 署名鍵の改ざんされた偽APKが出回るリスクがあるため、必ず公式GitHub Releasesまたは `go.chimneys.ai` から取得する。
  * **環境バックアップなしのリセット**: ローカル環境の互換性警告時に安易にアプリをアンインストールすると、オンデバイスUbuntu内のワークスペースや設定がすべて消失する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub（Issues / Discussions / Stargazers動向）、Reddit（r/LocalLLaMA, r/DeepSeek 等のコミュニティ議論）、YouTube・技術解説メディア（Repowise, ToolAI等）。※一般SaaS向けレビューサイト（G2, Capterra, ITreview）には未登録。
* **総合評価**: GitHubスター数 **51,758**（2026年12月時点・公開から約7週間で達成）と、OSSモバイルAIエージェント分野で極めて高い注目を集めている。
* **ポジティブな評価**:
  * 「Root化もTermuxの手動設定も不要で、スマホ単体にDeepSeek HarnessとUbuntu環境が丸ごと入るのが画期的」（GitHub / Redditコミュニティより要約）
  * 「外出先から自宅PCのDSHに接続し、タイムラインでタスクの進捗確認や割り込み指示を出せるため、モバイルでの開発体験が大きく変わった」
  * 「アップデートの頻度が驚異的で、DSH 0.3対応やMCP管理、細かなUI改善が数日おきに反映される」
* **ネガティブな評価 / 改善要望**:
  * 「オンデバイス実行環境だけで約1GBのストレージを消費し、古い端末や低メモリ機では動作が重いためリモート接続前提になる」（コミュニティレビューより要約）
  * 「iOS版のパブリックビルド（TestFlightやIPA）がまだ配布されておらず、iPhoneユーザーはMacでの自己ビルドが必要」
  * 「スマホ画面操作（Phone Control）は強力だが、誤操作やプロンプトインジェクション対策のため確認プロンプトを維持する重要性がたびたび指摘されている」
* **特徴的なユースケース**:
  * 移動中にスマホでDSH Goから自宅サーバーのコーディングエージェントへ指示を出し、完了通知を受け取ってPRや変更内容をその場で確認する「ポケットDevOps」運用。

## **16. 直近半年のアップデート情報**

* **2026-12-14**: **v1.9.2** リリース。Wi-Fiとモバイルデータ通信の切り替え時にリモート接続が自動再接続・同期復帰するよう改善。アプリ内「プラグイン → コネクタとMCP」でMCPサーバーのタイムアウト・再接続設定や公式コネクタ・カスタムOAuthのアカウント連携を完結可能に。再起動後のPID再利用やDSH 0.2.2由来の古いロックファイルによる起動停滞を自動解消。
* **2026-12-14**: **v1.9.1** リリース。カスタムMCPサーバーのネイティブ管理（Codex / Claude Codeからのインポート含む）と7大公式コネクタ（Feishu、WeCom、DingTalk、Tencent Meeting、Notion、Tencent Docs、Linear）に対応。Android/iOS/HarmonyOSで「サードパーティプラグインを無効化して再起動」するワンタップ復旧を追加。
* **2026-12-13**: **v1.9.0** リリース。内蔵エンジンを **DSH `0.3.0-rc.1`**（AndroidはNode.js 24.22.3 + Termux PRoot 5.1.107.105）へ全面刷新。タイムライン＆「時間脈絡（Activity Stream）」によるタスクツリー表示・一時停止・介入機能、会話ごとのチームモード切替、実行ホスト指定、DeepSeekアカウント/ZIPからのチャットインポート、HTMLミニアプリやインタラクティブカード（計算機・グラフ・タイマー等）を導入。
* **2026-12-11**: **v1.8.2** リリース。不要モジュールを非表示にできる「精簡モード（Slim Mode）」、暗号化盲信箱を介したクロスデバイス・コンパニオン対話（Porch）、デュアルソースのプラグイン市場、会話軌跡からのターンジャンプ機能、公式チャネル安全ガイドを追加。
* **2026-10-25**: リポジトリ初回公開。その後10月30日にTrendshift全言語デイリーランキング1位を獲得し、急成長を開始。

（出典: [DSH Go GitHub Releases](https://github.com/ccch1mneyyy/dsh-Go/releases) / [Changelog](https://github.com/ccch1mneyyy/dsh-Go/blob/main/docs/changelog.md)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | DSH Go | DeepSeek Harness | Phone Harness | OpenClaw | Hermes Agent |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **実行環境** | スマホ単体実行 | ◎<br><small>内蔵Ubuntu+Node (Root不要)</small> | ×<br><small>PCデスクトップ/Web中心</small> | ×<br><small>PCから実機を制御</small> | △<br><small>ゲートウェイ経由操作中心</small> | △<br><small>サーバー/PC主体</small> |
| **リモート操作** | 遠隔ホスト接続 | ◎<br><small>SSH / Noise IKトンネル</small> | ×<br><small>ローカルホスト中心</small> | ◯<br><small>クラウド端末/リモートADB</small> | ◎<br><small>チャットアプリ経由で遠隔操作</small> | ◎<br><small>20種以上のチャネル統合</small> |
| **端末操作** | スマホ画面自動操作 | ◎<br><small>A11y/Shizuku/SafetyGate</small> | ×<br><small>非対応</small> | ◎<br><small>iPhone/Android実機操作専門</small> | △<br><small>ブラウザ・PC操作中心</small> | △<br><small>外部連携依存</small> |
| **拡張性** | MCP・プラグイン管理 | ◎<br><small>ネイティブUI管理+Cordis</small> | ◎<br><small>Cordis完全プラグイン基盤</small> | ◯<br><small>MCPサーバー提供</small> | ◎<br><small>ClawHubスキル連携</small> | ◎<br><small>1,050以上のプラグイン+MCP</small> |
| **非機能要件** | 日本語UI対応 | ×<br><small>中国語・英語のみ</small> | △<br><small>英語中心</small> | ×<br><small>英語中心・日本語OCR弱</small> | △<br><small>英語ドキュメント中心</small> | ×<br><small>英語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **DSH Go** | DeepSeek Harnessの非公式モバイルクライアント＆内蔵Linux実行環境 | スマホ単体完結とPCリモート操作の両立、安全なPhone Control、タイムライン介入 | 日本語UI未対応、iOS版パブリック配布未定、非公式プロジェクト | Androidスマホ単体でDSHを動かしたい場合や、外出先からPC上のDSHを細かく監視・操作したい場合 |
| **DeepSeek Harness** | DeepSeek公式のCordisベース・オープンソースエージェント基盤 | 時間的・空間的合成が可能なプラグインアーキテクチャ、PC向けの豊かな開発体験 | モバイル専用ネイティブクライアントが公式には存在しない | PCやサーバー上でプラグインを自作・拡張しながら腰を据えて自律エージェントを構築したい場合 |
| **Phone Harness** | 脱獄不要で実機iPhone・Androidやクラウド端末を操作する実行基盤 | iOS実機（Mirroring/クラウドiPhone）への対応、エージェント非依存のMCP提供 | iPhoneクラウド端末が月額$80〜$100と高価、PCやクラウド側のインフラが必要 | Claude CodeやOpenClawなどの既存PCエージェントから、テスト目的で実機iPhone/Androidを自動操作させたい場合 |
| **OpenClaw** | ローカルファーストの汎用パーソナルAIアシスタント | WhatsApp/Telegram/Discord等あらゆるチャットUIから操作可能、強固なローカル実行 | モバイルアプリとしての内蔵Linux実行環境やスマホ画面自動操作には非特化 | 日常使いのメッセンジャーアプリを窓口にして、自宅PC上のAIにブラウザ操作やシステム管理を任せたい場合 |
| **Hermes Agent** | Nous Research製の自己改善ループ搭載OSSエージェント | 経験からのスキル自動生成・永続メモリ、20以上のチャット連携と単一ゲートウェイ | モバイル単体でのオンデバイス実行やスマホ画面操作には不向き | サーバーやPC上で学習・成長し続ける長期運用型の自律AIエージェントを構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * DSH Goは「AIエージェントをPCやターミナルから解放し、ポケットの中のスマートフォンに完全に持ち込む」というコンセプトを極めて高い技術力で具現化したオープンソースプロジェクトである。RootやTermux不要のオンデバイスUbuntu/Node.js環境、Noise IK暗号化トンネルを用いたPC遠隔操作、SafetyGateによる安全なスマホ画面操作、そしてタイムライン介入やネイティブMCP管理まで、単なるチャットラッパーの域を大きく超えた完成度を誇る。
* **推奨されるチームやプロジェクト**:
  * DeepSeek Harnessを日常的に利用しており、外出先からタスクの進捗確認・介入を行いたい開発者。
  * Android端末単体でコーディングエージェントやLinuxツールチェーン、MCPサーバーを動かしたいパワーユーザーやAIリサーチャー。
  * 承認ゲート付きの安全なモバイル画面自動操作（Phone Control）を検証・活用したいエンジニア。
* **選択時のポイント**:
  * 現時点ではAndroid版（APKサイドローディング）が実質的な本番環境であり、UIは中国語と英語のみである点に留意する必要がある。iPhoneメインのユーザーや日本語UIを必須とする場合は、iOS版の正式公開・多言語化を待つか、PC上のDeepSeek Harness＋OpenClaw等のチャット連携、あるいは実機テスト用途ならPhone Harnessの併用を検討すべきである。
