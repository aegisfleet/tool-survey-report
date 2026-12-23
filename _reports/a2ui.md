---
title: A2UI 調査レポート
tool_name: A2UI
tool_reading: エーツーユーアイ
category: エージェントプロトコル
developer: Google / A2UI Project
official_site: https://a2ui.org/
date: '2026-12-23'
last_updated: '2026-12-23'
tags:
  - AI
  - エージェント
  - オープンソース
  - 開発者ツール
  - 生成AI
description: AIエージェントが任意のコードを実行せず、宣言型JSONデータとネイティブコンポーネントカタログを用いて安全・低遅延に動的UIを生成するオープンソースのGenerative UIフレームワークおよびプロトコル。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AIエージェント開発者
    - フロントエンドエンジニア
    - モバイルアプリ開発者
  latest_highlight: 2026年11月に安定版A2UI v1.0をリリースし、双方向RPC・A2UI Express形式・マルチプラットフォーム公式レンダラーを整備
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 5
      reason: 実行可能コードではなく宣言型データのみをやり取りするセキュリティファーストな設計
    - point: 5
      reason: React・Angular・Lit・Flutter・SwiftUI・Jetpack Composeなどクロスプラットフォームのネイティブ描画に対応
    - point: 5
      reason: Apache-2.0のオープンソースでGitHubスター2万超、2026年11月にv1.0安定版到達など開発が非常に活発
    - point: 4
      reason: A2UI Express中間DSLによりトークン消費を約3分の1に削減し、低遅延ストリーミングを実現
  minus_points:
    - point: -3
      reason: 一部レンダラー（Jetpack Composeなど）やエコシステムでv0.9.1/v1.0のバージョン追従差があり、学習・検証コストが発生する
  summary: AIエージェントによるUI生成を安全・低遅延・ネイティブ体験で実現する有力なオープン標準であり、クロスプラットフォームなエージェントアプリ開発に適している。
links:
  github: https://github.com/a2ui-project/a2ui
  documentation: https://a2ui.org/
videos:
  youtube: https://youtu.be/seb6ozPvrL8
  youtube_shorts: https://youtu.be/EKEdQbXz0Cg
relationships:
  related_tools:
    - AG-UI
    - A2A Protocol
    - MCP Apps
    - CopilotKit
    - Vercel
---

# **A2UI 調査レポート**

## **1. 基本情報**

* **ツール名**: A2UI (Agent-to-User Interface)
* **ツールの読み方**: エーツーユーアイ
* **開発元**: Google / A2UI Project
* **公式サイト**: [https://a2ui.org/](https://a2ui.org/)
* **関連リンク**:
  * GitHub: [https://github.com/a2ui-project/a2ui](https://github.com/a2ui-project/a2ui)
  * ドキュメント: [https://a2ui.org/](https://a2ui.org/)
  * プロトコル仕様 (v1.0): [https://a2ui.org/specification/v1.0-a2ui/](https://a2ui.org/specification/v1.0-a2ui/)
  * A2UI Composer (ブラウザ試用): [https://a2ui-project.github.io/composer/](https://a2ui-project.github.io/composer/)
  * ロードマップ: [https://a2ui.org/roadmap/](https://a2ui.org/roadmap/)
* **カテゴリ**: エージェントプロトコル
* **概要**: A2UI（Agent-to-User Interface）は、AIエージェントがテキストだけでなくリッチでインタラクティブなUIを低遅延にストリーミング生成し、Web・モバイルの各プラットフォームでネイティブ描画するためのオープンソースのGenerative UIフレームワークおよびプロトコルである。LLMや意思決定モデルが任意のコード（HTML/JavaScript）ではなく、事前承認済みコンポーネントカタログを参照する宣言型JSONデータを出力することで、セキュリティとネイティブUXを両立する。2026年11月に安定版 **v1.0** がリリースされており、Apache License 2.0の下で開発が進められている（2026年12月時点でGitHubスター数約20,082、フォーク数約1,597）。

## **2. 目的と主な利用シーン**

* **解決する課題**: LLMを用いたAIエージェントはテキストやコードの生成に優れる一方、リモートや信頼境界（トラストバウンダリ）を越えてユーザーへリッチなUIを提示する際、任意コード実行・XSSなどのセキュリティリスクや、iframe埋め込みによるデザイン不一致・操作性低下が課題となっていた。A2UIはUIを「コード」ではなく「検証済みデータ」として表現することで、この課題を解決する。
* **想定利用者**: AIエージェント開発者、Web/モバイルフロントエンドエンジニア、マルチエージェント基盤を構築するプラットフォーム開発チーム
* **利用シーン**:
  * **動的なデータ収集フォーム**: 会話の文脈に合わせて、日付選択・スライダー・バリデーション付き入力欄などの専用フォームをリアルタイムに生成する。
  * **リモートサブエージェントからのUI委譲**: オーケストレーターが専門サブエージェント（旅行予約・承認ワークフローなど）にタスクを委譲し、その結果をホストアプリのネイティブウィジェットとしてシームレスに描画する。
  * **クロスプラットフォームなアダプティブUI**: 単一のサーバー側エージェントから、React・Angular・Lit（Web）、Flutter、SwiftUI（iOS）、Jetpack Compose（Android）へ共通プロトコルでUIを配信する。
  * **PIIや機密情報を保護するUI操作**: サーバー側・クライアント側のデータバインディングを分離し、決済情報や個人情報などの機密値をLLMに直接触れさせずにUI上で処理する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    U1["要望や指示を入力"]
    U2["ネイティブUIを操作・送信"]
  end
  subgraph Renderer["クライアント (レンダラー)"]
    R1["A2UIメッセージを受信・検証"]
    R2["カタログからネイティブUIを描画"]
  end
  subgraph AgentSDK["A2UI Agent SDK"]
    S1["出力を解析・Express形式を変換"]
    S2["アクション・RPCを処理"]
  end
  subgraph Model["LLM・意思決定モデル"]
    M1["UI記述とデータ構造を生成"]
  end
  U1 --> M1
  M1 --> S1
  S1 -->|"JSONペイロード配信"| R1
  R1 --> R2
  R2 --> U2
  U2 -->|"アクション・RPC送信"| S2
  S2 --> M1
```

* **代表的な流れ**: ユーザーの入力を受けたLLM・意思決定モデルがA2UIスキルに従ってUI記述（A2UI Expressなど）を生成し、Agent SDKが検証・コンパイルして標準A2UIプロトコルメッセージをレンダラーへ配信する。レンダラーは事前承認済みカタログに基づいてネイティブUIを描画し、ユーザーの操作結果やRPC呼び出しをAgent SDKへ送り返すことで双方向のインタラクションを実現する。

## **3. 主要機能**

* **宣言型UIプロトコル (v1.0)**: UI構造を隣接リストモデル（フラットなコンポーネントID参照）とJSONデータで表現し、段階的生成・ストリーミング更新に適したスキーマを定義する。
* **コンポーネントカタログ (`catalog.json`)**: ホストアプリ側がエージェントに利用を許可するコンポーネント定義・関数・プロンプト指針を事前定義し、任意コード実行やハルシネーションによる不正UI生成を防止する。
* **A2UI Express 推論形式**: モデルが冗長なJSONツリーを直接出力する代わりに、トークン効率に優れたコンパクトなDSL（`<a2ui>...</a2ui>` タグ内）を出力し、Agent SDKの `ExpressCompiler` がサーバー側で標準A2UIメッセージへ変換する。出力トークンを最大約3分の1に削減できる。
* **双方向関数呼び出し (RPC)**: v1.0で導入された `callRendererFunction` / `callAgentFunction` などの双方向RPCにより、すべてのUI操作をチャットストリーム経由にせず、レンダラーとエージェント間で直接データ取得や関数実行を行える。
* **データモデル分離とデータバインディング**: UI構造（Surface / Component Tree）とアプリケーション状態（Data Model）を分離し、JSON Pointerによるリアクティブなデータバインディングとクライアントサイド検証を提供する。
* **マルチプラットフォーム公式レンダラー**: Web（React, Angular, Lit）、クロスプラットフォーム（Flutter）、モバイルネイティブ（SwiftUI, Jetpack Compose）向けのレンダラーを提供し、WebViewやiframeに依存せずホストアプリの見た目・アクセシビリティを継承する。
* **マルチ言語 Agent SDK & スキル生成**: Python（`a2ui-agent-sdk`）、TypeScript（`@a2ui/agent`）、Dart（`a2ui_agent`）の公式Agent SDKを提供し、`SkillGenerator` によるカタログ交渉・プロンプト/スキル自動生成に対応する。
* **開発・評価ツール群**: スキーマ検証・型安全コード生成を行う A2UI CLI（`a2ui lint` / `a2ui codegen`）、ブラウザでUIを視覚作成できる **A2UI Composer**、シナリオ再生可能な **A2UI Theater**、Inspect AIベースの評価スイート（`eval/`）を備える。
* **MCP Apps・A2A相互運用**: `@a2ui/catalog-mcp` によるMCP Apps埋め込みや、MCP App内でのA2UIレンダリング、`a2ui-a2a` / `a2ui-adk` によるA2AプロトコルおよびGoogle ADK連携をサポートする。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 推論層（LLM・意思決定モデル）・トランスポート/コンパイル層（A2UI Agent SDK）・レンダリング層（A2UI Core + フレームワークアダプター + コンポーネントカタログ）の3層に疎結合化されたクライアント・サーバー型プロトコル。
* **主要コンポーネントとデータフロー**:
  * **推論層 (Inference)**: Agent SDKが生成したA2UIスキル・カタログ指針を参照し、LLM（Geminiなど）や意思決定モデルが A2UI Express などの交換可能な推論形式でUI構造とデータを出力する。
  * **Agent SDK・トランスポート層 (Transport)**: `ExpressCompiler` 等が出力ストリームを逐次パース・検証・マクロ展開し、安定したワイヤ形式（MIMEタイプ `application/a2ui+json`）のメッセージ（`createSurface` / `surfaceUpdate` 等）に変換してSSE / WebSockets / A2A経由で配信する。
  * **レンダリング層 (Rendering)**: 各プラットフォームのコアライブラリ（`@a2ui/web_core`、`a2ui_core`、`A2UISwiftCore` 等）がメッセージを受信・検証し、隣接リストのID参照からフレームワーク非依存のメモリ内UI表現とデータモデルを構築する。フレームワークアダプターがカタログ上のネイティブウィジェットへマッピングして描画する。
* **特筆すべき要素技術**:
  * **スワップ可能な推論形式**: ワイヤプロトコルとモデル向け推論形式（A2UI Express や実験的な決定木ベース形式 `a2ui-agent-experimental`）を分離し、モデル性能やレイテンシ要件に応じて最適化できる。
  * **厳密な信頼境界（Data-Not-Code）**: 実行可能スクリプトの転送を禁止し、JSON Schemaによるバリデーションと許可カタログ制約によって安全性を担保する。埋め込みWebアプリが必要な場合も `@a2ui/sandbox`（二重iframeサンドボックス）で隔離する方針をとる。

```mermaid
flowchart TB
  subgraph AgentSide["エージェント・サーバー側"]
    LLM["LLM・意思決定モデル"]
    SDK["A2UI Agent SDK<br/>(ExpressCompiler / 検証)"]
    ADK["A2A / ADK / MCP 連携層"]
    LLM -->|"A2UI Express / 推論形式"| SDK
    SDK --> ADK
  end

  subgraph Transport["トランスポート層"]
    Wire["application/a2ui+json<br/>(SSE / WebSockets / A2A)"]
  end

  subgraph ClientSide["クライアント・レンダラー側"]
    Core["A2UI Core<br/>(MessageProcessor / DataModel)"]
    Catalog["承認済みカタログ<br/>(catalog.json)"]
    Adapter["フレームワークアダプター<br/>(React / Angular / Lit / Flutter / SwiftUI / Compose)"]
    NativeUI["ネイティブUI描画"]
    Core --> Adapter
    Catalog --> Adapter
    Adapter --> NativeUI
  end

  ADK -->|"createSurface / surfaceUpdate"| Wire
  Wire --> Core
  NativeUI -->|"Action / callAgentFunction"| Wire
  Wire -->|"双方向RPC / ユーザー操作"| ADK
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Web/TypeScript開発: Node.js、パッケージマネージャー（npm / yarn / pnpm）
  * Pythonエージェント開発: Python 3.10+ および `uv`（または pip）
  * Dart/Flutter開発: Dart / Flutter SDK（`a2ui_cli` や `a2ui_flutter` 利用時）
  * Swift開発: Xcode / Swift Package Manager（`Package.swift`）
  * サンプル実行時: Gemini APIキー等のLLMプロバイダー認証情報（ライブラリ単体利用にアカウント登録は不要）
* **インストール/導入**:

  ```bash
  # リポジトリのクローン
  git clone https://github.com/a2ui-project/a2ui.git
  cd a2ui

  # Python パッケージの導入例
  pip install a2ui-core a2ui-agent-sdk a2ui-adk a2ui-a2a

  # TypeScript / Web パッケージの導入例（React利用時）
  pnpm add @a2ui/web_core @a2ui/react @a2ui/agent
  ```

* **初期設定**:
  * サンプル実行時は、環境変数にLLMのAPIキーを設定する（実キーはソースコードやドキュメントにハードコードしない）。

  ```bash
  export GEMINI_API_KEY="<YOUR_GEMINI_API_KEY>"
  ```

* **クイックスタート**:
  * **ブラウザで試す（インストール不要）**: [A2UI Composer](https://a2ui-project.github.io/composer/) でビジュアルエディタからA2UI JSONを生成でき、[A2UI Theater](https://a2ui-composer.ag-ui.com/theater) でLit・React・Angularレンダラーのストリーミング動作を確認できる。
  * **フルスタック体験**: 公式の [Quickstart](https://a2ui.org/quickstart/) に沿ってバックエンドエージェントとフロントエンドレンダラーを起動する。

## **6. 特徴・強み (Pros)**

* **セキュリティファーストな設計**: 実行可能コード（HTML/JS）を送信せず宣言型データと事前承認済みカタログのみでUIを構成するため、XSSや任意コード実行リスクを根本的に低減できる。
* **真のネイティブUI体験と高い移植性**: iframeに依存せずReact・Angular・Lit・Flutter・SwiftUI・Jetpack Composeのネイティブコンポーネントを描画するため、デザインシステムやアクセシビリティをそのまま引き継げる。
* **低遅延・低トークン消費（A2UI Express）**: ワイヤプロトコルとは別にコンパクトな推論形式（A2UI Express）を採用し、トークン消費量を約3分の1に抑えつつストリーミング描画の初動を高速化する。
* **双方向RPCと疎結合なデータバインディング**: v1.0の双方向関数呼び出し（`callRendererFunction` / `callAgentFunction`）により、チャット履歴を汚さずに動的なフォーム検証やデータ取得を行える。
* **充実したツールチェーンと相互運用性**: `a2ui_cli` による型安全コード生成、Composer/Theater、A2A・ADK・MCP・AG-UIとの連携が公式に整備されている。

## **7. 弱み・注意点 (Cons)**

* **バージョン追従差に注意が必要**: 仕様本体やPython/Swift/Web系パッケージがv1.0対応へ進んでいる一方、一部レンダラー（Jetpack Composeなど）や連携実装はv0.9.1追従の過渡期にある場合があり、依存バージョンの固定（例: `a2ui-agent-sdk` v0.15.0は `a2ui-core>=0.10.0,<0.11.0` 必須）が必要になる。
* **自由度の高いWebアプリ表現には不向き**: あくまでカタログに定義されたコンポーネントの組み合わせでUIを構成するため、完全カスタムのキャンバスエディタや自由なCSSスタイリングをサーバーから強制する用途には制限がある（その場合はMCP Apps等との併用が適切）。
* **導入時の学習コスト**: Surface・隣接リスト・Data Model・JSON Pointerバインディング・カタログ設計といったA2UI固有の概念を理解し、クライアント側とサーバー側の双方に統合する必要がある。
* **破壊的変更の頻度**: 開発スピードが非常に速く、`a2ui-core` / `a2ui-agent-sdk` / `a2ui_cli` / Swiftパッケージ等でマイナーバージョン更新に伴う破壊的変更（Breaking Changes）が頻繁に発生する。
* **日本語対応の状況**: 公式サイト・仕様書・ドキュメント・GitHub Discussionsは英語が中心である。プロトコル自体はUTF-8/多言語文字列を問題なく扱えるが、日本語での公式サポート窓口や国内向け解説記事はまだ限られている。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース (Apache-2.0)** | 無料 | 全仕様・SDK・レンダラー・CLIが商用利用を含め無料で利用可能 |

* **課金体系**: なし（Apache License 2.0のオープンソースソフトウェア）。ただし、エージェントが呼び出すLLM API利用料やホスティング環境（Cloud Run等）のインフラ費用は別途発生する。
* **無料トライアル**: 該当なし（常時無料）。

## **9. 導入実績・事例**

* **導入企業**: Google（Gemini Enterprise / Vertex AI Agent Engine / Google Workspace連携）、CopilotKit（AG-UI統合・A2UI Composer/Theater連携）など。
* **導入事例**:
  * **Google Cloud / Geminiエコシステム**: Vertex AI Agent EngineやCloud Run上でホストしたA2UI/A2A対応カスタムエージェントを、Google ChatアプリやGemini向けインタラクティブカードとして提供する構成が公式ドキュメントで紹介されている。
  * **CopilotKit / AG-UIエコシステム**: フルスタックAIエージェントアプリ向けに、AG-UIをトランスポート層・A2UIをUI層として組み合わせた統合体験（Day-Zero対応）が提供されている。
* **対象業界**: AIアプリ開発、エンタープライズSaaS、マルチプラットフォームのモバイル/Webサービス。

## **10. サポート体制**

* **ドキュメント**: 公式サイト（[https://a2ui.org/](https://a2ui.org/)）にて、クイックスタート、概念解説、v1.0/v0.9.1仕様書、カタログ作成ガイド、MCP連携ガイド、ロードマップが網羅的に提供されている。
* **コミュニティ**: GitHub Issuesおよび [GitHub Discussions](https://github.com/a2ui-project/a2ui/discussions) を中心に仕様提案や質問が行われている。
* **公式サポート**: オープンソースプロジェクトのため専用の有償サポート窓口は提供されていない（英語でのコミュニティ対応が中心）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API・プロトコル**: A2UI v1.0ワイヤプロトコル（`application/a2ui+json`）。SSE、WebSockets、HTTP、およびA2A Protocol等のトランスポート層上で動作する。
* **外部サービス連携**:
  * **A2A Protocol**: `a2ui-a2a` パッケージでマルチエージェント間通信とUIペイロード受け渡しを接続。
  * **Google ADK (Agent Development Kit)**: `a2ui-adk` パッケージでADKベースのエージェントへ統合。
  * **MCP / MCP Apps**: `@a2ui/catalog-mcp` でMCPツール呼び出し結果やUIリソースをA2UIサーフェス上に描画可能。逆にMCP App内部でA2UIを描画するガイドも提供。
  * **AG-UI / CopilotKit**: AG-UIイベントストリームを介してフロントエンドへA2UIペイロードを低遅延配信。
  * **LLMプロバイダー**: Geminiをはじめ、構造化出力・プロンプト指示に従える任意のLLMや意思決定モデルで利用可能。
  * **Vega / Vega-Lite**: リポジトリ内で `@a2ui/catalog-vegachart`（未公開/開発中）によるデータ可視化カタログも提供。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **React / Angular / Lit (Web)** | ◎ | `@a2ui/react`・`@a2ui/angular`・`@a2ui/lit` および `@a2ui/web_core` が公式npmパッケージとして提供 | パッケージ更新に伴う破壊的変更の確認が必要 |
| **Flutter / Dart** | ◎ | `a2ui_flutter`・`a2ui_core`・`a2ui_agent` がpub.devで提供され、`a2ui_cli` によるコード生成も利用可能 | CLIやcoreのバージョン整合性に注意 |
| **SwiftUI (iOS / macOS)** | ◯ | `A2UISwiftCore` / `A2UISwiftUI` がSwift Package Managerで公式提供 | バージョンアップ時のAPI変更頻度が高め |
| **Jetpack Compose (Android)** | ◯ | マテリアル3ベースの公式レンダラー対応が進行 | v1.0仕様への完全追従に一部タイムラグがある点に留意 |
| **Python (Agent開発)** | ◎ | `a2ui-core`・`a2ui-agent-sdk`・`a2ui-adk`・`a2ui-a2a` がPyPIで提供され最も開発が活発 | `a2ui-core` との厳密なバージョン範囲指定が必須 |

## **12. セキュリティとコンプライアンス**

* **認証**: A2UI自体はUI表現プロトコルであり、認証・認可（SSO、OAuth 2.0、RBAC等）はホストアプリケーションおよびトランスポート層（A2A / HTTPS / WebSockets等）で実装する設計となっている。
* **データ管理**: 「Data-Not-Code（コードではなくデータ）」原則に基づき、任意コードの実行を禁止してXSS等のインジェクションリスクを抑制している。また、クライアント側・サーバー側のデータバインディング分離により、機密データ（クレジットカード番号・PIIなど）をLLMコンテキストへ渡さずに処理できる。なお、埋め込みWebコンテンツを扱う `@a2ui/sandbox` は二重iframeによる隔離機構を採用している。
* **準拠規格**: オープンソースライブラリ・プロトコル仕様のため、SOC 2やISO 27001等のSaaS向け認証取得対象ではない。リポジトリルートに専用の `SECURITY.md` は確認されなかった（2026年12月時点）。利用組織は自社のセキュリティポリシーに従い、トランスポート・LLM基盤・ホスティング環境のコンプライアンスを満たす必要がある。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: エンドユーザーから見ると、ホストアプリのネイティブコンポーネントでそのまま描画されるため、フォント・色・ダークモード・アクセシビリティ・ジェスチャー操作などが自然に統一され、iframe埋め込みに比べて高い操作感を得られる。開発者向けには、ブラウザで動くA2UI Composer / Theaterが体験のハードルを下げている。
* **学習コスト**: 単なるMarkdownチャット出力と比べると、Surfaceライフサイクル・隣接リスト構造・データモデル・カタログ定義の設計・Agent SDK統合の理解が求められるため、導入初期の学習コストは中程度。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **厳密なカタログ設計**: ホストアプリで事前承認した最小限のコンポーネント・プロパティだけを `catalog.json` に定義し、`a2ui lint` / `a2ui codegen` で型安全性とスキーマ検証を自動化する。
  * **A2UI Expressの活用**: エージェントの推論形式にExpress形式を採用し、出力トークン数とレイテンシを削減する。
  * **UI構造とデータモデルの分離**: 状態更新のたびにコンポーネントツリー全体を再生成せず、データモデル差分更新を活用する。
  * **他プロトコルとのレイヤー分担**: ツール連携はMCP、イベント配信はAG-UI、エージェント間連携はA2A、ネイティブUI表現はA2UIと役割を分離して設計する。
* **陥りやすい罠 (Antipatterns)**:
  * **静的なWebページ構築への流用**: A2UIはエージェント主導の動的・アダプティブUI向けであり、通常の静的画面をすべてA2UIで記述すると開発効率が低下する。
  * **サーバー側からの過度なスタイリング強制**: 見た目やデザインシステムはクライアント側カタログに委ねるべきであり、サーバーからの細かい装飾指定に依存しないこと。
  * **バージョンピンニングの省略**: 開発ペースが速いため、`a2ui-core` や `a2ui-agent-sdk` 等のバージョンを固定せずに運用すると破壊的変更でビルドや互換性が崩れやすい。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub、DEV.to、技術ブログ・コミュニティレビュー（Google Developers Blog解説記事、InfoQ、CopilotKit記事等）。G2・Capterra・ITreviewといった商用SaaSレビューサイトには未登録。
* **総合評価**: 商用レビューサイトでのスコア化なし。GitHubでは約20,082スター（2026年12月時点）を獲得しており、Generative UI分野の有力標準として高い注目を集めている。
* **ポジティブな評価**:
  * 「任意コードを実行せず、アプリ側で承認されたカタログと宣言型データのみでUIを描画するセキュリティモデルが非常に堅牢」（DEV.to / InfoQ等の技術レビュー要約）
  * 「A2UI Expressの導入により、生JSON出力に比べてトークン消費量が大幅に減り、初回描画までのレイテンシと安定性が改善された」（技術ブログ・開発者評価要約）
  * 「v1.0の双方向RPC（`callRendererFunction` / `callAgentFunction`）により、すべての操作をチャット履歴に流さず実アプリらしい対話が可能になった」（コミュニティレビュー要約）
* **ネガティブな評価 / 改善要望**:
  * 「仕様本体とWeb/Python/Swift系はv1.0へ進んでいるが、Android Jetpack Composeレンダラーなど一部エコシステムでv0.9.1追従のラグがあり、依存バージョンの管理に注意が必要」（Android開発者ブログ・解説記事要約）
  * 「カタログ設計・データモデル・Expressコンパイルなど概念が多く、小規模なWebチャットアプリにはオーバースペックになりやすい」
  * 「頻繁なマイナーアップデートで破壊的変更が入るため、本番環境では慎重なバージョン固定と回帰テストが求められる」
* **特徴的なユースケース**:
  * チャット型アシスタント内に、旅行予約・フライト選択・承認フォームなどのネイティブUIカードを動的に差し込み、裏側のA2Aサブエージェントと協調させるマルチエージェントUI。

## **16. 直近半年のアップデート情報**

* **2026-12-22**: `python/a2ui-core` **v0.10.0**、`python/a2ui-agent-sdk` **v0.15.0**、`python/a2ui-agent-experimental` **v0.2.1**、**A2UI CLI v0.8.0** をリリース。`MessageProcessor.add_catalog` が既存の互換サーフェスへ新規カタログを自動伝播するよう変更（破壊的変更）、`DataModel.set` の事前パス検証強化、`a2ui-agent-sdk` の依存を `a2ui-core>=0.10.0,<0.11.0` に更新。
* **2026-12-21**: **Swift v0.14.0**（`v0.14.0+swift`）をリリース。`MessageProcessor.addCatalog(_:)` による既存サーフェスへのカタログ伝播対応（破壊的変更）などを反映。
* **2026-12-14**: **A2UI CLI v0.7.0** をリリース。`a2ui_core` `^0.11.0` 対応（破壊的変更）。
* **2026-12-11**: `python/a2ui-agent-sdk` **v0.14.1**、`python/a2ui-adk` **v0.5.0**、`python/a2ui-agent-experimental` **v0.2.0** をリリース。UI不要時にプレーンテキストで応答するよう `ExpressPromptGenerator` を改善し、カタログ非依存の決定モデル推論形式を追加。
* **2026-12-09**: `python/a2ui-core` **v0.9.0**、`python/a2ui-agent-sdk` **v0.14.0**、`python/a2ui-agent-experimental` **v0.1.0** をリリース。統合ファサードパッケージ `a2ui.agent` や決定モデル合成トラック群を追加。
* **2026-12-01**: **Swift v0.13.0**、`python/a2ui-core` **v0.8.0**、`python/a2ui-agent-sdk` **v0.13.0**、`python/a2ui-adk` **v0.4.0**、`python/a2ui-a2a` **v0.5.0**、**A2UI CLI v0.6.0** を一斉リリース。
* **2026-11-11**: **A2UI v1.0**（安定版）を公式リリース。双方向RPC（`callRendererFunction` / `callAgentFunction`）、スワップ可能な推論形式 **A2UI Express**、サーバー/クライアント側のデータバインディング分離、`application/a2ui+json` MIMEタイプの標準化、およびWeb・モバイル公式レンダラー群を整備。
* **2026-10-30**: **A2UI CLI v0.1.0** を初リリースし、カタログ検証と型安全コード生成のCLIワークフローを提供開始。

(出典: [GitHub Releases](https://github.com/a2ui-project/a2ui/releases)、[A2UI Protocol Versions](https://github.com/a2ui-project/a2ui/blob/main/specification/versions.json)、[A2UI Official Docs](https://a2ui.org/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | A2UI | AG-UI | MCP Apps | CopilotKit |
|:---:|:---|:---:|:---:|:---:|:---:|
| **役割** | 宣言型ネイティブUI生成 | ◎<br><small>カタログベースJSON</small> | △<br><small>イベント配信層が主</small> | ×<br><small>HTML5 / iframe描画</small> | ◯<br><small>React中心・A2UI連携</small> |
| **セキュリティ** | 任意コード実行の防止 | ◎<br><small>データのみで実行なし</small> | ◯<br><small>ペイロード実装依存</small> | ◯<br><small>サンドボックスiframe隔離</small> | ◯<br><small>実装方式に依存</small> |
| **自由度** | カスタムWeb UI・描画自由度 | △<br><small>カタログ定義内に限定</small> | -<br><small>UI仕様自体は非規定</small> | ◎<br><small>HTML/JS/CSSを自由実装</small> | ◎<br><small>Reactコンポーネントを自由利用</small> |
| **対応環境** | マルチプラットフォーム (Mobile含む) | ◎<br><small>Web・Flutter・SwiftUI・Compose</small> | ◯<br><small>トランスポート層は汎用</small> | △<br><small>主にWeb/デスクトップホスト</small> | △<br><small>主にWeb/React中心</small> |
| **通信** | 双方向イベント・ストリーミング | ◎<br><small>v1.0双方向RPC対応</small> | ◎<br><small>リアルタイムイベントバス</small> | ◯<br><small>ホスト・MCP間通信</small> | ◎<br><small>AG-UI基盤で双方向同期</small> |
| **標準化** | オープン仕様・相互運用 | ◎<br><small>Apache-2.0 / A2A・MCP連携</small> | ◎<br><small>オープンイベント仕様</small> | ◎<br><small>MCP拡張仕様</small> | ◯<br><small>OSSコア＋商用機能</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **A2UI** | 宣言型データによるクロスプラットフォームUIプロトコル | コード実行不要の安全性、ネイティブ描画、A2UI Expressの低遅延性 | 表現範囲がカタログ依存、破壊的変更が頻繁 | Web・モバイル横断で安全かつ一貫したネイティブUIを生成したい場合 |
| **AG-UI** | エージェントとフロントエンド間のリアルタイムイベントバス | 状態差分・ツール実行・割り込みを扱う汎用トランスポート層 | 単体ではUI描画仕様を定義しない | A2UI等のUIペイロードや状態をフロントエンドへ配信する基盤が必要な場合 |
| **MCP Apps** | MCPツールに紐づくHTML5 Web UI拡張 | サンドボックスiframe内で自由度の高いWebアプリを動かせる | Web技術依存が強くネイティブ統合感に限界 | 複雑なチャート・エディタ等、独立した高機能Web UIをチャット内に出したい場合 |
| **CopilotKit** | AIコパイロット組み込み向けフルスタック開発フレームワーク | 既存Reactアプリへ迅速に統合可能、A2UI・AG-UIに標準対応 | 主にReactエコシステム中心 | React/Next.jsアプリにエージェントUIとAG-UI/A2UI連携を素早く導入したい場合 |

## **18. 総評**

* **総合的な評価**:
  * A2UIは、AIエージェント時代における「安全で高速かつネイティブなUI生成」という難題に対し、宣言型JSONプロトコルと事前承認カタログという極めて合理的な回答を示している。2026年11月のv1.0安定版到達、A2UI Expressによるトークン削減、双方向RPCの追加、そしてWeb・Flutter・SwiftUI・Jetpack Composeをカバーする公式レンダラー群の整備により、単なる実験的仕様から実用フェーズへ大きく前進した。
* **推奨されるチームやプロジェクト**:
  * 信頼境界をまたぐリモートエージェントからUIを受け取りたいエンタープライズ基盤チームや、同一のエージェントからWebとiOS/Android双方へネイティブUIを配信したいプロダクト開発チームに強く推奨できる。
* **選択時のポイント**:
  * 自由なHTML/JSで高度なWebツールや独自キャンバスを埋め込みたい場合はMCP Apps、Reactアプリへの迅速なコパイロット組み込みが目的ならCopilotKitが有力となる。一方、任意コード実行の排除・デザインシステム統一・クロスプラットフォーム対応を重視する場合はA2UIが最適な選択肢となり、トランスポート層にAG-UI・エージェント間連携にA2Aを組み合わせる多層構成が効果的である。
