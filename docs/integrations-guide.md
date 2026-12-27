# AIプラットフォーム対応バッジ運用ガイド

レポート対象のツール／サービスが、どのAIプラットフォームから使えるか
（Museのコネクタ、ChatGPTのアプリ、公式MCPサーバー提供など）を
`_data/integrations.yml` で一元管理し、レポートページとホームのカードに
「🔌 Muse対応」「🔌 ChatGPT対応」のようなバッジを表示する。

## スキーマ

```yaml
platforms:
  muse:
    label: Muse
  chatgpt:
    label: ChatGPT
services:
  ahrefs:                 # サービスID（Muse分はコネクタID）
    name: Ahrefs
    report_slug: ahrefs   # _reports/ahrefs.md に対応。未収録なら null
    support:
      muse:
        type: connector   # connector / app / mcp / api など対応形態
        verified_at: '2026-12-26'
      chatgpt:
        type: app
        verified_at: '2026-12-26'
        source: https://chatgpt.com/plugins  # 確認したURL
```

- 紐付けキーはレポートの slug。ツール名の表記ゆれ・改名に影響されない。
- `report_slug: null` のサービスはレポート未収録で、そのまま追加待ち
  リストとして使える。
- 対応形態（`type`）と確認日（`verified_at`）を必ず分けて持つ。
  カタログは増減するため、確認日がないバッジは古くなったときに嘘になる。
  Muse分の確認日は対応を最初に確認した日で、継続中は更新しない
  （毎日の同期で差分が出ないようにするため）。カタログから消えれば
  対応自体が外れるので、古い確認日が残ることはない。

## Muse分の同期

Museのコネクタカタログは Muse VM の `/opt/hatch/connectors/` にあり、
GitHub Actions からは読めない。同期は Muse 側で次を実行し、
差分をPRにする（`_data/integrations.yml` のみのPRは検証付きで
自動マージされる）。

```bash
uv run python3 scripts/update_integrations.py
```

- カタログにある全サービスを `support.muse` 付きで登録する。
- レポートとの照合は slug と `tool_name` の正規化一致で行う。
  slug が一致しない既収録は、手で `report_slug` を付け替えれば
  次回同期でも保持される。
- カタログから消えたサービスは `support.muse` が外れ、他プラットフォーム
  の対応もなければエントリごと消える。
- 他プラットフォーム（ChatGPT等）の `support` は同期で上書きされない。

日次運用では、Museコネクタ未収録サービスの追加タスクが、レポート追加
後にこの同期を実行してバッジを付ける。

## 他プラットフォームの追加

1. `platforms` にプラットフォームと表示ラベルを追加する。
2. 対応を確認できたサービスに `support.<platform>` を追加する。
   確認したURLを `source` に残すこと。網羅的な一覧を機械取得できない
   プラットフォームは、確認できたものから足していく。
3. バッジ表示・`reports-summary.json` の `integrations` には自動で
   反映される。ホームの絞り込みピルはプラットフォームごとに
   `_layouts/home.html` と `assets/js/home.js` への追加が必要。

## ChatGPT分の登録（2026-12-26 初回）

ChatGPTの公式プラグイン（Apps・旧Connectors）について、ChatGPTから
提供された調査結果（調査日 2026-12-26）を基に、外部サービス57件を
`support.chatgpt`（`type: app`、`source: https://chatgpt.com/plugins`）
として登録した。バッジ対象は次の2種類とし、非公式・個人開発の
カスタムMCPは対象外とする。

- OpenAI公式のプラグイン
- サードパーティー製の公式ディレクトリ掲載プラグイン

公式情報源:

- ChatGPT公式プラグインディレクトリ: https://chatgpt.com/plugins
- OpenAI公式プラグイン紹介ページ: https://openai.com/business/plugins/
- OpenAI Help Center「Plugins in ChatGPT」:
  https://help.openai.com/en/articles/20001256-plugins-in-chatgpt

制約: 公式ディレクトリは動的にデータを読み込む構造で、全登録
プラグインの取得には至っていない。日本国内での利用可否やプラン別の
制限も個別確認していない。57件は暫定リストであり完全な一覧ではない。
今後のメンテナンスは、プラグイン一覧の取得・差分検出・更新PR作成を
GitHub Actionsで自動化する構成が望ましい（未着手）。

登録時の照合メモ:

- サービスIDは既存エントリ（MuseコネクタID）と正規化一致する場合は
  既存IDに寄せた（例: `google-drive` → `google_drive`）。新規分は
  調査結果のID案をそのまま使った。
- レポート収録済みでバッジが付くのは12件（Canva、Figma、Firecrawl、
  GitHub、Granola、HeyGen、Linear、monday.com、Notion、PostHog、
  Salesforce、Snowflake）。残り45件は `report_slug: null` の
  追加待ちで、レポートが追加されれば日次同期で自動的に紐付く。
- Hex は既存レポート `_reports/hex.md`（anoma.ly/hex）とは別製品
  （データ分析プラットフォーム）のため、`no_report_match: true` を
  付けて自動紐付けを止めている。同名別製品が判明したらこの方式で
  除外する。

### 参考: 登録した外部サービス57件（カテゴリ別）

- 生産性・プロジェクト管理: Notion、Google Drive、Google Calendar、
  Outlook Calendar、SharePoint、Box、Trello、Linear、monday.com、
  Atlassian Rovo、Granola、Fireflies.ai、Fathom、Otter.ai、Plaud
- コミュニケーション: Gmail、Outlook Email、Slack、Microsoft Teams、
  Zoom、Superhuman Mail、Hostinger Mail、Mailopoly Inbox、RingCentral
- デザイン・画像・動画生成: Canva、Adobe、Adobe Acrobat、Figma、
  Higgsfield、Magnific、HeyGen、OpenArt、Runway、Mobbin
- 開発・データ分析: GitHub、Firecrawl、BigQuery、Snowflake、
  Databricks Genie、ClickHouse、PostHog、Mixpanel、MotherDuck、Hex、
  Coupler.io
- マーケティング・営業: HubSpot、Salesforce、LinkedIn、Webflow、
  Windsor.ai、Apollo.io、ZoomInfo、Metricool、Ubersuggest
- 教育・研究: Consensus、Readwise、Acumen by Talarion

### 参考: OpenAI自身が提供するプラグイン6件（バッジ対象外）

外部サービスではないため `integrations.yml` には登録していない。
Data Analytics（データ分析）、Product Design（製品設計・
プロトタイピング）、Marketing（マーケティング）、Sales（営業支援）、
Real Estate Agent（不動産業務支援）、Plugin Creator（プラグイン開発）。

## Museでできること（capabilities）

Muse対応バッジのあるレポートには、ヘッダー下に「Museでできること」
欄を表示する。権限と範囲がサービス名から読めない、という利用者の
声（2026-12-26）への対応。データは `support.muse.capabilities` に持つ。

```yaml
support:
  muse:
    type: connector
    verified_at: '2026-12-26'
    capabilities:
      auth: oauth            # oauth / github_app_oauth / api_key /
                             # password / device_approval / unknown
      summary: "..."         # コネクタドキュメント冒頭の説明（英語）
      summary_ja: "..."      # 手書きの日本語要約（あれば優先表示）
      verified_at: '2026-12-26'
      access: read_write     # read_only / read_write
      tool_count: 153        # 直接ツール型CLIの操作数。MCPゲートウェイ型は null
      # access_override: read_only  # 自動判定が誤っている場合の上書き
```

- 抽出は同期スクリプトが行う。対象はレポート収録済みサービスのみ
  （未収録分まで持つとファイルが膨らむため）。
- 直接ツール型CLIは `--help` のツール一覧から、接続しなくても
  操作数と読み取り／書き込みを判定できる。書き込み判定はツール名の
  動詞（create/delete等）からの推定で、検索系POSTのような例外は
  誤判定しうる。その場合は `access_override` で直す。
- MCPゲートウェイ型（list-tools/call-tool 方式）は接続しないと
  ツール一覧が取れないため、ドキュメント本文から判定し
  `tool_count: null` とする。
- 認証方式はドキュメントから判定する。「承認が必要か」はコネクタ
  固有ではなく利用者の承認設定次第なので、表示は一般論の注記に留める。
- `summary_ja` と `access_override` は手書き修正として同期でも保持される。
- 表示はプラットフォーム共通処理で、`capabilities` を持つ対応
  （Muse / ChatGPT）ごとに「○○でできること」欄が出る。両対応なら
  両方表示される。

### ChatGPT分のcapabilities（2026-12-26 初回）

ChatGPTから提供された調査結果（公式プラグイン詳細ページに基づく
7件）と、公式ディレクトリの掲載文等で確認できた5件を合わせ、
レポート収録済み12件（Canva、Figma、Firecrawl、GitHub、Granola、
HeyGen、Linear、monday.com、Notion、PostHog、Salesforce、Snowflake）
に登録した。`source` は各プラグインの公式詳細ページ
（`https://chatgpt.com/plugins/<slug>`）で、レポート画面から
リンクする。

- 認証方式と正確な操作ツール数は公開情報だけでは確定できない
  ことが多いため、確認できたもの以外は `auth: unknown`、
  `tool_count: null` とし、推測値を入れない。Skills数は
  操作ツール数として扱わない。
- LinearとGranolaはCodex向けの記述に基づくため、その旨を
  `summary_ja` に明記した。ChatGPTとCodexで機能が異なる場合は
  区別して書く。
- 公式詳細ページはSPAで、素のHTTP取得ではシェルしか返らない
  ことを実測済み（2026-12-26）。GitHub Actionsでの自動取得は
  安定性未検証のため、現時点では手動更新とする。非公開APIや
  認証済みセッションには依存しない。

#### ChatGPT分の追加確認（2026-12-27）

レポート収録済みで未登録だった11件を再確認し、公式プラグイン・アプリが確認できた10件に `support.chatgpt`（`type: app`）と `capabilities` を追加した。

- 追加した10件:
  - `read_only`: Money Forward ME（Apps in ChatGPT。公式リリース・ヘルプでデータ更新不可を明記）
  - `read_write`: Asana、Cloudflare、ElevenLabs、Gamma、Vercel、Zapier（OpenAI公式プラグインページまたは各社公式ドキュメントで作成・更新・デプロイ等の操作を明記）
  - `access` 未設定: Ahrefs、Circleback、Stripe（公式ページ上で読み書き境界の明記がないため省略）
- 対象外（1件）: Tailscale（公式ChatGPTプラグイン・アプリの確認ができないため除外。サードパーティ製MCPサーバーは対象外）

### Gemini分の登録（2026-12-26 初回）

Google公式ヘルプ・公式ブログ・Google Workspace Marketplaceで確認できた
外部サービス6件に `support.gemini`（`type: app`）を登録した。

- レポート収録済みで `capabilities` を登録した2件:
  - GitHub（`source`: https://workspace.google.com/marketplace/app/github_integration/556146275714 ）
    Google Workspace MarketplaceのGoogle提供「GitHub Integration」
    （リポジトリ・Issue作成、コードレビュー管理等の操作が可能）を基準に
    `access: read_write` とし、Gemini Webアプリの「コードをインポート」
    機能（読み取り専用）との違いを `summary_ja` に明記した。
  - Salesforce（`source`: https://workspace.google.com/marketplace/app/salesforce_connector/823564434168 ）
    Google Workspace MarketplaceのGoogle提供「Salesforce Connector」
    に基づき登録した。
- レポート未収録（`report_slug: null`）で `support.gemini` のみ登録した4件:
  - Adobe、Webflow、Peloton（`source`: https://blog.google/innovation-and-ai/products/gemini-app/new-connected-apps-gemini/ ）
  - Zocdoc（`source`: https://blog.google/innovation-and-ai/products/gemini-app/new-connected-apps-services-gemini-august-2026/ ）

方針はChatGPT分と同じで、一括取得できる公開ディレクトリが存在しないため
手動更新とし、公開情報で確定できない認証方式・操作ツール数は
`auth: unknown` / `tool_count: null` として推測値を入れない。
Linear・Granola・monday.com など二次記事でのみ言及されるサービスは、
一次情報で確認できてから登録する。

### Claude分の登録（2026-12-26 初回）

レポート収録済み22件のうち21件に `support.claude`（`type: connector`）と
`capabilities` を登録し、ホーム画面の絞り込みピル（`🔌 Claude対応のみ`）も
追加した。対象は公式ディレクトリ掲載のコネクタで、レポート未収録サービスと
Claude Code用プラグインは含めていない。

- 対象外（1件）: Tailscale（公式ディレクトリの掲載を確認できないため）。
- 情報源と手動更新: 公開APIで一括取得できないため手動更新とする。
  公式内容を確認できたのは GitHub、Salesforce、HyperFrames の3件。
  それ以外の掲載有無・説明文の多くは非公式のディレクトリ転載一覧
  （https://github.com/UsmanHaider15/claude-connectors-list ）を基にしており、
  マージ前に各 `source` URLの公式確認が必要。
- 権限区分（`access`）と認証・ツール数:
  - 認証方式は全件 `auth: unknown`、ツール数は `tool_count: null`。
  - 読み書き区分は、GitHub（`read_only`）、Asana・Canva・Figma・Linear・
    Notion（非公式解説 https://claude-for.com/guides/claude-connectors 参照）、
    ElevenLabs・Gamma・PostHog・Stripe・Vercel・Zapier・Salesforce・
    HyperFrames（掲載説明文ベース）のみ設定。
  - Ahrefs・Circleback・Cloudflare・Firecrawl・Granola・monday.com・
    Snowflake は未設定（「権限範囲は要確認」と表示）。
- 個別注記:
  - HeyGen は「HyperFrames」コネクタとしての対応（HeyGen全体の機能ではない）。
  - Salesforce は通常版コネクタを参照（別掲載の「Salesforce - Beta」とは区別）。

### Grok分の登録（2026-12-26 初回）

Grok公式ドキュメント（https://docs.grok.com/grok/connectors ）に掲載されている
Built-in コネクタおよびコネクタカタログの外部サービス15件に `support.grok`
（`type: connector`）を登録し、ホーム画面の「🔌 AIツール対応」行に `Grok`
フィルタを追加した。個人・自社構築のカスタムMCPサーバーは対象外とする。

- レポート収録済みで `capabilities` を登録した7件:
  - Built-in（組み込み）: Salesforce（OAuth認証、`access: read_write`）
  - カタログ（OAuth連携）: Canva、Gamma、GitHub、Linear、Notion、Vercel
    （公式ドキュメントのカタログ表には個別の読み書き区分・ツール数の明記がないため、
    `auth: oauth`・`tool_count: null` とし、`access` は未設定）
- レポート未収録（`report_slug: null`）で `support.grok` のみ登録した8件:
  - Box、Gmail、Google Calendar、Google Drive、Google Docs、Google Sheets、
    Google Slides、SharePoint
- 運用方針: フルカタログ（https://grok.com/connectors ）はサインイン後にのみ
  全件表示されるため、ChatGPT・Gemini・Claudeと同様に手動更新とする。
  プラン制限やGrok Business/Enterpriseでの管理者承認要件・日本国内利用可否の
  個別確認は行っていない。
