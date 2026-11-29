---
title: Aqua Voice 調査レポート
tool_name: Aqua Voice
tool_reading: アクアボイス
category: AIコーディング支援
developer: Aqua Voice
official_site: https://aquavoice.com/
date: '2026-03-01'
last_updated: '2026-11-29'
tags:
  - AI
  - コーディング支援
  - 開発者ツール
  - SaaS
  - 音声入力
description: 開発者やAIツールに特化し、画面のコンテキストを理解して高精度なテキスト変換や会議文字起こしを行う音声入力・AI生産性プラットフォーム
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: $10/月
  target_users:
    - 開発者
    - プロダクトマネージャー
  latest_highlight: 2026年10〜11月にAndroidアプリ、Aqua CLI/API/MCP、Notetaker、Maxプランを展開し、Voice Arena（US英語Mac部門）で1位を獲得
  update_frequency: 高
evaluation:
  score: 80
  base_score: 70
  plus_points:
    - point: 5
      reason: 独自音声認識モデル「Avalon 1.5 / avalon-2」による技術用語・AIプロンプトの極めて高い認識精度（Voice Arena 1位）
    - point: 4
      reason: 画面コンテキスト認識、Realtime Mode、Send Itコマンド、Notetaker、CLI/API/MCP連携など豊富な機能群
    - point: 3
      reason: Mac/Windows/iOS/Androidの主要全OS対応とSOC 2 Type II・ISO 27001・HIPAA・GDPR準拠
  minus_points:
    - point: -2
      reason: 無制限利用やRealtime Mode、Notetaker無制限などの高度機能には有料プラン（Pro $10/月〜、Max $19/月〜）が必要
  summary: AIコーディング支援ツールでのプロンプト入力からボット不要の会議文字起こし、CLI/MCP連携まで網羅し、開発者とチームの生産性を飛躍的に高める音声入力ツール
links:
  documentation: https://aquavoice.com/guide
relationships:
  related_tools:
    - Cursor
    - Claude Code
    - Typeless
    - VibeVoice
    - Notely Voice
    - OpenHinoVoice
    - Hex
---

# **Aqua Voice 調査レポート**

## **1. 基本情報**

* **ツール名**: Aqua Voice
* **ツールの読み方**: アクアボイス
* **開発元**: Aqua Voice (Y Combinator W24)
* **公式サイト**: [https://aquavoice.com/](https://aquavoice.com/)
* **関連リンク**:
  * ドキュメント: [https://aquavoice.com/guide](https://aquavoice.com/guide)
  * 変更履歴: [https://aquavoice.com/changelog](https://aquavoice.com/changelog)
  * 料金プラン: [https://aquavoice.com/pricing](https://aquavoice.com/pricing)
* **カテゴリ**: AIコーディング支援
* **概要**: Aqua Voiceは、開発者やAIツールのヘビーユーザーに向けて最適化された高度な音声入力・AI文字起こしプラットフォームです。独自の音声認識モデル「Avalon」を搭載し、画面上のコンテキスト（コードや既存のテキスト）を理解しながら、技術用語やAIプロンプトを高精度かつ低遅延でテキスト化します。また、ボット不要の会議文字起こし「Notetaker」や開発者向けのCLI・API・MCPサーバーも提供しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: タイピングによる思考の分断、長いプロンプトやドキュメント作成時の物理的な入力速度のボトルネック、および従来の音声認識における技術用語の誤変換を解消します。
* **想定利用者**: 開発者、プロダクトマネージャー、ライター、AIツール（Cursor、Claude Code、ChatGPTなど）を日常的に活用するユーザーおよびエンジニアリングチーム。
* **利用シーン**:
  * AIコーディング支援ツール（Cursor, Windsurf, Claude Code）や自律型AIエージェントへの詳細なプロンプト入力。
  * Slack、Discord、Microsoft Teamsなどのチャットツールでの迅速なステータス報告やコミュニケーション。
  * **Aqua Notetaker** を活用したオンライン会議（Zoom, Google Meet等）や対面会議のボットなし文字起こし・アクションアイテム抽出。
  * **Aqua CLI / MCP** を通じたターミナルからの音声ファイル文字起こしや、AIエージェントによるカスタム辞書の自動更新。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["ホットキーを押下し音声で指示"]
    E["出力結果の確認・追加編集"]
  end
  subgraph Client["Aqua Voice クライアント"]
    B["音声録音と画面コンテキスト取得"]
    D["対象アプリへテキスト注入"]
  end
  subgraph Cloud["Avalon クラウド基盤"]
    C["Avalonモデルによる認識・整形"]
  end
  subgraph Target["対象アプリ (Cursor/Slack等)"]
    F["プロンプト送信・メッセージ確定"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがホットキーを押して話しかけると、Aqua Voiceクライアントが音声と同時に画面上のコンテキストを取得し、クラウド上のAvalonモデルへ送信します。Custom Instructionsや辞書を適用して高精度にテキスト化された結果が対象アプリの入力欄に即座に注入され、必要に応じて「Send It」コマンドでハンズフリー送信まで完結します。

## **3. 主要機能**

* **独自の音声認識モデル「Avalon 1.5 / avalon-2」**: 技術用語（例: Kubernetes、PyTorch、Claude Codeなど）や自然言語プロンプトの認識に特化した独自モデルを搭載し、Voice Arena（US英語Mac部門）で1位を獲得する高い精度を誇ります。
* **コンテキスト認識 & File Tagging**: 画面上に表示されているテキストやコードの文脈を理解し、大文字・小文字の使い分けや適切なフォーマットで出力します。音声入力中にファイル名をメンションすることで、CursorやWindsurf上でファイルタグとして認識させることも可能です。
* **Voice Edit Mode（音声編集）**: テキストを選択した状態で「リスト化して」「フィラーを除去して」「英語に翻訳して」などの音声指示を出すことで、その場で文章を書き換えることができます。
* **Realtime Mode & 「Send It」コマンド**: 話している最中からツールバーへリアルタイムに文字がストリーミング表示される「Realtime Mode」（Maxプラン以上）に対応し、発話の最後に「send it」と言うだけでEnterキーを押さずにメッセージ送信・確定ができます（日本語・英語など主要言語に対応）。
* **Aqua Notetaker**: Zoom、Google Meet、Teams、Slackハドルや対面会議において、会議ボットを参加させることなくローカルのシステム音声とマイク音声を録音し、話者分離された文字起こしとAI要約（決定事項・次のアクション）を生成します。
* **Custom Instructions / Dictionary / Replacements**: 用途・アプリ別の出力スタイル指示（Custom Instructions）、固有名詞や社内用語の登録（Custom Dictionary、他ツールからのインポート対応）、定型文・URLへの自動置換（Replacements）を備え、全デバイス間で同期されます。
* **Aqua CLI・API・MCPサーバー**: ターミナルから音声ファイルの文字起こしや辞書管理を行えるCLI（`aqua`）、OpenAI SDK互換の `avalon-2` API、およびClaudeやCursor等から過去の音声入力履歴・Notetaker議事録・辞書へアクセスできるリモートMCPサーバーを提供します。
* **クロスプラットフォーム対応**: macOS（「Liquid Glass」半透明フローティングバーやデスクトップペット「Aqua Pet」対応）、Windows（ネイティブオーディオ最適化）、iOS（カスタムキーボード拡張）、Android（他キーボード上に重ねるフローティング「Aqua Button」）の主要4プラットフォームに対応しています。
* **多言語対応**: 日本語（認識エラー率を33%改善）や英語を含む約50言語の自動検知・文字起こしに対応しています。

## **4. 動作原理・システム構成**

```mermaid
flowchart LR
  subgraph Client["クライアント層 (Mac / Windows / iOS / Android / CLI)"]
    Mic["音声キャプチャ (マイク/システム音声)"]
    Ctx["画面コンテキスト取得 (アクセシビリティAPI)"]
    Inject["テキスト注入・クリップボード制御"]
  end
  subgraph Cloud["Aqua Voice クラウド基盤"]
    WS["WebSocket / HTTPS APIゲートウェイ"]
    Avalon["Avalon 音声認識・整形エンジン"]
    Sync["辞書・指示・履歴ストア (ZDR対応)"]
  end
  subgraph External["外部AIエコシステム"]
    MCP["Aqua MCPサーバー (/mcp)"]
    Agents["Claude Code / Cursor / ChatGPT"]
  end

  Mic -->|"音声ストリーム"| WS
  Ctx -->|"画面内テキスト文脈"| WS
  WS --> Avalon
  Sync -->|"カスタム辞書・指示"| Avalon
  Avalon -->|"整形済みテキスト"| Inject
  Sync --> MCP
  MCP -->|"履歴検索・辞書更新"| Agents
```

* **アーキテクチャ**: クラウド・クライアント連携型アーキテクチャを採用しています。各OSのネイティブクライアント（またはCLI）が低遅延の音声キャプチャと画面コンテキスト取得を担い、WebSocketおよびHTTPS経由でクラウド上の独自モデル「Avalon」へ送信してリアルタイム推論・整形を行います。
* **主要コンポーネントとデータフロー**:
  * **ネイティブクライアント**: macOSのアクセシビリティAPIやWindowsのネイティブオーディオパイプライン（マイク起動遅延122ms）を利用し、アクティブウィンドウのコンテキストを抽出して音声データと共に送信します。Androidではオーバーレイ表示の「Aqua Button」、iOSではシステムキーボード拡張として動作します。
  * **Avalon推論エンジン**: ユーザーのCustom DictionaryやCustom Instructionsを参照しながら音声をテキスト化し、技術用語のスペル修正や句読点・段落整形を行ってクライアントへ返却します。
  * **Aqua API & MCPサーバー**: 開発者向けAPI（`https://api.aquavoice.com/v1`）はOpenAI互換インターフェースを提供し、MCPサーバー（`https://api.aquavoice.com/mcp`）はOAuth認可を通じて外部AIクライアントと接続します。
* **特筆すべき要素技術**:
  * 独自開発の音声認識・言語処理モデル「Avalon 1.5 / avalon-2」。
  * リアルタイム音声ストリーミング向けのWebSocket通信。
  * 外部AIエージェントと安全に連携するためのModel Context Protocol（MCP）およびCLIスキル注入機構（`aqua setup claude` 等）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * macOS、Windows、iOS、またはAndroid環境（CLIはmacOS、Linux、Windowsに対応）。
  * インターネット接続（WebSocketおよびHTTPS通信が可能な環境）。
  * Aqua Voiceアカウントの登録（メールアドレスまたはAppleアカウント）。
* **インストール/導入**:
  デスクトップ版・モバイル版は公式サイト（[https://aquavoice.com/](https://aquavoice.com/)）、App Store、またはGoogle Playからインストールします。開発者向けのAqua CLIは以下のコマンドで導入できます。

  ```bash
  # macOS / Linux (Shell)
  curl -fsSL https://aquavoice.com/install-cli | sh

  # macOS / Linux (Homebrew)
  brew install aqua-voice/tap/aqua
  ```

* **初期設定**:
  1. デスクトップアプリを起動してログインし、マイク権限およびアクセシビリティ権限（画面コンテキスト取得・テキスト入力用）を許可します。
  2. 設定画面で起動用ホットキー（デフォルトは `Fn` キー等）を確認・変更します。
  3. CLIを利用する場合は `aqua auth login` で認証し、必要に応じて `aqua setup claude` などでAIエージェント連携を設定します。
* **クイックスタート**:
  * **デスクトップ**: CursorやSlackなどの入力欄にカーソルを合わせ、ホットキーを押しながら話して離すとテキストが即座に入力されます。
  * **CLI**: 以下のコマンドで音声ファイルを文字起こしできます。

    ```bash
    aqua transcribe memo.m4a > memo.txt
    ```

## **6. 特徴・強み (Pros)**

* **技術用語とAIプロンプトの卓越した認識精度**: 独自モデルAvalonにより、一般的な音声認識モデルでは誤変換されがちなプログラミング言語、ライブラリ名、最新AIモデル名などを高い精度でテキスト化します。
* **圧倒的な入力速度と低遅延**: 通常のタイピング（平均約40 WPM）と比較して約230 WPM相当の入力速度を実現し、Windows版でのマイク起動遅延122msなど高速なレスポンスを提供します。
* **充実した開発者エコシステム**: デスクトップアプリに留まらず、OpenAI互換API、CLI、リモートMCPサーバーを備えており、ターミナルやコーディングエージェントのワークフローへシームレスに組み込めます。
* **全主要プラットフォームとシームレスな同期**: Mac、Windows、iOS、Androidのすべてをカバーし、カスタム辞書や指示がリアルタイムに同期されます。
* **エンタープライズ水準のセキュリティ**: SOC 2 Type II、ISO/IEC 27001:2022、HIPAA（BAA対応）、GDPRに準拠し、ゼロデータ保持（ZDR）にも対応しています。

## **7. 弱み・注意点 (Cons)**

* **オフライン環境での利用不可**: 音声認識とコンテキスト整形をクラウド上のAvalonモデルで実行するため、常時インターネット接続が必要です（WebSocketを遮断するプロキシ環境では制限を受ける場合があります）。
* **高度な機能は上位プランが必要**: 無料プランには累計2,000単語・最初の3会議までの制限があり、Realtime Modeや「Send It」コマンド、Notetaker無制限利用にはMaxプラン（$19/月〜）が必要です。
* **UI・ドキュメントは英語中心**: 日本語の音声認識精度は大幅に向上していますが、アプリの設定UIや公式ガイド・変更履歴は主に英語で提供されています。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | 無料 | 累計2,000単語まで音声入力可能、Notetakerは最初の3会議まで、Voice Edit Mode・Aqua Pet対応 |
| **Pro** | $10/月 (年払い)<br>$12/月 (月払い) | 無制限の音声入力（Avalonモデル）、Mac/Windows/iOS/Android間の全デバイス同期 |
| **Max** | $19/月 (年払い)<br>$24/月 (月払い) | Proの全機能に加え、Realtime Mode、「Send It」音声コマンド、Notetaker無制限利用、新機能への早期アクセス |
| **Business** | $19/席/月 (年払い)<br>$24/席/月 (月払い) | 最小2席〜。一括請求、チーム共有辞書、詳細レポート、SAML SSO / SCIM、ゼロデータ保持（ZDR）、HIPAA/BAA対応 |

* **API料金**: `avalon-2` モデルを利用したAPI文字起こしは音声1時間あたり **$0.39**（10秒最低課金・秒単位計算、初回$1.00分の無料枠あり）。
* **課金体系**: ユーザー単位のサブスクリプション（年払い・月払い選択可）、およびAPIの従量課金。
* **学生割引**: `.edu` メールアドレスでの登録により、ProおよびMaxプランの年額料金が70%オフになります。

## **9. 導入実績・事例**

* **導入企業**: Product Huntをはじめとする多数のスタートアップやソフトウェア開発チーム。
* **導入事例**:
  * Product HuntのProduct Operations責任者は、フォーラムに投稿したコメントのすべてをAqua Voiceで作成したことを報告しています。
  * AIコードエディタと組み合わせて自然言語で開発を進める「Vibe Coding」の実践者から、思考の速度を落とさず指示を出せるツールとして広く採用されています。
* **対象業界**: ソフトウェア開発、SaaSスタートアップ、プロダクトマネジメント、医療・法務などコンプライアンス要件の高い専門領域（HIPAA対応後）。

## **10. サポート体制**

* **ドキュメント**: 公式のUser Guide（[https://aquavoice.com/guide](https://aquavoice.com/guide)）およびFAQ、API/CLI/MCPドキュメントが整備されています。
* **コミュニティ**: 公式Discordサーバーが運営されており、ユーザー間の情報交換、要望投稿、バグ報告が活発に行われています。
* **公式サポート**: メール（`support@withaqua.com`）でのサポートに加え、セキュリティ関連の問い合わせ窓口（`security@aquavoice.com`）およびTrust Centerが用意されています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API（Avalon API）**: ベースURL `https://api.aquavoice.com/v1` で提供されており、`POST /v1/dictations` やOpenAI SDK互換の `POST /v1/audio/transcriptions`（モデル: `avalon-2`）を通じて、独自アプリへの音声認識組み込みが可能です（Bearerトークン認証、環境変数 `$AQUA_API_KEY` 等で指定）。
* **Aqua MCPサーバー**: リモートMCPエンドポイント（`https://api.aquavoice.com/mcp`）を通じ、Claude Desktop、Claude Code、ChatGPT（Developer Mode）、Cursor、VS Code、ZedなどからOAuth認証経由で音声入力履歴やNotetaker議事録の検索、カスタム辞書の追加・更新を自然言語で指示できます。
* **Aqua CLI**: `aqua setup claude` や `aqua setup codex` コマンドにより、ターミナル型コーディングエージェントへAqua操作スキルを直接登録できます。
* **OSレベル連携**: 特定のプラグインなしであらゆるテキスト入力欄（Slack, Notion, Cursor, ターミナル等）へ直接入力できます。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **AIコードエディタ (Cursor, Windsurf)** | ◎ | 画面コンテキスト認識、File Tagging、MCP連携に対応し極めて快適 | 特になし |
| **CLI / コーディングエージェント (Claude Code等)** | ◎ | `aqua` CLIや `aqua setup claude`、コマンド認識に完全対応 | ターミナル実行前の目視確認を推奨 |
| **Python / OpenAI SDK利用アプリ** | ◎ | `base_url` を変更するだけで `avalon-2` をOpenAI互換APIとして呼び出し可能 | 音声入力はクラウドAPI通信が必須 |
| **チャット・ドキュメントツール (Slack, Notion)** | ◎ | Custom Instructionsでアプリごとに文体・改行ルールを自動切替可能 | 特になし |

## **12. セキュリティとコンプライアンス**

* **認証**: メールアドレス認証、Appleアカウントでのサインインに対応。BusinessプランではSAMLベースのSSOおよびSCIMプロビジョニングに対応しています。
* **データ管理**: デフォルトでPrivacy Modeやゼロデータ保持（Zero Data Retention）構成をサポートし、学習への利用をオプトアウト（またはBusinessプランで完全無効化）できます。HIPAAモードを有効化すると、ZDR要件に沿った処理が自動強制されます。
* **準拠規格**: **SOC 2 Type II** 監査完了、**ISO/IEC 27001:2022** 認証取得、**HIPAA**（BAA締結対応）および **GDPR** に準拠しています。詳細は公式Trust Centerで確認可能です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: macOSでは「Liquid Glass」と呼ばれる半透明の洗練されたフローティングバーを採用し、画面の作業を邪魔しません。Androidでは既存キーボードの上部に配置できるフローティング「Aqua Button」、デスクトップでは音声入力量に応じて成長する「Aqua Pet」など、直感的で親しみやすいUXを備えています。
* **学習コスト**: ホットキーを押して話すだけの基本操作は学習コストがほぼゼロです。Custom Instructions、Voice Edit Mode、CLI/MCP連携といった応用機能も公式ガイドに沿って段階的に習得できます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Vibe CodingとRealtime Modeの併用**: CursorやClaude Codeで実装指示を出す際、MaxプランのRealtime Modeで認識結果を確認しながら話し、「send it」でそのままプロンプトを送信することで、キーボードに触れずに開発サイクルを回せます。
  * **AIエージェントによる辞書メンテナンス**: `aqua setup claude` やAqua MCPを設定し、「このプロジェクトのドキュメントにある固有技術用語をAqua辞書に追加して」とエージェントに依頼することで、手動登録の手間を省けます。
* **陥りやすい罠 (Antipatterns)**:
  * **社内プロキシ環境でのWebSocket遮断**: 厳格な企業ネットワークではWebSocket通信がブロックされ、音声認識がタイムアウトすることがあります。事前に通信許可設定を確認してください。
  * **機密クレデンシャルの発話**: パスワードやAPIシークレットなどを音声で読み上げることは、周囲への音声漏洩リスクの観点から避けるべきです。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Apple App Store、Product Hunt、Google Play、X (Twitter)
* **総合評価**: 約4.8〜5.0 / 5.0（Apple App Store）、5.0 / 5.0（Product Hunt）
* **ポジティブな評価**:
  * 「Mac標準の音声入力や他社ツールと比べても認識精度とレスポンスが別次元。技術用語がそのまま正確に出力される」（X上の開発者）
  * 「iPhone版のVoice Edit Modeと高速な文字起こしにより、外出先でのメールやチャット返信が劇的に速くなった」（App Storeレビュー）
  * 「Vibe Codingにおいて思考を止めずにLLMへ長文コンテキストを渡せる不可欠なツール」（エンジニア）
* **ネガティブな評価 / 改善要望**:
  * AirPodsなどのBluetoothヘッドセット使用時に、マイク起動までのわずかな遅延を感じる場合がある。
  * iOSのサードパーティキーボード仕様上、初回セットアップ時のフルアクセス許可などOS側の確認ステップに戸惑うユーザーがいる。
  * 稀にデフォルトのショートカットキーが他のデスクトップアプリと競合することがある。
* **特徴的なユースケース**:
  * 会議ボットを同席させたくない商談や1on1ミーティングで、Aqua Notetakerをローカル起動して静かに議事録とアクションアイテムを生成する。

## **16. 直近半年のアップデート情報**

* **2026-11**: 独立系音声認識ベンチマーク「Voice Arena」のUS英語・Mac部門で1位を獲得。ボット不要の会議文字起こし・要約機能「Aqua Notetaker」をMac/Windows/iOS/Android全プラットフォームへ拡大展開。
* **2026-10**: **Aqua Voice for Android** をGoogle Playで正式リリース（既存キーボード上に重ねて使えるフローティング「Aqua Button」、Edit Mode、Notetaker対応）。あわせてmacOS向け「Liquid Glass」UI、Aqua Pet、Windows版のネイティブオーディオ最適化（マイク起動遅延を298msから122msへ2.4倍高速化）、日本語認識エラー率の33%削減などを展開。
* **2026-10-02**: **Aqua CLI（`aqua`）** をリリース。ターミナルからの音声ファイル文字起こし、辞書・置換のインポート管理、`aqua setup claude` / `aqua setup codex` によるAIエージェント連携に対応（あわせてOpenAI互換のAqua APIおよびAqua MCPサーバーを提供）。
* **2026-07**: 上位プラン「**Max**」プランを提供開始。発話中にリアルタイム表示する「Realtime Mode」、音声のみで送信を確定する「Send It」コマンド、Notetaker無制限利用を追加。
* **2026-06-03**: バージョン0.14.21リリース。カスタム辞書への単語の一括追加機能をサポート。
* **2026-06-01**: バージョン0.14.17リリース。組織向け管理機能（SSO、詳細ダッシュボード、チーム共有辞書機能）を追加。
* **2026-05-28**: バージョン0.14.8リリース。ストリーミングセッション中に「send it」と言うことで自動送信する機能を追加。
* **2026-04-13**: バージョン0.14.0リリース。デスクトップ向けにAvalon 1.5を有効化し、段落区切りなどのフォーマットを改善。iPhone版アプリおよびAppleでのサインインを提供開始。

(出典: [Aqua Voice Changelog](https://aquavoice.com/changelog))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Aqua Voice | Typeless | VibeVoice | Notely Voice |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 音声認識精度・技術用語 | ◎<br><small>AvalonモデルでVoice Arena 1位</small> | ◎<br><small>言い淀み除去と自然な文章整形</small> | ◎<br><small>長時間音声に強い高精度OSSモデル</small> | ◯<br><small>ローカル動作の標準的モデル</small> |
| **コンテキスト** | 画面認識・編集 | ◎<br><small>カーソル周辺文脈とVoice Edit対応</small> | ◎<br><small>アプリ別トーン調整とSpeak to edit</small> | ×<br><small>画面認識やコンテキスト機能なし</small> | ×<br><small>文字起こしメモに特化</small> |
| **拡張性** | 開発者連携・会議記録 | ◎<br><small>API/CLI/MCP・Notetaker完備</small> | △<br><small>アプリ入力中心（CLI/MCPなし）</small> | ◯<br><small>OSSライブラリとして組込可能</small> | ×<br><small>独立したメモアプリ</small> |
| **対応環境** | マルチプラットフォーム | ◎<br><small>Mac/Win/iOS/Android/CLI</small> | ◎<br><small>Mac/Win/Linux/iOS/Android</small> | △<br><small>開発環境・サーバー実行中心</small> | ◯<br><small>デスクトップ・モバイル対応</small> |
| **非機能要件** | 料金体系 | ◯<br><small>無料枠あり、Pro $10/月〜</small> | ◯<br><small>無料枠あり、有料 $12/月〜</small> | ◎<br><small>オープンソース・無料</small> | ◎<br><small>オープンソース・無料</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Aqua Voice** | 技術用語・AI開発に最適化されたクロスプラットフォーム音声入力＆会議記録ツール。 | Avalonモデルの高精度、画面コンテキスト理解、CLI/API/MCP連携、SOC 2/ISO 27001/HIPAA準拠。 | クラウド通信が必須。Realtime Mode等の高度機能はMaxプラン以上。 | CursorやClaude CodeでのVibe Coding、技術文書の執筆、ボット不要の会議文字起こしを一元化したい場合。 |
| **Typeless** | 言い淀み除去や自動フォーマットに優れた汎用AI音声入力アプリ。 | 100以上の言語サポートと翻訳機能、Linuxを含む幅広いOS対応、自然な文章整形。 | 開発者向けのCLI/MCP連携や会議Notetaker機能は限定的。 | メールやビジネス文書作成で、話し言葉をそのまま綺麗な文章・翻訳文へ整えたい場合。 |
| **VibeVoice** | Microsoftによるオープンソースの高性能音声AIモデルファミリ。 | 長時間音声への高い耐性と、OSSとして自社システムへ自由に組み込める柔軟性。 | エンドユーザー向けのOS常駐入力UIではなく、ライブラリ・モデル提供が中心。 | 開発者が自社プロダクトやローカル環境に音声認識・合成エンジンを組み込みたい場合。 |
| **Notely Voice** | 完全ローカル動作を特徴とするOSSのAI音声メモアプリ。 | オフライン環境や厳格なローカル環境でプライバシーを保ったまま文字起こし可能。 | 他アプリへの直接入力やコーディング支援機能を持たない独立メモツール。 | インターネット接続なし・完全ローカルで講義や会議を安全に文字起こししたい場合。 |

## **18. 総評**

* **総合的な評価**:
  Aqua Voiceは、2026年後半の大型アップデートにより、単なるデスクトップ音声入力ツールから「開発者・チーム向けの総合音声AIプラットフォーム」へと大きく進化しました。独自モデルAvalonによる圧倒的な技術用語認識精度に加え、Android対応による全主要OSの網羅、ボット不要のAqua Notetaker、そしてCLI・API・MCPサーバーの提供によって、AIコーディング支援から会議記録・エージェント連携までを一貫してカバーしています。
* **推奨されるチームやプロジェクト**:
  * Cursor、Windsurf、Claude CodeなどのAI開発ツールを標準導入し、Vibe Codingを実践している開発チーム。
  * SOC 2 Type II、ISO 27001、HIPAA準拠が求められるエンタープライズや医療・ヘルスケア関連組織。
* **選択時のポイント**:
  「自然な文章へのリライトや多言語翻訳」を重視する場合はTypeless、「完全ローカル・OSSでの運用」を求める場合はNotely VoiceやVibeVoiceが候補となります。一方で、**正確無比な技術用語の認識、画面コンテキスト連動、およびCLI/MCPを通じたAIエージェントとの深い統合**を求めるなら、Aqua Voiceが最も有力な選択肢となります。
