---
category: エージェントプロトコル
date: '2026-02-03'
description: 異なるプラットフォーム上のAIエージェント同士が相互に通信し、タスクを委任・連携するためのユニバーサルな標準プロトコル
developer: The Linux Foundation
evaluation:
  base_score: 70
  minus_points:
    - point: 0
      reason: プロトコル自体が新しいため、普及とエコシステムの拡大はこれから
  plus_points:
    - point: 5
      reason: 異なるエージェントフレームワーク間の壁を取り払う相互運用性
    - point: 5
      reason: MCPと補完関係にあり、ツール利用とエージェント連携を両立可能
    - point: 5
      reason: The Linux Foundationによる中立的な運営とオープン標準
  score: 85
  summary: エージェント間連携のデファクトスタンダードとなる可能性を秘めた、極めて重要なプロトコル
last_updated: '2026-09-11'
links:
  codewiki: https://codewiki.google/github.com/a2aproject/A2A
  deepwiki: https://deepwiki.com/a2aproject/A2A
  documentation: https://a2a-protocol.org/
  github: https://github.com/a2aproject/A2A
official_site: https://a2a-protocol.org/
quick_summary:
  has_free_plan: true
  is_oss: true
  latest_highlight: The Linux Foundationによる標準化と複数言語SDKの提供
  starting_price: 無料
  target_users:
    - AIエージェント開発者
    - プラットフォームエンジニア
  update_frequency: 高
relationships:
  related_tools:
    - Microsoft Agent Framework
    - AG-UI
    - A2UI
tags:
  - エージェント
  - オープンソース
  - プロトコル
  - 相互運用性
title: A2A Protocol 調査レポート
tool_name: A2A Protocol
tool_reading: エーツーエー プロトコル
---

# **A2A Protocol 調査レポート**

## **1. 基本情報**

* **ツール名**: A2A Protocol (Agent to Agent Protocol)
* **ツールの読み方**: エーツーエー プロトコル
* **開発元**: The Linux Foundation (コミュニティ主導)
* **公式サイト**: [https://a2a-protocol.org/](https://a2a-protocol.org/)
* **関連リンク**:
  * GitHub: [https://github.com/a2aproject/A2A](https://github.com/a2aproject/A2A)
  * CodeWiki: [https://codewiki.google/github.com/a2aproject/A2A](https://codewiki.google/github.com/a2aproject/A2A)
  * ドキュメント: [https://a2a-protocol.org/](https://a2a-protocol.org/)
* **カテゴリ**: AIエージェント基盤 / プロトコル
* **概要**: 異なるプラットフォームやフレームワーク（LangGraph, CrewAI, Semantic Kernelなど）で構築されたAIエージェント同士が、相互に通信し、タスクを委任したり連携したりするためのユニバーサルな分散型標準プロトコル。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 異なるフレームワークで作られたエージェント同士が通信できない「サイロ化」の解消。
  * エージェントが他のエージェントにタスクを依頼する際の標準的な手段の欠如。
* **想定利用者**:
  * AIエージェント開発者
  * AIプラットフォーム提供者
  * 複雑なワークフローを構築したいシステムエンジニア
* **利用シーン**:
  * **複雑なタスクの委任**: ユーザーのエージェントが、専門的な能力を持つ外部のエージェント（例：旅行予約エージェント）にタスクを委任する。
  * **マルチエージェントシステム**: 異なる組織や環境にあるエージェント同士が協調して問題を解決する。
  * **エージェント間交渉**: タスクの実行条件やパラメータについてエージェント同士で交渉を行う。

## **3. 主要機能**

* **相互運用性 (Interoperability)**: LangGraph, CrewAI, Semantic Kernel, カスタム実装など、異なる基盤のエージェントを接続可能。
* **複雑なワークフロー (Complex Workflows)**: エージェントがサブタスクを委任し、情報を交換し、アクションを調整して、単一のエージェントでは解決できない問題を解決。
* **セキュアで不透明 (Secure & Opaque)**: 内部メモリやツール、独自のロジックを共有することなく相互作用でき、セキュリティと知的財産を保護。
* **Agent Discovery**: `/.well-known/agent-card` を通じてエージェントの能力やエンドポイントを発見する仕組み。
* **標準API**: `sendMessage` (同期/非同期メッセージ送信) や `sendMessageStream` (ストリーミング応答) などの統一インターフェース。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: HTTP/RESTベースの分散型ピアツーピア通信、およびクライアント・サーバー構成
* **主要コンポーネントとデータフロー**:
  * **Agent**: LangGraphやCrewAI等で構築されたAIエージェント本体。
  * **A2A Server**: エージェントが外部からのメッセージを受け取るためのHTTPサーバー。
  * **A2A Client**: 他のエージェントのA2A Serverにメッセージを送信するためのクライアント。
  * **Agent Card (`/.well-known/agent-card`)**: エージェントの機能、エンドポイント、サポートするプロトコルバージョンなどを記述したディスカバリ用ファイル。
  * エージェントは自身をサーバーとして公開し、相手のAgent Cardを取得して通信エンドポイントを特定後、JSON形式のメッセージを送信する。
* **特筆すべき要素技術**:
  * **Agent Discovery**: インターネットの標準的な仕組みである `.well-known` ディレクトリを用いた探索機能。
  * **OpenID Connect (OIDC)**: エージェント間のセキュアな相互認証。

```mermaid
graph TD
    subgraph AgentA[エージェント A環境]
        CoreA[AIコア・LLM] <--> ClientA[A2A Client]
        CoreA <--> ServerA[A2A Server]
    end

    subgraph AgentB[エージェント B環境]
        CoreB[AIコア・LLM] <--> ClientB[A2A Client]
        CoreB <--> ServerB[A2A Server]
        CardB[(Agent Card<br>/.well-known/agent-card)]
    end

    ClientA -->|1. Discovery要求| CardB
    CardB -->|"2. エンドポイント・能力応答"| ClientA
    ClientA -->|3. sendMessage| ServerB
    ServerB -->|4. 処理委任| CoreB
    CoreB -->|5. 結果応答| ServerB
    ServerB -->|6. Response| ClientA
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Go, Python, JavaScript, Java, C#/.NET などの対応言語環境。
  * HTTPサーバーを公開できる環境（エージェント間通信のため）。
* **導入 (Pythonの場合)**:

  ```bash
  # パッケージのインストール (例)
  pip install a2a-python
  ```

* **初期設定**:
  * エージェントの機能を記述した Agent Card を作成し、公開サーバーに配置。
* **クイックスタート**:
  * SDKを使用してサーバーを立ち上げ、他のエージェントからのリクエストを待ち受ける設定を行う。詳細は各言語のGitHubリポジトリのサンプルを参照。

## **6. 特徴・強み (Pros)**

* **MCPとの補完関係**: MCP (Model Context Protocol) が「エージェントとツール」の通信を担うのに対し、A2Aは「エージェントとエージェント」の通信を担う。両者を組み合わせることで強力なシステムが構築可能。
* **プラットフォーム非依存**: 特定のベンダーやフレームワークにロックインされない、真にオープンな標準。
* **分散型アーキテクチャ**: 中央集権的なサーバーを介さず、インターネットの仕組み（HTTP/REST）を利用して直接通信が可能。
* **プライバシー保護**: 内部プロンプトや思考プロセスを隠蔽したまま、結果だけをやり取りできる。

## **7. 弱み・注意点 (Cons)**

* **普及の段階**: 比較的新しいプロトコルであり、すべての主要なエージェントフレームワークがネイティブ対応しているわけではない（SDKによる対応が必要）。
* **ネットワーク要件**: エージェント同士が通信するためには、相互にアクセス可能なネットワーク環境が必要（ファイアウォール設定など）。
* **認証・認可の複雑さ**: 異なる組織間のエージェント連携では、信頼関係の構築と認証設定（OpenID Connectなど）が必要になる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS** | 無料 | Apache License 2.0の下で自由に利用・改変が可能 |

* **課金体系**: プロトコル自体は無料。エージェントをホスティングするインフラコストのみ発生。

## **9. 導入実績・事例**

* **The Linux Foundation**: プロジェクトのホスト組織として管理・推進。
* **Google (ADK)**: GoogleのAgent Development Kit (ADK) との連携や、IBM ACPの統合などが進められている。
* **Cisco agntcy**: A2Aを利用したエージェントフレームワークを提供。

## **10. サポート体制**

* **ドキュメント**: [公式サイト](https://a2a-protocol.org/) に詳細な仕様とガイドがある。
* **コミュニティ**: GitHub DiscussionsやIssueを通じて開発者コミュニティと交流可能。
* **公式サポート**: The Linux Foundationプロジェクトとしてのコミュニティサポートが中心。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: RESTful APIベースの標準仕様。JSON形式でメッセージをやり取りする。
* **外部サービス連携**: エージェント自体がツールとして外部API（Stripe, Slackなど）を叩くことはMCPの領域だが、A2Aを使えば「Slack操作が得意なエージェント」に依頼する形で連携可能。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python** | ◎ | 公式SDKあり。AI開発の主流言語であり親和性高い。 | 特になし |
| **Go** | ◎ | 公式SDKあり。高パフォーマンスなエージェントサーバーに最適。 | 特になし |
| **JavaScript/TS** | ◎ | 公式SDKあり。Webアプリケーションとの統合が容易。 | 特になし |
| **Java / C#** | ◯ | 公式SDKあり。エンタープライズ環境での採用に有利。 | 特になし |

## **12. セキュリティとコンプライアンス**

* **認証**: OpenID Connect (OIDC) を利用したエージェント間の相互認証をサポート。
* **データ管理**: エージェント間の通信内容はHTTPSで暗号化されることを想定。内部状態は共有されない。
* **準拠規格**: オープンスタンダードとして設計されており、特定の企業の独自規格ではない。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: プロトコルであるため、直接的なUIは存在しない。開発者はSDKを通じて利用する。
* **学習コスト**: REST APIやOAuth/OIDCの知識があれば理解しやすい。MCPの概念を知っていれば、その対としての位置付けですぐに理解できる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **MCPとの併用**: ツール利用はMCP、他の自律的判断が必要なタスクはA2Aと使い分ける。
  * **Agent Cardの整備**: 自身の能力を正確に記述したAgent Cardを公開し、他のエージェントから発見されやすくする。
* **陥りやすい罠 (Antipatterns)**:
  * **過剰な分割**: 単純な関数呼び出しで済むものを無理にA2Aエージェント化してオーバーヘッドを増やす（「エージェントはツールではない」原則の誤解）。
  * **認証の省略**: 開発環境以外で認証なしでエージェントを公開すること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: 技術ブログ、GitHub、SNS
* **総合評価**: エージェント間通信の標準化として高い期待が寄せられている。
* **ポジティブな評価**:
  * 「エージェント開発における『ラストワンマイル』である相互運用性を解決する決定打」
  * 「MCPとA2Aの組み合わせで、AIエージェントのエコシステムが完成に近づいた」
  * 「GoogleやIBMなどの技術が統合されており、信頼性が高い」
* **ネガティブな評価 / 改善要望**:
  * 「まだ仕様が新しく、実装例が少ない」
  * 「既存のシステムに組み込む際のベストプラクティスがもっと欲しい」
* **特徴的なユースケース**:
  * 自律型エージェントの専門性を活かし、特定のタスク（例えば旅行予約）を別の特化型エージェントに委任するようなマルチエージェント連携が期待されている。

## **16. 直近半年のアップデート情報**

* **2026-09**: 各種言語のSDKが最新のAgent Discovery仕様に合わせてアップデートされる。
* **2026-06**: `.well-known/agent-card`のフォーマットが拡張され、OIDC認証フローとの統合が強化される。
* **2026-02**: ドキュメントサイトの整備と多言語SDK (Go, Python, JS, Java, .NET) の提供が進む。
* **2025年**: IBM ACP (Agent Communication Protocol) がA2A Protocolに統合されることが発表。
* **2025年**: Cisco agntcyフレームワークでの採用。

(出典: [GitHub Releases](https://github.com/a2aproject/A2A/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | A2A Protocol | Model Context Protocol | LangChain | 独自API連携 |
|:---:|:---|:---:|:---:|:---:|:---:|
| **通信対象** | 相手 | エージェント対エージェント | エージェント対ツール | 内部エージェント/ツール | システム対システム |
| **状態保持** | ステートフル | ◎<br><small>マルチターン対話</small> | △<br><small>基本ステートレス</small> | ◎<br><small>グラフ状態管理</small> | △<br><small>実装次第</small> |
| **標準化** | 統一規格 | ◎<br><small>Linux Foundation</small> | ◎<br><small>オープン標準</small> | △<br><small>フレームワーク依存</small> | ×<br><small>バラバラ</small> |
| **発見機能** | Discovery | ◎<br><small>Agent Card</small> | ◯<br><small>サーバー機能</small> | △<br><small>一部対応</small> | ×<br><small>手動設定</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **A2A Protocol** | エージェント間通信の標準規格 | 異なるフレームワーク間の壁を越えて連携できる。自律的な交渉や委任が可能。 | 相手もエージェントである必要がある。 | 複数の自律エージェントを連携させて複雑なワークフローを構築する場合。 |
| **Model Context Protocol** | エージェントとツールの接続規格 | エージェントに外部データや機能（計算機、DB検索など）を与えるのに最適。 | エージェント同士の複雑な交渉には向かない。 | エージェントに特定の機能（ツール）を持たせたい場合。 |
| **LangChain** | エージェント構築フレームワーク | エージェントの内部ロジック構築に強力。 | フレームワーク内の連携は得意だが、外部との標準的な接続方法は独自になりがち。 | 単一のエージェントシステムを構築する場合。A2Aと組み合わせて使うのがベスト。 |

## **18. 総評**

* **総合的な評価**:
  A2A Protocolは、これからの「Agentic Web（エージェントが活動するウェブ）」において、TCP/IPやHTTPのような基礎的な役割を果たす重要なプロトコルである。MCPが「手足（ツール）」を標準化したのに対し、A2Aは「言葉（コミュニケーション）」を標準化したと言える。
* **推奨されるチームやプロジェクト**:
  * 複数の特化型エージェントを連携させてサービスを構築しようとしているチーム。
  * 自社のエージェントを外部に公開し、他社のエージェントから利用してもらいたい企業。
* **選択時のポイント**:
  * 単にツールを使わせたいだけならMCPで十分。
  * 「判断」や「交渉」を含めて他のエージェントに任せたいならA2Aを採用すべきである。
