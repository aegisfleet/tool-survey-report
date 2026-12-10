---
title: SkillsMP 調査レポート
tool_name: SkillsMP
tool_reading: スキルズエムピー / スキルズマーケットプレイス
category: エージェントスキル/標準仕様
developer: SkillsMP
official_site: https://skillsmp.com
date: '2026-01-25'
last_updated: '2026-12-10'
tags:
  - AI
  - エージェント
  - コーディング支援
  - 開発者ツール
  - API
description: AIエージェント（Claude Code, OpenAI Codex CLI, Cursor等）向けのオープン標準スキル（SKILL.md）を数百万件規模で検索・発見できるマーケットプレイス兼ディスカバリープラットフォーム。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料
  target_users:
    - 開発者
    - AIエンジニア
  latest_highlight: 2026年後半にインデックス規模が数百万件（推定200万〜400万件）へ拡大し、WebMCP対応やAPI v1・Cloudflare AIベクトル検索が普及
  update_frequency: 高
evaluation:
  score: 88
  base_score: 70
  plus_points:
    - point: 10
      reason: 数百万件規模という圧倒的な公開スキルインデックス数
    - point: 5
      reason: REST API v1、Cloudflare AIセマンティック検索、WebMCP対応による高い検索性・連携性
    - point: 5
      reason: Claude CodeやOpenAI Codex CLIなどSKILL.md準拠の複数エージェントに対応
  minus_points:
    - point: -2
      reason: GitHubの自動クロール型であるため品質・安全性のばらつきがあり、導入前のコード監査が必須
  summary: AIエージェントの機能を拡張するための最大級ディスカバリーハブ。圧倒的な網羅性とAPI・WebMCP連携が魅力だが、導入時の自己監査が重要。
relationships:
  related_tools:
    - Agent Skills
    - Anthropic Agent Skills
    - Claude Code
    - OpenAI Codex CLI
    - ClawHub
    - Composio
---
# **SkillsMP 調査レポート**

## **1. 基本情報**

* **ツール名**: SkillsMP (Skills Marketplace)
* **ツールの読み方**: スキルズエムピー / スキルズマーケットプレイス
* **開発元**: SkillsMP
* **公式サイト**: [https://skillsmp.com](https://skillsmp.com)
* **関連リンク**:
  * APIドキュメント: [https://skillsmp.com/docs/api](https://skillsmp.com/docs/api)
  * 更新履歴: [https://skillsmp.com/changelog](https://skillsmp.com/changelog)
* **カテゴリ**: エージェントスキル/標準仕様
* **概要**: SkillsMPは、Claude Code、OpenAI Codex CLI、Cursor、ChatGPTなどのAIエージェント向けスキル（Agent Skills）を数百万件規模で集約した独立系マーケットプレイス兼ディスカバリープラットフォームです。オープンな標準規格 `SKILL.md` に対応した公開GitHubリポジトリを自動クロール・インデックスし、キーワード検索、Cloudflare AIによるセマンティック検索、REST API v1、職業ベースのカテゴリ分類、およびWebMCPを介したブラウザエージェント連携を提供しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 世界中のGitHubリポジトリに点在する膨大な数のエージェントスキルの中から、目的に合ったスキルを探し出すコストを削減し、自身のAIエージェント環境に素早く組み込むことを可能にする。
* **想定利用者**: Claude Code、OpenAI Codex CLI、Cursorなどを利用するソフトウェアエンジニア、AIエンジニア、データサイエンティスト、各種プロフェッショナル。
* **利用シーン**:
  * 自分の職業や役割（ソフトウェア開発、DevOps、データ分析、管理職など）に特化したスキルを発見したい時
  * Claude CodeやCodex CLIに新しい機能（特定フレームワークのガイド、API操作、ドキュメント生成など）をコマンド一つで追加したい時
  * REST API v1やMCPサーバー連携を通じて、自社の開発ツールや自律型エージェントから動的にスキルを検索・取得したい時

### **2.1 代表的な利用フロー**

ユーザーが目的のスキルを検索してから、ソースコードの安全性を確認し、ローカルのAIエージェント環境へ組み込んで実行するまでの標準的な流れを示します。

```mermaid
swimlane-beta TB
  subgraph User["ユーザー / 開発者"]
    A["要件・課題に合うスキルを検索"]
    D["SKILL.mdとスクリプトの安全性を監査"]
    E["ローカル環境へスキルを導入"]
  end
  subgraph SkillsMP["SkillsMP プラットフォーム"]
    B["キーワード・AIベクトル検索を実行"]
    C["該当スキルとGitHub元URLを提示"]
  end
  subgraph Agent["AIエージェント (Claude Code等)"]
    F["導入済みSKILL.mdを読み込み・実行"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: 開発者がSkillsMP上で（またはAPI/WebMCP経由で）スキルを検索すると、SkillsMPがインデックスから該当スキルと元リポジトリを提示します。開発者はコードの安全性を確認した上でローカルのエージェントディレクトリ（`.claude/skills` 等）へ導入し、AIエージェントがそれを参照してタスクを実行します。

## **3. 主要機能**

* **数百万件規模のスキルインデックス**: 公開GitHubリポジトリから `SKILL.md` ファイルを自動収集しており、2026年後半時点で約190万〜400万件規模のスキル・関連アイテムを網羅。
* **AIセマンティック検索とプレビュー**: Cloudflare Workers AIおよびVectorizeを活用した自然言語によるセマンティック検索（AI Search）と、Masonryレイアウトによる直感的な内容プレビューを提供。
* **職業ベースのカテゴリ分類**: 米国労働省のSOC分類に基づく800以上の職業別カテゴリから、自身の職務や業界に関連するスキルをブラウジング可能。
* **REST API v1**: キーワード検索（`/api/v1/skills/search`）およびAIセマンティック検索（`/api/v1/skills/ai-search`）を提供するREST APIを備え、外部ツールやCLI（PyPIの `skillsmp` パッケージ等）、MCPサーバーからの検索統合に対応。
* **WebMCP（ブラウザエージェント）連携**: WebMCP標準（`document.modelContext` 等）に対応したツール（`search_skills`、`open_skill_search` 等）を公開しており、対応ブラウザエージェントがDOMスクレイピングなしで直接カタログを検索可能。
* **ワンクリックインストール連携**: `skills.sh`（npx / bunx / pnpm）や各エージェント向けの導入コマンド生成により、コマンドラインから素早くスキルを取得可能。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クラウドベースのWebプラットフォーム（CloudflareのCDN・AI基盤と組み合わせた検索インデックスおよびAPIサーバー構成）。
* **主要コンポーネントとデータフロー**:
  1. **クローラー / インデクサー**: 公開GitHubリポジトリを定期的に巡回し、一定の条件（例：GitHubスター数2以上など）を満たす `SKILL.md` ファイルおよびメタデータを抽出・インデックス化します。スキル実体のソースコードはGitHub側にホストされたまま維持されます。
  2. **検索・ベクトルエンジン**: キーワードやスター数・更新日によるフィルタリングに加え、Cloudflare Workers AI / Vectorizeを用いた埋め込みベクトル検索を実行します。
  3. **配信インターフェース**: Web UI（人間向け）、REST API v1（CLI・MCPサーバー向け、Bearerトークン認証）、およびWebMCP（ブラウザエージェント向け）の3系統で検索結果を提供します。
* **特筆すべき要素技術**:
  * **Cloudflare AI / Vectorize**: 自然言語クエリによる意味検索を低レイテンシで処理するベクトル検索基盤。
  * **SKILL.md オープン標準**: エージェントに段階的開示（Progressive Disclosure）で知識をロードさせるMarkdownベースのスキル定義仕様。
  * **WebMCP**: ブラウザ上で動作するAIエージェントに対して構造化されたツール呼び出しインターフェースを提供するプロトコル。

```mermaid
graph TD
  subgraph GitHub["外部ソース (GitHub)"]
    GH["公開リポジトリ (SKILL.md)"]
  end
  subgraph Core["SkillsMP 基盤"]
    Crawler["自動クローラー・インデクサー"]
    DB["メタデータDB / 検索インデックス"]
    Vector["Cloudflare AI Vectorize"]
    API["REST API v1 & WebMCP"]
  end
  subgraph Clients["クライアント / 利用者"]
    Browser["Webブラウザ / ブラウザエージェント"]
    CLI["開発者CLI・MCPサーバー"]
  end

  GH -->|"定期クロール・メタデータ抽出"| Crawler
  Crawler --> DB
  Crawler --> Vector
  DB --> API
  Vector --> API
  API -->|"HTML / WebMCP"| Browser
  API -->|"JSON (Bearer認証)"| CLI
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Webブラウザ（検索・閲覧のみの場合、アカウント登録は不要）
  * APIを利用する場合はSkillsMPのアカウント作成とAPIキーの発行
  * 対象となるAIエージェント（Claude Code、OpenAI Codex CLI、Cursorなど）
* **インストール/導入**:
  Webプラットフォームであるため本体へのインストールは不要です。スキルをローカル環境へ導入する場合は `skills.sh` などのCLIや、コミュニティ製の `skillsmp` CLI（PyPI）を利用します。

  ```bash
  # skills.sh を利用したスキル導入例
  npx skills.sh install <skill-name>

  # コミュニティ製CLIを利用する場合の例
  pip install skillsmp
  ```

* **初期設定**:
  * Web画面からの検索・ブラウジングは登録不要で即座に利用できます。
  * REST API v1を利用する場合は、公式サイトのアカウント設定画面でAPIキーを発行し、環境変数に設定します。

  ```bash
  export SKILLSMP_API_KEY="<YOUR_SKILLSMP_API_KEY>"
  ```

* **クイックスタート**:
  * [公式サイト](https://skillsmp.com) にアクセスしてキーワードを入力するか、「Explore Occupations」から職業別のスキルを閲覧します。
  * API経由で検索する場合は以下のようにリクエストを実行します。

  ```bash
  curl -X GET "https://skillsmp.com/api/v1/skills/search?q=nextjs&limit=10&sortBy=stars" \
    -H "Authorization: Bearer $SKILLSMP_API_KEY"
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的な網羅性**: 数百万件規模の `SKILL.md` を自動収集しており、マイナーなライブラリや特定業務向けのスキルまで見つかりやすい。
* **ペイウォールなしの無料検索**: 検索やブラウジングに課金障壁がなく、登録不要でオープンにコードのプレビューが可能。
* **API・WebMCPによる自動化親和性**: REST API v1とWebMCPに対応しているため、人間だけでなくMCPサーバーや自律型AIエージェント自身がスキルを動的探索する用途にも組み込める。
* **マルチエージェント対応**: 特定のベンダーに依存しない `SKILL.md` 標準を採用しているため、Claude Code、OpenAI Codex CLI、Cursorなど複数のツールで横断利用できる。

## **7. 弱み・注意点 (Cons)**

* **品質のばらつきとセキュリティリスク**: 公開GitHubリポジトリを自動クロールする「網羅型ディレクトリ」であるため、動作しない古いスキルや品質の低いものが混在する。また、プラットフォーム側での厳格なマルウェアスキャンやサンドボックス実行保証はないため、プロンプトインジェクションや悪意あるスクリプトへの自己防衛（コード監査）が不可欠。
* **バージョン管理・ロールバック機能の不在**: npmやClawHubのようなパッケージレジストリとは異なり、あくまで検索インデックス（マップ）として機能するため、依存関係解決やバージョン固定・ロールバックは利用側で管理する必要がある。
* **公式サポートの不在と英語中心の構成**: 個人・コミュニティ主導のプラットフォームであるため企業向けSLAや専任サポートはなく、収録スキルの大半は英語で記述されている。

## **8. 料金プラン**

Webサイトでの検索・閲覧および基本的な利用は完全無料で提供されています。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **無料利用（コミュニティ）** | 無料 | スキルの検索、閲覧、職業別カテゴリの利用、APIキー発行によるREST API v1利用。 |

* **課金体系**: なし（任意のコミュニティ寄付モデル等により運営）
* **無料トライアル**: 全機能が無料で利用可能（APIのレート制限や商用大規模利用の要件については公式サイトを要確認）

## **9. 導入実績・事例**

* **導入企業**: 特定の企業導入事例は公開されていない。ただし、個人開発者、AIエンジニア、スタートアップを中心に広く利用されている。
* **導入事例**:
  * Claude CodeやCursorのユーザーが、React / Next.js等の特定フレームワーク向けベストプラクティスや開発ワークフローを検索・導入。
  * MCPサーバーやエージェントクライアント（Agent Skills Manager Pro等）のバックエンド検索ソースとしてREST API v1を統合。
  * 2026年のセキュリティ・ベンチマーク研究（クローン検出やスキル安全性評価）における大規模データセットの参照元として活用。
* **対象業界**: ソフトウェア開発全般、DevOps、データサイエンス、および米国労働省SOC分類に基づく幅広い一般業務分野。

## **10. サポート体制**

* **ドキュメント**: 公式サイト（[API Docs](https://skillsmp.com/docs/api) 等）にAPIエンドポイントや利用方法が公開されている。
* **コミュニティ**: GitHubトピック（`skillsmp` 等）やReddit（r/claude, r/AI_Agents）を中心に、クリエイターや利用者による情報交換が行われている。
* **公式サポート**: 専任のメール・チャット・電話サポート窓口に関する明確な記載は公式サイト上では確認できない。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST API v1（`/api/v1/skills/search`、`/api/v1/skills/ai-search`）を提供しており、APIキー認証（Bearerトークン）を通じてプログラムからスキル検索・取得が可能。
* **外部サービス連携**:
  * **GitHub**: インデックス対象となる公開スキルのホスティング元。
  * **Claude Code**: `.claude/skills` 形式での主要な利用先エージェント。
  * **OpenAI Codex CLI / ChatGPT**: `SKILL.md` 互換のコーディングエージェント。
  * **Cursor / Windsurf**: ルール・スキル読み込みに対応したAIエディタ。
  * **MCPクライアント / ブラウザエージェント**: 各種MCPサーバーラッパーやWebMCP対応ブラウザエージェント。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code** | ◎ | `SKILL.md` 仕様の主要ターゲットであり、そのまま配置・適用しやすい。 | 導入前のスキル内容確認が必要 |
| **OpenAI Codex CLI** | ◎ | 同じく `SKILL.md` 形式に対応しており、ローカルスキルとして活用可能。 | 同上 |
| **REST API / MCP統合** | ◎ | API v1やWebMCPを通じて、自作エージェントやIDE拡張から動的に検索可能。 | APIキーの発行とレート制限管理が必要 |
| **Custom Agents** | ◯ | `SKILL.md` パーサーを実装することで、膨大な公開ナレッジを即座に流用できる。 | エージェント側でのロード・隔離設計が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: Webブラウジングは認証不要。REST API v1の利用にはアカウント設定から発行するAPIキー（`Authorization: Bearer` ヘッダー）による認証が必要。また、サイト本体にはCloudflareによるセキュリティ保護（WAF/ボット対策）が適用されている。
* **データ管理**: スキルファイルの実体は各開発者のGitHubリポジトリに保存されており、SkillsMPはインデックス情報とメタデータのみを管理する。
* **準拠規格**: SOC2やISO27001などの認証取得状況は公式サイトで公開されていない。問い合わせが必要。なお、自動クロール型であるため、取得したスキルに含まれるシェルスクリプトや指示文の安全性は利用者自身で検証する必要がある。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Masonryレイアウトを用いたモダンで視認性の高いインターフェースを備え、スキルの中身（`SKILL.md`）を導入前に画面上でプレビューしやすい設計。
* **学習コスト**: Web検索とコマンドのコピー＆ペースト、またはAPIキーの環境変数設定のみで完結するため、学習コストは非常に低い。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **スター数と更新日でのフィルタリング**: GitHubスター数や最終更新日を目安に、一定の検証を受けたアクティブなスキルを優先的に選ぶ。
  * **段階的な適用と監査**: ダウンロードしたスキル（特に実行スクリプトや外部API呼び出しを含むもの）は、適用前に必ず全文を確認し、プロンプトインジェクションや不審なコマンドがないか監査する。
  * **Curatedレジストリとの併用**: 汎用性・網羅性の探索にはSkillsMPを使い、本番運用や機密性の高い業務にはAnthropic公式スキルや検証済みレジストリを組み合わせる。
* **陥りやすい罠 (Antipatterns)**:
  * **無確認での自動インストール**: 出典やコードを確認せずにCLIで一括導入し、意図しないローカルコマンド実行や情報漏洩リスクを招く。
  * **過剰なスキルの詰め込み**: 関連性の低いスキルを大量に配置し、エージェントのコンテキストウィンドウやトリガー精度を悪化させる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit (r/claude, r/AI_Agents), 技術ブログ (Medium, KDnuggets 等)
* **総合評価**: 無料かつ圧倒的な規模の検索エンジンとして肯定的な評価が多い一方、セキュリティ・品質管理面での注意喚起が目立つ。
* **ポジティブな評価**:
  * 「Claude CodeやCodex向けのコミュニティスキルを横断検索できる最大の場所として非常に重宝している。」
  * 「ペイウォールや強制課金がなく、ブラウザ上で `SKILL.md` の中身をそのままプレビューできるのが良い。」
  * 「特定のフレームワークやニッチなワークフローのヒントを探す出発点として最適。」
* **ネガティブな評価 / 改善要望**:
  * 「自動スクレイピング型のため、動かない古いスキルや重複・低品質なファイルも多く玉石混交である。」
  * 「マルウェア検査やサンドボックス保証がないため、自分で中身を精査しないまま使うのは危険。」
  * 「パッケージマネージャのようなバージョン固定やロールバック機能はなく、あくまで検索ディレクトリに留まる。」
* **特徴的なユースケース**:
  * 開発者が新しい技術スタックに触れる際、既存のベストプラクティスをまとめた `SKILL.md` を検索して参考にしたり、自作エージェントのMCPツールからAI検索APIを呼び出して動的に手順書を取得するケースが報告されている。

## **16. 直近半年のアップデート情報**

* **2026年後半（継続的拡大）**: **インデックス規模の大幅拡大（数百万件規模へ）とセキュリティ議論の活発化**: 公開GitHubからのクロール規模が2026年中盤の170万〜190万件超からさらに拡大し、推定数百万件規模の `SKILL.md`・関連アイテムを網羅。あわせて2026年のセキュリティ監査レポートや研究分野での参照が増え、網羅型ディレクトリとしての位置づけが定着。
* **2026年中盤〜後半**: **REST API v1（APIキー認証）・Cloudflare AIベクトル検索・WebMCP対応の浸透**: `/api/v1/skills/search` および Cloudflare Workers AI / Vectorize を用いた `/api/v1/skills/ai-search` の利用が拡大し、PyPIパッケージ（`skillsmp`）、MCPサーバー連携、VS Code拡張等からの統合が進展。さらにブラウザエージェント向けのWebMCPツール公開にも対応。
* **2026-04-09**: **Occupation Browsing & Search Engine Upgrade**: 職業別カテゴリ検索の追加および検索エンジンの性能向上。
* **2026-03-08**: **Search Page Masonry Redesign & Database Migration & Performance Boost**: 検索ページのデザイン変更とデータベースの最適化。
* **2026-02-06**: **Timeline Date Algorithm Update & Browse Pagination Cap**: タイムラインのアルゴリズム更新とスクレイピング対策。
* **2026-01-21**: **One-Click Install via skills.sh**: コマンドラインからのワンクリックインストール機能をリリース。
* **2026-01-18**: **Skills Library Exceeded 71,000+ & Two New Languages**: スキル数が71,000件を突破。
* **2025-11-30**: **RESTful API & Performance Optimizations**: REST APIの提供開始とパフォーマンスの向上。

(出典: [SkillsMP Changelog](https://skillsmp.com/changelog)、[SkillsMP API Docs](https://skillsmp.com/docs/api) など)

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (SkillsMP) | Anthropic Agent Skills | ClawHub | Composio |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 収録数・網羅性 | ◎<br><small>数百万件規模</small> | △<br><small>公式厳選のみ</small> | ◯<br><small>コミュニティ投稿</small> | ◯<br><small>1,500+連携</small> |
| **品質** | 安全性・審査 | △<br><small>自動収集・自己監査</small> | ◎<br><small>公式保証</small> | ◯<br><small>モデレーションあり</small> | ◎<br><small>サンドボックス実行</small> |
| **検索・連携** | AI検索 / API・MCP | ◎<br><small>API v1 / WebMCP</small> | △<br><small>GitHub参照中心</small> | ◯<br><small>ベクトル検索 / CLI</small> | ◎<br><small>MCPゲートウェイ</small> |
| **コスト** | 無料利用 | ◎<br><small>完全無料</small> | ◎<br><small>OSS無料</small> | ◎<br><small>OSS無料</small> | △<br><small>一部有料</small> |
| **拡張性** | 登録のオープン性 | ◎<br><small>GitHub公開で自動収録</small> | ×<br><small>公式管理</small> | ◯<br><small>CLIから公開可</small> | △<br><small>プラットフォーム管理</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **SkillsMP** | 世界最大級の自動クロール型エージェントスキル検索プラットフォーム。 | 数百万件規模の圧倒的な網羅性。REST API v1・Cloudflare AI検索・WebMCPに対応し完全無料。 | 品質や安全性の事前審査がなく、バージョン管理機能もない。 | 幅広いユースケースのスキルを横断検索したい場合や、API経由で公開スキルを探したい場合。 |
| **Anthropic Agent Skills** | Anthropicによる公式スキルリポジトリとオープン規格のリファレンス実装。 | 本番品質のOffice関連スキル等がApache 2.0で公開され、安全性・信頼性が高い。 | 公式・厳選スキル中心のため網羅的なニッチ用途はカバーしきれない。 | 確実に安全で高品質な公式ベーススキルを優先して使いたい場合。 |
| **ClawHub** | OpenClaw向けの公式パブリックスキル・レジストリ（OSS）。 | CLIによる公開・バージョン管理・Nixプラグイン対応と、明確なモデレーション体制。 | OpenClawエコシステム中心であり、純粋なインデックス規模ではSkillsMPより小さい。 | スキルのバージョン管理やモデレーション済みのCLI運用を重視する場合。 |
| **Composio** | 1,500以上のSaaS連携と認証管理を提供するエージェント基盤。 | フルマネージドOAuth認証とリモートサンドボックス実行による高い安全性。 | アカウントやインフラ依存があり、大規模利用では有料プランが必要。 | 企業内SaaSとのセキュアなAPI連携や認証代行をエージェントに組み込みたい場合。 |

## **18. 総評**

* **総合的な評価**:
  SkillsMPは、数百万件規模に拡大した公開 `SKILL.md` エコシステムを横断検索できる最大のディスカバリーハブとしての地位を確立しています。REST API v1、Cloudflare AIを活用したセマンティック検索、さらにはWebMCPへの対応により、人間の開発者だけでなくAIエージェント自身がスキルを探索するための基盤としても高い実用性を持っています。一方で自動クロール型ゆえに品質・安全性のばらつきがあるため、利用者側でのコード監査と組み合わせて使うことが前提となります。
* **推奨されるチームやプロジェクト**:
  Claude Code、OpenAI Codex CLI、Cursorなどを日常的に活用し、業務や技術スタックに特化したワークフロー・プロンプト資産を素早く見つけて開発効率を高めたい開発者やAIエンジニア。
* **選択時のポイント**:
  SaaSのOAuth認証代行やサンドボックス実行環境が必要な場合はComposio、公式保証された安全なスキルを重視する場合はAnthropic Agent Skills、CLIでのバージョン管理を求める場合はClawHubが適しています。膨大な公開知識の中から最適なスキルを無料で幅広く発掘したい場合には、SkillsMPが最も有力な選択肢となります。
