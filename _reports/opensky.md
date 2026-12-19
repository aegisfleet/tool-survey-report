---
title: Opensky 調査レポート
tool_name: Opensky
tool_reading: オープンスカイ
category: デスクトップ/GUIエージェント
developer: Saad Kamal（OSSコミュニティ）
official_site: https://saadkamal.github.io/opensky/
date: '2026-12-19'
last_updated: '2026-12-19'
tags:
  - AI
  - オープンソース
  - エージェント
  - 自動化
  - ローカルAI
description: macOS・Windows・Linux対応のオープンソースAIデスクトップエージェント。音声やテキストでアプリ起動やGUI操作を指示でき、ChatGPT・各種API・完全オフラインのローカルAIを柔軟に選択可能。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者・パワーユーザー
    - プライバシー重視のローカルAI利用者
    - デスクトップ作業を音声で効率化したいユーザー
  latest_highlight: 2026年12月18日にv0.9.2をリリース（Windows環境等での誤停止の大幅削減と誤ウィンドウへの入力防止強化）
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: macOS・Windows・Linuxのクロスプラットフォーム対応と、クラウドAI（ChatGPT/Gemini Live等）・完全ローカルAI（Whisper/Qwen3-VL/Ollama）の柔軟な切り替え
    - point: 5
      reason: フォーカス・ピクセル変化検証、送信/削除/課金前の承認プロンプト、独自ポインタによるマウス競合回避など多層的な安全ガードレール
    - point: 4
      reason: MITライセンスの完全無料OSSで、署名・公証済みインストーラ（Mac/Windows）やローカル完結コマンド・ワークフローを提供
    - point: 4
      reason: 極めて活発な開発サイクル（2026年12月公開直後から連日リリースを重ねv0.9.2へ到達）
  minus_points:
    - point: -3
      reason: Linux版では音声認識（Whisper）や内蔵ローカルVLMが標準同梱されておらず、Wayland（niri/Sway等）では一部機能に制約がある
    - point: -2
      reason: UI・ドキュメントともに英語中心であり、日本語音声コマンドやローカルフレーズの対応は限定的
    - point: -2
      reason: 公開初期段階（v0.9.2時点）のためWindows Smart App Controlや一部環境での検証が途上であり、SOC2等の企業向け認証は未取得
  summary: 完全ローカル実行とリアルタイムクラウド連携を両立し、誤操作防止ガードレールに優れた次世代OSSデスクトップエージェント。
links:
  github: https://github.com/saadkamal/opensky
  documentation: https://github.com/saadkamal/opensky/blob/main/PRODUCT.md
videos:
  youtube: https://youtu.be/w_N71mnSpYk
  youtube_shorts: https://youtu.be/iXsG-LG34bk
relationships:
  related_tools:
    - UI-TARS Desktop
    - Cua Driver
    - agent-desktop
    - Computer use（Gemini）
    - Ollama
---

# **Opensky 調査レポート**

## **1. 基本情報**

* **ツール名**: Opensky
* **ツールの読み方**: オープンスカイ
* **開発元**: Saad Kamal（OSSコミュニティ / 署名済みビルド配布元表記: Monstar Lab Pte Ltd）
* **公式サイト**: [https://saadkamal.github.io/opensky/](https://saadkamal.github.io/opensky/)
* **関連リンク**:
  * GitHub: [https://github.com/saadkamal/opensky](https://github.com/saadkamal/opensky)
  * ドキュメント: [Opensky Product Guide (PRODUCT.md)](https://github.com/saadkamal/opensky/blob/main/PRODUCT.md)
* **カテゴリ**: デスクトップ/GUIエージェント
* **概要**: Openskyは、OpenAIの「Skydive」に対するオープンソース（MITライセンス）の代替として開発された、macOS・Windows・Linux向けのAIデスクトップエージェントです。音声またはテキストで自然言語の指示を与えることで、アプリの起動、UI要素のハイライト、クリック、スクロール、文字入力といったデスクトップ操作を自動化します。ChatGPTアカウント（Codex経由）やOpenAI/Gemini/OpenRouter等のAPI接続に加え、内蔵のWhisperおよびQwen3-VL 2BやOllamaを用いた完全オフラインのローカル実行にも対応しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 商用のプロプライエタリなComputer-Useエージェントに伴う高額なサブスクリプション費用やベンダーロックイン、さらに「画面や音声データがすべてクラウドに送信される」というプライバシー上の懸念を解消しつつ、ターミナル操作不要で誰でも安全にデスクトップ操作を自動化できる環境を提供することを目的としています。
* **想定利用者**: ターミナルを使わずに音声でPC操作を効率化したい一般ユーザー、APIコストやデータ流出を抑えてローカルLLMでデスクトップ自動化を試したい開発者・AI研究者。
* **利用シーン**:
  * **音声によるハンズフリーPC操作**: 「スクロールして」「新しいタブを開いて」「ミュートボタンを指し示して」などを音声で即座に実行する。
  * **複数ウィンドウを跨いだ定型作業・情報検索**: ECサイトでのレビュー確認、ブラウザやチャットアプリへの定型入力（送信前に人間が承認）を自然言語で指示する。
  * **完全オフライン環境でのGUI自動化**: 機密データを含む画面を外部サーバーへ送信せず、ローカルのWhisperとQwen3-VL / Ollamaだけで操作を完結させる。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    U1["ショートカットでバーを起動し音声/テキスト指示"]
    U2["承認プロンプトを確認しAllowを実行"]
  end
  subgraph Opensky["Opensky (ローカル制御層)"]
    O1["内蔵Whisperで音声をテキスト化"]
    O2{"内蔵コマンド・ワークフローに一致?"}
    O3["ローカルで即時実行 (外部送信なし)"]
    O4["画面キャプチャと操作計画の検証"]
    O5["フォーカス・ピクセル変化を確認し操作実行"]
  end
  subgraph AI["AIプロバイダ (クラウド / ローカルVLM)"]
    A1["画面画像と指示を解析し最大8ステップの操作案を生成"]
  end
  subgraph OS["OS / 対象アプリ"]
    S1["クリック・入力・スクロールを反映"]
  end
  U1 --> O1
  O1 --> O2
  O2 -->|"一致"| O3
  O3 --> S1
  O2 -->|"不一致 (AI推論が必要)"| A1
  A1 -->|"tool_calls で操作手順を返却"| O4
  O4 -->|"送信・削除・課金等の確認が必要"| U2
  U2 --> O5
  O4 -->|"安全な操作"| O5
  O5 --> S1
```

* **代表的な流れ**: ユーザーがコマンドバーを呼び出して発話・入力すると、Openskyはまずローカルで組み込みコマンドや保存済みワークフローへの一致を判定し、該当する場合はAIを呼ばず即時実行します。AIの判断が必要な場合のみ選択中のプロバイダ（クラウドまたはローカルVLM）へ画面とテキストを送り、返却された操作ステップを安全チェックおよび必要に応じたユーザー承認を経てOSへ反映します。

## **3. 主要機能**

* **音声・テキストによる自然言語デスクトップ操作**: アプリ起動、クリック、ダブルクリック、右クリック、スクロール、テキスト入力、ショートカット送信など、14種類の定義済みアクションを組み合わせてGUIを操作します（任意のシェルコマンド実行は意図的に禁止されています）。
* **完全ローカル実行モード（オフライン対応）**: macOSおよびWindows版ではWhisperによるローカル音声文字起こしを標準同梱し、初回1.9GBのモデル（Qwen3-VL 2B）をダウンロードすることでインターネット切断状態でも動作します。さらにOllama、MonstarX Studio、Rapid-MLXとも接続可能です。
* **柔軟なクラウドAI・ライブ会話連携**: ChatGPTサブスクリプション（ローカルCodexプロセス経由）、OpenAI（`gpt-6.1-terra` / `gpt-realtime-2.1`）、Google（Gemini 4 Live / `gemini-4-neon`）、OpenRouter、Vercel AI Gateway、DeepSeek、TrustedRouterに対応しています。
* **ローカル即時コマンド & ワークフロー機能**: 「scroll down」「new tab」「zoom in」などの定型コマンドはAIに送信せずローカルで高速処理します。また、最大8ステップのローカルコマンド列をJSON形式で保存・再利用できるワークフロー機能（`save workflow` / `run workflow`）を備えています。
* **番号指定ナビゲーションと対象ポインティング**: `show numbers` でアクティブウィンドウ内のUI要素に番号ラベルを表示し `click 2` のように確定指定できるほか、「Point to the Search button」といった指示でクリックせずに画面上に青いマーカーで位置だけを指し示す機能を持ちます。
* **非破壊的な独自ポインタ（Mac / Windows）**: macOSとWindowsではOSのマウスカーソルを奪わずにOpensky専用の青いポインタを表示するため、エージェントの動作中もユーザー自身のマウス操作を妨げません。
* **多層的な安全ガードレールと承認フロー**: メッセージ送信・購入・削除・ファイル移動・録音などの高リスク操作の前には必ずプレビューを表示し、ユーザーによる **Allow** 承認を求めます。操作直前には対象ウィンドウのフォーカスと対象領域のピクセル変化を再検証し、状態が変わっていれば即座に停止します。

## **4. 動作原理・システム構成**

```mermaid
flowchart TD
  subgraph UI_Layer["フロントエンド / Electron レンダラー層"]
    Bar["コマンドバー (bar.js / overlay.js)"]
    Setup["セットアップ・設定画面 (setup.js / settings.js)"]
  end
  subgraph Core_Layer["ローカル制御・ガード層 (Electron Main)"]
    Voice["音声処理 (whisper.js / speech.js)"]
    Cmd["ローカルコマンド・ワークフロー (commands.js / workflows.js)"]
    Guard["入力ガード・変化検証 (input-guard.js / visibility.js)"]
    AI_Router["AI接続ルーター (providers.js / codex.js / gemini.js)"]
  end
  subgraph OS_Layer["OSネイティブ / アクセシビリティ層"]
    MacWin["macOS AX API / Windows UIA・独自ポインタ"]
    Linux["Linux X11 / Wayland (gnome-portal.py / wayland.js)"]
  end
  subgraph Model_Layer["推論バックエンド (選択式)"]
    LocalVLM["ローカルVLM (llama-server / Ollama / MonstarX Studio)"]
    CloudAPI["クラウドAPI (ChatGPT Codex / OpenAI / Gemini Live / OpenRouter等)"]
  end

  Bar --> Voice
  Bar --> Cmd
  Voice --> Cmd
  Cmd -->|"内蔵コマンド一致"| MacWin
  Cmd -->|"AI推論が必要"| AI_Router
  AI_Router --> LocalVLM
  AI_Router --> CloudAPI
  LocalVLM -->|"tool_calls"| Guard
  CloudAPI -->|"tool_calls"| Guard
  Guard -->|"承認 & フォーカス/ピクセル検証OK"| MacWin
  Guard -->|"承認 & 画面検証OK"| Linux
```

* **アーキテクチャ**: Electron（Node.js 24ベース）を基盤とした**ローカルファーストのデスクトップアプリケーション**です。クラウド専用バックエンドやユーザーアカウントを持たず、プロンプト制御・画面キャプチャ・入力ガード・承認UIのすべてをローカルプロセス内で完結させています。
* **主要コンポーネントとデータフロー**:
  * **音声・コマンド前処理**: 音声入力時はローカルの `whisper-server`（whisper.cpp）が発話末尾の無音を検知して先行文字起こしを開始し、組み込みコマンドに一致すれば外部へ一切データを送らずOS操作を実行します。
  * **コンテキスト最適化**: スクリーンショットは長辺最大1,440ピクセルにスケーリングされ、前回と画面が同一の場合は重複送信をスキップしてトークン消費とレイテンシを抑えます。
  * **モデルからの操作受信**: モデル応答はChat Completionsの `message.tool_calls` 経由で最大8ステップを受け取り、プレーンテキスト出力による意図しない実行を防止します。
* **特筆すべき要素技術**:
  * **厳格な事前・直前検証（Input Guard）**: Mac・Windows・X11環境では各アプリのアクセシビリティ情報からフォーカスウィンドウおよびコントロールIDを取得し、直前の画像と対象領域のピクセル差分を比較します。ユーザーが手動でクリックやタイピングを行った場合やウィンドウが切り替わった場合は、誤入力を防ぐため最大0.4秒の再確認後に自動停止します。
  * **サンドボックスと権限分離**: レンダラープロセス（コマンドバー）はサンドボックス化・コンテキスト分離されており、バー自身が自分の操作を自動承認できない設計となっています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * 対応OS: macOS（Apple Silicon）、Windows（x64）、Linux（x64 / X11・Wayland）
  * ソースビルド時のみ Node.js 24 および npm が必要（通常利用は配布インストーラで完結）
  * アカウント登録・クレジットカード: Opensky自体のアカウントは不要（ローカルAI利用時はAPIキーも不要）
* **インストール/導入**:
  * **macOS**: [GitHub Releases](https://github.com/saadkamal/opensky/releases) から署名・公証済みの `.dmg` をダウンロードし、Applicationsフォルダへドラッグします。
  * **Windows**: `.exe` インストーラ（Setup）または `.zip` をダウンロードして実行します。
  * **Linux**: AppImageまたは `tar.gz` を取得し、デスクトップ操作ツール（`docs/linux.md` 参照）を導入して実行します。
  * **ソースからビルドする場合**:

    ```bash
    git clone https://github.com/saadkamal/opensky.git
    cd opensky
    node scripts/check-lockfile.js
    npm ci --ignore-scripts
    npm start
    ```

* **初期設定**:
  * 初回起動時のセットアップ画面で接続先を選択します（「Use ChatGPT」「Keep it on this Mac/PC（1.9GBローカルモデル）」「各種APIキー」「Connect your own server」「Decide later」）。
  * macOSでは画面収録・アクセシビリティ・マイク権限の許可をガイドに従って有効化します。
* **クイックスタート**:
  * `Ctrl + Space`（macOSは `⌃ Space`）でバーを開き、APIキー不要のローカルテストとして `label Hello` と入力すると画面にラベルが表示されます。
  * 続いて `open a new tab` や `scroll down` を試すことで、ローカルコマンドの動作を即座に確認できます。

## **6. 特徴・強み (Pros)**

* **圧倒的なプライバシー制御と選択肢の広さ**: 「何が外部に送信されるか」が接続方式ごとに明確化されており、内蔵Whisper＋ローカルVLM構成を選べば音声も画面もPC外部へ一切出さずに利用できます。
* **高い安全性と誤操作防止設計**: 任意のシェルコマンドを実行させず14種類のGUIアクションに限定している点に加え、ウィンドウフォーカス監視・ピクセル一致検証・高リスク操作の承認必須化により、エージェントの暴走や誤送信リスクを極めて低く抑えています。
* **高速なローカル応答（先行文字起こし）**: 発話終了のポーズ中にローカルWhisperが先行して文字起こしを行うため、「scroll down」等の組み込みコマンドはクラウド往復なしで即座に反応します。
* **署名済みバイナリと低い導入障壁**: オープンソースでありながらmacOS版はApple公証済み、Windows版もコード署名済みインストーラが提供されており、非エンジニアでもすぐ使い始められます。

## **7. 弱み・注意点 (Cons)**

* **Linux環境での機能制限**: macOS・Windows版と異なり、Linux版にはWhisper音声認識と内蔵ローカルAIが同梱されておらず、別途ビルドやOllama連携が必要です。また、Wayland（特にniriやSway）では番号指定や録画、一部コマンドが制限されます。
* **日本語対応の限界**: UIは英語・韓国語・簡体字中国語・繁体字中国語に対応していますが日本語UIは含まれておらず、組み込み音声コマンドやドキュメントも英語中心です（中国語の一部スクロール・矢印コマンド等はあるものの、日本語のネイティブ対応は限定的です）。
* **ライブ会話利用時のデータ共有とコスト**: Gemini LiveやOpenAI Realtimeを有効にした場合、無音時も含めマイク音声と画面フレームが継続的に送信され、長時間接続ではトークン課金が膨らむ点に注意が必要です。
* **公開直後による検証途上の領域**: Windows 11のSmart App Control有効環境や一部のLinuxデスクトップ環境では動作検証が継続中であり、2026年12月末までは新機能追加よりバグ修正と信頼性向上を最優先としています。

## **8. 料金プラン**

Openskyソフトウェア自体はMITライセンスの**完全無料**です。クラウドAIプロバイダを利用する場合のみ、各社へのAPI利用料またはサブスクリプション費用が発生します（公式ドキュメント `docs/costs.md` の2026年12月時点試算に基づく）。

| 接続方式 / プラン | 料金 | 主な特徴・対象ユーザー |
|---|---|---|
| **Opensky 本体 + ローカル実行** | **無料** | 内蔵Whisper + Qwen3-VL 2B、Ollama、MonstarX Studio、内蔵コマンド。API課金ゼロで完全オフライン利用が可能 |
| **ChatGPT（Codex経由）** | **既存プラン枠内** | 個人のChatGPTサブスクリプション枠を利用（別途API請求なし） |
| **DeepSeek API (V4.1 Flash オフピーク)** | 約 $0.02 / 時間（通常利用目安） | テキスト＋スクリーンショットをオンデマンド送信。極めて低コスト |
| **OpenRouter (Gemini 4 Neon 等)** | 約 $0.55 / 時間（通常利用目安） | 複数モデルを単一APIキーで切り替え可能 |
| **Gemini Live (Google AI Studio)** | 約 $0.63〜$3.08 / 時間 | 音声と画面をリアルタイムストリーミング（共有時間により変動） |
| **OpenAI Realtime** | 約 $1.33 / 時間（miniは約 $0.22 / 時間） | OpenAIのリアルタイム音声・画面対話を利用 |

* **課金体系**: ソフトウェア本体は無料（課金なし）。クラウドAPI利用時のみ各プロバイダのトークン従量課金。
* **無料トライアル**: 本体無料のためトライアル制限なし（アカウント登録不要）。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月に公開されたばかりのオープンソースプロジェクトであるため、公式の法人導入事例は公開されていません。ただし、公開数日でGitHubスター数5,600超・フォーク数790超を獲得し、開発者コミュニティを中心に急速に普及しています。
* **導入事例**: 公開デモではECサイトでの製品レビュー検索（色違い商品のレビューである旨の自動指摘）や、ローカル環境での音声によるブラウザ・アプリ操作などが報告されています。
* **対象業界**: ソフトウェア開発、AI研究、個人生産性向上、プライバシー要件の厳しいローカルAI活用領域。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内に体系的なガイドが整備されています（[PRODUCT.md](https://github.com/saadkamal/opensky/blob/main/PRODUCT.md)、[SECURITY.md](https://github.com/saadkamal/opensky/blob/main/SECURITY.md)、[docs/local.md](https://github.com/saadkamal/opensky/blob/main/docs/local.md)、[docs/commands.md](https://github.com/saadkamal/opensky/blob/main/docs/commands.md)）。
* **コミュニティ**: [GitHub Discussions](https://github.com/saadkamal/opensky/discussions) および [GitHub Issues](https://github.com/saadkamal/opensky/issues) を中心に活発な議論・バグ報告・多言語翻訳レビューが行われています。
* **公式サポート**: 商用エンタープライズサポート窓口（電話・SLA付きチャット等）はなく、コミュニティベースのサポートおよびGitHub Security Advisoriesでの脆弱性受付のみ提供されています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API・CLI**: 外部向けREST APIサーバーは持ちませんが、ソース環境から `npm run cli -- "request"` でヘッドレスに近いテキスト指示が可能であり、OpenAI互換のChat Completions APIを話す任意のローカル/カスタムゲートウェイに接続できます。
* **外部サービス・モデル連携**:
  * **クラウドAI**: ChatGPT（Codex）、OpenAI API、Google Gemini API（Gemini Live）、OpenRouter、Vercel AI Gateway、DeepSeek、TrustedRouter
  * **ローカルAIランタイム**: Ollama、MonstarX Studio、Rapid-MLX、vLLM、LM Studio、Azure OpenAI（OpenAI互換エンドポイント経由）

### **11.2 技術スタックとの相性**

| 技術スタック / 環境 | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **macOS (Apple Silicon)** | ◎ | 署名・公証済みDMG、内蔵Whisper、ローカルVLM、独自ポインタすべてがフル機能で動作 | 初回に画面収録・アクセシビリティ権限の許可が必要 |
| **Windows 10/11 (x64)** | ◯ | 署名済みインストーラ、内蔵Whisper、独自ポインタに対応 | Smart App Control有効環境での検証が一部継続中 |
| **Linux (X11 / GNOME Wayland)** | △ | API接続・Ollama連携や基本操作に対応 | Whisperが別導入となり、niri/Sway等では機能制限あり |
| **Ollama / ローカルLLM基盤** | ◎ | `http://localhost:11434/v1` を指定するだけでビジョン対応モデルを自動判別・接続可能 | 画像認識＋ネイティブ `tool_calls` 対応モデル（Qwen3-VL等）が必須 |

## **12. セキュリティとコンプライアンス**

* **認証**: Opensky独自のユーザーアカウントやSSO（SAML/OIDC）はありません。ChatGPT連携時はローカルのCodex認証フローを、API連携時は各プロバイダのAPIキー（OSローカルに保持）を使用します。
* **データ管理**: 内蔵コマンドやローカルVLM利用時は音声・画面データ・ワークフロー定義（`workflows.json`）のすべてがローカルPC内に留まります。OpenAI API利用時はストレージ無効（storage turned off）で送信され、画面変化がないフレームは再送されません。ライブ会話（Gemini Live等）はセッション中のみ音声・画面を送信し、Stop押下で即時遮断されます。
* **準拠規格**: SOC 2やISO 27001などの第三者認証は取得していません（ローカル実行型のOSSデスクトップアプリのため、利用する外部AIプロバイダ側の規約・認証に依存します）。脆弱性報告はGitHub Private Security Advisoriesで受け付けています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 画面の邪魔にならないコンパクトなフローティングコマンドバーを採用しており、マウスを近づけると設定アイコンが表示される洗練されたUIを持ちます。承認プロンプトでは「何をクリック・送信しようとしているか」が明確に表示され、EscキーやStopボタン、独自ポインタなど直感的なコントロールが可能です。
* **学習コスト**: 初期セットアップウィザードが充実しており、macOSやWindowsではターミナルを一切開かずに数分で使い始められるため、一般ユーザーにとっても学習コストは非常に低い水準です。一方、LinuxでのWhisper構築やカスタムワークフローJSONの作成には若干の技術知識を要します。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **内蔵コマンドとAIの使い分け**: 画面スクロールやタブ操作などは組み込みコマンド（またはワークフロー）として実行し、視覚的理解が必要な操作のみVLMに委ねることで、応答速度を大幅に向上させAPIコストを削減できます。
  * **ローカルVLMの選定**: ローカル運用では画像認識精度と速度のバランスに優れた `qwen3-vl:2b-instruct`（Ollama）などのビジョン＋Tool Calling対応モデルを選択することが推奨されています。
  * **安全テスト環境の活用**: 新しいワークフローや複雑な操作を試す際は、機密情報を含むウィンドウを閉じ、空白ドキュメントやサンプルデータを用意した状態でテストします。
* **陥りやすい罠 (Antipatterns)**:
  * **ライブ会話の繋ぎっぱなし**: Gemini Live等のライブ会話をオンにしたまま離席すると、無音状態でもマイク音声と画面変化が継続送信され続け、意図しないトークン課金とプライバシー露出につながります。離席時は必ず **Stop** を押下してください。
  * **Tool Calling非対応モデルの接続**: カスタムゲートウェイ等で `message.tool_calls` を返せないモデルを指定すると、操作が実行されずバーに生のJSONテキストが表示される原因となります。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit（`r/LocalLLaMA` / `r/OpenAI`）、テック系ブログ・解説記事（2026年12月時点。なお、G2・Capterra・ITreview等のBtoB SaaSレビューサイトには公開直後のため未登録）。
* **総合評価**: 定量スコア未集計（G2/Capterra未掲載のため）。コミュニティ全体では「実用的なオープンソースSkydive代替」として非常に高い注目を集めています。
* **ポジティブな評価**:
  * 「高価な商用サブスクリプションやベンダーロックインを避けつつ、$0で音声・テキストによるデスクトップ自動化を実現できる点が素晴らしい」（Reddit / YouTubeレビュー要約）
  * 「OllamaとWhisperを組み合わせることで、画面データを一切外部クラウドに流さず完全オフラインで動かせるプライバシー性が魅力」（`r/LocalLLaMA` 等コミュニティ評価要約）
  * 「スクロールなどの基本コマンドが約260〜300ms程度で即応し、ローカルVLM（Qwen-VL系）でも1秒台でUI要素を正確に指し示せる」（ベンチマーク・技術ブログ要約）
* **ネガティブな評価 / 改善要望**:
  * 「OSの画面収録やアクセシビリティ権限を与える以上、モデルの誤認識やページ上のプロンプトインジェクションによる誤クリックのリスクには細心の注意が必要」（Hacker News / Reddit議論要約）
  * 「Linux環境での初期セットアップ（Whisperの別途ビルド等）やWaylandでの制約がMac/Windowsに比べてまだ多い」（コミュニティフィードバック要約）
  * 「メールや銀行・本番環境など重要操作では承認設定（Ask before）を絶対に緩めるべきではないという慎重論」（Redditセキュリティ議論要約）
* **特徴的なユースケース**:
  * オンラインショッピング中の商品比較・レビュー確認をハンズフリーで音声指示し、画面上の小さな注記（色違い商品のレビュー等）をAIに読み取らせる活用が公式デモおよびユーザー間で好評を得ています。

## **16. 直近半年のアップデート情報**

* **2026-12-18**: **v0.9.2** リリース — Windows環境を中心とした意図しない一時停止（誤停止）を大幅に削減し、誤ったウィンドウへの文字入力を防ぐフォーカス検証を強化。
* **2026-12-17**: **v0.9.1** リリース — macOS・Windows向けにユーザーのマウス操作を妨げない独自ポインタを導入。確認プロンプトの最適化と自動アップデート機構を強化。
* **2026-12-17**: **v0.9.0** リリース — UIデザインとセットアップフローを全面刷新し、macOS/Windowsでの即時音声利用および内蔵ローカルVLM構成をサポート。
* **2026-12-16**: **v0.8.0** リリース — アクティブウィンドウのUI要素に番号を振る「番号指定ナビゲーション」と、再利用可能な「ローカルワークフロー機能」を追加。
* **2026-12-15**: **v0.7.0** リリース — コマンドバーの小型化とUIコントロール認識精度の向上。
* **2026-12-15**: **v0.6.0〜v0.6.3** リリース — 署名済みインストーラ、ローカル音声制御、Mac/Linux/Windowsの自動アップデート基盤を導入。

（出典: [GitHub Releases](https://github.com/saadkamal/opensky/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Opensky | UI-TARS Desktop | Cua Driver | agent-desktop |
|:---:|:---|:---:|:---:|:---:|:---:|
| **操作方式** | 音声入力・ライブ会話 | ◎<br><small>内蔵Whisper・Gemini Live対応</small> | ×<br><small>テキスト指示中心</small> | ×<br><small>SDK/CLI経由</small> | ×<br><small>CLI/Cライブラリ</small> |
| **実行環境** | 完全ローカル/オフライン | ◎<br><small>内蔵Whisper+Qwen3-VL/Ollama</small> | ◎<br><small>Ollama/vLLM対応</small> | ◯<br><small>ローカルVLM連携可</small> | ◎<br><small>OSネイティブAPI直接操作</small> |
| **精度・安定性** | 非破壊的操作・誤操作防止 | ◎<br><small>独自ポインタ・承認・変化検証</small> | ◯<br><small>視覚+A11yツリー併用</small> | ◎<br><small>フォーカス非奪取実行</small> | ◎<br><small>A11yツリー+Ref ID同定</small> |
| **対象範囲** | クロスプラットフォーム | ◯<br><small>Mac/Win/Linux (Linux一部制限)</small> | ◯<br><small>Mac/Win/Linux</small> | ◎<br><small>Mac/Win/Linux安定対応</small> | ◎<br><small>Mac/Win/Linux+CDP</small> |
| **導入容易性** | 非エンジニア向けUI/導入 | ◎<br><small>署名済みGUIインストーラ</small> | ◯<br><small>デスクトップアプリ提供</small> | △<br><small>開発者向けSDK/MCP</small> | △<br><small>CLI/開発者向け</small> |
| **非機能要件** | 日本語対応 | △<br><small>一部対応・英語中心</small> | △<br><small>英語/中国語中心</small> | △<br><small>英語ドキュメント中心</small> | △<br><small>英語ドキュメント中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **Opensky** | 音声・テキスト両対応の一般ユーザー〜開発者向けOSSデスクトップエージェント | 内蔵Whisperによる即時音声認識、クラウド/ローカルの柔軟な切り替え、厳格な承認・誤入力ガード | Linux版は音声機能が別導入、日本語UI・音声コマンドが限定的 | - |
| **UI-TARS Desktop** | ByteDance製のVLMベース自律型GUIエージェント | 視覚情報とアクセシビリティツリーを統合した自律タスク遂行能力とOllama対応 | 環境構築やモデル準備に一定の技術知識が必要で、音声ライブ対話には非対応 | 自律的なマルチステップGUIタスクをVLM中心で実行したい場合 |
| **Cua Driver** | バックグラウンド実行に特化したOSSのComputer-Use基盤 | ユーザーのマウスやフォーカスを奪わずバックグラウンドで操作可能。MCPや各種SDKが充実 | エンドユーザー向けの音声UIやコマンドバーは持たない開発者向け基盤 | 自作のAIエージェントやMCPサーバーにデスクトップ操作を組み込みたい場合 |
| **agent-desktop** | Vercel Labs製のRust製高速A11yツリー操作CLI/ライブラリ | ピクセル推測に頼らずOSアクセシビリティツリー経由で確定的・高速に操作可能 | 独自描画UI（ゲーム等）は認識不可。音声対話やエンドユーザー向けGUIは非提供 | 開発者がエージェント用ツールとして高信頼なCLI/FFIドライバーを求める場合 |

## **18. 総評**

* **総合的な評価**:
  * Openskyは、OpenAI Skydiveのような最先端の音声・画面共有型デスクトップエージェント体験を、MITライセンスの完全無料OSSとしてmacOS・Windows・Linuxへ持ち込んだ画期的なプロジェクトです。「任意のシェル実行を許さない14アクション制限」「送信・課金・削除前の必須承認」「フォーカスとピクセル差分の直前検証」など、実用上の最大障壁であるセキュリティと誤操作リスクに対する設計思想が非常に堅実です。
* **推奨されるチームやプロジェクト**:
  * **プライバシー重視の個人・開発者**: 画面や音声を外部クラウドに出さず、Ollamaや内蔵ローカルVLMで安全なAIデスクトップ操作を試したいユーザー。
  * **日常業務の効率化を求めるパワーユーザー**: 署名済みインストーラで手軽に導入し、音声コマンドやローカルワークフローでブラウザ・アプリ操作を時短したいユーザー。
* **選択時のポイント**:
  * 開発者が自作エージェントにバックグラウンドGUI操作を組み込む用途であれば `Cua Driver` や `agent-desktop` が適していますが、「人間が目の前のPCを音声やテキストで対話しながら安全に自動操作する」ための完成されたデスクトップアプリを求める場合、Openskyは最も有力な選択肢となります。
