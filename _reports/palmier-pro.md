---
title: Palmier Pro 調査レポート
tool_name: Palmier Pro
tool_reading: パルミエ プロ
category: AI動画編集
developer: Palmier, Inc.
official_site: https://www.palmier.io/
date: '2026-06-21'
last_updated: '2026-12-24'
tags:
  - AI
  - 動画編集
  - 生成AI
  - エージェント
  - MCP
description: AIメディア生成、Webレビュー連携、MCPサーバー機能をタイムライン上で直接利用できる、Swift製macOS専用AIネイティブビデオエディター
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料
  target_users:
    - 動画クリエイター
    - AI開発者
    - 制作チーム
  latest_highlight: 2026年12月22日のv1.1.0でWeb共有・レビュー機能「Share and Review」やOpus 5.6・Seedance 2.6に対応し、v1.0系で新ワークスペース・Remix・Templates・プロキシ編集・BYOKを大幅拡充
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 8
      reason: タイムライン内でのAI生成・Remix・Templates・MCP連携・Webレビューが一気通貫で完結する先進的なワークフロー
    - point: 5
      reason: エディター本体とMCPサーバー、ローカル文字起こし・検索、4K/XML書き出しが無料でアカウント不要
    - point: 5
      reason: Seedance 2.6・Kling V4.5 Preview・Muse 2・Lyria 4・ElevenLabs Dubbing v2.5等の最新モデルを迅速に統合
    - point: 3
      reason: v1.0系でプロキシ編集・編集可能XMLエクスポート・チーム管理・BYOKなど実務機能が大幅に充実
  minus_points:
    - point: -3
      reason: macOS 26 (Tahoe)以降のApple Silicon専用であり、Windows/LinuxやIntel Mac非対応
    - point: -2
      reason: v0.7.6以降の新規バイナリリリースがGPLv3からプロプライエタリへ移行し、最新ソースコードは非公開となった
  summary: v1.0〜v1.1.0で実務機能とレビュー連携が大きく進化したAIネイティブ動画編集ツールだが、macOS専用環境とライセンス変更に留意が必要
links:
  github: https://github.com/palmier-io/palmier-pro
  deepwiki: https://deepwiki.com/palmier-io/palmier-pro
  documentation: https://www.palmier.io/docs
relationships:
  related_tools:
    - Cursor
    - Claude
    - Claude Code
    - DaVinci Resolve
    - OpenCut
    - video-use
---

# **Palmier Pro 調査レポート**

## **1. 基本情報**

* **ツール名**: Palmier Pro
* **ツールの読み方**: パルミエ プロ
* **開発元**: Palmier, Inc.（Y Combinator S24採択）
* **公式サイト**: [https://www.palmier.io/](https://www.palmier.io/)
* **関連リンク**:
  * GitHub: [https://github.com/palmier-io/palmier-pro](https://github.com/palmier-io/palmier-pro)
  * DeepWiki: [https://deepwiki.com/palmier-io/palmier-pro](https://deepwiki.com/palmier-io/palmier-pro)
  * ドキュメント: [https://www.palmier.io/docs](https://www.palmier.io/docs)
  * リリースノート / 変更履歴: [https://www.palmier.io/changelog](https://www.palmier.io/changelog) | [GitHub Releases](https://github.com/palmier-io/palmier-pro/releases)
* **カテゴリ**: AI動画編集
* **ライセンス**: v0.7.6まで（`last-gpl-source` ブランチ/タグ以前）はGPLv3のオープンソース。v0.7.6以降のバイナリリリースはプロプライエタリ（[BINARY_LICENSE.md](https://github.com/palmier-io/palmier-pro/blob/main/BINARY_LICENSE.md)）に移行し、最新ソースコードは非公開。
* **概要**: AIエージェント連携と生成AIメディア機能をマルチトラックのタイムラインに統合した、SwiftネイティブのmacOS専用AIビデオエディター。内蔵MCPサーバーを介してClaude Code、Cursor、Codexなどの外部エージェントからタイムラインを直接操作でき、2026年12月のv1.0〜v1.1.0で新ワークスペース、Remix、100種類以上のTemplates、プロキシ編集、Webレビュー機能「Share and Review」などを備える本格的な制作環境へと進化している。

## **2. 目的と主な利用シーン**

* **解決する課題**: Web上のAI動画生成サービスとローカル動画エディターを行き来する手間（生成→ダウンロード→インポート→再編集の繰り返し）を解消し、プロンプト管理・アセット管理・チームレビュー・エージェント連携の分断をなくす。
* **想定利用者**: プロモーション動画やSNS向けAI動画コンテンツを制作するクリエイター、制作チーム・エージェンシー、AIエージェントを用いた動画制作パイプラインを構築したい開発者。
* **利用シーン**:
  * タイムライン上でのAI動画・画像・音声・BGMの直接生成とノンリニア編集
  * Claude CodeやCursor、Codex等の外部AIエージェントとMCP経由で連携した、台本作成からカット編集・キャプション生成・書き出しまでの一貫制作
  * 既存のInstagram・TikTok・YouTube動画の構成・テンポ・スタイルを参照した「Remix」による高速な映像制作
  * Web共有リンク「Share and Review」を通じたクライアント/チームレビューと、コメントスレッドからのAIエージェント自動修正
  * 大容量4K素材でのラフ編集（プロキシ編集）と、編集可能テキスト・キーフレームを保ったXML/FCPXML書き出しによるPremiere Pro・DaVinci Resolve・Final Cut Proへの引き継ぎ

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["プロンプト・素材・参照動画を入力"]
    E["タイムライン確認・修正指示"]
  end
  subgraph Palmier["Palmier Pro (macOS)"]
    B["ローカル編集・プロキシ生成・文字起こし"]
    D["タイムライン反映・4K/XML書き出し"]
  end
  subgraph Agent["AIエージェント (内蔵 / MCP)"]
    C["構成設計・カット操作・コメント対応"]
  end
  subgraph External["クラウド生成AI / レビューWeb"]
    F["動画・画像・音声生成API実行"]
    G["Share and Reviewリンクでコメント収集"]
  end
  A --> B
  B --> C
  C --> F
  F --> D
  D --> E
  D --> G
  G --> C
```

* **代表的な流れ**: ユーザーが素材やプロンプトを入力すると、Palmier Proがローカルで文字起こしやプロキシ処理を行い、内蔵またはMCP接続されたAIエージェントがタイムライン操作やクラウド生成AIモデルの呼び出しを実行する。書き出したレビューリンク（Share and Review）から届いたコメントはタイムライン上のスレッドとして戻り、再びエージェントへ引き継いで修正を回すことができる。

## **3. 主要機能**

* **AIメディア生成機能（タイムライン統合）**: タイムラインから離れず、テキストプロンプトや参照画像から動画・画像・音声・音楽・吹き替え・アップスケーリングを直接生成できる。Seedance 2.6 / 2.5 / 2.0、Kling V4.5 Preview / V4 / V3、Muse Video 2 / Muse Image 2、Gemini Omni Flash 1.2、MiniMax H3、Happy Wan / Happy Wan Prime、Nano Banana 3、Seedream 5.5、GPT Image 2.6、FLUX 3、Lyria 4、ElevenLabs v4 / Music v2.5 / Dubbing v2.5、Seed Audio 1.5など多数の最新モデルに対応する。
* **ファースト・ラストフレーム制御と透過背景・ステム分離**: 生成動画の開始・終了フレーム固定によるカットの連続性確保に加え、Nano Banana 3 / GPT Image 2.5・2.6 / Seedream 5.5による透過背景画像生成、Seed Audio 1.5による音声クリップの声・効果音・BGMへのステム分離に対応する。
* **RemixとTemplates（旧Skills）**: Instagram・TikTok・YouTube等の参照動画のテンポ・カット・動き・スタイルを再現する「Remix」機能と、バイラル編集・ルック・モーショングラフィックス向けに100種類以上の再利用可能な「Templates」を備える。
* **内蔵AIエージェント（Multi-Session Chat）**: シングルウィンドウの新ワークスペースで複数プロジェクト・複数チャットセッションを同時管理可能。GPT-6.3 Astra、Opus 5.6、Gemini 4 Carbon / Neon（ネイティブ動画・音声理解対応）などを活用し、各ステップでツール実行意図を表示しながらタイムラインへ直接編集を加える。
* **MCP（Model Context Protocol）サーバー**: ローカルHTTP（`http://127.0.0.1:19789/mcp`）で動作するMCPサーバーを内蔵（swift-sdk 1.0 / HummingbirdCoreベース）。Claude Desktop（mcpbによるワンクリック導入）、Claude Code、Cursor、Codex、Antigravity、OpenCode等から接続でき、アプリ再起動後のセッション自動再開にも対応する。
* **Share and Review（Webレビュー連携）**: タイムラインをパブリックまたはチーム限定リンクで共有し、閲覧者がWeb上で付けたコメントをタイムライン内のReviewパネル（コメントスレッド）へ同期できる。コメントをそのままAgentへ引き継いで修正し、同一リンクへ新版を公開可能。
* **プロフェッショナル編集・マスキング・プロキシ**: 複数トラック（動画・音声・画像・テキスト）、トリム、分割、速度カーブ、ブレンドモード、キーフレーム、カスタムキーボードショートカット（DaVinci Resolve / Premiere Pro / Final Cut Pro / CapCutプリセット）に対応。ProRes/HEVCプロキシ生成や、ホバー選択・ブラシ/消しゴム調整・前後トラッキング対応のマスキングツール、行ごとの背景付きキャプション（Instagram風）を備える。
* **ローカル文字起こし・セマンティック検索**: ローカル環境での文字起こしと素材検索（SigLIP2等を活用）を無料で提供し、キャプション・検索・Agent間で文字起こし結果を共有して二重実行を回避する。
* **高度なエクスポートとNLE相互運用**: ローカル4K書き出し（H.264 / H.265 / ProRes）に加え、編集可能テキスト・タイトルキーフレーム（位置/スケール/回転/不透明度/ブラー）・速度カーブ・ブレンドモード・コメントマーカーを保持したPremiere XML（XMEML）およびFCPXMLエクスポートに対応する。
* **チーム管理・Generation History・BYOK**: 管理者によるメンバーごとの月次クレジット上限設定、モデルアクセス制御、生成履歴ダッシュボード（`palmier.io/dashboard/generations`）と保持期間設定、Teamプラン向けのBYOK（fal / BytePlus / Google AI Studioの自社APIキー利用）に対応する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファーストのSwiftネイティブデスクトップアプリ ＋ クラウド生成AI/レビューAPIのハイブリッド構成**。編集対象の実データ（動画・音声・プロジェクト）やタイムライン描画、プロキシ、文字起こしはApple Silicon搭載Mac上でローカル処理され、生成AI推論・高精度クラウド文字起こし・Web共有レビューのみクラウドバックエンドと通信する。なお、v0.7.6以前のソースコードはGitHubでGPLv3として公開されているが、v0.7.6以降の最新バイナリ内部実装は非公開である。
* **主要コンポーネントとデータフロー**:
  * **エディターUI・NLEエンジン**: Swift製シングルウィンドウワークスペース。タイムライン・ビューワー・メディアプール・Reviewパネルを備え、大容量素材はローカルまたはLucidLink等のネットワークドライブから必要分のみ読み込み、ProRes/HEVCプロキシで軽快に再生する。
  * **ローカルストレージとプライバシー分離**: プロジェクトは `.palmier` ファイルで管理されるが、v1.0.5以降、チャット履歴はプロジェクトファイル外（Macローカル）に分離保存されるため、プロジェクト共有時にチャット履歴が混入しない。
  * **MCPサーバー（HummingbirdCore）**: `127.0.0.1:19789/mcp` で待ち受けるローカルHTTPサーバー。v1.0.7でHummingbirdCoreベース・swift-sdk 1.0へ刷新され、SSEバックプレッシャー維持とステートレス互換、再起動後のセッション再開を実現している。
  * **エージェント実行ハーネス**: 内蔵チャットおよび外部CLI（Claude Code、Codex等）の接続を仲介し、Settings > Agent > File Access で `Read-Only` / `Local Disk`（デフォルト）/ `Full Disk Access` の書き込み制限を適用する。
  * **クラウドバックエンド**: 生成AIモデルの推論オーケストレーション、クレジット課金/BYOKルーティング、Generation History管理、Share and ReviewのWebホスティングを担う。

```mermaid
flowchart TB
  subgraph LocalMac["Macローカル環境 (Apple Silicon / macOS 26+)"]
    UI["Palmier Pro UI (Swiftネイティブ)"]
    Engine["タイムライン・プロキシ・XML書き出し"]
    LocalAI["ローカル文字起こし・素材検索"]
    Storage["プロジェクト (.palmier) / ローカルチャット履歴"]
    MCP["MCPHTTPServer (HummingbirdCore / :19789)"]
    Guard["Agentファイルアクセス制御"]
  end
  subgraph ExternalAgents["外部MCPクライアント"]
    Claude["Claude Desktop / Claude Code"]
    CursorCodex["Cursor / Codex / OpenCode / Antigravity"]
  end
  subgraph CloudServices["クラウドサービス・外部API"]
    GenAPI["生成AIモデル群 (Seedance / Kling / Muse / Lyria等)"]
    BYOK["自社APIキー (fal / BytePlus / Google AI Studio)"]
    ReviewWeb["Share and Review / Generation History"]
  end
  UI --> Engine
  UI --> LocalAI
  Engine --> Storage
  Claude -->|"HTTP / SSE"| MCP
  CursorCodex -->|"HTTP / SSE"| MCP
  MCP --> Guard
  Guard --> Engine
  Engine -->|"生成リクエスト"| GenAPI
  Engine -->|"BYOKルーティング (Team)"| BYOK
  Engine -->|"共有・コメント同期"| ReviewWeb
  ReviewWeb -->|"コメントをスレッド反映"| UI
```

* **特筆すべき要素技術**:
  * **Swiftネイティブ実装**: リポジトリ公開版（v0.7.6時点）では約98.7%がSwiftで記述され、Apple Siliconに最適化されている。
  * **MCP HTTP/SSE通信とmcpbバンドル**: Claude Desktop向けワンクリック拡張（`mcpb`）や、`HummingbirdCore` ベースのローカルHTTP/SSEサーバーを採用。
  * **プロキシ＆ネットワークドライブ最適化**: 4K素材向けの背景プロキシ生成と、LucidLink等のクラウドストレージからのデータ転送削減最適化。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Apple Silicon（Mシリーズ）搭載のMac
  * macOS 26 (Tahoe) 以降
  * 基本的な動画編集、ローカル文字起こし/検索、MCPサーバー利用、4K/XML書き出しにはアカウント不要（クラウドAI生成機能・内蔵Agent・Share and Reviewを利用する場合のみアカウントとクレジットが必要）
  * 外部エージェント連携時は各CLIのバージョン要件に注意（例: v1.1.0時点でOpus 5.6利用時はClaude Code `2.1.354` 以上、v1.0.5時点でCodexハーネスはCLI `0.177.0` 以上）
* **インストール/導入**:

  ```bash
  # 公式サイト (https://www.palmier.io/) または GitHub Releases 最新版から PalmierPro.dmg をダウンロードしてインストール
  curl -L -o PalmierPro.dmg https://github.com/palmier-io/palmier-pro/releases/latest/download/PalmierPro.dmg
  ```

* **初期設定（MCPサーバー接続）**:
  アプリを起動した状態で、利用する外部エージェントに応じて接続する。

  ```bash
  # Claude Code の場合
  claude mcp add --transport http palmier-pro http://127.0.0.1:19789/mcp

  # Codex の場合
  codex mcp add palmier-pro --url http://127.0.0.1:19789/mcp
  ```

  * **Cursor**: アプリ内 `Help` → `MCP Instructions` → `Install in Cursor`（または `~/.cursor/mcp.json` に `http://127.0.0.1:19789/mcp` を設定）
  * **Claude Desktop**: アプリ内 `Help` → `MCP Instructions` → `Install in Claude Desktop`（同梱の `mcpb` 拡張でワンクリック導入）
  * **Antigravity / OpenCode**: アプリ内のMCP接続手順に従ってワンクリック/設定追加が可能（v1.0.7〜）
  * **BYOK（Teamプラン）**: `Settings` → `Models` から自社APIキー（例: `process.env.FAL_KEY` / `<YOUR_API_KEY>` に相当するGoogle AI Studio・fal・BytePlusキー）を登録
* **クイックスタート**:
  1. Palmier Proを起動し、新しいHome画面からプロンプト入力、素材インポート、または既存プロジェクト（DaVinci Resolve / Premiere Pro / Final Cut Pro / CapCut）の読み込みでプロジェクトを作成する。
  2. メディアパネルや内蔵チャットでモデルを選択して動画・画像・音声を生成するか、Templates/Remixを適用する。
  3. タイムライン上で編集・確認し、必要に応じてShare and Reviewリンクを発行してレビューを集め、最後に4KまたはXMEML/FCPXMLで書き出す。

## **6. 特徴・強み (Pros)**

* **生成・編集・エージェント・レビューの一気通貫ワークフロー**: WebツールとローカルNLEを往復する手間をなくし、AI生成、タイムライン編集、MCPエージェント操作、Webレビュー（Share and Review）まで単一ワークフローで完結する。
* **外部AIエージェントエコシステムとの深いMCP統合**: Claude Code、Claude Desktop、Cursor、Codex、Antigravity、OpenCodeなど幅広いMCPクライアントからローカルのタイムラインを直接読み書きできる。アプリ再起動後のセッション維持や、Agentファイルアクセス権限の粒度制御（Read-Only / Local Disk / Full Disk Access）など運用面も成熟してきた。
* **圧倒的に幅広い最新生成AIモデル対応と競争力のある単価**: Seedance 2.6、Kling V4.5 Preview、Muse Video 2、Lyria 4、ElevenLabs Dubbing v2.5など最新モデルを迅速に取り込んでおり、公式の価格比較表では主要モデル（SeedanceやSeedream等）で他プラットフォームより割安な単価設定を打ち出している。
* **既存プロ向けNLEとの高い相互運用性**: 編集可能テキストやキーフレーム、速度カーブ、ブレンドモード、コメントマーカーを保持するXMEML/FCPXML書き出しに対応し、最終仕上げをPremiere Pro / DaVinci Resolve / Final Cut Proへ安全に引き継げる。
* **エディター本体が完全無料・ローカルファースト**: マルチトラック編集、ローカル文字起こし/検索、MCP連携、4K/XML書き出しはアカウント不要・無料で利用でき、大容量の元動画ファイルをクラウドへアップロードせずに高速編集できる。

## **7. 弱み・注意点 (Cons)**

* **動作環境が極めて限定的**: Apple Silicon搭載MacかつmacOS 26 (Tahoe) 以降専用であり、Windows、Linux、Intel Mac、旧バージョンmacOSでは利用できない。
* **v0.7.6以降のクローズドソース化（ライセンス変更）**: 初期はGPLv3オープンソースとして注目されたが、2026年8月のv0.7.6を最後に新規バイナリリリースはプロプライエタリ（非公開ソース）へ移行し、リポジトリでのコントリビューション受付も終了した。最新版の内部実装を監査・改変したい組織には注意が必要。
* **高度なカラーグレーディング・VFX領域の差**: マスキングや基本補正、キーフレーム、プロキシは大幅に強化されたものの、DaVinci ResolveやPremiere Proのような専門的なカラーコレクション・ノードベースVFX・映画級オーディオミキシングの完全代替ではない。
* **クラウド生成コストと安定性の課題**: エディター自体は無料だが生成AIやクラウド文字起こし、内蔵エージェント利用にはクレジット消費が必要。また急速なバージョンアップの過程で、MCP接続切断や重負荷時の不具合修正が頻繁に行われているため、最新版への追従が望ましい。
* **UIの日本語対応状況**: 公式サイトのREADMEは日本語版を含む多言語が用意されているが、アプリUI自体は英語前提の情報が多く、日本語UIの正式対応範囲は公式サイト上で明確には保証されていない。

## **8. 料金プラン**

エディター本体、ローカル文字起こし・検索、MCPサーバー連携、4K/XMLエクスポートは無料。クラウドAI生成、クラウド文字起こし、内蔵AIエージェント、Share and Review等で有料プランとクレジットを利用する。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Free** | 無料（$0） | フルマルチトラック編集、Claude/Codex/Cursor等のMCP連携、ローカル文字起こし・検索、4K/XML書き出し（アカウント不要） |
| **Pro** | $29/月 | Freeの全機能に加え、月額3,000クレジット、AI動画・画像・音声生成、内蔵AIエージェント、Remix・Templates、Share and Reviewリンク |
| **Team** | $69/席/月（2席〜 / $138〜） | Proの全機能に加え、月額10,000共有クレジット、自社APIキー（BYOK: fal / BytePlus / Google AI Studio）、一括請求、メンバー別月次上限・モデルアクセス制御、チーム限定レビューリンク |
| **Enterprise** | カスタム（要問い合わせ） | Teamの全機能に加え、大量生成クレジット、ハンズオンオンボーディング、専用Slackチャンネル、セキュリティ/調達レビュー |

* **課金体系**: 月額サブスクリプション（月次クレジット付与）＋追加チャージ（Top-up）方式。
  * 月次サブスクリプションクレジットは翌月へ繰り越されない。
  * 追加クレジット（Top-up）は100クレジット/$1で有料プラン加入中にいつでも購入でき、有効期限なし（解約後も保持）。消費順序はサブスクリプションクレジット優先、その後Top-up。残高低下時のオートトップアップも設定可能。
  * BYOK（Teamプラン）で自社APIキーを使用する場合、生成コストは各プロバイダから直接請求され、Palmier側はクレジット換算で5%の手数料を課金する仕組み（fal / BytePlus等）。
* **モデル別参考単価（公式価格表より抜粋）**: Seedance 2.6（720p）$0.32/秒、Seedance 2.0（720p）$0.151/秒、Kling V4（1080p）$0.262/秒、MiniMax H3 Max（768p）$0.09/秒、Nano Banana 3（2K画像）$0.08/枚、Seedream 5.5（2K画像）$0.035/枚、ElevenLabs v4（1,000文字）$0.10。上位クレジットパッケージでは最大17%割引となる。
* **無料トライアル**: Freeプランが期限なし・アカウント不要で利用可能。

## **9. 導入実績・事例**

* **導入企業**: Y Combinator S24採択企業のPalmier, Inc.自身が自社制作ニーズから開発。公式サイト上では「クリエイター、編集者、エージェンシー、チームにより100,000回以上ダウンロード」と公表されている。
* **導入事例**: 個別の大手企業名の公開事例は限られるが、スタートアップのローンチ動画制作、SNSショート動画のRemix量産、エージェンシーにおけるクライアント確認（Share and Review）＋エージェント修正の反復ワークフローでの利用が中心。公式サイトのデモ映像もPalmier ProのAI機能で制作されている。
* **対象業界**: 映像制作・クリエイティブエージェンシー、マーケティング・PR部門、SNSクリエイター、AIスタートアップ・開発者コミュニティ。

## **10. サポート体制**

* **ドキュメント**: 公式サイトの [Docs](https://www.palmier.io/docs) に導入手順、タイムライン編集、生成AI、エージェント/MCP連携ガイドが整備されており、[Changelog](https://www.palmier.io/changelog) に各バージョンの変更点が継続的に記録されている。
* **コミュニティ**: 公式 [Discord](https://discord.com/invite/SMVW6pKYmg) コミュニティや [X (@Palmier_io)](https://x.com/Palmier_io) が活発に運用されており、アップデート告知やユーザー同士の情報交換が行われている。
* **公式サポート**: フィードバックや問い合わせはメール（`founders@palmier.io`）およびGitHub Issuesで受付。Enterpriseプランでは専用Slackチャンネルとハンズオンオンボーディング、セキュリティ/調達レビューが提供される。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**: ローカルHTTP/SSEベースのMCP（Model Context Protocol）サーバー（`http://127.0.0.1:19789/mcp`）を内蔵。v1.0.7で `swift-sdk 1.0` / `HummingbirdCore` ベースに刷新された。
* **外部サービス連携**:
  * **MCPクライアント**: Claude Desktop（mcpb同梱）、Claude Code、Cursor、Codex、Antigravity、OpenCode
  * **AIモデルプロバイダ**: ByteDance（Seedance / Seedream / Seed Audio）、Kling、Google（Gemini Omni Flash 1.2 / Gemini 4 / Lyria 4）、OpenAI（GPT-6.3 Astra / GPT Image）、Anthropic（Opus 5.6）、ElevenLabs（v4 / Music v2.5 / Dubbing v2.5）、MiniMax、FLUX、Runway、Topaz、LTX、fal、BytePlus 等
  * **NLE相互運用**: Adobe Premiere Pro（XMEML）、DaVinci Resolve（XMEML / FCPXML）、Final Cut Pro（FCPXML）、CapCut（プロジェクトインポート・ショートカットプリセット）
  * **ストレージ**: LucidLink等のクラウド/ネットワークドライブ最適化

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code / Cursor / Codex (MCP)** | ◎ | 公式手順・`mcpb`ワンクリック導入が完備され、タイムラインを自然言語で直接制御可能 | 各CLI側の最低バージョン要件に注意 |
| **DaVinci Resolve / Premiere Pro / FCP** | ◎ | 編集可能テキスト・キーフレーム・速度カーブ・マーカーを保持したXMEML/FCPXML相互運用に対応 | 高度なVFX・色調整は各NLE側で仕上げるのが推奨 |
| **Apple Silicon / macOS 26 (Tahoe)** | ◎ | Swiftネイティブで高速動作し、プロキシ生成やローカル検索も最適化済み | Intel Mac・旧macOS・Windows・Linuxは非対応 |
| **自社APIキー運用（fal / BytePlus / Google AI Studio）** | ◯ | TeamプランでBYOKに対応し、直接課金・チーム一括管理が可能 | 一部プロバイダでは5%のプラットフォーム手数料が発生 |
| **Windows / Linux制作環境** | × | 非対応のため利用不可 | ブラウザベースのAI動画ツールやクロスプラットフォームNLEが必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: エディター本体・ローカル文字起こし・MCPサーバー利用はアカウント/ログイン不要。クラウド生成機能やレビュー機能ではメール/Googleログイン等のアカウント認証を利用する（v0.12系でメールサインインと既存Googleアカウント統合に対応）。Teamプランでは管理者によるメンバー別月次クレジット上限およびモデルアクセス制限が可能。
* **データ管理**: 編集用の元動画データはローカルディスク（または外付け/ネットワークドライブ）上で処理され、アップロード不要。v1.0.5以降、エージェントのチャット履歴は `.palmier` プロジェクトファイルから分離してMacローカルに保存されるため、プロジェクト共有時の会話漏洩を防ぐ。v1.0.3でAgentのファイルアクセス制御（`Read-Only` / `Local Disk` / `Full Disk Access`）を導入。v1.0.6でGeneration Historyのデータ保持期間をユーザーが設定可能になった。
* **準拠規格**: SOC 2やISO 27001等の取得状況は公式サイト上では公開されていない。エンタープライズ向けのセキュリティおよび調達レビューは個別問い合わせ（Enterpriseプラン）で対応している。プライバシーポリシーおよび利用規約は2026年12月（v1.0.6時点）に更新済み。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: v1.0.0で刷新されたシングルウィンドウワークスペースに、サイドバー、タイムライン、ビューワー、メディアプール、Reviewパネルが整理されている。Premiere ProやDaVinci Resolveに近い伝統的なNLEレイアウトに加え、主要NLEおよびCapCutのキーボードショートカットプリセットを備えるため、既存編集者の移行障壁が低い。
* **学習コスト**: 従来のカット編集は直感的に操作でき、Remixや100種類以上のTemplates、内蔵AIチャット（ツール実行意図の可視化）により初心者でも短時間で動画を作り始められる。一方、MCP連携やBYOK、XMLの細かい引き継ぎ設定を使いこなすには開発者寄り・編集者寄りの基礎知識があると有利。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **外部エージェント＋MCPの自動化パイプライン**: Claude CodeやCursorに台本作成や構成整理をさせ、MCP経由でPalmier Proのタイムライン構築・生成・キャプション配置を一括実行し、仕上げの判断だけを人間が行う。
  * **Share and Reviewの反復ループ**: クライアントやチームのレビューコメントをタイムライン上のスレッドに集約し、`Send to Agent` で該当フレームとコメントごとエージェントへ渡して修正する。
  * **プロキシ＋NLE XMLのハイブリッド運用**: 4K素材や重いタイムラインではProRes/HEVCプロキシを有効化して軽快に編集し、最終的なカラーグレーディングや音響整音が必要な案件はXMEML/FCPXMLでDaVinci ResolveやPremiere Proへ引き継ぐ。
  * **Agentファイルアクセス権限の最小化**: 外部ドライブやクラウドストレージを扱う際は、デフォルトの `Local Disk` または `Read-Only` を維持し、意図しないファイル書き込みを防ぐ。
* **陥りやすい罠 (Antipatterns)**:
  * **単一ツールで映画級カラー・VFXまで完結させようとすること**: 現時点でも高度なカラーグレーディングや複雑なコンポジットは専用NLEが優位であり、XML引き継ぎを前提に設計した方が品質と効率が高い。
  * **外部エージェントCLIのバージョン不一致を放置すること**: 新モデル（Opus 5.6等）や新ハーネス機能は特定バージョン以上のClaude Code / Codex CLIを要求するため、接続不良時はCLI側の更新を確認する必要がある。
  * **過去のオープンソース前提でライセンスを判断すること**: v0.7.6以降の新規バイナリリリースはプロプライエタリのため、自社規定でGPLv3ソース監査や改変再配布が必須の場合は注意が必要。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub Issues/Releases、Discord、YouTubeレビュー動画、テック系ブログ・コミュニティ（Reddit/Hacker News周辺言及含む）
* **総合評価**: G2、Capterra、ITreview等の主要BtoBレビューサイトでのスコア登録は現時点では確認されていない。テックコミュニティやクリエイターの間では「エージェント型動画編集の先進事例」として注目度が高い。
* **ポジティブな評価**:
  * WebのAI生成ツールとデスクトップNLEを行き来する「ファイル運び（ダウンロード→インポート）」のループを根本から解消する設計が高く評価されている。
  * Swiftネイティブによる軽快な動作や、MCPでClaude Desktop/Claude Codeから直接タイムラインを編集できる体験が革新的と支持されている。
  * エディター本体が無料で、Templates/Skillsを使ったSNS動画・広告の反復制作が効率化できる点が好評。
* **ネガティブな評価 / 改善要望**:
  * Apple SiliconかつmacOS 26 (Tahoe) 以降限定という厳しい動作要件により、Windowsユーザーや旧Mac環境から利用できない点への不満が多い。
  * 急速なアップデートに伴い、MCP接続の安定性、音声同期、高負荷時のフリーズ等に関する改善要望・バグ報告が見られる（v1.0.7〜v1.1.0でも継続的に修正中）。
  * 公開・配信（各SNSプラットフォームへの自動投稿等）まではスコープ外であり、エクスポート後の運用は別ツールが必要になる点が指摘されている。
* **特徴的なユースケース**:
  * 社内のSlack議論からアイデアを取り込み、BGM系MCPサーバーとPalmier ProのMCPサーバーを組み合わせてプロモーション動画のラフカットを自動生成するワークフロー。
  * YouTube/TikTokの参考動画をRemix機能で解析し、自社のアセットや生成AIショットに差し替えて高速にA/Bテスト用動画を作成する用途。

## **16. 直近半年のアップデート情報**

* **2026-12-22 (v1.1.0)**: **Share and Review**（パブリック/チーム限定Web共有リンクでコメント収集し、タイムラインのReviewパネルからAgentへ引き継いで修正・新版公開可能）を追加。**Opus 5.6**、**Seedance 2.6**に対応。チャットでのツール意図表示、行ごとのテキスト背景（Instagram風キャプション）、プロジェクト複製、MCP切断時のクラッシュ修正、文字起こし結果の共有化などを実装。
* **2026-12-16 (v1.0.7)**: **Muse Image 2 / Muse Video 2**、**Lyria 4**（Google音楽生成）、**ElevenLabs Dubbing v2.5**に対応。Team管理機能（メンバー別月次クレジット上限・モデルアクセス制御）を追加。MCPサーバーを `HummingbirdCore` / `swift-sdk 1.0` ベースに刷新し、アプリ再起動後のセッション維持やAntigravity/OpenCode向け接続手順を追加（直後の **2026-12-17 v1.0.8** でエージェント状態確認時のフリーズ不具合を修正）。
* **2026-12-14 (v1.0.6)**: 生成履歴ダッシュボード **Generation History** とデータ保持期間設定を追加。**Kling V4.5 Preview**（最大45秒・1080p）および **Gemini Omni Flash 1.2**（参照画像拡充・最大15秒）に対応。Premiere XML（XMEML）で編集可能テキストとタイトルキーフレームを保持し、FCPXMLの混在フレームレート同期を改善。
* **2026-12-11 (v1.0.5)**: **GPT-6.3 Astra**をチャットに統合し、Gemini 4 Carbon / Neon等によるネイティブ動画・音声理解ハーネスを導入。チャット履歴を `.palmier` プロジェクトファイルからMacローカルへ分離保存するよう変更。
* **2026-12-10 (v1.0.3)**: 保存高速化とLucidLink等クラウドストレージの転送量削減を実装。Agentファイルアクセス制御（`Read-Only` / `Local Disk` / `Full Disk Access`）を追加。
* **2026-12-09 (v1.0.2)**: **Seed Audio 1.5**によるステム分離（声・効果音・BGM）、Nano Banana 3 / GPT Image 2.5・2.6 / Seedream 5.5による透過背景生成、Happy Wan / Happy Wan Prime（最大45秒）に対応。TeamプランでGoogle AI StudioキーのBYOKに対応し、XML/FCPXMLの速度カーブ・ブレンドモード・コメントマーカー出力を強化。
* **2026-12-05 (v1.0.0)**: メジャーリリース **Palmier Pro 1.0**。シングルウィンドウ新ワークスペース、複数チャット同時管理、**Remix**機能、100種類以上の **Templates**（旧Skills）、ProRes/HEVCプロキシ編集、改良型マスキング（ブラシ/消しゴム/前後トラッキング）、コメントスレッド、カスタムショートカットプリセット（Resolve/Premiere/FCP/CapCut）、Team向けBYOK（fal / BytePlus）を導入。
* **2026-10-29 (v0.12.0)**: Headless対応と複数エージェント運用、Usage Dashboard、Timeline History、Caption Presets、統合サインインフローを追加。
* **2026-08-18 (v0.7.6)**: オープンソース（GPLv3）としての最終リリース。これ以降のバイナリリリースはプロプライエタリライセンス（`BINARY_LICENSE.md`）へ移行。
* **2026-06-20 (v0.3.5)**: 初期公開期のバグ修正・機能改善リリース。
* **2026-06**: Palmier Proとして一般公開。動画生成AI機能のタイムライン統合およびMCPサーバー機能を搭載したmacOS向けアプリとしてリリース。

(出典: [Palmier Pro Changelog](https://www.palmier.io/changelog), [GitHub Releases](https://github.com/palmier-io/palmier-pro/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Palmier Pro | DaVinci Resolve | OpenCut | video-use |
|:---:|:---|:---:|:---:|:---:|:---:|
| **AI生成** | タイムライン内AI動画・音声生成 | ◎<br><small>Seedance/Kling/Muse/Lyria等を統合</small> | △<br><small>AI支援はあるが多モデル生成は外部中心</small> | ×<br><small>生成AI統合なし</small> | △<br><small>編集自動化・エージェント処理に特化</small> |
| **エージェント** | MCP・外部エージェント連携 | ◎<br><small>MCPサーバー内蔵・複数クライアント対応</small> | ◯<br><small>対話型AIアシスタント連携・スクリプトAPI対応</small> | ×<br><small>非対応</small> | ◎<br><small>CLI/エージェントによる動画編集自動化</small> |
| **編集機能** | 本格ノンリニア編集・カラー/VFX | ◯<br><small>プロキシ/マスク/キーフレーム完備</small> | ◎<br><small>業界最高峰のカラー・Fusion VFX・Fairlight</small> | △<br><small>基本カット・シンプルUI中心</small> | △<br><small>GUI編集より自動処理重視</small> |
| **レビュー** | Web共有レビュー連携 | ◎<br><small>Share and ReviewでAgent連携可</small> | ◎<br><small>Blackmagic Cloud連携</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **動作環境** | マルチプラットフォーム | △<br><small>macOS 26 (Tahoe) / Apple Silicon専用</small> | ◎<br><small>Windows / macOS / Linux</small> | ◎<br><small>Webブラウザ / クロスプラットフォーム</small> | ◯<br><small>CLIベースで柔軟</small> |
| **ライセンス** | オープンソース対応 | △<br><small>v0.7.6まではGPLv3、以降はプロプライエタリ</small> | ×<br><small>プロプライエタリ（無料版あり）</small> | ◎<br><small>オープンソース</small> | ◯<br><small>オープンソース系ワークフロー</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Palmier Pro** | MCP連携と生成AIを統合したmacOS専用AIネイティブNLE | タイムライン内生成・Remix・Templates・MCP連携・Webレビューが一貫完結し、XMLで既存NLEへ連携可能 | macOS 26 / Apple Silicon専用。v0.7.6以降はプロプライエタリ | AI生成素材とエージェント自動化を軸に高速で動画制作・レビューしたいMacユーザー |
| **DaVinci Resolve** | 映画・商用制作の標準オールインワンNLE | 最高峰のカラーグレーディング、Fusion VFX、Fairlight音響、クロスプラットフォーム対応 | 多モデルAI動画生成の統合やMCPベースの自然言語編集は不得意 | 最終的な色調補正、VFX合成、長尺・商用案件のプロ仕上げが必要な場合 |
| **OpenCut** | プライバシー重視・モダンUIのOSS動画編集ソフト | インストール不要のWeb利用も可能で、完全オープンソースの透明性を持つ | 高度なエフェクトやAIエージェント連携は発展途上 | OSを問わず手軽に無料でシンプルな動画編集を行いたい場合 |
| **video-use** | AIエージェント向けの動画編集・処理ツール | コード/CLIワークフローに組み込みやすく、自動編集パイプラインに適する | 伝統的なGUIタイムラインでの微調整や手動編集には不向き | GUIを使わずスクリプト・エージェント主導で動画編集を自動化したい場合 |

## **18. 総評**

* **総合的な評価**:
  Palmier Proは、2026年後半のv1.0〜v1.1.0を経て、「実験的なオープンソースAI動画エディター」から「実務投入可能なAIネイティブ制作プラットフォーム」へと大きく飛躍した。タイムライン内での最新モデル生成（Seedance 2.6、Kling V4.5 Preview、Muse 2、Lyria 4等）、Remix、100種類以上のTemplates、プロキシ編集、編集可能XML書き出し、そしてWebレビュー結果をそのままAIエージェントへ引き継ぐShare and Reviewの統合は、同分野でも極めて先進的である。一方、v0.7.6以降のクローズドソース化とApple Silicon / macOS 26限定という環境制約は明確なトレードオフとなっている。
* **推奨されるチームやプロジェクト**:
  Apple Silicon Mac環境を標準とし、AI生成素材やSNS向けショート動画の高速制作、クライアントレビューと修正サイクルの効率化、あるいはClaude Code/Cursor等のMCPクライアントを用いた動画制作自動化に取り組みたいクリエイター・スタートアップ・制作チーム。
* **選択時のポイント**:
  完全無料のエディター機能とMCP連携でまずはワークフローの相性を検証でき、必要に応じてPro/TeamプランやBYOK（自社APIキー）へ拡張できる導入しやすさが魅力である。最終的な色調・VFXの仕上げが重要な案件では、XMEML/FCPXMLエクスポートを通じてDaVinci ResolveやPremiere Proと併用する構成が最も現実的かつ強力である。
