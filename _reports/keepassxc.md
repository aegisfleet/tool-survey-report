---
title: KeePassXC 調査レポート
tool_name: KeePassXC
tool_reading: キーパスエックスシー
category: 認証/ID管理
developer: KeePassXC Team
official_site: https://keepassxc.org/
date: '2026-10-22'
last_updated: '2026-10-22'
tags:
  - オープンソース
  - パスワード管理
  - クロスプラットフォーム
  - セキュリティ
description: オフラインで安全にパスワードを管理できる、広告やトラッキングのないオープンソースのパスワードマネージャー
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - セキュリティ重視の個人
    - 開発者
    - プライバシーを重視する企業
  latest_highlight: 2026年10月にメジャーアップデートの2.8.0安定版をリリースし、Qt6への移行やリモートデータベース同期をサポート
  update_frequency: 中
evaluation:
  score: 87
  base_score: 70
  plus_points:
    - point: 5
      reason: 完全なオープンソースでクラウド非依存のため、セキュリティとプライバシーが高い
    - point: 5
      reason: Windows、macOS、Linuxで動作し、各OSにネイティブ対応している
    - point: 3
      reason: フランス国家サイバーセキュリティ庁(ANSSI)からのセキュリティVisa取得などの実績
    - point: 4
      reason: 継続的なアップデートと新機能追加（Wayland対応、Qt6移行など）が活発
  minus_points:
    - point: 0
      reason: 特に大きな減点項目なし（クラウド連携は外部ストレージを併用する必要があるが、それはツールの設計思想であるため減点としない）
  summary: クラウドに依存せず、最高レベルのセキュリティと自己管理を求めるユーザーに最適なパスワードマネージャー
links:
  github: https://github.com/keepassxreboot/keepassxc
  documentation: https://keepassxc.org/docs/
relationships:
  related_tools:
    - Syncthing
---
