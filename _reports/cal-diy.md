---
title: Cal.diy 調査レポート
tool_name: Cal.diy
tool_reading: カルドットディーアイワイ
category: コラボレーション/生産性
developer: Cal.com, Inc. / Cal.diy コミュニティ
official_site: https://cal.diy
date: '2026-12-04'
last_updated: '2026-12-04'
tags:
  - オープンソース
  - 自動化
  - API
  - コンテナ
description: Cal.comからスピンアウトした、100% MITライセンスのコミュニティ主導型セルフホスト予約・スケジューリングプラットフォーム。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 個人開発者
    - フリーランス
    - セルフホスト運用者
  latest_highlight: 2026年11月にNode.js 22へアップグレードし、Docker Composeのセキュリティ設定や予約処理を強化
  update_frequency: 高
evaluation:
  score: 79
  base_score: 70
  plus_points:
    - point: 8
      reason: 100% MITライセンスで商用ライセンスキーや有料機能制限がなく、完全なデータ所有権を確保できる
    - point: 6
      reason: 主要カレンダー（Google・Outlook・Apple・CalDAV）やビデオ会議、決済・自動化連携が標準で充実
    - point: 4
      reason: 日本語を含む44言語のUIローカライズと、API v2・Embedなど開発者向け機能が整っている
    - point: 3
      reason: コミット頻度が非常に高く、コミュニティ・メンテナーによる継続的な改善が行われている
  minus_points:
    - point: -5
      reason: チーム・組織機能、Round-Robin、Workflows、SAML SSOなどのエンタープライズ機能が削除されている
    - point: -4
      reason: 公式には「個人・非商用/非本番用途」が推奨されており、公式サポートやSLA保証がない
    - point: -3
      reason: PostgreSQL・SMTP・認証キー管理などセルフホスト運用に伴う技術的・保守的コストが高い
  summary: 個人やセルフホスト愛好家にとって極めて自由度が高く高機能なMITライセンス予約基盤だが、チーム利用や商用SLAを求める場合はCal.com等の利用が推奨される。
links:
  github: https://github.com/calcom/cal.diy
relationships:
  related_tools:
    - n8n
    - Zapier
    - Make
    - Stripe
    - Google Calendar
---

# **Cal.diy 調査レポート**

## **1. 基本情報**

* **ツール名**: Cal.diy
* **ツールの読み方**: カルドットディーアイワイ
* **開発元**: Cal.com, Inc. / Cal.diy コミュニティ
* **公式サイト**: [https://cal.diy](https://cal.diy)
* **関連リンク**:
  * GitHub: [https://github.com/calcom/cal.diy](https://github.com/calcom/cal.diy)
  * ドキュメント: [https://cal.diy](https://cal.diy)
* **カテゴリ**: コラボレーション/生産性
* **概要**: Cal.diyは、スケジューリング基盤「Cal.com」が商用リポジトリをクローズドソース化した際に、オープンソースコミュニティ向けに切り出された100% MITライセンスのセルフホスト型予約プラットフォームです。商用ライセンスキーやEnterprise Editionの制限コードが一切含まれず、個人利用やセルフホスト環境でカレンダー連携・空き時間管理・オンライン会議予約・決済連携などを自由に構築できます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 商用SaaSの予約ツールにおけるシート課金コストや機能制限、外部クラウドへの顧客・スケジュールデータの預託リスクを解消し、開発者や個人が完全なデータ所有権のもとで予約システムを運用できるようにします。
* **想定利用者**: 個人開発者、フリーランス、コンサルタント、プライバシー重視のセルフホスト運用者（ホームラボ運用者など）。
* **利用シーン**:
  * 個人のポートフォリオサイトやブログに予約ウィジェットを埋め込み、相談・面談予約を受け付ける
  * GoogleカレンダーやAppleカレンダー（CalDAV）を統合し、ダブルブッキングを防止した1on1予約ページを公開する
  * StripeやPayPalと連携し、有料のオンラインメンタリングや個別レッスンの予約・決済を自動化する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Host["ホスト (管理者)"]
    A["Docker等でCal.diyを起動・初期設定"]
    B["イベントタイプと空き時間を設定"]
  end
  subgraph Guest["予約者 (ゲスト)"]
    C["予約ページで日時を選択し予約確定"]
  end
  subgraph CalDiy["Cal.diy"]
    D["空き枠計算・DBへ予約保存"]
    F["確認メール送信・Webhook発火"]
  end
  subgraph External["外部サービス (カレンダー・会議・決済)"]
    E["予定登録・ビデオ会議URL生成"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ホストがセルフホスト環境でイベントタイプや連携先を設定すると、予約者が公開URLから空き枠を選んで予約を確定します。Cal.diyがPostgreSQLへ予約を保存すると同時に外部カレンダーへの予定登録・ビデオ会議リンク生成を行い、確認メールとWebhook通知を配信します。

## **3. 主要機能**

* **イベントタイプ管理**: 標準の1on1予約に加え、定期予約（Recurring Events）、複数名参加の着席予約（Seated Events）、ハッシュURLによる限定公開リンク（Private Links）を作成できます。
* **柔軟な空き時間・スケジュール制御**: 曜日ごとのスケジュール設定、特定日の上書き（Date Overrides）、予約前後のバッファ時間、最低通知期間、予約上限数、不在設定（Out-of-Office）を細かく制御できます。
* **マルチカレンダー双方向同期**: Google Calendar、Outlook / Office 365、Apple Calendar、CalDAV、Zoho Calendar、Lark / Feishu、Exchange、ICSフィードなど多様なカレンダーの空き状況を参照し、確定した予定を自動で書き込みます。
* **ビデオ会議リンク自動生成**: Cal Video（Daily.co）、Zoom、Google Meet、Microsoft Teams、Jitsi、Webex、Whereby等と連携し、予約確定時に会議URLを自動発行します。
* **有料予約・決済連携**: StripeやPayPalなどの決済プロバイダーと連携し、予約確定時に事前決済を必須とする有料セッションを提供できます。
* **Web埋め込み (Embed)**: インライン埋め込み、ポップアップ表示、フローティングボタン形式で既存のWebサイトやNext.jsアプリに予約画面をシームレスに組み込めます。
* **Webhook・外部自動化連携**: 予約の作成・変更・キャンセル等のイベントをトリガーにWebhookを送信でき、n8n、Zapier、Make、Pipedreamなどと連携した自動化が可能です。
* **REST API v2 & Platform機能**: APIキーやOAuthクライアントを利用したREST API v2を提供しており、外部アプリケーションからのプログラム制御に対応しています。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Client["クライアント層"]
    Browser["Webブラウザ / Embedウィジェット"]
  end
  subgraph App["アプリケーション層 (Cal.diy Monorepo)"]
    NextWeb["Next.js Webアプリ (UI / tRPC)"]
    ApiV2["API v2 (REST API)"]
    AppStore["App Storeモジュール (各種連携)"]
  end
  subgraph Data["データ・キャッシュ層"]
    Postgres[("PostgreSQL (Prisma ORM)")]
    Redis[("Redis (キャッシュ / レート制限)")]
  end
  subgraph Ext["外部連携先"]
    CalExt["外部カレンダー (Google / CalDAV等)"]
    VideoExt["ビデオ会議 (Zoom / Daily等)"]
    PaySMTP["決済・メール (Stripe / SMTP)"]
  end
  Browser -->|"HTTPS / tRPC"| NextWeb
  Browser -->|"REST"| ApiV2
  NextWeb --> AppStore
  ApiV2 --> Postgres
  NextWeb --> Postgres
  NextWeb --> Redis
  AppStore -->|"OAuth / API"| CalExt
  AppStore -->|"API"| VideoExt
  AppStore -->|"API / SMTP"| PaySMTP
```

* **アーキテクチャ**: Next.js（v16系）とReact（v18系）、tRPC、Prisma ORMを中核としたTurborepo構成のモノレポによるセルフホスト型Webアプリケーションです。
* **主要コンポーネントとデータフロー**:
  * **apps/web / apps/api**: フロントエンドUI・予約ページ・tRPCエンドポイントを提供するNext.jsアプリと、REST API v2を提供するAPIサービスで構成されます。
  * **packages/prisma / PostgreSQL**: ユーザー情報、イベントタイプ、空き時間、予約データ、暗号化された外部連携クレデンシャルをPostgreSQLに永続化します。
  * **Redis**: セッションやレート制限、キャッシュ用途としてDocker Compose構成に含まれています。
  * **packages/app-store**: カレンダー、ビデオ会議、決済、CRM、アナリティクス等の連携プラグイン群が独立したモジュールとして実装されています。
* **特筆すべき要素技術**:
  * **クレデンシャル暗号化**: `CALENDSO_ENCRYPTION_KEY` を用いて、データベースに保存される外部サービスのOAuthトークンやAPIキーをAES-256で対称暗号化しています。
  * **NextAuthによる認証管理**: セッションCookieや認証トークンの署名・暗号化に `NEXTAUTH_SECRET` を利用し、Email/Password認証やGoogle/Microsoft OAuth、TOTPによる2段階認証（2FA）を処理します。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Docker および Docker Compose（推奨）、または Node.js（v22系推奨、最低18.x以上）・PostgreSQL（13.x以上）・Yarn
  * Cal.comのアカウントや商用ライセンスキーは不要（ただしメール送信用のSMTPサーバー、外部連携する場合は各サービスのOAuthクレデンシャルが必要）
* **インストール/導入（Docker Composeによる最短手順）**:

  ```bash
  # リポジトリのクローン
  git clone https://github.com/calcom/cal.diy.git
  cd cal.diy

  # 環境変数テンプレートのコピー
  cp .env.example .env
  ```

* **初期設定**:
  * `.env` ファイルを開き、`NEXTAUTH_SECRET` と `CALENDSO_ENCRYPTION_KEY` にランダムなシークレットを設定します（以下のコマンドで生成可能です）。
    * `openssl rand -base64 32` → `NEXTAUTH_SECRET` に設定
    * `openssl rand -base64 24` → `CALENDSO_ENCRYPTION_KEY` に設定
  * 本番相当環境やセルフホスト運用では、`NEXT_PUBLIC_WEBAPP_URL`、`DATABASE_URL`、およびメール通知・パスワードリセット用のSMTP設定（`EMAIL_SERVER_HOST`、`EMAIL_FROM` 等）を構成します。
* **クイックスタート**:

  ```bash
  # PostgreSQL、Redis、Cal.diy Webアプリを一括起動
  docker compose up -d
  ```

  * 起動後、ブラウザで `http://localhost:3000` にアクセスすると初期セットアップウィザードが表示され、管理者アカウントを作成してすぐに予約ページを公開できます。

## **6. 特徴・強み (Pros)**

* **100% MITライセンスで制約なし**: 従来の「Open Core」モデルでよくあるライセンスキー認証や有料機能のロック画面が一切なく、コードを自由に改変・ホスティングできます。
* **完全なデータ所有権とプライバシー**: 顧客情報、予約履歴、カレンダー連携データを外部SaaSに預けず、自身の管理下にあるPostgreSQLデータベースのみで完結できます。
* **個人向け機能の圧倒的な充実度**: 無料でありながら、複数カレンダー同期、有料決済、Embed埋め込み、API v2、Webhook、44言語のローカライズが制限なく利用可能です。
* **最新のモダンWeb技術スタック**: Next.js / TypeScript / Prisma / tRPCで構築されており、Web開発者にとってコードの解読やカスタマイズ、コントリビュートが容易です。

## **7. 弱み・注意点 (Cons)**

* **チーム・エンタープライズ機能の削除**: Cal.comとの棲み分けにより、Teams、Organizations、Round-Robin予約、Collective予約、Workflows（自動メール/SMSリマインダー）、Routing Forms、Insights、SAML SSO、SCIM等はすべて削除されています。
* **公式サポート・本番保証がない**: リポジトリおよび公式サイトの冒頭で「個人・非本番用途（personal, non-production use）を強く推奨」「自己責任で利用（Use at your own risk）」と明記されており、Cal.com Inc.によるSLAやセキュリティ保証はありません。
* **セルフホストの運用・保守コスト**: サーバー構築、SSL証明書管理、PostgreSQLのバックアップ、バージョンアップ時のマイグレーション、脆弱性パッチ適用をすべて自力で行う必要があります。
* **日本語対応の状況**: アプリケーションUIは日本語（`ja`）を含む44言語のロケールに対応していますが、セルフホスト用の公式ドキュメントや設定ガイドは英語のみでの提供となっています。

## **8. 料金プラン**

Cal.diy自体はオープンソースソフトウェアであり、マネージドの有料プランは存在しません。参考として公式が商用用途向けに案内しているCal.comの体系と併記します。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Cal.diy (セルフホスト)** | 無料（MITライセンス） | 全機能を制限なく利用可能。インフラ費用（VPS・DB等）のみ自己負担 |
| **Cal.com (参考: 商用SaaS/Enterprise)** | 無料プラン〜従量/シート課金 | チーム・組織機能、Workflows、Routing Forms、SSO、公式サポートを提供 |

* **課金体系**: ソフトウェアライセンス料は完全無料（サーバー・データベース等のインフラ実費のみ）。
* **無料トライアル**: オープンソースのため該当なし（Docker等で即座に試用可能）。

## **9. 導入実績・事例**

* **導入企業**: Cal.diyは公式に「個人・非本番用途向け」と位置づけられているため、公式の企業導入事例は公開されていません。一方、ベースとなったCal.comは多数のスタートアップやエンタープライズ企業で採用されています。
* **導入事例**: 個人開発者やフリーランスのポートフォリオ予約システム、技術系コミュニティのホームラボ（Raspberry PiやVPSでの運用）、プライバシーを重視する個人コンサルタントの有料相談窓口などで幅広く活用されています（GitHubスター数50,000超、フォーク数15,000超の基盤を継承）。
* **対象業界**: ソフトウェア開発、個人コンサルティング、教育・メンタリング、クリエイターエコノミー領域。

## **10. サポート体制**

* **ドキュメント**: 公式セルフホストドキュメント（[https://cal.diy](https://cal.diy)）にて、インストール、Docker構成、DBマイグレーション、各App連携手順、主要PaaS（AWS / GCP / Azure / Railway / Render / Vercel / Elestio / Northflank）へのデプロイ方法が英語で公開されています。
* **コミュニティ**: GitHubリポジトリ（[Issues](https://github.com/calcom/cal.diy/issues) / Pull Requests）を中心にコミュニティメンテナーおよびコントリビューターがバグ修正や改善を行っています。
* **公式サポート**: Cal.diyに対するCal.com Inc.の公式サポートは提供されていません。商用サポートやオンプレミスのエンタープライズ契約が必要な場合は、Cal.comのセールス窓口（`https://cal.com/sales`）への問い合わせが案内されています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST API v2（APIキー認証・OAuthクライアント対応）を提供しており、予約やイベントタイプ、空き状況の外部連携が可能です。なお、旧API v1は削除されています。
* **外部サービス連携**:
  * **カレンダー**: Google Calendar, Microsoft Outlook / Office 365, Apple Calendar, CalDAV, Zoho Calendar, Lark, Feishu, Exchange
  * **ビデオ会議**: Cal Video (Daily.co), Zoom, Google Meet, Microsoft Teams, Webex, Jitsi, Whereby
  * **自動化・CRM・決済**: Webhook, n8n, Zapier, Make, Pipedream, HubSpot, Salesforce, Stripe, PayPal, Google Analytics 4, PostHog

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Docker / Docker Compose** | ◎ | 公式Dockerfile・`docker-compose.yml`が用意され、DB・Redis含め一括構築可能 | ビルド時のメモリ消費が大きいため十分なRAM確保が必要 |
| **Next.js / React** | ◎ | 本体の基盤技術であり、`@calcom/embed-react`等の公式Embedパッケージで容易に統合可能 | Monorepo構成のため、本体ソースを改変する場合はTurborepoの理解が必要 |
| **Railway / Render / Elestio** | ◯ | 公式ドキュメントにデプロイガイドがあり、PostgreSQL付きで比較的容易にホスティング可能 | 常時稼働DB・Redis維持のためのPaaS利用料が発生する |
| **Vercel (サーバーレス)** | △ | Next.jsとの親和性は高いが、外部PostgreSQL・Cronジョブ設定等の追加構成が必要 | タイムアウト制約やビルド時間の長さに注意が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: Email/Password認証、Google OAuth、Microsoft / Azure AD OAuth、およびTOTPベースの2段階認証（2FA）に対応しています。SAML SSOおよびSCIMディレクトリ同期機能はCal.diyから削除されています。
* **データ管理**: セルフホスト環境のため、全データは運用者自身のPostgreSQLデータベースに保存されます。外部連携トークン等は `CALENDSO_ENCRYPTION_KEY` によるAES-256暗号化で保護され、セッションは `NEXTAUTH_SECRET` で保護されます。なお、2026年11月のセキュリティ修正により、Docker Compose上のRedisおよびPrisma Studioのポートはループバックアドレス（`127.0.0.1`）にバインドされるよう改善されました。
* **準拠規格**: セルフホスト型のオープンソースソフトウェアであるため、Cal.diy自体としてのSOC2やISO27001等の認証取得はありません。GDPR等の法規制対応やインフラセキュリティは運用者の責任範囲となります。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Cal.com譲りの洗練されたモダンでミニマルなデザインを採用しており、予約者（ゲスト）にとっても直感的に操作できる高い完成度を備えています。ダッシュボードも日本語を含む多言語に対応しています。
* **学習コスト**: 日常のイベントタイプ作成やカレンダー連携の操作は比較的容易ですが、初回のセルフホスト構築（PostgreSQL、SMTP、OAuthアプリ登録、環境変数設定、リバースプロキシ構築）にはWebインフラ・Dockerの基礎知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **環境変数と暗号化キーの厳重なバックアップ**: `CALENDSO_ENCRYPTION_KEY` を初回起動後に変更・紛失すると、DB内の連携トークンが復号できなくなるため、必ず安全なシークレット管理基盤にバックアップします。
  * **SMTPサーバーの事前構成**: 予約確認メールだけでなく、パスワードリセットや2FA関連の通知を正常に機能させるため、ResendやAmazon SES、SendGrid等の信頼できるSMTPを必ず設定します。
  * **Webhook + 自動化ツールの併用**: Cal.diyでは `Workflows` 機能が削除されているため、予約後のリマインダー送信やCRM登録などの高度な自動化は、Webhook経由で **n8n** や **Zapier**、**Make** に委譲する構成が推奨されます。
* **陥りやすい罠 (Antipatterns)**:
  * **チーム・組織運用への無理な転用**: TeamsやRound-Robin機能が削除されているため、複数人でのシフト割り当てや組織管理を前提とした業務システムに導入しようとすると要件を満たせません。
  * **Redis / Prisma Studioの外部公開**: 開発用ポートをパブリックIPに公開すると不正アクセスのリスクがあるため、必ずリバースプロキシ配下で最小限のポート（Webのみ）を公開します。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/selfhosted`）、Hacker News、G2（ベース製品であるCal.comの評価を参照）
* **総合評価**: 4.6/5.0（G2におけるCal.comの評価。Cal.diy単体のスコアは未集計）
* **ポジティブな評価**:
  * 「Calendlyのようなシート課金がなく、MITライセンスで自由にセルフホストできる点が素晴らしい」（Reddit `r/selfhosted` より要約）
  * 「UIが非常にモダンで洗練されており、オープンソースの予約ツールの中で最も完成度が高い」（G2・コミュニティ評価より要約）
  * 「個人の相談窓口やフリーランスの予約ページとして必要なカレンダー・Zoom・Stripe連携がすべて無料で揃っている」（コミュニティ評価より要約）
* **ネガティブな評価 / 改善要望**:
  * 「Cal.comが商用リポジトリをクローズド化し、『AIセキュリティ』を理由にCal.diyへ機能を削って切り出した点には失望した」（Hacker News / Redditより要約）
  * 「チーム機能やWorkflows機能が削除されたため、小規模チームでのセルフホスト用途には使えなくなった」（Reddit `r/selfhosted` より要約）
  * 「設定項目が多く、セルフホスト時の環境変数やOAuth設定の初期構築は初心者にはハードルが高い」（G2・コミュニティ評価より要約）
* **特徴的なユースケース**:
  * 個人開発者が自身の技術ブログやSaaSのLPにEmbed機能で相談予約を組み込み、予約データをWebhookでセルフホストのn8nへ流してSlack通知やNotion記録を自動化する構成が多く見られます。

## **16. 直近半年のアップデート情報**

* **2026-11-13**: `.env.example` から未使用のサポートチャット関連環境変数を整理・削除。
* **2026-11-11**: カスタムイベント名における予約者名および回答内容のリテラル挿入処理を修正。
* **2026-11-03**: `@calcom/atoms` の公開停止処理、Twilio関連ページ・環境変数の整理、およびカレンダー連携失敗時の通知メール送信修正を実施。
* **2026-11-02**: Docker Compose設定においてRedisおよびPrisma Studioのポートをループバック（`127.0.0.1`）にバインドするセキュリティ修正を実施。また、ランタイムのNode.jsバージョンを20から22へアップグレード。
* **2026-10-18**: オーバーレイカレンダーv2およびトラブルシューターv2機能を追加。
* **2026-09-12**: 多言語対応（i18n）にインドネシア語ロケールを追加。
* **2026-09-04**: PayPalおよびHitPay決済連携におけるゼロデシマル通貨（日本円など）の金額スケーリング不具合を修正。

(出典: [GitHub Commits](https://github.com/calcom/cal.diy/commits/main) / [GitHub Releases](https://github.com/calcom/cal.diy/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Cal.diy | Cal.com (商用) | Calendly | TidyCal | Easy!Appointments |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **ライセンス・提供形態** | セルフホスト / OSS | ◎<br><small>100% MITライセンス</small> | △<br><small>商用コア非公開・Entのみ</small> | ×<br><small>プロプライエタリSaaS</small> | ×<br><small>プロプライエタリSaaS</small> | ◎<br><small>GPLv3 OSS (PHP/MySQL)</small> |
| **基本機能** | 個人予約・カレンダー同期 | ◎<br><small>主要カレンダー網羅</small> | ◎<br><small>主要カレンダー網羅</small> | ◎<br><small>主要カレンダー対応</small> | ◯<br><small>Google/Outlook/Apple</small> | ◯<br><small>Google/CalDAV等</small> |
| **チーム・自動化** | チーム予約 / Workflows | ×<br><small>機能削除済み</small> | ◎<br><small>Round-Robin/WF標準</small> | ◎<br><small>充実したチーム機能</small> | △<br><small>簡易的なグループ予約</small> | ◯<br><small>複数スタッフ管理可</small> |
| **開発者向け** | API / Webhook / Embed | ◎<br><small>REST API v2標準</small> | ◎<br><small>API v2・Platform完備</small> | ◯<br><small>有料プランでAPI充実</small> | △<br><small>Zapier等中心</small> | ◯<br><small>REST APIあり</small> |
| **コスト** | 個人利用の費用 | ◎<br><small>完全無料（インフラ実費）</small> | ◎<br><small>個人向け無料プランあり</small> | △<br><small>無料枠は1イベント制限</small> | ◎<br><small>買い切りプランあり</small> | ◎<br><small>完全無料（インフラ実費）</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Cal.diy** | MITライセンスの完全オープンソースセルフホスト予約基盤 | 課金壁なし、完全なデータ所有権、モダンなUIとAPI v2 | チーム機能・SSO・公式サポートがない、保守コスト | 個人・開発者がプライバシーと自由度を最優先でセルフホストしたい場合 |
| **Cal.com (商用)** | Cal.diyのベースとなった商用プラットフォーム | チーム予約、Workflows、Routing Forms、公式SLA | 主要コアがクローズドソース化、チーム利用は有料 | 企業・チームで運用し、公式サポートや高度な自動化が必要な場合 |
| **Calendly** | 業界標準のクラウド予約SaaS | 圧倒的な認知度、CRM連携の深さ、ゼロメンテナンス | シート課金で高額になりやすい、無料プランの制限が強い | 営業・CSチームが即座に安定したSaaSを導入したい場合 |
| **TidyCal** | AppSumo等で人気の低価格・買い切り型SaaS | 買い切り価格でランニングコストが極めて低い | 高度なルーティングやエンタープライズ連携が弱い | サーバー管理なしで安価に有料予約機能を運用したいフリーランス |
| **Easy!Appointments** | PHP/MySQL製の老舗OSS予約システム | 共有レンタルサーバーでも動作し店舗・複数スタッフ管理に強い | UIがやや古風でモダンなSaaSほどの体験ではない | サロンやクリニックなど店舗型ビジネスで安価に自前構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Cal.diyは、Cal.comが商用コードを非公開化する中でコミュニティに残された「100% MITライセンスの純粋なオープンソース予約エンジン」です。個人利用に必要なカレンダー同期、会議URL自動生成、決済、API v2、Embed機能が高水準で維持されており、セルフホスト派の開発者やフリーランスにとって非常に魅力的な選択肢となっています。一方で、チーム機能やWorkflows、公式サポートが意図的に取り除かれているため、用途を見極めて導入する必要があります。
* **推奨されるチームやプロジェクト**:
  * 個人開発者、フリーランス、コンサルタントの1on1予約・有料メンタリング基盤
  * 顧客データを自社インフラ内に留めたいプライバシー重視のプロジェクト
  * n8nやZapierなどの自動化基盤と組み合わせて独自の予約フローを構築したいエンジニア
* **選択時のポイント**:
  * 「個人利用かつセルフホストの運用スキルがある」場合はCal.diyが最適解の一つになります。逆に、複数人のチームでRound-Robin割り当てを行いたい場合や、サーバー保守・セキュリティ対応をベンダーに任せたい場合は、商用のCal.comやCalendly、あるいは安価なTidyCalを選択するのが賢明です。
