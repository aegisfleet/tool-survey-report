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
