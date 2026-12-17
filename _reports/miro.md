---
title: Miro 調査レポート
tool_name: Miro
tool_reading: ミロ
category: 作図/ホワイトボード
developer: Miro
official_site: https://miro.com/
date: '2026-01-26'
last_updated: '2026-12-18'
tags:
  - SaaS
  - アジャイル開発
  - コラボレーション
  - 生成AI
  - プロジェクト管理
description: チームでのブレインストーミングから複雑なシステム設計、AIワークフロー、プロトタイピングまで、あらゆるコラボレーションを視覚的に実現するイノベーションワークスペース。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: $8/月
  target_users:
    - プロダクトマネージャー
    - エンジニア
    - UX/UIデザイナー
  latest_highlight: 2026年12月にPrototype Variations・Claude Design連携、Mermaid双方向編集、カスタム付箋カラーやLaser Pointerを追加
  update_frequency: 高
evaluation:
  score: 87
  base_score: 70
  plus_points:
    - point: 8
      reason: オンラインホワイトボードの枠を超え、高度な作図やAIワークフロー、プロトタイプ作成まで可能な多機能性
    - point: 5
      reason: Miroverseコミュニティによる5,000以上の豊富なテンプレート
    - point: 5
      reason: Jira, Slack, Microsoft 365, MCP連携など250以上のツールとの強力な連携
    - point: 4
      reason: Miro AI / Sidekicks / Flowsによる図の自動生成やワークフロー自動化などの支援機能
  minus_points:
    - point: -2
      reason: 大規模なボードでは動作が重くなる場合がある
    - point: -2
      reason: 多機能ゆえに、単純なホワイトボードとして使うには学習コストがやや高い
    - point: -1
      reason: オフライン環境では利用できない
  summary: 圧倒的な機能性とエコシステムを持つ、チームコラボレーションツールの決定版。単なるホワイトボード以上の価値を提供する。
links:
  documentation: https://help.miro.com/hc/en-us
relationships:
  related_tools:
    - Figma
    - Canva
    - draw.io (diagrams.net)
    - AFFiNE
---
# **Miro 調査レポート**

## **1. 基本情報**

* **ツール名**: Miro
* **ツールの読み方**: ミロ
* **開発元**: Miro
* **公式サイト**: [https://miro.com/](https://miro.com/)
* **関連リンク**:
  * ドキュメント: [https://help.miro.com/hc/en-us](https://help.miro.com/hc/en-us)
  * レビューサイト: [ITreview](https://www.itreview.jp/products/miro/reviews)
* **カテゴリ**: 作図/ホワイトボード
* **概要**: Miroは、チームが場所を問わずアイデアを共有し、協力してプロジェクトを進めるためのオンラインホワイトボードプラットフォーム（イノベーションワークスペース）。ブレインストーミング、図表作成、アジャイル開発の管理、AIを活用したワークフローやプロトタイピングなど、多岐にわたる用途で活用されている。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * リモートワークやハイブリッドワークにおけるコミュニケーションの質とスピードの向上
  * アイデア出しから実行計画、プロトタイプ検証までのプロセスの分断解消
  * 複雑なシステムやワークフローの可視化
* **想定利用者**:
  * プロダクトマネージャー、プロジェクトマネージャー
  * ソフトウェアエンジニア、システムアーキテクト
  * UX/UIデザイナー、マーケター
* **利用シーン**:
  * **アジャイル開発**: スプリントプランニング、レトロスペクティブ、カンバンボードやテーブルでのタスク管理
  * **製品設計**: ユーザーフロー図、ワイヤーフレーム、AIを活用した複数パターンのプロトタイプ作成・比較
  * **ワークショップ**: オンラインでの付箋を使ったブレインストーミング、Miro Engageによるライブ投票・Q&A
  * **システム設計**: AWS/Azure構成図やUML図、ER図、Mermaidコードと双方向連携した図解の作成

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー (PM・開発者・デザイナー)"]
    A["アイデア・要件・参考URLを入力"]
    D["Laser Pointerやコメントでレビュー"]
  end
  subgraph Miro["Miro キャンバス"]
    B["ボード上に付箋・ドキュメント・図形を配置"]
    E["ボード内容の確定・フレーム整理"]
  end
  subgraph AI["AI・MCP連携 (Flows / Claude)"]
    C["AI Flows・MCP経由で図解やプロトタイプ生成"]
  end
  subgraph External["外部ツール (Jira / Slack)"]
    F["付箋やテーブルをチケットへ双方向同期"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーが要件や参考資料をMiroキャンバス上に入力すると、Miro AI / FlowsやMCP経由で接続された外部AIエージェントが図解やプロトタイプ案を生成し、チームでライブレビュー（Laser Pointer・Suggesting Mode等）を行った上でJiraなどの開発ツールへシームレスに同期する。

## **3. 主要機能**

* **無限キャンバス**: 広大なスペースにテキスト、画像、ドキュメント（Miro Docs）、カスタムカラー対応の付箋などを自由に配置可能。Miro Docsでは変更提案モード（Suggesting Mode）にも対応する。
* **Miro AI / AI Workflows (Sidekicks & Flows)**: 自然言語からのマインドマップ生成、付箋の自動要約・分類に加え、「Sidekicks」（エージェント型AIアシスタント）と「Flows」（マルチステップのビジュアルAIワークフロー）により、PDFやMarkdownファイルを入力としたドキュメント・図・プロトタイプの自動生成を自動化（Enterprise向けにGA提供）。
* **高度な作図ツール**: 3,900以上のシェイプやアイコン（UML, AWS, Azure, ERD等）に加え、Mermaidコードから編集可能なネイティブ図形への変換・双方向編集に対応。さらにCSVインポート（フィールドマッピング対応）やTimeline/Kanbanと連携する高度なMiro Tables機能を備える。
* **インタラクティブ機能 & Miro Engage**: タイマー、投票、ビデオ通話、BGM、リアクションに加え、QRコード等で非登録者も参加できるライブエンゲージメント機能（Miro Engage）、複数人で使えるLaser Pointer（`Z`キー）、ボード間を連動移動するFollow Me Across Boardsを提供。
* **Miro Prototypes**: 静的なデザインやスクリーンショット、Figmaアセット、WebサイトのURL（ブランドカラー自動抽出）からインタラクティブなプロトタイプを生成可能。単一プロンプトから複数案を並列生成・比較できる「Prototype Variations」や、Claude Designからのワンクリック送信にも対応。
* **Miro MCP Server**: Model Context Protocol（MCP）サーバーを介し、ボードと任意のAIコーディングツール（Claude Code, Cursor, GitHub Copilot等）を接続。統一された`canvas_*`ツール群により、仕様・図解からのコード生成やキャンバスへのプロトタイプ展開を双方向で支援。
* **トークトラック (Talktrack)**: ボード上の操作を録画して共有でき、非同期での説明やフィードバックに利用可能。Enterprise向けには録画前のカスタム利用規約同意機能も備える。
* **ナレッジ統合**: Microsoft Copilot（ボード作成・カーソル帰属表示）、Glean、Gemini等のインテグレーションにより、組織のナレッジソースや外部AIへ直接アクセス可能。
* **開発者向けプラットフォーム**: REST API（Audit Logs API v2等）やWeb SDKを利用して、独自のアプリや連携機能を開発可能。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クラウド完結型のマルチテナントSaaSとして提供されており、Webブラウザおよびデスクトップアプリ（Windows/Mac）をクライアントとし、リアルタイム同期を担う分散バックエンドと接続する構成をとる（内部ソースコードやインフラ構成の詳細は非公開であり、以下は公式ドキュメントおよび公開されているAPI/SDK/MCP仕様から確認できる範囲の構成である）。
* **主要コンポーネントとデータフロー**:
  * **クライアント描画エンジン**: 無限キャンバス上で数千単位のオブジェクトを60FPSで滑らかに描画するため、DOMベースではなくWebGL / HTML5 Canvasを活用した高速レンダリングおよびビューポート仮想化（画面内オブジェクトの優先描画）を採用。
  * **リアルタイム同期・WebSocket層**: 複数ユーザーの同時編集やカーソル位置・Laser Pointerなどのエフェメラル（一時的）データを、WebSocketを介した低遅延な双方向通信で配信し、永続データ（付箋や図形の更新）と分離して処理・競合解決を行う。
  * **AI・外部連携層**: Miro AI / Flowsの推論基盤に加え、REST API、Web SDK、およびMiro MCP Serverを提供し、外部のLLMエージェント（Claude Code等）やプロジェクト管理ツール（Jira等）と構造化データを双方向にやり取りする。
  * **ガバナンス・永続化層**: ボードデータは暗号化ストレージに保存され、Enterprise Guard（Content Explorer、カスタム情報検出ラベル、Audit Logs API v2）を通じてアクセス制御やコンプライアンス監視が実行される。
* **特筆すべき要素技術**: WebGL/Canvasによる空間インデックス描画、WebSocketによるリアルタイム状態同期、Model Context Protocol（MCP）による外部AIエージェントとの標準化接続。

```mermaid
flowchart TB
  subgraph Client["クライアント層 (ブラウザ / デスクトップ)"]
    UI["WebGL / Canvas 無限キャンバスエンジン"]
    SDK["Miro Web SDK (カスタムアプリUI)"]
  end
  subgraph Realtime["リアルタイム同期層"]
    WS["WebSocket クラスター (状態同期・プレゼンス配信)"]
  end
  subgraph AI_Layer["AI・外部連携層"]
    Flows["Miro AI / Sidekicks & Flows"]
    MCP["Miro MCP Server (canvas_* ツール群)"]
    API["REST API / Webhook (Jira / Copilot等)"]
  end
  subgraph Governance["永続化・ガバナンス層"]
    DB["暗号化ボードストレージ (スナップショット・履歴)"]
    Guard["Enterprise Guard (Content Explorer / Audit Logs v2)"]
  end

  UI -->|"操作イベント・カーソル送信"| WS
  WS -->|"差分ブロードキャスト"| UI
  WS -->|"永続化コミット"| DB
  UI -->|"AI生成リクエスト"| Flows
  Flows -->|"図解・プロトタイプ反映"| WS
  MCP -->|"外部AIエージェント連携 (Claude Code等)"| WS
  API -->|"外部サービス双方向同期"| DB
  Guard -->|"監査ログ・データ検出"| DB
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Webブラウザ（Chrome, Edge, Firefox, Safariなど）またはデスクトップアプリ
  * Miroアカウント（Google, Slack, MicrosoftアカウントなどでのSSOも可能。Freeプランでも作成可能）
* **インストール/導入**:
  * ブラウザ版はインストール不要。
  * デスクトップ版は公式サイトからダウンロード可能（Windows/Mac）。
  * 開発者向けにWeb SDKやMCP連携を利用する場合は、Miro Developer Portalからアプリ登録やOAuth設定を行う（`pnpm dlx create-miro-app` 等でSDKプロジェクトを作成可能）。
* **初期設定**:
  * アカウント作成後、チーム（スペース）を作成し、メンバーを招待。
  * セキュリティ設定から2段階認証（2FA）を有効化（Freeプランを含む全プランで利用可能）。
  * 必要に応じてSlack、Jira、Microsoft Copilot、Miro MCPなどの連携アプリをインストール。
* **クイックスタート**:
  1. 「New board」をクリックして新しいボードを作成。
  2. 用途に合わせてテンプレート（例: Mind Map, Kanban, Flow）を選択、またはMermaidコードやMarkdownファイルをインポート。
  3. ツールバーから付箋、テキスト、Miro AIを選んで配置・生成を開始。

## **6. 特徴・強み (Pros)**

* **圧倒的なテンプレート数**: コミュニティベースの「Miroverse」には5,000以上のテンプレートがあり、ベストプラクティスを即座に導入できる。
* **強力な外部連携とMCP対応**: JiraやAzure DevOpsとの双方向同期に加え、Miro MCP ServerやClaude Design連携により、企画からAIコーディング・プロトタイピングまでをシームレスに接続できる。
* **オールインワン**: ブレインストーミング用ツール、作図ツール（Mermaid双方向編集含む）、テーブル/タスク管理、ライブ投票（Miro Engage）、プロトタイピングをMiro一つに集約できる。
* **直感的な操作性**: 誰でも直感的に使えるUIでありながら、ショートカットキー（`Z`でのLaser Pointer、`Shift + P`でのハイライター等）やアクセシビリティ設定も充実しており熟練者にも使いやすい。

## **7. 弱み・注意点 (Cons)**

* **パフォーマンス**: オブジェクト数が数千を超えるような超巨大なボードでは、読み込みや描画が遅くなる場合がある。
* **学習コスト**: 機能が非常に多いため、初心者が全ての機能（AI Workflows、Tables、Prototypes等）を把握するには時間がかかる。
* **オフライン利用**: 基本的に常時オンライン接続が必要で、完全なオフラインモードは提供されていない。
* **日本語対応とサポート**: UIや主要ドキュメントは日本語に対応しているものの、最新のChangelogや一部の高度な開発者向けドキュメント・AI機能のプロンプト最適化は英語先行となる場合がある。
* **モバイル体験**: タブレットやスマホアプリも存在するが、複雑な編集作業はPC版に比べて行いにくい。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | 無料 | 編集可能なボード3つまで、Miro AI（月間クレジット制限あり）、基本テンプレート、2FA対応 |
| **Starter** | $8/ユーザー/月 (年払い)<br><small>月払いは約$10/月</small> | 編集可能なボード数無制限、プライベートボード、高解像度エクスポート、90日間のボード履歴、25 Miro AIクレジット/月 |
| **Business** | $20/ユーザー/月 (年払い)<br><small>月払いは約$25/月</small> | 複数ワークスペース、SAML SSO、無制限ボード履歴、高度な作図・テーブル機能、Jira/Azure同期、Miro MCP、50 Miro AIクレジット/月、AI Workflows (Sidekicks & Flows) |
| **Enterprise** | 要問い合わせ | 企業向けセキュリティ（SCIM、データレジデンシー、SLA）、AI Workflows GA機能、カスタムAIクレジット、Enterprise Guard（Content Explorer、Audit Logs API v2等）アドオン対応 |

* **課金体系**: ユーザーライセンス単位の課金（年払いは月払いと比較して約20〜25%割引）。
* **追加オプション (Paid add-ons)**: Miro Prototypes、Miro Insights、Miro Portfolios、Enterprise Guardなど。
* **無料トライアル**: Businessプランなどで無料トライアルあり。

## **9. 導入実績・事例**

* **導入企業**: Cisco, Dell, Deloitte, HP, Kaiser Permanente, Liberty Mutual, Oktaなど、Fortune 100の99%が利用。
* **導入事例**:
  * **Cisco**: ハイブリッドワーク環境でのチームコラボレーション基盤として全社導入。
  * **Okta**: 製品開発プロセスにおけるアイデア出しからロードマップ策定までを一貫して管理。
* **対象業界**: ソフトウェア開発、コンサルティング、製造、金融など全業界。

## **10. サポート体制**

* **ドキュメント**: [Miro Help Center](https://help.miro.com/hc/en-us) に詳細なガイドと動画チュートリアルがある。
* **コミュニティ**: [Miro Community](https://community.miro.com/) フォーラムが活発で、ユーザー間でのQ&Aや機能リクエストが行われている。
* **公式サポート**: メールサポート（Starter以上）、専任CSM・プレミアムサポート（Enterpriseオプション）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST API（Audit Logs API v2等）、Web SDKが公開されており、ボード上のアイテム操作や外部システムとのデータ連携が可能。
* **外部サービス連携**:
  * **Jira / Azure DevOps / Asana**: 付箋やMiro Tablesとチケットの双方向同期。
  * **AIインテグレーション**: Microsoft Copilot（ボード作成・カーソル帰属表示）、Glean、Geminiとのナレッジ連携。
  * **MCP・デザイン連携**: Miro MCP Server（`canvas_*`ツール群）経由でのClaude Code / Cursor / GitHub Copilot連携、およびClaude Designからのワンクリック送信。
  * **Slack / Microsoft Teams**: 通知の受け取りや、アプリ内でのボード展開。
  * **Google Workspace / Microsoft 365**: ドキュメントの埋め込みやSSO連携。
  * **Figma / Adobe XD**: デザインファイルの埋め込みやプロトタイプ変換連携。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **JavaScript / TypeScript** | ◎ | Web SDKはJS/TSベースであり、型定義も提供されているため開発体験が良い。 | 特になし |
| **React** | ◎ | Miro Web SDKはReactとの親和性が高く、カスタムアプリのUI構築が容易。 | 公式のUIコンポーネントライブラリ（Mirotone）の活用が推奨される。 |
| **Python** | ◯ | REST APIを利用して、データ分析やバッチ処理、MCPクライアント連携を行うのに適している。 | Web SDK（フロントエンド操作）は利用できない。 |
| **Node.js** | ◎ | REST APIのバックエンド処理、OAuth認証フロー、カスタムMCP連携の実装に最適。 | 特になし |

## **12. セキュリティとコンプライアンス**

* **認証**: SSO (SAML 2.0 / SCIMプロビジョニング), 2段階認証 (2FA：Freeプランを含む全プランで利用可能)。Enterpriseではドメイン管理も可能。
* **データ管理**: 転送中および保存データの暗号化 (TLS 1.2+, AES-256)。Enterprise GuardによるContent Explorer（ボードコンテンツの横断監視）、カスタム情報検出ラベル、Audit Logs API v2、Talktrackのカスタム利用規約同意など高度なデータガバナンスに対応。
* **準拠規格**: ISO 27001, SOC 2 Type II, SOC 3, GDPR, TISAX, NIST。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 非常にスムーズなズーム・パン操作が可能で、付箋を貼る、線を繋ぐといった基本操作が心地よい。色のみに依存しない識別モード（Differentiate without color）やコラボレーションサウンドなどアクセシビリティ設定も強化されている。
* **学習コスト**: 基本操作は数分で覚えられるが、「AI Workflows（Flows/Sidekicks）」「Miro Tables」「Miro Prototypes」や開発連携などの高度な機能を使いこなすには、公式のアカデミーやドキュメントを参照する必要がある。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **テンプレート活用**: ゼロから作らず、Miroverseから目的に近いテンプレートを探してカスタマイズする。
  * **フレーム機能**: ボード内を「フレーム」で区切ることで、プレゼンテーションモードでのスライドショーやPDFエクスポートが容易になる（テーマ連動の自動背景色にも対応）。
  * **MermaidとMCPの併用**: システム設計図をMermaidコードとして管理・双方向編集し、Miro MCP経由でAIコーディングツールへ仕様を直接渡す。
  * **タグと検索**: 付箋にタグやカスタムカラーを付け、アクティビティフィルターを活用することで、大規模ボードでの情報整理とキャッチアップを効率化する。
* **陥りやすい罠 (Antipatterns)**:
  * **整理整頓不足**: 無限キャンバスだからといって無秩序に配置しすぎると、どこに何があるかわからなくなる（「フレーム」で整理すべき）。
  * **バックアップ忘れ**: 重要なボードは定期的にバックアップ（.rtbファイルとしてエクスポート）を取ることが推奨される（Enterprise以外では制限がある場合も）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: ITreview, Google検索 (G2, Capterraのレビュー引用)
* **総合評価**: 4.8/5.0 (G2より引用), 4.7/5.0 (Capterraより引用)
* **ポジティブな評価**:
  * 「リモートワークでの会議がMiroのおかげで劇的に効率化した」 (ITreview)
  * 「Jiraとの連携機能が神。付箋をそのままチケット化できるのが便利すぎる」 (Google検索・レビューサイトより)
  * 「テンプレートが豊富で、どんな会議やワークショップにも対応できる」 (ITreview)
* **ネガティブな評価 / 改善要望**:
  * 「要素が増えすぎるとブラウザが重くなる」 (Google検索・レビューサイトより)
  * 「無料プランの制限（ボード3つ）が厳しく、すぐに有料プランが必要になる」 (ITreview)
  * 「機能が増えすぎてメニューが複雑になってきた」 (Google検索・レビューサイトより)
* **特徴的なユースケース**:
  * 単なる会議ツールとしてだけでなく、企業の「ナレッジベース」や「プロジェクトポータル」、さらにはAIエージェントへのコンテキスト共有ハブとして資料やリンクを集約するケースが増えている。

## **16. 直近半年のアップデート情報**

* **2026-12**: **Prototype Variations・Claude Design連携・Mermaid双方向編集**: 単一プロンプトから複数のプロトタイプ案を並列比較できる「Prototype Variations」やClaude Designからのワンクリック送信に対応。また、Mermaidコードとネイティブ図形の双方向変換・編集、カスタム付箋カラー（Hex/ブランドカラー）、テーマ連動フレーム、Laser Pointer（`Z`キー）を追加。
* **2026-11**: **Suggesting Mode・2FA全プラン解放・テーブルCSVインポート**: Miro Docsで変更提案モード（Suggesting Mode）を提供開始。さらにFreeプランを含む全プランで2FAが利用可能となり、Miro TablesのCSVフィールドマッピングインポート、付箋内リスト・行間調整、アクセシビリティ設定（色覚補助・コラボレーションサウンド）を追加。
* **2026-10**: **ボードアクティビティ追跡強化・Microsoft Copilot連携拡張**: 未読や種類・場所別のアクティビティフィルタリング機能を強化し、Microsoft Copilotによるボード作成時のカーソル帰属表示やMiro Tablesへの外部チケット取り込みを拡充。
* **2026-09**: **Audit Logs API v2移行とEnterprise Guard強化**: Audit Logs API v1を終了しv2へ統一。Enterprise向けにボード横断監視を行うContent Explorerや、データ検出用のカスタムラベル管理機能を追加。
* **2026-08**: **Miro MCP Serverの`canvas_*`統合とAPI整理**: MCPサーバーの旧`layout_*`および旧ボード読み書きツールを統一された`canvas_*`ツール群へ移行・刷新し、Miro Marketplaceアプリのセキュリティ審査要件を更新。
* **2026-07**: **AI Workflows (Sidekicks & Flows) のGA提供とMiro Engage展開**: Enterprise向けにFlowsとSidekicksを正式版（GA）として提供開始し、QRコード参加型のライブ投票・Q&A機能「Miro Engage（Beta）」を展開。
* **2026-06-08**: **Claude Code連携**: Miro Prototypesにて、MCP経由でClaude Codeと連携し、コーディングエージェントから直接キャンバス上にプロトタイプ画面を展開可能に。
* **2026-06-01**: **スクリーンショット・Figmaからのプロトタイプ変換**: 画像やFigmaのリンクから、UI構造とスタイルを維持したプロトタイプを自動生成する機能を追加。
* **2026-04-27**: **プロトタイプボタンのスタイル・URLベースのテーマ作成**: プロトタイプライブラリのボタンでのテキスト装飾やアイコン追加に対応。さらにプロンプトにURLを貼り付けることで、サイトのテーマ色をプロトタイプに自動適用可能に。
* **2026-04-20**: **図形の拡充とMarkdownインポート**: 開発やセキュリティなど幅広い用途向けの600種類の新しい図形を追加し、Markdownファイル（.md）の直接インポートに対応。
* **2026-04-06**: **ディバイダー（区切り線）の追加**: 形状・線およびプロトタイプライブラリから水平・垂直の固定区切り線が追加可能に。
* **2026-01-19**: **プロトタイプコネクタの表示切替**: プロトタイプ作成時のコネクタ（接続線）の表示/非表示を切り替え可能になり、視認性が向上。
* **2026-01-12**: **フォーカスモードでのピクセル指定**: 図形や画像などのサイズをピクセル単位で正確に指定可能に。
* **2025-12-08**: **高度なコンポーネント追加**: プロトタイプライブラリに、カレンダーやテーブルなどの高度なUIコンポーネントが追加。

(出典: [Miro Changelog](https://miro.com/changelog/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | Figma | Canva | draw.io |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 付箋・描画 | ◎<br><small>直感的で高機能</small> | ◯<br><small>FigJamで対応</small> | ◎<br><small>直感的・高速</small> | △<br><small>作図特化のため簡易的</small> |
| **作図機能** | UML/ER図等 | ◎<br><small>Mermaid双方向編集対応</small> | △<br><small>プラグイン等で対応</small> | △<br><small>基本図形のみ</small> | ◎<br><small>エンジニア向け作図特化</small> |
| **開発連携** | Jira・MCP連携 | ◎<br><small>双方向同期・Miro MCP</small> | ◯<br><small>Code Layers (Beta)等</small> | ×<br><small>非対応</small> | ◎<br><small>Jira連携・@drawio/mcp</small> |
| **デザイン** | プロトタイプ | ◎<br><small>Miro Prototypes / Variations</small> | ◎<br><small>業界標準の高度な設計</small> | ◯<br><small>簡易的な画面遷移</small> | ×<br><small>非対応</small> |
| **Web構築** | サイト公開 | ×<br><small>非対応</small> | ◯<br><small>Figma Sites対応</small> | ◯<br><small>Webサイト作成機能</small> | ×<br><small>非対応</small> |
| **AI機能** | AI支援/エージェント | ◎<br><small>Miro AI/Sidekicks/Flows</small> | ◎<br><small>Figma Agent対応</small> | ◎<br><small>Canva Craft/Brush統合</small> | ◯<br><small>AI Generate/MCP対応</small> |
| **非機能要件** | 日本語対応 | ◎<br><small>完全対応</small> | ◎<br><small>完全対応</small> | ◎<br><small>完全対応</small> | ◎<br><small>完全対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール** | 多機能オールインワン | 開発・デザイン・ビジネス全般に対応できる機能の広さと、Jira/MCP連携、AI Workflows。 | 高機能すぎて単純な利用には複雑に感じる場合がある。 | - |
| **Figma** | デザイナー向け | UI/UXデザインにおける業界標準ツール。Code Layersや強力なプロトタイプ機能。 | 複雑なプロジェクト管理や、エンジニア向けの高度なシステム構成図には向かない。 | 既にFigmaを導入しているデザインチームや、本格的なUIデザインと連動したブレスト用途。 |
| **Canva** | 非デザイナー向けデザイン | 豊富なテンプレートと独自モデル（Canva Craft/Brush）で誰でも簡単にデザイン作成可能。 | エンジニア向けのシステム図や複雑なプロトタイプ作成には不向き。 | プレゼン資料やグラフィック作成を伴うプロジェクトや、非デザイナー中心のチーム。 |
| **draw.io** | 作図特化 | 完全に無料で利用可能。エンジニア向けのシステム構成図やUML図、公式MCPサーバー連携に特化。 | コラボレーション機能や付箋・ライブ投票などのホワイトボード機能は限定的。 | エンジニアが個人や小規模チームでシステム設計図やUML図を素早く作成したい場合。 |

## **18. 総評**

* **総合的な評価**:
  * Miroは、単なるホワイトボードツールから「イノベーションワークスペース」へと進化しており、AI Workflows（Sidekicks & Flows）、Mermaid双方向編集、Miro Prototypes、そしてMCP経由のAIコーディングツール連携まで、開発・デザイン・企画の全工程をカバーする高い完成度を持つ。特に開発チームやプロダクトチームにとっては、Jira連携や作図機能の充実度から最も有力な選択肢である。
* **推奨されるチームやプロジェクト**:
  * アジャイル開発を行うソフトウェアチーム、プロダクトマネージャー、リモートワーク中心の組織、AIを活用した要件定義・プロトタイピングやシステム設計を行うプロジェクト。
* **選択時のポイント**:
  * 「何でもできる自由度」と「開発エコシステム・AIエージェントとの統合」を重視するならMiroが最適。逆に、Figmaを中心としたUIデザインフローがあるならFigJam、完全無料でローカル完結のシステム作図を重視するならdraw.ioも検討に値する。
