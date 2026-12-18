---
title: Freefall 調査レポート
tool_name: Freefall
tool_reading: フリーフォール
category: デスクトップ/GUIエージェント
developer: Walid Boulanouar (オープンソースコミュニティ)
official_site: https://freefall.run
date: '2026-12-18'
last_updated: '2026-12-18'
tags:
  - AI
  - オープンソース
  - エージェント
  - 自動化
  - 自律型
  - ローカルAI
  - Python
description: 音声と画面認識でデスクトップアプリを自律操作する、モデル非依存のオープンソース（MIT）AIエージェント
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（API利用時は従量課金）
  target_users:
    - 開発者
    - パワーユーザー
    - プライバシー重視ユーザー
  latest_highlight: 2026年12月17日リリースのv0.3.0で全二重Live音声・ベンチマーク自動モデル選択・Windows/Linuxプレビューを大幅強化
  update_frequency: 高
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 8
      reason: MITライセンスの完全オープンソースであり、OpenAI/Anthropic/Gemini/OpenRouter/Ollama等あらゆるモデルやローカルSTT（Parakeet/Canary/Whisper）を自由に選択可能
    - point: 6
      reason: 4つの動作モード（Dry-run/Background/Drive/Guide）、パスワード領域自動黒塗り、不可逆操作の事前確認、Esc 2回停止など堅牢な安全設計
    - point: 5
      reason: ScreenCaptureKitによる変更検知フレーム配信・行単位コマンドストリーミング・Decisionモデル分離による低レイテンシ実現とMCPサーバー対応
    - point: 4
      reason: 公開後数日でGitHub 25,000スター超・v0.3.0（約200件の改善）まで急速に開発が進行
  minus_points:
    - point: -5
      reason: macOS（Apple Silicon）専用バイナリが中心でIntel Mac非対応、Windows/Linux版はプレビュー段階
    - point: -4
      reason: macOS DMGおよびWindows MSIが未署名（開発初期）のため初回起動時に手動のセキュリティ許可が必要
    - point: -3
      reason: UIおよび公式ドキュメントは英語中心で日本語UI未対応（音声認識は--stt-language jaで日本語対応）
  summary: OpenAI Skydiveの有力なOSS代替として、モデル非依存の柔軟性・ローカル実行・徹底した安全設計を兼ね備えた次世代デスクトップGUIエージェント
links:
  github: https://github.com/walidboulanouar/freefall
  documentation: https://walidboulanouar.github.io/freefall/
videos:
  youtube: https://youtu.be/gJjWDedSIA4
  youtube_shorts: https://youtu.be/8yPJCrah3cE
relationships:
  related_tools:
    - agent-desktop
    - Cua Driver
    - Computer use（Gemini）
    - Microsoft Scout
---

# **Freefall 調査レポート**

## **1. 基本情報**

* **ツール名**: Freefall
* **ツールの読み方**: フリーフォール
* **開発元**: Walid Boulanouar（オープンソースコミュニティ）
* **公式サイト**: [https://freefall.run](https://freefall.run)
* **関連リンク**:
  * GitHub: [https://github.com/walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
  * ドキュメント: [https://walidboulanouar.github.io/freefall/](https://walidboulanouar.github.io/freefall/)
* **カテゴリ**: デスクトップ/GUIエージェント
* **概要**: Freefallは、音声指示またはテキスト入力によってPC画面をリアルタイムに認識し、クリック・文字入力・スクロールなどのデスクトップ操作を自律的に行うオープンソース（MITライセンス）のAIエージェントである。2026年12月14日のOpenAI Skydive発表直後にそのオープンソース代替として公開され、OpenAI・Anthropic・Google Gemini・OpenRouter・Ollama等のあらゆるモデル（およびChatGPTプラン経由のCodex CLI）に対応している。変更検知ベースの連続スクリーン配信と行単位のコマンドストリーミング、さらにローカル音声認識や4つの安全モードを備え、macOS（Apple Silicon）を中心にWindows・Linux（プレビュー）でも動作する。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のGUI操作エージェントはスクリーンショットを1ターンごとに取得して処理するため遅延が大きく、またOpenAI Skydiveのような商用製品は特定ベンダーのモデルや高額なサブスクリプションプラン（ChatGPT Pro等）に縛られるという課題があった。Freefallはモデル非依存（BYOK/ローカルLLM対応）と低レイテンシなストリーミング実行、さらにコードレベルで強制される安全ゲートを組み合わせることで、誰でも無料（API実費のみ）かつ安全に音声・画面ベースのPC自動化を利用できるようにする。
* **想定利用者**: ソフトウェア開発者、日々のブラウザ・デスクワークを効率化したいパワーユーザー、機密画面や音声を外部クラウドに送信せずローカル完結でエージェントを動かしたいプライバシー重視のユーザー、MCP経由で他のAIコーディングエージェントにGUI操作能力を付与したいエンジニア。
* **利用シーン**:
  * 音声（Push-to-Talkまたは全二重Liveモード）によるブラウザ検索、メール下書き作成、アプリ起動、タブ操作のハンズフリー実行
  * バックグラウンドモードを用いた「ユーザーが別作業を続けている裏での対象アプリ内タスク処理（カーソルを奪わない操作）」
  * ガイドモードによる「画面上のボタンや手順への矢印・ハイライト描画と音声解説（クリックは行わない操作ナビゲーション）」
  * Claude Code、Codex、Cursorなどの外部エージェントからMCP（Model Context Protocol）経由での画面監視・GUI操作委譲

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["音声またはテキストで指示"]
    F["確認ダイアログを承認・Esc 2回で緊急停止"]
  end
  subgraph Client["Freefallクライアント (Swift / Rust)"]
    B["変更画面・音声・UI要素を配信"]
    E["安全ゲート通過後にOS入力を実行"]
  end
  subgraph Brain["Freefall Brain (Pythonサーバー)"]
    C["音声認識・即時コマンド判定"]
    D["Planner実行と行単位安全評価"]
  end
  subgraph Model["AIモデル (クラウド / ローカル)"]
    M["操作コマンドを1行ずつ生成"]
  end
  A --> B
  B --> C
  C -->|"通常タスク"| M
  M -->|"コマンド行"| D
  D -->|"高リスク操作の確認"| F
  D -->|"安全確認済み"| E
  E -->|"最新画面を再取得"| B
```

* **代表的な流れ**: ユーザーがPush-to-Talk（`⌃Space`）やテキストで指示を出すと、ネイティブクライアントが変更された画面フレームやアクセシビリティ要素（`#N`）、音声をローカルWebSocket経由でPython製のBrainへ送信する。Brainは即時コマンド（スクロールやタブ移動など）を約1msで処理するか、必要に応じて外部・ローカルのAIモデルへ計画を依頼し、1行ずつ返されるコマンドを安全ゲートで検証したうえでクライアント側のOS操作（クリック・入力等）として実行する。

## **3. 主要機能**

* **モデル非依存のマルチプロバイダ対応**: `vendor:model` 形式でOpenAI、Anthropic、Google Gemini、OpenRouter、DeepSeek、Ollama、LM Studio、vLLM、任意のOpenAI互換サーバーを指定でき、さらにChatGPTプラン（Codex CLI連携）によるAPIキー不要の実行にも対応する。
* **4つの実行モード（Dry-run / Background / Drive / Guide）**: クリックせず計画のみ表示する「Dry-run」、マウスカーソルを奪わずアクセシビリティAPI経由で対象アプリのみ操作する「Background（デフォルト）」、実マウス・キーボードを操作する「Drive」、クリックせずに画面上に矢印や枠線を描画して手順を案内する「Guide」を切り替えられる。
* **変更検知ベースの連続スクリーン配信**: macOSのScreenCaptureKit等を用い、画面に変化があったフレームのみを縮小・タイムスタンプ付きで配信するため、毎ターン静止画を撮り直す方式より大幅に高速化されている。
* **行単位コマンドストリーミングとDecisionモデル分離**: Plannerモデルが1行ずつ出力するコマンド（`click`, `type`, `press`, `scroll`, `open`等）を完了した行から逐次実行し、リスク判定や発話完了判定などの軽量な判断は高速なDecisionモデル（OpenAI Decisions APIやローカルヒューリスティック等）へ分離している。
* **即時ローカルコマンド（モデル呼び出し不要）**: 「scroll down」「next tab」「zoom in」「click」「open Safari」「again」などの定型指示はLLMを呼ばず約1msでローカル実行される。
* **ローカル完結の音声認識（On-Device STT）**: ONNX Runtimeを用いた`parakeet:v3`、`canary:180m-flash`、`whisper:small` / `whisper:turbo`のオンデバイス音声認識、またはローカルの`whisper.cpp`サーバー（`127.0.0.1`限定）に対応し、音声データを外部に送信せず処理できる。
* **全二重Liveモード（プレビュー）**: `gemini-live-1` や全二重の `gemini-live-duplex-1`、OpenAI Realtimeを用い、音声と画面を常時接続してユーザーが話している最中から操作・割り込み停止（バージイン）を行える。
* **MCPサーバー機能（`freefall mcp`）**: stdioおよびローカルHTTP（`127.0.0.1:8766/mcp` + Bearerトークン認証）でMCPサーバーを提供し、Claude CodeやCursor等の外部エージェントから画面観察（`freefall_observe`）や操作（`freefall_act`等）を呼び出せる。
* **アプリ別カスタムノートとPrivateモード**: 特定アプリ前面時のみモデルに送信される「Per-app notes（アプリ別指示）」や、指定した1アプリのウィンドウのみをキャプチャしそれ以外を黒塗りにする「Privateモード」を備える。

## **4. 動作原理・システム構成**

```mermaid
flowchart LR
  subgraph Host["ローカルマシン (macOS / Windows / Linux)"]
    UI["ネイティブクライアント<br/>(Swiftアプリ / Rustクライアント)"]
    STT["ローカルSTT<br/>(ONNX / whisper.cpp)"]
    Brain["Freefall Brain (Python)<br/>WebSocket 127.0.0.1:8765"]
    Gate["安全ゲート・即時コマンド判定"]
    MCP["MCPサーバー<br/>(stdio / HTTP 127.0.0.1)"]
    UI -->|"画面フレーム・音声・AX要素"| Brain
    UI -->|"音声入力"| STT
    STT -->|"文字起こし"| Brain
    Brain --> Gate
    Gate -->|"実行コマンド・描画指示"| UI
    MCP -->|"タスク・観察リクエスト"| Brain
  end
  subgraph Providers["AIプロバイダ (クラウド / ローカル)"]
    Planner["Plannerモデル<br/>(OpenAI / Claude / Gemini / Ollama等)"]
    Decider["Decisionモデル<br/>(Decisions API / Structured / Local)"]
  end
  Brain -->|"画面・指示・AX要素"| Planner
  Planner -->|"1行ずつコマンド出力"| Brain
  Brain -->|"リスク・完了判定"| Decider
  Decider -->|"型付き判定結果"| Brain
```

* **アーキテクチャ**: ローカルファーストの**クライアント・サーバー構成（ネイティブフロントエンド + Python Brainバックエンド）**を採用している。macOSではSwift製のメニューバーアプリ（`app/`）が画面キャプチャ・オーバーレイ描画・OSイベント注入を担い、WindowsおよびLinux（プレビュー）ではRust製のネイティブクライアント（`clients/`）が同等の役割を果たす。これらはローカルループバック上のWebSocket（`ws://127.0.0.1:8765/v1/session`）を通じてPython製の`freefall` Brainと通信する。
* **主要コンポーネントとデータフロー**:
  * **画面・要素キャプチャ**: macOSではScreenCaptureKitで変化のあるフレームのみを取得し、同時にAccessibility APIから操作対象アプリのUI要素リスト（`#N`）を読み取る。送信前に対象アプリのパスワードフィールド領域を検出しフレーム上で黒塗り（マスク）処理を行う。
  * **PlannerとDeciderの分離**: 画面認識と手順計画は大型のマルチモーダルモデル（Planner）が行い、「発話が自分宛てか」「操作は危険か」「完了したか」といった二値・選択式の判断はDecisionモデルへ切り分けることで、6つのクロック（観測・転送・推論・ディスパッチ・応答・フィードバック）を記録しながら総レイテンシを短縮している。
  * **実行と安全ゲート**: 出力されたコマンド行は1行ごとにローカルの安全ゲートを通過し、メッセージ送信・削除・決済・認証情報入力・アプリ終了・タブ/ウィンドウ閉鎖などの不可逆操作はコードレベルで必ずユーザー確認（30秒カウントダウン付き確認ピル）を要求する。
* **特筆すべき要素技術**:
  * **外部SDK非依存の軽量HTTPクライアント**: OpenAI/Anthropic/Gemini等のベンダーSDKに依存せず、薄いHTTP/WebSocketクライアント（`httpx` / `websockets`）で各プロバイダと通信する。
  * **アクセシビリティ要素参照（`#N`）と再検証**: ピクセル座標だけでなくUI要素番号 `#N` で操作を指示でき、実行直前に要素が変化していないかを再検証して誤クリックを防止する。
  * **オプションのPointer Lane（Dexter-1）**: `FREEFALL_POINTER=dexter` 設定時、`msgpack` 形式のWebSocket経由で小型ポインティングモデル（Dexter-1 0.8B）へマウス座標特定を委譲できる。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **macOS**: macOS 14以降（Apple Silicon専用。Intel Macは `cryptography` ビルド要件等のため非対応）
  * **Windows / Linux（プレビュー）**: Windows x64（MSIインストーラ）、Linux x86_64（AppImage、X11/Wayland対応）
  * **ソースビルド時**: Xcode Command Line Tools（`xcode-select --install`、Xcode本体は不要）、Python 3.11以上（オンデバイスSTT利用時は3.12または3.13）
  * **アカウント登録**: ツール自体のアカウント登録は不要。利用するAIプロバイダのAPIキー（またはローカルOllama、あるいはデモ用オフラインモデル）を用意する。
* **インストール/導入**:
  * ワンラインインストーラ（macOS / Linux、SHA-256検証付き・sudo不要）:

  ```bash
  curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh
  ```

  * ソースコードからビルドする場合（macOS）:

  ```bash
  git clone https://github.com/walidboulanouar/freefall && cd freefall
  make app
  open app/build/Freefall.app
  ```

  * ※DMGから手動導入した場合、未署名アプリのため初回のみ「システム設定 > プライバシーとセキュリティ > このまま開く」から起動許可が必要。
* **初期設定**:
  * 初回オンボーディングで「画面収録」「アクセシビリティ」「マイク」の権限を**Freefall.app自身**に付与する（ターミナルではなくFreefall本体に付与する必要がある）。
  * 使用するモデルとAPIキーを設定する（macOSアプリではログインKeychainに保存、CLIでは `OPENAI_API_KEY` や `OPENROUTER_API_KEY` 等の環境変数を設定）。キーがない場合は **Demo**（オフラインのスクリプトモデル）または **Local**（Ollama等）を選択可能。
* **クイックスタート**:
  * CLIで環境診断およびドライランを実行する例:

  ```bash
  freefall doctor
  freefall run --provider fake:demo --decider local --text "scroll down"
  ```

  * macOSアプリでは、`⌃Space`（複数キーボードレイアウト環境では `⌃⇧Space`）を押しながら話しかけるか、メニューバーのポップオーバーからテキストでタスクを入力して動作を確認できる。

## **6. 特徴・強み (Pros)**

* **完全なモデル・プロバイダ非依存**: OpenAI、Anthropic、Google Gemini、OpenRouter、DeepSeekから、Ollama/LM Studioによる完全ローカルLLMまで自由に選択でき、特定の高額サブスクリプションへのロックインがない。
* **カーソルを奪わないBackgroundモード**: macOSのアクセシビリティAPIを活用し、ユーザーが別のウィンドウで作業を続けながら裏で対象アプリを操作できるため、実用性が高い。
* **コードで強制される多層安全設計**: 送信・削除・決済などの確認要求、パスワードフィールドの自動黒塗り、Privateモードによる単一アプリ限定キャプチャ、`Esc` 2回での即時強制停止など、暴走や情報漏洩を防ぐ仕組みが充実している。
* **高速なレスポンス設計**: 変更フレームのみを配信するScreenCaptureKitパイプライン、約1msの即時コマンド、行単位のコマンドストリーミングにより、従来のターン制スクリーンショット型エージェントより体感が速い。
* **音声処理のローカル完結が可能**: ONNX Runtimeまたはローカル`whisper.cpp`サーバーを利用することで、音声データを外部サーバーへ送信せずにPush-to-Talkを利用できる。

## **7. 弱み・注意点 (Cons)**

* **開発初期（公開直後）の不安定さ**: 2026年12月15日の公開から数日しか経過しておらず、macOS DMGやWindows MSIはコード署名・公証（Notarization）が未完了のため、OSのセキュリティ警告を手動で回避する必要がある。
* **プラットフォーム対応の偏り**: Apple Silicon搭載のmacOSがメインターゲットであり、Intel Macは非対応。Windows版・Linux版はv0.3.0時点でプレビュー扱いであり、実機検証が途上である。
* **日本語対応の状況**: UIおよび公式ドキュメントはすべて英語で提供されており、日本語UIはない。ただし音声認識（`--stt-language ja` または `stt_language = "ja"`）およびモデルのプロンプト理解は日本語に対応している。
* **ブラウザ内のパスワード隠蔽の制約**: macOSネイティブアプリではパスワードフィールドの黒塗りが確実に行われる一方、Chrome等のChromium系ブラウザではアクセシビリティツリーの構築負荷や挙動の都合上、現時点ではベストエフォート扱いとなっている。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Freefall（OSS本体）** | 無料（MITライセンス） | 全機能（GUIアプリ、CLI、MCPサーバー、ローカルSTT）を無料で利用可能 |
| **クラウドAPI併用** | 各APIの従量課金 | OpenAI、Anthropic、Gemini、OpenRouter等の利用量に応じた実費のみ発生 |
| **ローカルLLM併用** | 無料 | Ollama、LM Studio、vLLM等とローカルSTTを組み合わせればAPI費用ゼロで完結 |

* **課金体系**: Freefall自体は完全無料・オープンソースであり、サブスクリプションやライセンス料は一切かからない。クラウドAIモデルを利用する場合のみ、ユーザーが設定した各プロバイダのAPI利用料（または既存のChatGPTプラン枠）が直接課金される。
* **無料トライアル**: 登録やクレジットカードなしで、`fake:demo`（デモモデル）やオンボードのドライラン機能により即座に試用できる。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月15日に公開されたばかりの新規オープンソースプロジェクトであるため、特定の法人による公式導入事例はまだ公開されていない。ただしGitHubリポジトリは公開後わずか3日間で25,000スター・4,500フォークを突破しており、v0.3.0にはコミュニティからの約200件の改善・フィードバックが反映されている。
* **導入事例**: 個人開発者やAIエンジニアを中心に、OpenAI Skydiveの無料代替としての利用や、Claude Code・Cursor等とMCP連携させたハイブリッド開発ワークフローでの活用が報告されている。
* **対象業界**: ソフトウェア開発、テックスタートアップ、プライバシー要件が厳しい環境での個人・研究用途。

## **10. サポート体制**

* **ドキュメント**: 公式ウェブサイト（[https://freefall.run](https://freefall.run)）、GitHubの`README.md`、`BENCHMARKS.md`、`SECURITY.md`、`CONTRIBUTING.md`、および`docs/release-notes/`にセットアップからコマンド文法、ベンチマーク計測手順、データ送信範囲まで詳細に記載されている。
* **コミュニティ**: GitHubのIssuesおよびPull Requests（[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)）を中心に、Reddit（`r/OpenAI`, `r/opensourcealternative`等）やHacker Newsで活発に議論・フィードバックが行われている。
* **公式サポート**: オープンソースプロジェクトのため商用SLAや電話・メール窓口はなく、GitHub Issuesを通じたコミュニティサポートおよびメンテナーによるレビュー対応となる（脆弱性報告はGitHubのPrivate Security Advisoryで7日以内の返信を目標としている）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: ローカルWebSocket API（`ws://127.0.0.1:8765/v1/session`）によるクライアント-Brain間通信、およびMCP（Model Context Protocol）サーバー（stdio / HTTP `127.0.0.1:8766/mcp`）を公開している。
* **外部サービス連携**:
  * **LLM / マルチモーダルAPI**: OpenAI（Responses / Realtime / Decisions）、Anthropic Messages、Google Gemini（Live / Computer Use / Decision）、OpenRouter、DeepSeek、Vercel AI Gateway、Codex CLI（ChatGPTプラン連携）
  * **ローカル推論サーバー**: Ollama、LM Studio、vLLM、その他OpenAI互換サーバー、Dexter-1（ポインティングサーバー）、whisper.cpp（ローカルSTTサーバー）
  * **外部AIエージェント連携（MCPクライアント）**: Claude Code、OpenAI Codex CLI、Cursor

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **macOS (Apple Silicon / Swift)** | ◎ | ネイティブメニューバーアプリ・ScreenCaptureKit・Accessibility APIをフル活用 | Intel Macは非対応、アプリ未署名のため初回許可が必要 |
| **Python 3.11+ (Brain / CLI)** | ◎ | `freefall` CLI・MCPサーバー・プロバイダアダプタがすべてPythonで実装 | オンデバイスSTT（`local-stt`）はPython 3.12〜3.13が必要 |
| **MCP対応エージェント (Claude Code / Cursor)** | ◎ | `freefall mcp` で即座に画面監視・GUI操作ツールとして統合可能 | HTTPモード利用時はBearerトークン設定とローカル保護が必須 |
| **ローカルLLM (Ollama / LM Studio)** | ◯ | 外部へ画面や音声を一切送らずにプライバシー重視で運用可能 | Qwen3-VL 4B等のビジョン対応モデルが必要で精度は大型モデルに劣る |
| **Windows / Linux (Rustクライアント)** | △ | v0.3.0でMSIインストーラやAppImageを提供しUI Automation/AT-SPIに対応 | プレビュー段階であり、macOS版に比べ実機検証や機能が限定的 |

## **12. セキュリティとコンプライアンス**

* **認証**: ツールのアカウント認証は不要。各AIプロバイダのAPIキーはmacOSのログインKeychainまたは環境変数から実行時にのみ読み込まれ、ディスク上の設定ファイルやログにはキー名のみを記録し値そのものは保存しない（エラーメッセージ内のキーも自動マスクされる）。MCPのHTTPモードでは `127.0.0.1` バインドと `FREEFALL_MCP_TOKEN` によるBearer認証を必須としている。
* **データ管理**: テレメトリ（遠隔データ収集）は一切存在しない。タイミング計測や実行ログはローカルの `runs/*.jsonl` に保存される。画面フレームや音声はユーザーが明示的に同意した設定済みプロバイダにのみ送信され、送信先がメニューバーに常時表示される。また、フォーカス中のパスワードフィールドは送信前フレーム上で自動的に黒塗りされる。
* **準拠規格**: オープンソースプロジェクトのためSOC2やISO27001等の企業向け認証は取得していない（詳細は `SECURITY.md` にて公開）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: macOS版はメニューバー常駐型のシンプルなポップオーバーUIと、画面上で現在の状態（待機・聴取中・思考中・作業中・一時停止・エラー・完了）を視覚的に示す「Freefall Companion」カーソル表示を備える。確認ダイアログは30秒のカウントダウンピルとして操作対象の上に表示され、直感的にキャンセルまたは即時実行できる。
* **学習コスト**: GUIアプリのオンボーディングは3ステップで完結し、「See it work first」による事前ドライラン体験も用意されているため、初期ハードルは低い。一方、CLIやMCP連携、ローカルSTT（`whisper.cpp` 等）のカスタマイズを使いこなすには一定の開発者知識が必要となる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 初めて試す操作や複雑なタスクはまず **Dry-runモード** でコマンド計画を確認し、日常業務ではカーソルを奪わない **Backgroundモード** を基本とする。
  * 音声データや機密画面を外部に出したくない場合は、**Privateモード**（対象アプリ限定）とオンデバイスSTT（`parakeet:v3` 等）または **Ollama** を組み合わせる。
  * よく使う定型指示はメールやブラウザごとの **Per-app notes** に登録し、毎回同じ指示を話さずに済むよう最適化する。
* **陥りやすい罠 (Antipatterns)**:
  * macOSの権限（画面収録・アクセシビリティ・マイク）をFreefall.appではなくターミナル側に付与してしまい、アプリが動作しないケース（`freefall doctor` でアプリ自身の権限状態を確認できる）。
  * ソースから毎回アドホック署名でリビルドしてしまい、ビルドごとにmacOSの権限がリセットされるケース（継続開発時は `make app-stable` でローカル自己署名IDを使い回すことが推奨されている）。
  * Windows/Linux版のプレビュー環境で、未確認のまま本番作業や機密操作を委譲すること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/OpenAI`, `r/accelerate`, `r/opensourcealternative`）、Hacker News、各種テックメディアレビュー（G2、Capterra、ITreviewへの登録は公開直後のためなし）
* **総合評価**: G2等のスコアは未登録だが、GitHubでは公開3日間で25,000スター超を獲得し高い注目を集めている。
* **ポジティブな評価**:
  * 「OpenAI Skydiveの公開から24時間以内に、モデル非依存で動くMITライセンスの代替が登場したのは驚異的」（Reddit等での反響）
  * 「高額なChatGPT Proプラン（月額$100〜）や利用上限を気にせず、手持ちのAPIキーやローカルモデルで動かせるのが最大の強み」
  * 「Backgroundモードで自分のマウスカーソルを奪わずにアプリの裏側を操作してくれるため、並行作業がしやすい」
* **ネガティブな評価 / 改善要望**:
  * 「未署名のバイナリであるため初回起動時にmacOSやWindowsのセキュリティ警告を手動で解除する必要があり、非エンジニアにはやや敷居が高い」
  * 「公開直後のためエッジケースでの不具合やOpen Issuesが多く、Windows/Linux版はまだ安定性に課題がある」
  * 「キーボードショートカットに慣れた開発者にとっては、音声でGUIを指示するよりもターミナルや直接操作の方が速い場面も多い」（Hacker Newsでの議論）
* **特徴的なユースケース**:
  * Claude CodeやCursorなどのコーディングエージェントからMCPサーバー経由でFreefallを呼び出し、GUIアプリの動作確認やブラウザ操作を自律実行させる開発ユースケース。

## **16. 直近半年のアップデート情報**

* **2026-12-17**: **v0.3.0 リリース** — v0.2.0以降のコミュニティフィードバックを含む約200件の変更を収録。Live音声のデフォルトを高速な `gemini-live-1` に変更し、オプトインで割り込み可能な全二重 `gemini-live-duplex-1` を追加。初回起動時のベンチマーク基準による自動モデル選択、パスワードフィールドのフレーム黒塗り強化、macOSでのChatGPTワンクリックサインイン、Windows MSIおよびLinux AppImageプレビューの安定性向上を実施。
* **2026-12-15**: **v0.2.0 リリース** — 画面上への図形・矢印描画によるGuideモード、オンデバイス音声認識（Parakeet / Canary / Whisper）、アプリ別ノート（Per-app notes）、Windows・Linuxプレビュークライアント、行単位コマンドストリーミングとDecisionモデル分離を導入。
* **2026-12-15**: **初期公開** — OpenAI Skydiveの発表（2026-12-14）を受け、GitHub上でMITライセンスのオープンソースプロジェクトとして公開。

(出典: [GitHub Releases](https://github.com/walidboulanouar/freefall/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Freefall | agent-desktop | Cua Driver | Computer use（Gemini） | UI-TARS Desktop |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | オープンソース (OSS) | ◎<br><small>MITライセンス</small> | ◎<br><small>OSS公開</small> | ◎<br><small>OSS提供</small> | ×<br><small>プロプライエタリAPI</small> | ◎<br><small>Apache-2.0</small> |
| **基本機能** | モデル非依存・ローカルLLM | ◎<br><small>主要API・Ollama・ローカルSTT</small> | ◯<br><small>複数モデル対応</small> | ◎<br><small>複数VLM対応</small> | ×<br><small>Gemini専用</small> | ◎<br><small>UI-TARSモデル・ローカル対応</small> |
| **操作性** | 音声入力・Live対話 | ◎<br><small>Push-to-Talk・全二重Live</small> | ×<br><small>テキスト/CLI中心</small> | ×<br><small>API/コード制御中心</small> | △<br><small>API単体では非搭載</small> | ×<br><small>テキストチャット中心</small> |
| **安全性** | 安全制御・隔離実行 | ◎<br><small>4モード・確認ピル・PW黒塗り</small> | ◯<br><small>サンドボックス連携</small> | ◎<br><small>VM/コンテナ隔離</small> | ◯<br><small>安全確認ステップ</small> | △<br><small>確認機能あり</small> |
| **連携** | 外部エージェント連携 (MCP) | ◎<br><small>標準MCPサーバー内蔵</small> | ◯<br><small>CLI/エージェント連携</small> | ◯<br><small>SDK提供</small> | △<br><small>API組み込み前提</small> | ◯<br><small>MCP対応</small> |
| **非機能要件** | 日本語対応 | △<br><small>英語UI・日本語STT/プロンプト可</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | ◯<br><small>日本語プロンプト対応</small> | △<br><small>英語/中国語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Freefall** | 音声と画面配信で操作するモデル非依存GUIエージェント | 低レイテンシ、ローカル音声認識、Background/Guideモード、MCP標準対応 | 公開直後でバイナリ未署名、Windows/Linuxはプレビュー | 音声で手軽にMac等を操作したい、またはOpenAI Skydiveを無料で代替したい場合 |
| **agent-desktop** | CLIベースでデスクトップGUI操作をエージェントに提供するOSS | 軽量なCLI統合と他エージェントからの呼び出しやすさ | 音声対話や画面ガイド描画などのリッチなGUI機能はない | ヘッドレスやCLI中心の自動化パイプラインにGUI操作を組み込みたい場合 |
| **Cua Driver** | VM・コンテナ上でOS操作エージェントを動かす基盤 | 隔離された仮想環境で安全にクロスプラットフォーム実行可能 | 音声リアルタイム操作やローカルデスクトップへの手軽な導入には不向き | テストやクラウドVM上で完全に隔離されたGUIエージェントを動かしたい場合 |
| **Computer use（Gemini）** | Googleが提供するGeminiモデルの公式GUI操作機能 | Google製モデルとの高い統合性とブラウザ/画面操作精度 | Gemini専用であり、ローカル完結やOSSカスタマイズができない | Gemini APIを使って自社アプリやワークフローにGUI操作を組み込む場合 |
| **UI-TARS Desktop** | ByteDance系のマルチモーダルGUIエージェントアプリ | 専用VLM（UI-TARS）による高いGUI要素認識精度 | 音声リアルタイム操作やBackgroundモードでの並行作業には非対応 | 専用のオープンウェイトVLMを用いてGUIタスクを自動化したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Freefallは、OpenAI Skydiveの登場を契機に「音声×画面認識によるリアルタイムGUI操作」を完全にオープンソースかつモデル非依存で実現した画期的なプロジェクトである。変更検知フレーム配信、行単位コマンドストリーミング、Decisionモデル分離というアーキテクチャ設計により、OSSでありながら高い応答速度を達成しており、さらにパスワード領域の自動黒塗りやBackgroundモードといった実用上の安全・快適性にも強く配慮されている。一方、公開から数日というフェーズゆえのバイナリ未署名やWindows/Linux版のプレビュー状態など、成熟面での課題は残る。
* **推奨されるチームやプロジェクト**:
  * Apple Silicon搭載のMacを利用しており、自分のAPIキーやローカルLLM（Ollama等）を使ってコストを抑えつつ最新の音声・画面操作エージェントを試したい開発者やパワーユーザー。
  * Claude CodeやCursorなどのコーディングエージェントに、MCP経由で安全なGUI操作・画面確認能力を追加したいエンジニアリングチーム。
* **選択時のポイント**:
  * **手軽な音声×GUI自動化やSkydive代替**を求めるならFreefallが最有力となる。一方、**本番環境での完全なVM隔離**が必要ならCua Driver、**Googleエコシステム内でのAPI統合**ならComputer use（Gemini）を選択するのが適切である。
