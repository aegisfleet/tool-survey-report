---
title: Horizon 調査レポート
tool_name: Horizon
tool_reading: ホライゾン
category: 特定用途AIアシスタント
developer: Thysrael (OSSコミュニティ)
official_site: https://thysrael.github.io/Horizon/
date: '2026-12-30'
last_updated: '2026-12-30'
tags:
  - AI
  - オープンソース
  - 大規模言語モデル
  - 自動化
  - Python
  - MCP
description: RSS・Hacker News・Reddit・Bluesky・X・GitHubなど11種の情報源を自動収集し、カスタムプロファイルとLLMによる採点・重複排除・背景補完を経て多言語の日次ブリーフィングを生成するオープンソースのAIニュースレーダー。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（LLM API利用料は別途）
  target_users:
    - 開発者
    - 技術リサーチャー
    - 個人利用者
  latest_highlight: 2026年12月28日にv2.1.0をリリースし、Bluesky・GitHub Trending・OpenBBフィリング連携、WeCom配信、アラビア語/フランス語対応を追加
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 8
      reason: 11種の情報源、Processing Profilesによる種別ごとの採点・出力制御、クロスソース重複排除、過去記事BM25検索、MCPサーバーなど機能が極めて充実
    - point: 4
      reason: MITライセンスのOSSとして無料でセルフホストでき、GitHub Actionsでのサーバーレス自動運用にも対応
    - point: 5
      reason: 2026年2月公開から約10ヶ月でGitHub 23,700スター超・Trending週間1位を獲得し、v2.1.0まで極めて活発に更新
    - point: 3
      reason: OpenAI・Anthropic・Gemini・Ollama・ChatGPT OAuth・LiteLLMなど多様なLLMプロバイダとフォールバックに対応
  minus_points:
    - point: -3
      reason: 日本語READMEはあるものの、固定UIラベル（見出し・日付等）はen/zh/ru/ar/frの5言語のみで、日本語指定時は固定文言が英語フォールバック
    - point: -3
      reason: 全収集アイテムをLLMで採点するためAPIコストが発生し、小型のローカルLLMではスコアリング精度が不安定になりやすい
    - point: -2
      reason: v1.xからv2.0.0で設定スキーマに破壊的変更があり、初期構築や移行に一定の学習コストを要する
  summary: 情報過多に悩む開発者・リサーチャー向けに、収集から採点・背景補完・配信までを高度にカスタマイズできる最有力OSS AIニュースレーダー。
links:
  github: https://github.com/Thysrael/Horizon
  documentation: https://thysrael.github.io/Horizon/configuration
videos:
  youtube: https://youtu.be/GCbn5lZAU3Y
  youtube_shorts: https://youtu.be/yeKQQiAHcP0
relationships:
  related_tools:
    - Firecrawl
    - RustXNG
---

# **Horizon 調査レポート**

## **1. 基本情報**

* **ツール名**: Horizon
* **ツールの読み方**: ホライゾン
* **開発元**: Thysrael（オープンソースコミュニティ、MITライセンス）
* **公式サイト**: [https://thysrael.github.io/Horizon/](https://thysrael.github.io/Horizon/)
* **関連リンク**:
  * GitHub: [https://github.com/Thysrael/Horizon](https://github.com/Thysrael/Horizon)
  * ドキュメント: [https://thysrael.github.io/Horizon/configuration](https://thysrael.github.io/Horizon/configuration)
  * リリース一覧: [https://github.com/Thysrael/Horizon/releases](https://github.com/Thysrael/Horizon/releases)
* **カテゴリ**: 特定用途AIアシスタント
* **概要**: Horizonは、RSS・Hacker News・Reddit・Telegram・Twitter/X・Bluesky・Mastodon・GitHub・OpenBB・GDELT・Google Newsといった11種の情報源から最新情報を自動収集し、AIでノイズを除去・採点・重複排除して日次ブリーフィングを生成するオープンソース（Python製・MITライセンス）のパーソナルAIニュースレーダーである。v2.0以降に導入された「Processing Profiles」により、速報ニュース・技術ブログ解説・金融ニュース・論文など情報種別ごとに採点基準と要約構造を柔軟に切り替えられる点が大きな特徴。生成結果はMarkdownアーカイブ、GitHub Pages、メール、WeChat、WeCom、各種Webhookへ自動配信でき、さらにMCPサーバーとしてAIエージェントからも段階的に操作できる。

## **2. 目的と主な利用シーン**

* **解決する課題**: 技術系ブログ、SNSタイムライン、フォーラム、ニュースフィードなどに良質な情報が分散し、毎日の巡回コストとアルゴリズム由来のノイズ（情報過多）が増大している課題。また、速報ニュースと長文の技術深掘り記事を同じ基準・同じ要約フォーマットで処理すると重要な論点が欠落する課題。
* **想定利用者**: ソフトウェアエンジニア、AI/MLリサーチャー、技術系コンテンツクリエイター、金融・市場ウォッチャー、情報収集を効率化したい個人ユーザー。
* **利用シーン**:
  * 毎朝、複数のRSSフィード・Hacker News・Reddit・GitHub Trending・Blueskyから厳選された「今日読むべき上位15〜20件」を日次ダイジェストとして自動受信する。
  * `tech-news`（速報・影響・コミュニティ議論重視）と `tech-blog`（課題背景・解決策・再利用可能な知見重視）の複数プロファイルを併用し、1つのブリーフィング内で最適な粒度の要約を読む。
  * 過去アーカイブに対するBM25全文検索（`history_search`）を活用し、続報ニュースを過去の経緯や関連報道と紐づけて把握する。
  * MCPサーバー（`horizon-mcp`）経由でClaude CodeなどのAIアシスタントから収集済みアイテムを再採点・再要約し、モデルやプロファイルごとの出力を比較検証する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["関心・情報源・プロファイルを設定"]
    F["日次ブリーフィングを閲覧"]
  end
  subgraph Horizon["Horizon パイプライン"]
    B["情報収集・重複排除"]
    C["プロファイル振り分け・採点"]
    D["枠調整・背景補完・要約生成"]
  end
  subgraph External["外部ソース・LLM・配信先"]
    E1["RSS・HN・Reddit・SNS・GitHub"]
    E2["LLM API または Ollama"]
    E3["Pages・Email・Webhook・WeChat"]
  end
  A --> B
  B --> E1
  E1 --> C
  C --> E2
  E2 --> D
  D --> E3
  E3 --> F
```

* **代表的な流れ**: ユーザーが設定ウィザード（`horizon-wizard`）やJSON設定で情報源・プロファイル・しきい値を定義すると、Horizonが11種の外部ソースからコンテンツを収集し、LLMを用いてプロファイル別の採点・重複排除・背景補完・多言語要約を実行し、MarkdownやGitHub Pages・メール・Webhook等の配信チャネル経由でユーザーに届ける。

## **3. 主要機能**

* **11種のマルチソース自動収集**: Hacker News（上位コメント含む）、RSS/Atom（全文抽出対応）、Reddit（上位コメント含む）、Telegram公開チャンネル、Twitter/X（ApifyまたはPlaywright Cookie方式）、Bluesky（認証不要の公開AppView）、Mastodon（認証不要）、GitHub（ユーザーイベント・リリース・Trending）、OpenBB（金融ニュース・企業フィリング）、GDELT、Google Newsに対応している。
* **Processing Profiles（カスタム処理プロファイル）**: v2.0.0で導入された中核機能。`profiles/<id>/` 配下のMarkdownプロンプトとJSONブロック定義により、「何を対象とするか・どう0〜10点採点するか・どの項目を出力するか」を情報種別ごとに分離できる。標準で `tech-news`、`tech-blog`、`finance-news`、`ai-creator`、`flightsim-news`、`science-news` の6種を内蔵する。
* **AIスコアリングとしきい値フィルタリング**: 各アイテムをプロファイルのルーブリックに基づいて0〜10点で評価し、理由・一文要約・タグをJSON形式で生成する。プロファイルごとに個別しきい値（例: 速報ニュースは `7.0`、技術ブログは `4.0`）を設定できる。
* **クロスソース重複排除とクォータ制御**: 同一トピックの重複報道をプロファイル内でマージし、さらに `digest.max_items` や `category_groups` / `profile_order` による件数上限・カテゴリ枠配分で、特定の騒がしいトピックがブリーフィング全体を占有するのを防ぐ。
* **過去記事検索（`history_search`）とWeb背景補完**: ローカルのMarkdownアーカイブを外部DBなしでBM25検索し、続報を過去のブリーフィングと結びつけるほか、Web検索ツールやコミュニティコメントを組み合わせて文脈の深い要約を生成する。
* **フルテキスト記事抽出**: `trafilatura` が標準インストールされており、RSS等で本文が省略されている記事の全文を取得できる。オプションでFirecrawl、Outcrawl、SpecStreamなどの外部エクストラクタも指定可能。
* **マルチLLMプロバイダ＆順序付きフォールバック**: OpenAI、Anthropic、Gemini、Azure、DeepSeek、Doubao、MiniMax、Ollama、LiteLLM、Atlas Cloud、さらにOpenAI APIキー不要のChatGPT OAuth（`openai-chatgpt`）をサポート。`ai.models` に複数モデルを定義すれば、レート制限・課金エラー・接続障害・空レスポンス時に自動で次のモデルへフォールバックする。
* **多言語ブリーフィング＆RTLレイアウト対応**: 任意の言語タグでAI要約を生成でき、固定UIラベル（見出し・ラベル・日付等）は英語（`en`）・中国語（`zh`）・ロシア語（`ru`）・アラビア語（`ar`）・フランス語（`fr`）を内蔵。アラビア語などのRTL（右から左）言語ではGitHub PagesやメールのRTLレイアウトにも対応する。
* **多様な配信チャネル**: ローカルMarkdownアーカイブ、GitHub Pages日次サイト、SMTP/IMAPメール配信（購読・解除対応）、Webhook（Feishu/Lark、DingTalk、WeCom/企業微信、Slack、Discord、カスタム）、WeChat（iLink Bot、QRログイン）に対応する。
* **MCPサーバー＆Agent Skill統合**: 内蔵MCPサーバー（`horizon-mcp`）がパイプラインの各段階を12個のツールと7種のリソースとして公開する。また `npx skills add Thysrael/Horizon --skill horizon -g` でClaude Code・Codex・OpenCode・OpenClaw向けスキルとして導入できる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Python 3.11.5+製のモジュール型バッチパイプライン＋内蔵MCPサーバー（stdio通信）構成。外部データベースサーバを必要とせず、設定ファイル・状態・アーカイブをローカルディレクトリ（デフォルト `data/`）のJSON/Markdownファイルで管理するローカルファースト設計である。

```mermaid
flowchart TB
  subgraph Sources["情報源レイヤー"]
    S1["RSS・Atom・Google News・GDELT"]
    S2["Hacker News・Reddit・GitHub"]
    S3["Twitter/X・Bluesky・Mastodon・Telegram"]
    S4["OpenBB (金融・フィリング)"]
  end

  subgraph Pipeline["Horizon コアパイプライン"]
    C["コレクター・全文抽出 (trafilatura等)"]
    R["プロファイル判定 (明示指定 / AI自動)"]
    SC["AIスコアリング (0-10点・JSON検証)"]
    F["しきい値フィルタ・重複排除・枠調整"]
    EN["背景補完 (BM25履歴検索・Web検索)"]
    SM["要約生成・多言語ローカライズ"]
  end

  subgraph Interfaces["実行・制御インターフェース"]
    CLI["CLI (horizon) / GitHub Actions"]
    MCP["MCPサーバー (horizon-mcp / stdio)"]
  end

  subgraph Delivery["出力・配信レイヤー"]
    D1["Markdownアーカイブ (data/summaries/)"]
    D2["GitHub Pages 静的サイト"]
    D3["Email (SMTP/IMAP)・Webhook・WeChat"]
  end

  Sources --> C
  C --> R
  R --> SC
  SC --> F
  F --> EN
  EN --> SM
  SM --> Delivery
  CLI --> Pipeline
  MCP --> Pipeline
```

* **主要コンポーネントとデータフロー**:
  * **収集層（`src/scrapers/`・`src/extractors/`）**: 各ソースを非同期・並行で取得し、共通データモデル（`src/models.py`）に正規化する。RSSのホスト別並行取得や `Retry-After` ヘッダを尊重したバックオフ制御を備える。
  * **処理層（`src/processing/`）**: `profiles.py` がプロファイル定義を読み込み、`collection_window.py` が収集時間枠を管理する。`deduplication.py` と `selection.py`（`DigestSelector`）がトピック重複排除・しきい値再適用・クォータ配分を行い、`history.py` がローカルMarkdownアーカイブに対するUnicode正規化対応BM25検索を提供する。
  * **AI層（`src/ai/`）**: `client.py` が各LLMプロバイダを抽象化し、リトライ・モデルフォールバック・スロットリング・並行度制御（`analysis_concurrency` / `enrichment_concurrency`）を担う。`analyzer.py` は不正なJSON応答に対して1回の自動修復試行を行う。
  * **配信層（`src/services/`）**: `pages.py`（GitHub Pages用出力と月別言語インデックス）、`email.py`、`webhook.py`、`feishu.py`、`wecom.py`、`wechat.py` が各チャネルへ配信する。
  * **MCP層（`src/mcp/`）**: 既存ビジネスロジックを再実装せずそのままラップし、各段階の成果物を `data/mcp-runs/<run_id>/` 配下の `raw_items.json` / `scored_items.json` / `filtered_items.json` / `enriched_items.json` / `summary-<lang>.md` / `meta.json` として永続化する。
* **特筆すべき要素技術**:
  * **パッケージ・環境**: `uv`、`pyproject.toml`（hatchling）、Pydantic v2、aiohttp / httpx、`trafilatura`、`feedparser`、`lxml`、`mcp` SDK（1.x）。
  * **セキュリティ・堅牢性**: `.env` や環境変数参照（`${VAR_NAME}`）により `config.json` にシークレットを直書きしない設計。HTTP取得には `safe_request` によるリダイレクト検証、Webhook/APIエラーログのトークンマスキング機能を備える。
  * **オプション依存関係**: 金融データ用 `openbb`、X Cookie取得用 `twitter`（Playwright）、マルチプロバイダ統合用 `litellm` がextrasとして分離されている。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.11.5以上（パッケージマネージャーとして `uv` を推奨）
  * LLM APIキー（OpenAI / Anthropic / Gemini / DeepSeek等）またはローカルOllama環境、もしくはChatGPTサブスクリプション（`openai-chatgpt` OAuth）
  * Agent Skillを使う場合は Node.js 22.20+
  * Docker / Docker Compose での実行にも対応（`twitter` extraはデフォルトDockerfile非搭載）
* **インストール/導入**:

  ```bash
  git clone https://github.com/Thysrael/Horizon.git
  cd Horizon
  uv sync
  ```

  Agent SkillとしてAIアシスタントから導入する場合:

  ```bash
  npx skills add Thysrael/Horizon --skill horizon -g
  ```

* **初期設定**:
  * 対話式ウィザードを実行し、興味分野やLLMプロバイダを指定して `data/config.json` を自動生成する。

  ```bash
  uv run horizon-wizard
  ```

  * 手動設定の場合は `.env.example` を `.env` にコピーし、`OPENAI_API_KEY=<YOUR_OPENAI_API_KEY>` のように使用するAPIキーを環境変数として設定する（`config.json` 側には `api_key_env` に変数名のみ記載する）。
  * ChatGPT OAuthを利用する場合は `uv run horizon-chatgpt login` と `uv run horizon-chatgpt models` で認証・モデル選択を行う。
* **クイックスタート**:

  ```bash
  # 過去24時間分のニュースを収集・採点・要約
  uv run horizon --hours 24

  # MCPサーバーを起動（stdioモード）
  uv run horizon-mcp
  ```

  実行結果は `data/summaries/` に保存され、CLI上にも収集・保存・配信結果のサマリーが表示される。定期実行したい場合は、リポジトリ内の `.github/workflows/daily-summary.yml.disabled` を設定の上 `daily-summary.yml` にリネームしてGitHub Actionsで運用できる。

## **6. 特徴・強み (Pros)**

* **Processing Profilesによる編集ルールの分離**: 速報ニュースと技術解説・論文・金融記事で異なる採点ルーブリックと要約テンプレートを使い分けられ、Pythonコードを書き換えずにMarkdown編集だけで独自ジャンルを追加できる。
* **非常に幅広い情報源と完全無料（OSS）**: 認証不要で使えるBluesky・Mastodon・GitHub Trending・Hacker News・RSSをはじめ11種のソースを網羅。MITライセンスのため、自前運用すればSaaS課金なしで使い続けられる。
* **ノイズ除去の緻密さ**: 0〜10点の採点、プロファイル別しきい値、クロスソース重複排除、カテゴリ・プロファイル別クォータ上限が組み合わされており、量に押し流されない高品質な日次ダイジェストを作れる。
* **外部DB不要の履歴連携と高いAI連携性**: ローカルMarkdownに対するBM25検索で続報の文脈を補完し、さらにMCPサーバー（`horizon-mcp`）とAgent SkillでAIコーディングエージェントのワークフローに直接組み込める。
* **マルチLLM・フォールバック耐性**: 特定プロバイダのレート制限や障害時にも `ai.models` の順序付きフォールバックで日次バッチが止まりにくく、ローカルOllamaも併用できる。

## **7. 弱み・注意点 (Cons)**

* **日本語対応の制約**: 日本語README（`docs/i18n/README.ja.md`）は提供されており、LLMによる本文・要約の日本語生成や日本語BM25履歴検索は可能だが、固定UIラベル（見出し・ラベル・日付・通知タイトル等）は `en`・`zh`・`ru`・`ar`・`fr` の5言語のみ内蔵されており、日本語指定時は固定文言が英語にフォールバックする。
* **LLM呼び出しコストとローカルモデルの精度差**: 収集した全アイテムをルーブリックに沿って採点するためLLM呼び出し回数が多い。小型のローカルLLM（Ollama）では採点が不安定になりやすいというコミュニティ報告もあり、実用にはAPIコストまたは十分な性能のモデル選定が必要になる。
* **v1.xからの破壊的変更と初期設定の煩雑さ**: v2.0.0で旧 `filtering` セクションが廃止され `collection` / `processing` / `digest` へ再編された。`horizon-wizard` があるとはいえ、複数ソース・Webhook・GitHub Pagesまで含めると設定項目は多め。
* **SNSスクレイピングの制約**: Twitter/Xのキーワード検索や返信取得はApify依存となり、Playwright Cookie方式もアカウントや環境構築の保守コストを伴う。
* **RSSリーダー型のリアルタイム閲覧UIは非標準**: 基本はバッチ生成による日次ブリーフィング型であり、FeedlyやFreshRSSのようなインタラクティブなWebリーダーUI自体は標準同梱していない（コミュニティ製の `MastHead` 等で補完可能）。

## **8. 料金プラン**

Horizon本体はMITライセンスの完全無料オープンソースソフトウェアであり、SaaSの有料プランは存在しない。ただし、利用するLLM APIや外部オプションサービスの従量課金は別途発生する。

| プラン / 利用形態 | 料金 | 主な特徴 |
|---------|------|---------|
| **セルフホスト（ローカル / VPS）** | 無料（MITライセンス） | 全機能利用可能。VPS費用とLLM API利用料のみ負担 |
| **GitHub Actions運用** | 無料枠あり | リポジトリ付属ワークフローでサーバーレス自動実行・GitHub Pages配信（GitHubの無料枠上限内） |
| **ローカルLLM併用（Ollama）** | 無料（電気代・ハードウェア代） | 外部LLM API課金ゼロで完結可能（モデル性能に応じた採点精度に注意） |
| **外部オプション連携** | 各サービス従量課金 | OpenAI/Anthropic/Gemini API、ChatGPTサブスク、Apify（X検索等）、Firecrawl等 |

* **課金体系**: ツール本体は無料（OSS）。実運用コストは選択するLLMプロバイダのトークン課金、および任意のホスティング/スクレイピングサービスに依存する。
* **無料トライアル**: 該当なし（常時無料）。

## **9. 導入実績・事例**

* **導入企業**: オープンソースの個人・開発者向けプロジェクトのため、公式な法人導入企業リストは公開されていない。
* **導入事例**: 公式サイト（GitHub Pages）の[ライブデモ](https://thysrael.github.io/Horizon/)で日次生成された多言語ブリーフィングが継続公開されている。また、コミュニティ発のエコシステムプロジェクトとして、ドメイン管理・段階実行用のローカルWebコンソール「[MastHead](https://github.com/ianewsfr-a11y/masthead)」や、SSH経由でVPS上のHorizonを管理・通知するAndroidコンパニオンアプリ「[Hovq](https://github.com/DEGSOL/HorizonManager)」が登場している。
* **対象業界**: ソフトウェア開発・AI/ML研究開発・テックメディア/クリエイター・金融情報ウォッチングなど、個人および小規模チームの技術情報収集領域を中心に急速に普及している。2026年12月28日時点でGitHub Trending週間1位、スター数23,700超を記録。

## **10. サポート体制**

* **ドキュメント**: 公式GitHub Pages上に[設定ガイド](https://thysrael.github.io/Horizon/configuration)、Processing Profiles、Scoring、Scrapers、Extractors、Twitter Cookieガイド、Upgrading to 2.0、MCP、Agent Skillの各リファレンスが充実。READMEは英語・中国語・日本語・フランス語で提供されている。
* **コミュニティ**: GitHub Issues / Discussions（カスタムプロファイルの共有など）、中国語圏中心のQQグループ（Group 1/2）、および情報源を共有するコミュニティサイト（`horizon1123.top`）が運用されている。
* **公式サポート**: 商用サポート窓口はなし。質問・バグ報告・機能要望はGitHub Issues / Pull Requestsで受け付けており、セキュリティ脆弱性は `SECURITY.md` に記載のメール窓口で7日以内の一次回答を目安に非公開対応している。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 汎用REST APIサーバーではなく、CLI（`horizon`、`horizon-wizard`、`horizon-chatgpt`、`horizon-webhook`、`horizon-wechat`）と **MCPサーバー（`horizon-mcp`、stdio）** を提供する。MCPツールとして `hz_validate_config`、`hz_fetch_items`、`hz_score_items`、`hz_filter_items`、`hz_enrich_items`、`hz_generate_summary`、`hz_run_pipeline`、`hz_list_runs`、`hz_get_run_meta`、`hz_get_run_stage`、`hz_get_run_summary`、`hz_get_metrics` の12種を公開。
* **外部サービス連携**:
  * **情報源**: RSS/Atom、Hacker News、Reddit、Telegram、Twitter/X（Apify / Playwright）、Bluesky、Mastodon、GitHub（Events / Releases / Trending）、OpenBB、GDELT、Google News
  * **全文抽出**: `trafilatura`（標準）、Firecrawl、Outcrawl、SpecStream
  * **LLMプロバイダ**: OpenAI、Anthropic、Google Gemini、Azure OpenAI、DeepSeek、Doubao、MiniMax、Ollama、LiteLLM、Atlas Cloud、ChatGPT OAuth
  * **配信先**: Markdown、GitHub Pages、Email（SMTP/IMAP）、Feishu/Lark、DingTalk、WeCom（企業微信）、Slack、Discord、WeChat（iLink Bot）、カスタムWebhook

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python 3.11.5+ / `uv`** | ◎ | ネイティブ実装かつ `uv.lock` 同梱で環境構築・実行が極めて高速 | Python 3.11.5未満では動作しない |
| **GitHub Actions / Pages** | ◎ | ワークフローテンプレート同梱でサーバーレス定期実行＆静的サイト公開が可能 | 秘密情報（APIキー）のSecrets管理が必要 |
| **MCPクライアント（Claude Code / Codex等）** | ◎ | 内蔵 `horizon-mcp` と公式Agent Skillにより設定から段階実行まで直結 | stdio起動のためホスト側に実行環境が必要 |
| **Docker / Docker Compose** | ◯ | `Dockerfile` / `docker-compose.yml` 同梱でVPS等へ容易に隔離デプロイ可能 | `twitter`（Playwright）extraは既定イメージに含まれない |
| **ローカルLLM（Ollama）** | △ | API費用を抑えつつ完全ローカルで運用可能 | 小型モデルでは0〜10点採点・JSON形式遵守が不安定になりやすい |

## **12. セキュリティとコンプライアンス**

* **認証**: ツール本体はシングルユーザー/セルフホスト前提のため独自のSSO・多要素認証は持たない。LLM APIキーやWebhook URL等は `.env` または環境変数参照（`${VAR_NAME}`）経由で注入し、`config.json` に秘密情報を保存しない設計。ChatGPT連携ではOAuthログインフロー（`horizon-chatgpt`）を使用する。
* **データ管理**: 収集データ・中間成果物・生成済みブリーフィングはローカル（`data/` ディレクトリ）にJSON/Markdownとして保存される。ただしクラウドLLM APIやFirecrawl等の外部サービスを利用する場合、採点・要約対象の記事本文が各プロバイダへ送信されるため、機密情報や社内限定フィードの扱いには注意が必要。HTTP取得では `safe_request` によるリダイレクト検証、エラーログではApifyトークンやFeishu/Lark Webhook URL認証情報の自動マスク処理が実装されている。
* **準拠規格**: 個人・OSSコミュニティ主導のツールのため、SOC 2・ISO 27001・ISMAP等の第三者認証は取得していない。脆弱性報告手順とディスクロージャーポリシーはリポジトリの `SECURITY.md` で公開されており、2026年12月には `brotli` / `brotlicffi` の脆弱性対応（CVE-2026-111497）など依存パッケージのセキュリティ修正も迅速に行われている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: CLIツールが中心だが、`rich` ライブラリによる見やすいターミナルログと実行サマリーを備え、`horizon-wizard` の対話式ウィザードで初期設定を迷わず完了できる。生成されるMarkdownおよびGitHub Pagesサイトは、スコアランク・概要・背景・コミュニティ議論・参照リンクが整理されており閲覧性が高い。
* **学習コスト**: 基本的なセットアップ（ウィザード実行〜初回生成）は低い。一方、カスタムプロファイル（`analysis.md` / `match.md` / JSONブロック）の設計、カテゴリ別クォータ調整、MCPでの段階別再実行、GitHub PagesやWebhookの自動配信まで使いこなす場合は中程度の学習コストがかかる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 情報源ごとに `profile` を明示指定（例: `"profile": "tech-blog"`）してAIルーティングの呼び出し回数を削減し、混合フィードのみ候補配列（例: `["tech-news", "tech-blog"]`）や自動判定を使う。
  * 速報系（`tech-news`）はしきい値を高め（`7.0` 前後）、長文技術解説（`tech-blog`）は低め（`4.0` 前後）に設定した上で `digest.group_by: "profile"` とクォータ上限を組み合わせ、速報に長文良記事が埋もれないようにする。
  * `ai.models` に複数プロバイダ・モデルのフォールバック順序を設定し、レート制限や一時障害でも日次ブリーフィング生成が途切れないようにする。
  * `api_key_env` に環境変数名のみを記載し、実シークレットは `.env` やGitHub Actions Secretsで管理する。
* **陥りやすい罠 (Antipatterns)**:
  * v1.xの古い設定ファイル（トップレベル `version` や `filtering` キー）をそのままv2.xで実行する（バリデーションエラーで停止するため、必ず移行ガイドに沿って更新する）。
  * 大量の高頻度RSS・SNSフィードにしきい値未設定のまま全件AI採点をかける（LLM APIコストが急増しやすい）。
  * 採点用モデルに能力の低い小型ローカルモデルのみを割り当てる（スコアのばらつきやJSONパースエラーが増え、重要記事を取りこぼす恐れがある）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/LocalLLM等）、GitHub Issues/Releases/Discussions、技術コミュニティ紹介記事（G2・Capterra・ITreviewへの公式登録は2026年12月時点でなし）。
* **総合評価**: GitHubスター数 23,702 / フォーク 3,065（2026年12月29日時点、GitHub Trending週間1位）。
* **ポジティブな評価**:
  * **収集ステージが軽量・高速**: Hacker NewsやRSSの収集はGPUやAPIキー不要で数秒で完了する点が評価されている（Reddit r/LocalLLMより要約）。
  * **v2.0のMarkdownベース・プロファイル設計**: コードをフォークせずMarkdownフォルダを編集するだけで採点基準や出力構造をカスタマイズできる柔軟性が好評（Reddit・GitHubコミュニティより要約）。
  * **MCPによる段階別テスト・比較**: 一度取得したデータに対して異なるローカルモデルやパラメータで再採点・比較できるワークフローが高く評価されている（Reddit r/LocalLLMより要約）。
  * **クォータ上限によるノイズ抑制**: 単一トピックに埋め尽くされないバランスの良い日次ダイジェストが作れる点が支持されている（GitHubコミュニティより要約）。
* **ネガティブな評価 / 改善要望**:
  * **LLM採点への依存度とローカル精度**: 全アイテムをLLMで採点するため呼び出し回数が増え、小型ローカルLLMでは採点結果が粗く不安定になりやすいとの指摘がある（Reddit r/LocalLLMより要約）。
  * **メジャー更新時の破壊的変更**: v1.xからv2.0への移行時に設定仕様が大きく変わり、既存のセルフホストユーザーが対応を迫られた（Reddit r/LocalLLMより要約）。
  * **APIキー未設定時の停止**: 有効なLLM設定がないとバッチ採点パイプラインが即座に停止するため、初回セットアップ時の設定確認が必須（Reddit r/LocalLLMより要約）。
* **特徴的なユースケース**: エンジニアによる技術トレンド追跡だけでなく、コミュニティメンバーが `flightsim-news` のようなニッチ領域専用プロファイルをPR投稿し、パイプラインコード無変更で専門ニュースレーダーを構築する使い方が広がっている。

## **16. 直近半年のアップデート情報**

* **2026-12-28**: 複数コミットのセキュリティ・安定性改善（ApifyポーリングエラーログおよびFeishu/Lark Webhook URLのトークンマスキング強化、`temperature` / トークン上限パラメータ拒否時の自動調整、Bluesky・RSSの `Retry-After` 待機改善、GitHub Trending空結果とエラーページの判別など）。
* **2026-12-28**: **v2.1.0 リリース**。Bluesky（認証不要AppView）・GitHub Trending・OpenBB企業フィリングの追加、アラビア語（RTLレイアウト）およびフランス語固定UIラベル対応、GitHub Pagesの翻訳切替と月別言語インデックス、WeCom（企業微信）グループBot配信、CLI実行サマリー表示、レート制限時のWebhook再試行制御、日本語/韓国語/アラビア語/ロシア語を含むBM25履歴検索精度改善、CVE-2026-111497対応の `brotli` / `brotlicffi` 更新などを実装。
* **2026-12-24**: **v2.0.0 リリース（Custom Profiles）**。単一ハードコードプロンプトを廃止し、種別ごとに採点基準と要約構造を定義できるProcessing Profilesを導入。あわせて過去ブリーフィングのBM25検索（`history_search`）、`ai.models` 順序付きモデルフォールバック、ChatGPT OAuth / LiteLLM / Atlas Cloud対応、Horizon Agent Skill、Xキーワード検索、RSS並行取得、`trafilatura` の標準同梱、WeChat配信、ロシア語出力、設定スキーマ再編（破壊的変更）を実施。
* **2026-02-20**: GitHubリポジトリ公開。以降約10ヶ月で40名以上のコントリビューターが参加し、23,700スター超へ急成長。

(出典: [Horizon Releases](https://github.com/Thysrael/Horizon/releases) / [CHANGELOG.md](https://github.com/Thysrael/Horizon/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Horizon | Feedly | Inoreader | Miniflux | FreshRSS |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **収集** | マルチソース（RSS＋SNS/HN/GitHub等） | ◎<br><small>11種を標準統合</small> | ◯<br><small>RSS・ニュースレター・上位プランで監視</small> | ◎<br><small>RSS・Web監視・SNS/ニュースレター</small> | △<br><small>RSS/Atom中心</small> | △<br><small>RSS/Atom中心</small> |
| **AI処理** | LLM採点・カスタム要約プロファイル | ◎<br><small>Markdownで自由定義・マルチLLM</small> | ◯<br><small>Pro+以上でFeedly AI搭載</small> | ◯<br><small>ProでAIトークン・要約支援</small> | ×<br><small>非搭載</small> | ×<br><small>非搭載（拡張依存）</small> |
| **重複排除・枠制御** | クロスソース重複排除・件数上限 | ◎<br><small>プロファイル別しきい値・枠配分</small> | ◯<br><small>Pro+以上で重複排除あり</small> | ◯<br><small>ルール・フィルタが強力</small> | ×<br><small>非搭載</small> | △<br><small>基本フィルタのみ</small> |
| **閲覧UI** | リアルタイムWebリーダーUI | △<br><small>静的ブリーフィング中心（拡張UIは別）</small> | ◎<br><small>高機能Web・モバイルアプリ</small> | ◎<br><small>高機能Web・モバイルアプリ</small> | ◎<br><small>軽量ミニマルUI</small> | ◎<br><small>多機能セルフホストUI</small> |
| **連携・拡張** | MCPサーバー / AIエージェント連携 | ◎<br><small>内蔵MCP・Agent Skill</small> | ×<br><small>非標準</small> | ×<br><small>非標準</small> | ×<br><small>非標準</small> | ×<br><small>非標準</small> |
| **コスト・運用** | セルフホスト・無料利用（OSS） | ◎<br><small>MIT（LLM API代のみ）</small> | ×<br><small>SaaS（Pro $6〜/月・年払）</small> | ×<br><small>SaaS（Pro $7.5〜/月・年払）</small> | ◎<br><small>Apache 2.0（公式ホスト$15/年）</small> | ◎<br><small>AGPL-3.0（無料）</small> |
| **非機能要件** | 日本語UI対応 | △<br><small>本文生成可・固定ラベル英語</small> | △<br><small>主に英語UI</small> | ◯<br><small>日本語UI対応</small> | ◯<br><small>日本語UI対応</small> | ◯<br><small>日本語UI対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Horizon** | OSS・Python製のAIニュースレーダー | 11種ソース、カスタムプロファイル採点、履歴BM25検索、MCP統合 | 固定日本語UI未対応、LLMコスト・設定負荷 | 自分専用のAI編集ダイジェストやMCP連携ワークフローを無料OSSで構築したい場合 |
| **Feedly** | AI搭載型の大手SaaSニュースリーダー | 完成度の高いUI・モバイルアプリ、企業向け脅威/市場インテリジェンス | 高度なAI機能はPro+（年額$144前後）以上が必要 | 運用保守なしでWeb/モバイルから快適にRSSとAI要約を使いたい場合 |
| **Inoreader** | パワーユーザー向け高機能SaaSリーダー | 強力なルール・フィルタ、ニュースレター受信、日本語UI | 無料版は機能制限あり、Proは月額$9.99 / 年額$90 | サーバーを管理せず大量フィードの高度な自動化・分類を行いたい場合 |
| **Miniflux** | Go・PostgreSQL製の超軽量OSSリーダー | 高速・ミニマル・低リソース、公式ホスト版も$15/年と安価 | AI要約・SNS収集・重複排除は非搭載 | AI処理よりもシンプルで高速な王道RSSリーダーを長く運用したい場合 |
| **FreshRSS** | PHP製の定番セルフホストRSSアグリゲーター | 充実したWebリーダーUI、プラグインエコシステム、日本語対応 | AI機能やマルチSNS収集は標準外 | 家族・個人で自前サーバーに使いやすいRSSリーダーを立てたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Horizonは、単なるRSSリーダーではなく「LLMを編集長として組み込んだパーソナル情報収集パイプライン」という新しい立ち位置を確立した極めて完成度の高いOSSツールである。v2.0で導入されたProcessing Profilesとv2.1.0の多ソース・多言語拡張により、技術ニュース・深掘りブログ・金融情報・コミュニティ議論をノイズなく日次ブリーフィング化する能力は競合を大きく上回る。一方で、全件AI採点に伴うAPIコスト・ローカルモデル選定の難しさ、固定UIラベルの日本語未対応、リアルタイム閲覧UIを標準同梱しない点には留意が必要である。
* **推奨されるチームやプロジェクト**:
  * 毎日の技術情報収集（RSS、Hacker News、Reddit、GitHub Trending、Bluesky等）を自動化し、本当に読むべき上位記事だけを朝まとめて把握したいエンジニア・リサーチャー。
  * GitHub ActionsやVPSでのセルフホストに抵抗がなく、プロンプトやルーブリックを自分の興味領域に合わせて細かくチューニングしたいパワーユーザー。
  * Claude Code等のAIエージェントからMCP経由でニュース収集・再採点・要約パイプラインを呼び出したい開発者。
* **選択時のポイント**:
  * 「スマホで隙間時間に未読を消化する従来型リーダーUI」を求めるならFeedly・Inoreader・FreshRSS・Minifluxが適している。逆に、「情報の洪水からLLMに価値ある記事だけを厳選・重複排除・背景補完させ、MarkdownやWebhookで受け取りたい」という要件であれば、Horizonが最有力候補となる。
