---
title: "Cua Driver 調査レポート"
tool_name: "Cua Driver"
tool_reading: "クア ドライバー"
category: "デスクトップ/GUIエージェント"
developer: "Cua AI"
official_site: "https://cua.ai"
date: "2026-12-02"
last_updated: "2026-12-02"
tags:
  - "AI"
  - "エージェント"
  - "オープンソース"
  - "自動化"
  - "開発者ツール"
description: "macOS・Windows・Linuxのネイティブデスクトップアプリやブラウザを、ユーザーのマウスカーソルやフォーカスを奪わずバックグラウンドで操作可能にするOSSのComputer-Use基盤。"

quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料"
  target_users:
    - "AIエージェント開発者"
    - "自動化・QAエンジニア"
    - "デスクトップアプリ開発者"
  latest_highlight: "2026年12月にv0.71.1へ更新、type_textのliteralオプションやMCP --text-onlyモード、Gemini Computer Use公式パートナーガイドを公開"
  update_frequency: "高"

evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 6
      reason: "OSネイティブのアクセシビリティ層とスクリーンショットを併用し、フォーカスを奪わないバックグラウンドGUI操作を実現"
    - point: 5
      reason: "macOS/Windows/Linuxのクロスプラットフォーム対応に加え、MCP・CLI・Python/TypeScript/Rust SDKとGemini連携を完備"
    - point: 4
      reason: "MITライセンスのOSSであり、Cua SpacesやLumeなど仮想環境・ベンチマークを含むエコシステムが充実"
    - point: 3
      reason: "ほぼ毎日の頻度で活発に開発・リリースが行われており、機能改善とバグ修正が極めて迅速"
  minus_points:
    - point: -2
      reason: "UI・公式ドキュメント・サポートが英語中心であり、日本語での情報やコミュニティが限定的"
    - point: -2
      reason: "macOSのアクセシビリティ・画面収録権限設定や、アプリ側のアクセシビリティ実装差異による調整が必要"
  summary: "バックグラウンドでの非破壊的GUI操作とクロスOS対応、MCP/Gemini連携を備えた次世代Computer-Use基盤として極めて高い完成度を誇る。"

links:
  github: "https://github.com/trycua/cua"
  documentation: "https://cua.ai/docs/cua-driver"
relationships:
  related_tools:
    - "Computer use（Gemini）"
    - "agent-desktop"
    - "UI-TARS Desktop"
    - "Microsoft Scout"
---

# **Cua Driver 調査レポート**

## **1. 基本情報**

* **ツール名**: Cua Driver
* **ツールの読み方**: クア ドライバー
* **開発元**: Cua AI（Y Combinator Spring 2025 採択スタートアップ）
* **公式サイト**: [https://cua.ai](https://cua.ai)
* **関連リンク**:
  * GitHub: [trycua/cua](https://github.com/trycua/cua)
  * ドキュメント: [Cua Driver Documentation](https://cua.ai/docs/cua-driver)
  * Google AI Studio パートナーガイド: [Computer use with Gemini and Cua Driver](https://aistudio.google.com/learn/partner-cua-computer-use-gemini)
  * レビューサイト: G2、Capterra、ITreviewへの単体登録は確認できず（GitHub・Hacker News・Reddit等の開発者コミュニティを中心に評価）
* **カテゴリ**: デスクトップ/GUIエージェント
* **概要**: Cua Driverは、AIエージェントがmacOS、Windows、Linux上のネイティブデスクトップアプリケーションやElectronアプリ、Webブラウザを検査・操作するためのオープンソース（MITライセンス）のComputer-Use基盤である。OS標準のアクセシビリティツリーとスクリーンショットを同時に取得し、単一スナップショットに紐づく `element_token` を用いて正確なUI操作を行う。従来の画面占有型ツールと異なり、ユーザーの物理マウスカーソルやウィンドウフォーカスを奪わずにバックグラウンドでアプリを操作できる点が最大の特徴であり、Google AI Studioの公式パートナーガイドでもGemini Computer Useとの標準連携ドライバとして紹介されている。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 従来のGUI自動化ツール（PyAutoGUI等）ではエージェントが物理マウス・キーボードやフォーカスを占有してしまい、作業中に人間がPCを利用できなくなる問題
  * ピクセル座標のみに依存したGUI操作が画面解像度・ウィンドウ位置・UIレイアウトの微小な変化で容易に破綻する問題
  * APIが提供されていないレガシー業務アプリやネイティブデスクトップアプリ（Excel、LibreOffice、CAD、Slack等）に対するAIエージェント連携の困難さ
* **想定利用者**:
  * GeminiやClaude Code等のフロンティアモデルを用いて自律型デスクトップエージェントを構築するAIエンジニア
  * ネイティブアプリとWebブラウザを跨ぐE2Eテスト・業務自動化（RPA刷新）を推進するQA・自動化エンジニア
  * 自社アプリケーションにAI操作機能やMCP連携を組み込みたいデスクトップソフトウェア開発者
* **利用シーン**:
  * ユーザーが他の作業を進めながら、バックグラウンドでネイティブアプリ間のデータ転記やファイル変換をGeminiエージェントに自動実行させる
  * Antigravity、Claude Code、Cursor等のMCP対応エージェントからローカルアプリを直接操作し、動作確認やデバッグを自動化する
  * `google-genai` SDKのInteractions APIと `cua-driver` SDKを組み合わせ、約100行程度のカスタムループで業務特化型GUIエージェントを構築する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["タスクを指示"]
    F["完了結果を確認"]
  end
  subgraph Agent["AIエージェント (Gemini等)"]
    B["指示を解釈・状態取得を要求"]
    D["ツリーと画像から次操作を推論"]
  end
  subgraph Driver["Cua Driver"]
    C["画面とアクセシビリティツリーを取得"]
    E["バックグラウンド操作を実行"]
  end
  subgraph TargetApp["対象アプリ・OS"]
    G["UI要素を更新・応答"]
  end
  A --> B
  B -->|"get_window_state()"| C
  C -->|"element_token + 画像"| D
  D -->|"操作指示 (click / type_text)"| E
  E -->|"AX / UIA / AT-SPI経由"| G
  G -->|"実行結果"| F
```

* **代表的な流れ**: ユーザーがAIエージェント（GeminiやAntigravity等）にタスクを指示すると、エージェントはCua Driverの `get_window_state()` を呼び出し、対象ウィンドウのアクセシビリティツリー（`element_token` 付き）とスクリーンショットを同時に取得する。エージェントはその情報を基に次の操作を推論し、Cua DriverがOSのアクセシビリティ層経由でバックグラウンド操作を実行することで、ユーザーの作業を妨げずにタスクを完了する。

## **3. 主要機能**

* **バックグラウンドGUI操作（Background Delivery）**: 対応するOS・アプリケーションにおいて、ウィンドウを最前面に出したり物理マウスカーソルを移動させたりすることなく、クリックやキー入力を直接対象ウィンドウへ送信する。
* **ツリー＋ピクセル統合観測（`get_window_state` / `get_desktop_state`）**: 1回の呼び出しで構造化されたアクセシビリティツリーと同期されたスクリーンショットを同時に取得し、AIモデルの視覚認識と構造認識の両方を最大化する。
* **スナップショット紐付き要素トークン（`element_token`）**: 脆弱なピクセル座標や連番インデックスではなく、特定スナップショットに紐づく一意の `element_token` を使ってボタン押下やテキスト入力を実行し、誤操作を防止する。
* **座標フォールバックとマルチモード入力**: アクセシビリティツリーに露出しないカスタムUIやWebコンテンツに対してはスクリーンショット座標ベースのクリックへフォールバック可能であり、ネイティブメニューパス指定や `literal` テキスト入力もサポートする。
* **MCPサーバー・CLI標準搭載**: `cua-driver mcp` によるstdioベースのModel Context Protocol（MCP）サーバーと、`cua-driver call` によるCLIを標準提供し、コード記述なしで主要AIエージェントと即時接続できる。
* **テキスト専用モデル向け `--text-only` モード**: 画像を出力せずアクセシビリティツリー情報のみを返す `mcp --text-only` オプションを備え、画像非対応モデルやトークンコスト削減にも対応する。
* **権限モードとケーパビリティマニフェスト制御**: `standard`（通常自動化）、`bounded`（承認済みマニフェスト内のツール・リソースのみ許可）、`unrestricted` の3つの権限モードにより、エージェントの操作範囲を厳密に制限できる。
* **言語ネイティブSDK（Python / TypeScript / Rust）**: Rust製のコアランタイムをUniFFIバインディング経由でPython（`cua_driver`）およびTypeScript（`@trycua/cua-driver`）からインプロセスで呼び出せる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのネイティブランタイム（Rust製コアエンジン・デーモン）と、MCP（stdio）/ CLI / UniFFI言語バインディングのマルチインターフェース構成。クラウドVMや外部リレーを介さず、ホストOS上で直接動作する（必要に応じてLumeやCua Spacesの仮想マシン内でも実行可能）。

```mermaid
flowchart TD
  subgraph ClientLayer["エージェント / アプリケーション層"]
    MCPClient["MCP対応エージェント<br>(Antigravity / Claude Code / Cursor)"]
    CustomLoop["カスタムエージェントループ<br>(Gemini Interactions API + Python/TS SDK)"]
  end

  subgraph DriverCore["Cua Driver コア (Rustランタイム)"]
    Router["インターフェース層<br>(MCP stdio / CLI / UniFFI C-ABI)"]
    Policy["権限・境界制御<br>(standard / bounded マニフェスト)"]
    StateEngine["状態観測エンジン<br>(ツリー + キャプチャ同期・capture_id管理)"]
    ActionEngine["バックグラウンド入力エンジン<br>(element_token解決・座標フォールバック)"]
  end

  subgraph OSLayer["OSネイティブ層 (macOS / Windows / Linux)"]
    AX["アクセシビリティAPI<br>(macOS AX / Windows UIA / Linux AT-SPI)"]
    ScreenCap["画面キャプチャ・ディスプレイサーバー<br>(ScreenCaptureKit / X11 / Wayland)"]
    App["対象ネイティブアプリ / Electron / ブラウザ"]
  end

  MCPClient -->|"JSON-RPC over stdio"| Router
  CustomLoop -->|"インプロセス UniFFI"| Router
  Router --> Policy
  Policy --> StateEngine
  Policy --> ActionEngine
  StateEngine -->|"要素構造取得"| AX
  StateEngine -->|"画像取得"| ScreenCap
  ActionEngine -->|"AXPress / UIA / XTest"| AX
  AX --> App
  ScreenCap --> App
```

* **主要コンポーネントとデータフロー**:
  * **Rustコアワークスペース**: プラットフォーム別のクレート、デーモン（`cua-driver serve`）、UniFFIバインディングを内包し、Python/TypeScriptパッケージからも同一のネイティブバイナリをインプロセス実行する。
  * **観測とアクションの紐付け**: `get_window_state` 等で画面とツリーを取得する際、一意の `capture_id` と要素ごとの `element_token` が発行される。後続のクリックや入力操作はこれらのトークンを参照して実行されるため、古い状態に対する誤操作を防ぐ。
  * **オプションの視覚認識拡張（`cua-perception`）**: デフォルトのMITライセンス構成ではモデルアーティファクトを含まないが、明示的に `cua-perception` 拡張を導入することで、OmniParserおよびPP-OCRを用いてスクリーンショットからテキスト領域やアイコン領域を抽出できる（ただしOmniParser部分はAGPL-3.0ライセンスとなる点に注意が必要）。
* **特筆すべき要素技術**:
  * **OS別ネイティブAPI統合**: macOSのAccessibility API（AX）およびScreenCaptureKit、WindowsのUI Automation（UIA）、LinuxのAT-SPI・X11（XTest）・Wayland（GNOME/Sway/niri/Hyprlandコンポジタ対応）を統一抽象化している。
  * **既存ブラウザプロファイル接続の明示的制御**: ログイン済みのChromiumプロファイルへの接続には `--grant existing-profile` フラグやホスト側承認（`DriverAuthorizationHost`）を要求し、意図しない認証情報アクセスを防止している。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応OS**: macOS（Apple Silicon / Intel、macOS 26以降ではCua Spaces経由が推奨）、Windows 10/11、Linux（X11 / Wayland環境）
  * **OS権限（macOSの場合）**: 「アクセシビリティ」および「画面収録（Screen Recording）」のシステム権限許可が必要
  * **Gemini連携時の要件**: Google AI Studioの有料ティアAPIキー（`GEMINI_API_KEY`）と、`google-genai`（Python）または `@google/genai`（TypeScript）SDK
* **インストール/導入**:

  ```bash
  # macOS / Linux でのスタンドアロンインストール
  /bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
  ```

  ```powershell
  # Windows (PowerShell) でのインストール
  irm https://cua.ai/driver/install.ps1 | iex
  ```

  ```bash
  # Python / TypeScript SDK として組み込む場合
  pip install cua-driver google-genai
  # または
  pnpm add @trycua/cua-driver @google/genai
  ```

* **初期設定**:
  * macOSではインストール後にシステム設定からターミナル（またはCua Spacesアプリ）へアクセシビリティ・画面収録権限を付与する。
  * Gemini Computer Useと連携する場合は環境変数にAPIキーを設定する。

  ```bash
  export GEMINI_API_KEY="<YOUR_API_KEY>"
  ```

* **クイックスタート**:
  * **方法1（ノーコード / MCP連携）**: AntigravityやClaude Code等のMCP設定に `cua-driver mcp` を登録し、「電卓アプリを開いて 6 × 7 を計算し、結果が42であることを確認して」と指示する。
  * **方法2（CLIでの動作確認）**:

  ```bash
  # デスクトップ状態やウィンドウ状態の取得テスト
  cua-driver call get_desktop_state
  ```

## **6. 特徴・強み (Pros)**

* **非破壊的なバックグラウンド操作**: 物理カーソルやキーボードフォーカスを占有しないため、人間の作業と並行してAIエージェントにデスクトップ作業を任せられる。
* **ツリーと画像のハイブリッド認識**: アクセシビリティツリーの構造情報（`element_token`）とスクリーンショットを同時に扱うことで、純粋な画像認識のみのツールと比較して高速かつ高精度なUI特定が可能。
* **優れたクロスプラットフォーム対応と開発者体験**: macOS、Windows、Linux（X11および主要Waylandコンポジタ）を単一のMCP/CLI/SDKインターフェースで統一的に扱える。
* **Google Gemini Computer Useとの高い親和性**: Google AI Studioの公式パートナーガイドで解説されている通り、GeminiのInteractions APIおよび `google-genai` SDKとシームレスに組み合わせられる。
* **MITライセンスによる高い導入柔軟性**: コアのCua DriverおよびSDKはMITライセンスで公開されており、商用製品や社内システムへの組み込みが容易である。

## **7. 弱み・注意点 (Cons)**

* **日本語情報・ローカライズの不足**: 公式ドキュメント、CLI出力、エラーメッセージ、コミュニティサポート（Discord/GitHub）は英語中心であり、日本語の解説記事やサポート窓口は少ない。
* **OS・アプリ側のアクセシビリティ実装依存**: バックグラウンド操作やツリー取得の精度は対象アプリのアクセシビリティ対応状況に左右され、一部アプリ（カスタム描画UIや権限昇格が必要なWindows管理アプリ等）では座標操作や追加設定が必要になる。
* **拡張機能のライセンス差異**: コアはMITライセンスだが、視覚認識拡張（`cua-perception` / `cua-som`）はAGPL-3.0ライセンスのOmniParserを含むため、再配布やネットワーク経由での提供時にはライセンス要件の精査が必要。
* **ローカル権限管理の責任**: ホストOS上で直接動作するドライバであるため、プロンプトインジェクション等による誤操作を防ぐには `bounded` モード（マニフェスト制限）やLume/Cua Spacesによる仮想環境隔離の併用が推奨される。

## **8. 料金プラン**

Cua Driver単体はMITライセンスのオープンソースソフトウェアであり、ローカル環境での利用は完全に無料である。なお、開発元のCua AIは仮想デスクトップ管理・チーム共有アプリ「Cua Spaces」のクラウド連携・リレー機能に対して以下の有料プランを提供している（Bring-Your-Own-Computeモデル）。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Cua Driver (OSS単体)** | 無料 | MITライセンス。CLI・MCP・Python/TS/Rust SDKの全機能がローカルで無制限利用可能 |
| **Cua Spaces Free** | 無料 | 個人向け。接続コンピュータ上でのSpaces利用、Teleport機能、同時利用2台・リモートリレー月20時間まで |
| **Cua Spaces Pro** | $18/月（年払 $180/年） | パワーユーザー向け。同時利用5台・リモートリレー月200時間まで拡張 |
| **Cua Spaces Teams** | $30/シート/月（年払 $300/年） | 1〜100シート対応。チーム共有コンピュータ、ユーザーロール管理、デバイス承認、プールリソース（1シートあたり+5台/+200時間） |
| **Enterprise / クラウド環境** | 要問い合わせ（一部約$249/月〜の案内あり） | SAML SSO、SCIMプロビジョニング、組織ポリシー・監査ログ対応 |

* **課金体系**: Cua Driver自体は無料。Gemini等と連携する場合は、利用するLLM API（Google AI Studio等）の従量課金が別途発生する。Cua Spacesのチーム機能はシート単位および同時接続・リレー時間の上限に基づく課金。
* **無料トライアル**: Cua DriverおよびCua Spaces Freeプランが永続無料枠として提供されている。

## **9. 導入実績・事例**

* **導入企業**: 具体的な導入企業名は公式サイト上で広く公開されていないが、GitHubリポジトリ（`trycua/cua`）は33,000以上のスターを獲得しており、CodeRabbit等のスポンサー支援を受けている。
* **導入事例**: Google AI Studio公式パートナーガイドにおいてGemini Computer Useとの標準連携ドライバとして採用されているほか、Claude Code、Codex、Cursor、Hermes等の主要AIコーディングエージェントからローカルのmacOS/Windows/Linuxアプリを操作する用途で広く活用されている。
* **対象業界**: AIエージェント開発スタートアップ、ソフトウェア開発・QA自動化チーム、データ入力やレガシーアプリ操作の自動化を検証するDX推進部門。

## **10. サポート体制**

* **ドキュメント**: [Cua公式ドキュメント](https://cua.ai/docs/cua-driver) にクイックスタート、CLIリファレンス、SDKガイド、権限モデル仕様が体系的に整備されている。Google AI Studio側にもパートナーガイドが公開されている。
* **コミュニティ**: [GitHub Issues](https://github.com/trycua/cua/issues) でのバグ報告・機能要望および [公式Discordサーバー](https://discord.com/invite/mVnXXpdE85) での活発な技術ディスカッションが行われている（英語中心）。
* **公式サポート**: OSS版はコミュニティベースのサポート。セキュリティ脆弱性報告はGitHubのSecurity Policy経由で受け付けており、法人・エンタープライズ向けの個別サポートやコンプライアンス相談は公式サイト経由での問い合わせとなる。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**: Model Context Protocol（MCP over stdio）、CLI（`cua-driver call`）、インプロセスネイティブSDK（Python / TypeScript / Rust C-ABI）を提供。
* **外部サービス・エージェント連携**:
  * **AIモデル / API**: Google Gemini（Interactions API / `google-genai`）、Anthropic Claude、OpenAI Codex、ローカルLLM（CUA-S1等）
  * **エージェントクライアント**: Antigravity、Claude Code、Cursor、OpenClaw、Hermes
  * **仮想化・サンドボックス基盤**: Lume（Apple Silicon向けmacOS/Linux VM）、Cua Spaces、Docker / QEMU / gVisorコンテナ

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Google Gemini (`google-genai`)** | ◎ | Google AI Studio公式パートナーガイドがあり、Interactions APIとのループ実装が容易 | 有料ティアのGemini APIキーが必要 |
| **Python** | ◎ | `cua_driver` パッケージがPyPIで提供され、UniFFI経由で高速なインプロセス実行が可能 | OSのアクセシビリティ権限設定が前提 |
| **TypeScript / Node.js** | ◎ | `@trycua/cua-driver` がnpmで提供され、型付きツール定義をそのまま利用可能 | Electron環境等ではネイティブバイナリ解決に留意 |
| **Rust** | ◎ | コア実装自体がRustであり、クレートとして直接組み込み可能 | ビルド・テスト環境構築の学習コストがやや高い |
| **MCP対応エージェント (Antigravity / Claude Code)** | ◎ | `cua-driver mcp` を登録するだけでゼロコード連携が可能 | 画像トークン消費を抑える場合は `--text-only` 検討 |

## **12. セキュリティとコンプライアンス**

* **認証**: Cua Driver単体はローカルプロセスとして動作するためクラウド認証は不要（`cua-driver mcp --grant existing-profile` 等の明示的フラグや `DriverAuthorizationHost` によるホスト承認機構を搭載）。上位のCua Spacesエンタープライズ環境ではSAML SSOおよびSCIMプロビジョニングに対応。
* **データ管理**: 画面キャプチャやアクセシビリティツリーはローカルで処理され、エージェントへ渡す範囲を `standard` / `bounded`（Capability Manifest制限）/ `unrestricted` で制御可能。Cua SpacesのApp Teleport機能ではローカル暗号化（Cua Keyvault）とTouch ID等のハードウェア認証を利用する。
* **準拠規格**: 公式サイト上でSOC 2 Type IIやISO 27001等の第三者認証取得状況は公開されていない。厳格なコンプライアンス要件がある場合は、セルフホスト・ローカル完結構成での利用、または開発元への問い合わせが必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Cua Driver自体はヘッドレスのCLI/MCP/SDKツールであるため専用GUIを持たないが、macOS向けには「Cua Spaces」アプリを通じてステータス確認・修復（Repair）・接続テスト（Test now）・権限管理をGUIから直感的に行える。
* **学習コスト**: AntigravityやClaude Code等のMCPクライアントから利用する場合はインストールとMCP登録のみで数分で開始でき、学習コストは低い。一方、カスタムSDKループの構築や `bounded` マニフェストの厳密な設計には、OSのアクセシビリティ構造とComputer-Useループへの理解が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 可能な限り座標クリックではなく、アクセシビリティツリーから取得した `element_token` ベースの操作を優先し、UIレイアウト変更への耐性を高める。
  * 信頼できない入力や本番業務を自動化する場合、`CUA_DRIVER_PERMISSION_MODE=bounded` とCapability Manifestを設定し、許可するツールと対象アプリを最小権限に制限する。
  * 開発マシン上の誤操作リスクを完全に排除したい場合は、ホストOS直接実行ではなくCua SpacesやLumeの隔離されたVM内でCua Driverを動作させる。
* **陥りやすい罠 (Antipatterns)**:
  * 古い `get_window_state` で取得した `element_token` を画面遷移後に使い回し、スナップショット不一致エラーを発生させるケース。
  * 非MITライセンス（AGPL-3.0）を含む `cua-perception` 拡張をライセンス確認なしに商用製品へバンドル・再配布してしまうケース。
  * macOSのアクセシビリティ・画面収録権限を付与しないまま実行し、空のツリーや黒塗りのスクリーンショットを取得してしまう初期設定ミス。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit（r/LocalLLaMA、r/ClaudeAI等）、GitHub Discussions / Issues
* **総合評価**: G2・Capterra等のBtoB SaaSレビューサイトでの数値スコアは未掲載（GitHubスター数 33,600超と極めて高いコミュニティ支持を獲得）
* **ポジティブな評価**:
  * 「従来のVMやリモートデスクトップ型と異なり、自分のマウスカーソルを乗っ取られずに裏でアプリを動かせるのが画期的」（Reddit / Hacker Newsより要約）
  * 「PyAutoGUIのような脆い座標スクリプトではなく、OSのアクセシビリティ層と画像を組み合わせているため安定性が高い」（開発者コミュニティより要約）
  * 「Apple Silicon上のLumeやCua Spacesと組み合わせることで、高速で安全なサンドボックス環境を手軽に作れる」（Hacker Newsより要約）
* **ネガティブな評価 / 改善要望**:
  * 「Electronアプリや独自描画UI（ゲームや一部Webコンテンツ）ではアクセシビリティツリーが不完全な場合があり、座標フォールバックの調整が要る」（GitHub Issuesより要約）
  * 「WindowsやLinux Waylandの各コンポジタ固有の挙動差異（入力文字種やウィンドウフォーカス等）への対応に細かなアップデートを追う必要がある」（GitHub Issuesより要約）
  * 「Cua SpacesのFSLライセンスや `cua-perception` のAGPLライセンス境界を事前に確認する必要がある」（技術ブログ・コミュニティより要約）
* **特徴的なユースケース**:
  * ユーザーがターミナルでコーディングを続けながら、バックグラウンドでLibreOffice CalcやInkscape等のGUIアプリを複数セッション並列操作させるマルチプレイヤー開発ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-02**: Cua Driverインストーラ版を **v0.71.1** へ更新。`type_text` に文字列をトリミングせずそのまま入力する `literal` オプションを追加し、Linux XTestでのCaps Lock時の大文字小文字保持やChromeローカライズUI検出を改善。
* **2026-12-01**: **v0.70.7** をリリース。macOSバックグラウンド `type_text` / `press_key` の改善、GNOME Waylandヘルパーへの `Move` 操作追加、録画レンダリングのアイドル時間早送り機能を実装。
* **2026-11-30**: **v0.70.0** にて `cua-driver mcp --text-only` オプションを追加し、テキスト専用モデル向けに画像を返さないモードをサポート。
* **2026-09-30**: **v0.31.0** をリリース。Windows WinUI3ハーネス対応、CUA-S1意思決定モデルのネイティブ統合評価、および `cua-perception` / `jev-use` のプレビュー表記を解除（一般提供化）。
* **2026年秋〜冬**: Google AI Studioの公式パートナーガイド「Computer use with Gemini and Cua Driver」が公開され、Gemini Interactions APIおよびAntigravityとの公式連携リファレンスが整備された。

(出典: [trycua/cua GitHub Releases](https://github.com/trycua/cua/releases) / [trycua/cua コミット履歴](https://github.com/trycua/cua/commits/main/libs/cua-driver))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Cua Driver | Computer use（Gemini） | agent-desktop | UI-TARS Desktop | Microsoft Scout |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **操作方式** | バックグラウンド操作（非フォーカス占有） | ◎<br><small>OS層へ直接入力配信</small> | △<br><small>実行環境ドライバに依存</small> | ◯<br><small>AX経由でバックグラウンド可</small> | ×<br><small>主に前面GUI操作</small> | △<br><small>ローカル/クラウド併用</small> |
| **認識方式** | アクセシビリティツリー＋画像併用 | ◎<br><small>1回の呼出で両方を同期取得</small> | △<br><small>基本は視覚（画像）ベース</small> | ◎<br><small>AXツリー主体の高速操作</small> | ◯<br><small>視覚VLM主体（OSWorld対応）</small> | ◯<br><small>Work IQ + 画面認識</small> |
| **対応OS** | クロスプラットフォーム（Win/Mac/Linux） | ◎<br><small>3OSのネイティブAPI対応</small> | ◎<br><small>ブラウザ・3OS・Android</small> | ×<br><small>macOS専用</small> | ◎<br><small>Windows/macOS/Linux</small> | △<br><small>Windows/M365中心</small> |
| **連携性** | MCP / CLI / 多言語SDK | ◎<br><small>MCP・CLI・Py/TS/Rust</small> | ◯<br><small>Gemini API / SDK</small> | ◯<br><small>CLI・MCP対応</small> | △<br><small>専用アプリ中心</small> | △<br><small>M365エコシステム中心</small> |
| **モデル自由度** | 任意LLM（BYOM）対応 | ◎<br><small>Gemini・Claude・ローカル可</small> | ×<br><small>Geminiモデル専用</small> | ◎<br><small>任意のMCPクライアント</small> | ◯<br><small>UI-TARSモデル最適化</small> | ×<br><small>Microsoft Copilot専用</small> |
| **非機能要件** | 日本語ドキュメント・UI | △<br><small>英語中心</small> | ◎<br><small>公式日本語ドキュメントあり</small> | △<br><small>英語中心</small> | ◯<br><small>多言語対応</small> | ◎<br><small>Microsoft公式日本語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Cua Driver** | クロスOS対応のバックグラウンドComputer-Use実行基盤 | フォーカスを奪わない操作、ツリー＋画像同期、MITライセンス、MCP/SDK完備 | 英語中心、OS権限設定やアプリ別差異の考慮が必要 | 任意のLLM（Gemini等）でWindows/Mac/Linuxのネイティブアプリを裏で自律操作したい場合 |
| **Computer use（Gemini）** | Google公式の視覚ベースGUI操作API機能 | 正規化座標と推論意図出力、Google AI Studio統合、マルチモーダル精度 | 実行ドライバは別途用意が必要（Cua Driver等と併用） | Geminiモデルを頭脳としてWeb・デスクトップ・Android操作を構築したい場合 |
| **agent-desktop** | Vercel Labs製のmacOS特化AX操作CLI/MCP | macOS Accessibilityツリーに特化した極めて高速・軽量な動作 | macOS専用でWindows/Linux非対応 | macOS環境のみで完結し、軽量なアクセシビリティ操作を行いたい場合 |
| **UI-TARS Desktop** | ByteDance製のGUIエージェントアプリ＆専用VLM | 視覚認識（VLM）による汎用GUI操作、GUIアプリとして単体導入が容易 | 操作中に画面・マウスを占有しがち | 専用GUIアプリで手早く視覚ベースのデスクトップ自動化を試したい場合 |
| **Microsoft Scout** | Microsoft 365連携の業務向けPC操作エージェント | M365 Copilot / Work IQとの深い統合、エンタープライズガバナンス | 高コスト・特定ライセンス必須、OSSではない | すでにM365 Copilotを全社導入している大企業の業務自動化 |

## **18. 総評**

* **総合的な評価**:
  * Cua Driverは、AIエージェントによるデスクトップ操作を「画面を乗っ取る脆い実験的デモ」から「日常業務と並行稼働できる実用的なインフラ（Computer-Use 2.0）」へと引き上げる極めて完成度の高いOSS基盤である。特にアクセシビリティツリーとスクリーンショットの同期取得、バックグラウンド入力配信、そしてMCP・CLI・多言語SDKの網羅性は他の類似ツールを一歩リードしている。
* **推奨されるチームやプロジェクト**:
  * Gemini Computer Use（Interactions API）やClaude Code、Antigravity等を活用し、自社業務アプリやローカル環境での自律自動化を構築したいAIエンジニアリングチーム。
  * macOS・Windows・Linuxを跨ぐネイティブアプリのE2EテストやRPA代替を、低コスト（MITライセンス）かつ高い保守性で実現したいQA・DX推進部門。
* **選択時のポイント**:
  * Gemini Computer Useを「頭脳（推論エンジン）」として採用する場合、Cua Driverはその「手足（実行ドライバ）」として最適なパートナー構成となる。macOSのみであれば軽量な `agent-desktop`、M365中心の大企業であれば `Microsoft Scout` も候補となるが、クロスOS対応・バックグラウンド実行・モデル非依存の柔軟性を求めるならCua Driverが第一選択肢となる。
