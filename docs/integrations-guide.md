# AIプラットフォーム対応バッジ運用ガイド

レポート対象のツール／サービスが、どのAIプラットフォームから使えるか
（Museのコネクタ、ChatGPTのアプリ、公式MCPサーバー提供など）を
`_data/integrations.yml` で一元管理し、レポートページとホームのカードに
「🔌 Muse対応」のようなバッジを表示する。

## スキーマ

```yaml
platforms:
  muse:
    label: Muse
  # chatgpt:
  #   label: ChatGPT
services:
  ahrefs:                 # サービスID（Muse分はコネクタID）
    name: Ahrefs
    report_slug: ahrefs   # _reports/ahrefs.md に対応。未収録なら null
    support:
      muse:
        type: connector   # connector / app / mcp / api など対応形態
        verified_at: '2026-12-26'
      # chatgpt:
      #   type: app
      #   verified_at: '2026-12-26'
      #   source: https://example.com/  # 確認したURL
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
