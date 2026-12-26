---
title: GitHub Secret Scanning 調査レポート
tool_name: GitHub Secret Scanning
tool_reading: ギットハブ シークレット スキャニング
category: シークレットスキャン
developer: GitHub, Inc.
official_site: https://github.com/features/security
date: '2026-06-22'
last_updated: '2026-12-26'
tags:
  - シークレットスキャン
  - セキュリティ
  - DevSecOps
  - CI/CD
  - 開発者ツール
description: GitHub上のリポジトリ、Actionsログ、パブリック領域全体からハードコードされたシークレットを検出し、プッシュ保護と自動通知で漏洩を防ぐネイティブセキュリティ機能。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料 (パブリック) / $19/アクティブコミッター/月 (プライベート)
  target_users:
    - 開発者
    - セキュリティチーム
    - 企業・組織
  latest_highlight: 2026年12月にCrowdStrike・GoDaddy・Confluentの検出追加やPublic Monitoringの汎用パターン対応を実施
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 5
      reason: パブリックリポジトリで無料提供され、導入ハードルが極めて低い
    - point: 5
      reason: GitHubネイティブ統合とプッシュ保護による事前の漏洩防止が強力
    - point: 4
      reason: 多数のパートナープロバイダーとの自動通知・無効化エコシステムを保持
    - point: 4
      reason: ファインチューニング済みAIモデル、Public Monitoring、Actionsログスキャンなど継続的な機能拡充
    - point: 2
      reason: 日本語ドキュメントが充実し、エンタープライズ向けデータレジデンシー（日本リージョン）にも対応
  minus_points:
    - point: -2
      reason: プライベートリポジトリでの利用には有料アドオン（GitHub Secret Protection）が必要
    - point: -2
      reason: GitHub専用のため、GitLabやBitbucketなど他社VCS環境は保護対象外
  summary: GitHubを利用する組織にとって最優先で導入すべきネイティブのシークレット漏洩防止基盤だが、プライベートリポジトリ向けの有償コストとプラットフォーム依存には留意が必要。
links:
  documentation: https://docs.github.com/ja/code-security/secret-scanning/about-secret-scanning
relationships:
  parent: GitHub
  related_tools:
    - GitGuardian
    - Infisical
    - Secretlint
    - Gitleaks
    - TruffleHog
---

# **GitHub Secret Scanning 調査レポート**

## **1. 基本情報**

* **ツール名**: GitHub Secret Scanning
* **ツールの読み方**: ギットハブ シークレット スキャニング
* **開発元**: GitHub, Inc.
* **公式サイト**: [https://github.com/features/security](https://github.com/features/security)
* **関連リンク**:
  * ドキュメント: [https://docs.github.com/ja/code-security/secret-scanning/about-secret-scanning](https://docs.github.com/ja/code-security/secret-scanning/about-secret-scanning)
  * サポートパターン一覧: [https://docs.github.com/ja/code-security/secret-scanning/supported-secret-scanning-patterns](https://docs.github.com/ja/code-security/secret-scanning/supported-secret-scanning-patterns)
  * 変更履歴: [https://github.blog/changelog/](https://github.blog/changelog/)
  * レビューサイト: [G2 (GitHub)](https://www.g2.com/products/github/reviews) | [Capterra (GitHub)](https://www.capterra.com/p/151292/GitHub/reviews/)
* **カテゴリ**: シークレットスキャン
* **概要**: GitHub Secret Scanningは、リポジトリの全Git履歴、Issue、Pull Request、Wiki、さらにはGitHub Actionsワークフローログ（パブリックプレビュー）などにハードコードされたAPIキー、トークン、秘密鍵、パスワードなどの認証情報を自動検出し、漏洩を防ぐGitHubネイティブのセキュリティ機能である。2025年にGitHub Advanced Security（GHAS）から独立し、プライベート/内部リポジトリ向けには単独製品「GitHub Secret Protection」として提供されている。2026年にはエンタープライズ向けのパブリック領域監視（Public Monitoring）や、ファインチューニング済みAIモデル・Copilotセキュリティレビューとの連携へと進化している。

## **2. 目的と主な利用シーン**

* **解決する課題**: ソースコードやCI/CDログへの認証情報ハードコード、および開発者による外部パブリックリポジトリへの誤公開に起因するシークレット漏洩と不正アクセスの防止。
* **想定利用者**: ソフトウェア開発者、セキュリティエンジニア（AppSec）、DevSecOpsエンジニア、エンタープライズ組織の管理者。
* **利用シーン**:
  * ソースコードをリポジトリへプッシュする前のリアルタイム検証とブロック（プッシュ保護）。
  * 既存リポジトリの過去コミット履歴・Issue・PR・GitHub Actionsワークフローログの継続的監査。
  * パブリックリポジトリでの漏洩発生時における、パートナープロバイダーへの自動通知とトークン自動失効。
  * 自社エンタープライズのシークレットがGitHub上の外部パブリックリポジトリへ漏洩していないかのリアルタイム監視（Public Monitoring）。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Dev["開発者・コーディングエージェント"]
    A["コードをコミットしプッシュ実行"]
    E["認証情報を削除しローテーション対応"]
  end
  subgraph GH["GitHub Secret Scanning"]
    B["プッシュ保護で差分をリアルタイム検査"]
    C["既存履歴・ログを非同期スキャン"]
    D["アラート生成・有効性チェック実行"]
  end
  subgraph Sec["セキュリティ管理者"]
    F["バイパス承認またはアラートをトリアージ"]
  end
  subgraph Partner["パートナープロバイダー"]
    G["漏洩通知を受信しトークンを失効"]
  end
  A --> B
  B -->|"検知・ブロック"| E
  B -->|"バイパス申請"| F
  B -->|"通過後"| C
  C --> D
  D --> F
  D -->|"パブリック漏洩時"| G
  F --> E
```

* **代表的な流れ**: 開発者（またはコーディングエージェント）がプッシュを実行すると、プッシュ保護がリアルタイムで検査して漏洩を未然にブロックする。バイパス申請や過去履歴・ログのスキャンで検知されたアラートはセキュリティ管理者が有効性チェックの結果をもとにトリアージし、パブリックリポジトリでの漏洩時にはパートナープロバイダーへ自動通知して迅速にトークンを失効させる。

## **3. 主要機能**

* **パートナーパターン検出と自動通知**: AWS、Azure、Google Cloud、Slack、Datadog、Cloudflare、CrowdStrike、GoDaddy、Confluentなど多数のサービスプロバイダーと連携し、登録パターンを高精度で検出する。パブリックリポジトリでの漏洩時にはプロバイダーへ自動通知し、トークンの無効化を促す。
* **プッシュ保護 (Push protection)**: 開発者がシークレットを含むコードをプッシュしようとした際、リモートリポジトリへ保存される前にリアルタイムでブロックする。組織レベルでの「委任されたバイパス（Delegated bypass）」により、例外処理の承認フローを統制できる。
* **AI検出（ファインチューニング済み専用モデル）**: 文脈を認識する専用AIモデルにより、正規表現だけでは検出しにくいパスワードなどの非構造化シークレットを低ノイズで検出する。2026年10月には専用モデルへの自動アップグレードと、プッシュ保護・Copilotセキュリティレビューへの統合（プライベートプレビュー）が発表された。
* **汎用パターン検出 (Generic patterns)**: HTTP認証ヘッダー、データベース接続文字列、秘密鍵など、特定プロバイダーに紐づかない一般的な認証情報も網羅的に検出する。
* **Public Monitoring（公開モニタリング）**: GitHubのパブリック領域（`github.com` 全体）をリアルタイム監視し、自社エンタープライズに帰属するシークレットが外部の公開リポジトリやフォークに露出した際に検知・通知する（2026年7月パブリックプレビュー、2026年12月に汎用パターンにも対応）。
* **GitHub Actionsワークフローログスキャン**: 完了済みのGitHub Actionsワークフローログ内に露出したシークレットを自動検出する（2026年11月よりGitHub Enterprise Cloud向けにパブリックプレビュー）。
* **Copilotセキュリティレビュー連携（オンデマンドスキャン）**: Copilotのセキュリティレビュー専門エージェント（Copilot CLI、アプリセッション、SDK統合、PRレビュー）と統合され、マージ前に開発者やコーディングエージェントがオンデマンドでシークレットを検出できる（2026年11月発表）。
* **有効性チェック (Validity checks) と失効アクション**: 検出されたトークンが現在も有効（Active）かを確認し、トリアージの優先順位付けを支援する。Base64エンコードされたGitHubトークンの失効アクションにも対応（2026年10月）。
* **カスタムパターン設定**: 組織独自の社内APIトークンや認証情報形式を正規表現で定義し、全社リポジトリの監査・プッシュ保護に組み込める。

## **4. 動作原理・システム構成**

GitHub Secret ScanningはGitHubのクラウド基盤上に組み込まれた完全マネージドなセキュリティサービスであり、内部ソースコードおよびモデル構造の詳細は非公開である。公式ドキュメントで公開されている範囲のアーキテクチャ・処理フローを以下に示す。

* **アーキテクチャ**: GitHubのGitホスティング基盤・Webhooks・Actionsインフラと密結合したクラウド完結型（GitHub Enterprise Server利用時はオンプレミス/自社クラウド構成）。
* **主要コンポーネントとデータフロー**:
  * **同期ゲート（プッシュ保護）**: `git push` 受信時にGitサーバー層でコミット差分を検査し、マッチしたシークレットがあればプッシュを拒否して開発者へフィードバックを返す。
  * **非同期スキャナー**: リポジトリの全Git履歴・Issue・PR・Wiki・Actionsワークフローログ・パブリック領域（Public Monitoring）を継続的にスキャンし、新規パターン追加時には自動で再スキャンを実行する。
  * **パターン・AIエンジン**: パートナーパターン（正規表現）、汎用パターン、カスタムパターン、およびファインチューニング済みAIモデルの多層構成で検出を実施する。
  * **アラート・通知基盤**: 検出結果をSecurityタブへ集約し、有効性チェックの実行、REST/GraphQL API・Webhook・監査ログへの出力、およびパートナープロバイダーへの自動通知を行う。
* **特筆すべき要素技術**:
  * 正規表現パターンマッチングと文脈認識AIモデルのハイブリッド検出。
  * エンタープライズのセキュリティ構成（Security Configurations）による大規模一括適用とバイパス承認ワークフロー。
  * Webhookペイロードにおける `secret_category` フィールドや監査ログによる外部SIEM/SOAR連携。

```mermaid
flowchart TB
  subgraph Input_Layer["検出対象ソース"]
    I1["Gitプッシュ差分"]
    I2["Git履歴・Issue・PR・Wiki"]
    I3["GitHub Actionsログ"]
    I4["外部パブリック領域 (Public Monitoring)"]
  end
  subgraph Engine_Layer["GitHub Secret Scanning 基盤"]
    E1["同期検査ゲート (プッシュ保護)"]
    E2["非同期スキャナー・定期再スキャン"]
    E3["検出エンジン (パートナー/汎用/カスタム/AIモデル)"]
    E4["有効性チェック・失効アクション"]
  end
  subgraph Output_Layer["通知・統制・連携"]
    O1["開発者へブロック通知 / バイパス申請"]
    O2["Securityタブ / アラート管理"]
    O3["REST・GraphQL API / Webhook / 監査ログ"]
    O4["パートナープロバイダー自動通知"]
  end
  I1 --> E1
  E1 --> E3
  E1 -->|"漏洩検知時"| O1
  I2 --> E2
  I3 --> E2
  I4 --> E2
  E2 --> E3
  E3 --> E4
  E4 --> O2
  O2 --> O3
  E4 -->|"パブリック漏洩"| O4
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * GitHubアカウントおよび対象リポジトリの存在。
  * プライベート/内部リポジトリで有効化する場合は、GitHub TeamまたはGitHub Enterpriseプランと「GitHub Secret Protection」ライセンスの契約が必要。
* **インストール/導入**:
  * 追加のCLIや外部エージェントのインストールは不要。
  * パブリックリポジトリではデフォルトでシークレットスキャンが有効化されている。
  * プライベート/内部リポジトリでは、組織またはリポジトリの「Settings（設定）」>「Security（セキュリティ）」>「Advanced Security」または「Code security（コードセキュリティ）」画面から有効化する。
* **初期設定**:
  * 「Secret scanning」および「Push protection」を「Enable」にする。
  * 組織規模での運用では、Security Configurations（セキュリティ構成）を用いて対象リポジトリへ一括適用し、必要に応じてカスタムパターンや委任バイパス（Delegated bypass）ルールを設定する。
* **クイックスタート**:
  * 有効化後、ダミーのテスト用パターン（公式ドキュメント記載の安全なテスト手順に従ったプレースホルダー相当のテスト文字列）やカスタムパターンで定義したダミー文字列をコミットして `git push` を実行し、プッシュ保護によってブロックされることおよびバイパス手順の動作を確認する。

## **6. 特徴・強み (Pros)**

* **GitHubとのネイティブ統合**: CI/CDジョブの追加や外部SaaSとの複雑な連携設定なしに、管理画面の設定のみで即座に有効化できる。
* **強力なプッシュ保護**: 漏洩後の検知ではなく、プッシュ時にソースの段階でブロックすることで流出リスクを根本から削減できる。
* **パブリックリポジトリでの無料提供**: オープンソースプロジェクト向けに、プッシュ保護およびパートナーパターンの検出・自動通知が無料で提供されている。
* **広範なパートナーエコシステム**: 多数のクラウド・SaaSプロバイダーと連携し、検出から自動通知・トークン失効までが一貫した仕組みとして確立している。
* **2026年のスコープ拡大**: Public MonitoringやActionsログスキャン、AIモデル統合により、リポジトリ本体以外の漏洩経路もカバーできるようになった。

## **7. 弱み・注意点 (Cons)**

* **プライベートリポジトリの有償コスト**: 高度な機能やプライベートリポジトリでの利用には、GitHub Team/Enterpriseの基本料金に加えて「GitHub Secret Protection」（$19/アクティブコミッター/月）のアドオン課金が発生する。
* **プラットフォーム依存**: GitHub専用のため、GitLabやBitbucketなど他社VCSを併用している組織では、別途ツールによる統合管理が必要になる。
* **大規模環境での運用設計負荷**: 数千リポジトリ規模では、カスタムパターンのチューニングやバイパス承認フロー、アラートトリアージのガバナンス設計が求められる。
* **日本語対応の状況**: 公式ドキュメントは日本語版が充実している一方、管理UIの一部や最新のChangelog、サポート情報の一次ソースは英語中心であり、新機能のキャッチアップには英語情報への参照が必要。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **パブリックリポジトリ** | 無料 | パブリックリポジトリでのシークレットスキャン、プッシュ保護、パートナーパターンの検出およびプロバイダー自動通知を利用可能。 |
| **GitHub Secret Protection** | $19 / アクティブコミッター / 月 | GitHub TeamおよびEnterprise向けの単独アドオン。プライベート/内部リポジトリでのシークレットスキャン、プッシュ保護、カスタムパターン、汎用パターン、AI検出、有効性チェック、委任バイパス等を提供。 |
| **GitHub Code Security（併売参考）** | $30 / アクティブコミッター / 月 | CodeQLコードスキャン、依存関係レビュー、Copilot Autofix等を提供する別アドオン。Secret Protectionと両方契約する場合は合計$49/アクティブコミッター/月。 |

* **課金体系**: プライベート/内部リポジトリでSecret Protectionを有効化したリポジトリに対し、**直近90日以内にコミットをプッシュしたユニークなアクティブコミッター数**で課金される。閲覧専用ユーザー、非アクティブアカウント、およびボットアカウント（GitHub Apps）はライセンスを消費しない。
* **無料トライアル**: GitHub Enterpriseのトライアル等を通じた検証が可能（詳細はGitHub営業窓口または公式料金ページを参照）。

## **9. 導入実績・事例**

* **導入企業・組織**: GitHub自身（社内エンタープライズ運用）、およびGitHub上でパブリックリポジトリを運用する多数のオープンソースプロジェクト・グローバル企業。
* **導入事例**:
  * GitHub社自身のケーススタディでは、約15,000に及ぶリポジトリに対してエンタープライズ/組織レベルのポリシーでSecret ScanningとPush Protectionを一括強制適用し、新規漏洩の流入を遮断。さらに有効性チェックを活用した自動トリアージで2万件以上の初期アラートを処理し、「インボックス・ゼロ」を達成したことが報告されている。
* **対象業界**: ソフトウェア開発を行うあらゆる業界・組織。特に2025年末以降の日本リージョンを含む「GitHub Enterprise Cloud with data residency」の整備により、データ保管場所の要件が厳しい国内エンタープライズや金融機関等でも導入が進みやすい環境が整っている。

## **10. サポート体制**

* **ドキュメント**: 日本語・英語ともに包括的なGitHub Docsが整備されており、設定手順・APIリファレンス・サポートパターン一覧を参照できる。
* **コミュニティ**: GitHub Community Forumで質問やベストプラクティスの情報交換が活発に行われている。
* **公式サポート**: 契約プランに応じたGitHub公式サポート窓口（チケット/チャット等）を利用可能。Enterpriseプランではエンタープライズ向けサポートおよび技術支援が提供される。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: GitHub REST API、GraphQL API、およびWebhooks（`secret_scanning_alert` 等、`secret_category` フィールドや `exemption_request.number` に対応）を通じて、アラート取得・更新・バイパス管理・SIEM連携が可能。
* **外部サービス連携**: AWS、Azure、Google Cloud、Slack、Datadog、Cloudflare、Elastic、Supabase、CrowdStrike、GoDaddy、Confluent、Resend、GitLab、Buildkite、Docker、Firebaseなど多数のプロバイダーがパートナープログラムおよびプッシュ保護のデフォルト対象として連携。
* **Copilot / 開発者ワークフロー連携**: Copilotセキュリティレビュー（CLI・アプリ・SDK・PRレビュー）とのオンデマンド連携により、エージェント駆動開発のパイプラインにも組み込める。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **GitHub Actions** | ◎ | ネイティブ統合されており、完了済みワークフローログのスキャン（プレビュー）にも対応。 | ワークフローログスキャンはGitHub Enterprise Cloud向けプレビュー段階。 |
| **GitHub Copilot (CLI/PR/SDK)** | ◎ | セキュリティレビュー専門エージェントと統合され、マージ前のオンデマンド検査が可能。 | 一部AI統合機能はプライベートプレビュー段階。 |
| **他社CI/CD (Jenkins, CircleCI等)** | ◯ | リポジトリおよびプッシュ単位で動作するため、CI/CDツールに依存せず保護可能。 | アラート確認・管理はGitHub UI/APIが中心となる。 |
| **GitLab / Bitbucket等の他社VCS** | × | GitHub専用機能のため直接適用不可。 | マルチVCS環境ではGitGuardian等の併用が必要。 |

## **12. セキュリティとコンプライアンス**

* **認証**: GitHubの認証基盤（SSO/SAML、多要素認証、Enterprise Managed Users等）に準拠し、アラート閲覧やバイパス承認に細かい権限管理を適用可能。
* **データ管理**: スキャンはGitHubのインフラストラクチャ上で実行される。クラウド版でもデータ保管場所を限定できる「GitHub Enterprise Cloud with data residency」が日本リージョンを含めて提供されており、厳格な国内データレジデンシー要件にも対応しやすい。
* **準拠規格**: GitHubプラットフォーム全体としてSOC 2、ISO 27001、GDPRなどの主要なセキュリティ・コンプライアンス基準に準拠。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: リポジトリおよび組織の「Security」タブに統合されており、開発者・管理者ともに使い慣れたUIでアラートの確認、理由付き解決（Resolve）、バイパス申請・承認が行える。
* **学習コスト**: 極めて低い。管理者はSecurity Configurationsで一括有効化でき、開発者は通常のGit操作の中でプッシュブロック時のガイダンスに従って対応するだけで運用を開始できる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 全社一括のSecurity Configurationsを用いて、Secret ScanningとPush Protectionを標準適用する。
  * 有効性チェック（Validity checks）を起点に、現在も有効なトークンから優先的にローテーションとトリアージを行う。
  * 自社独自の認証情報形式にはカスタムパターンを定義し、外部公開リスクの高いエンタープライズはPublic Monitoringを有効化する。
  * バイパスが必要なケースは「委任バイパス（Delegated bypass）」で構成し、セキュリティチームの承認ログを残す。
* **陥りやすい罠 (Antipatterns)**:
  * 開発者に対してプッシュ保護のバイパスを無制限・無監査で許可してしまうこと。
  * 過去の履歴アラートの消化に追われ、プッシュ保護を有効にせず新規漏洩の流入を放置すること。
  * パートナーパターン任せにし、社内固有のAPIキーや環境変数形式に対するカスタムパターン設定を怠ること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2（GitHubプロフィール）、Capterra（GitHubプロフィール）、Reddit等のコミュニティフィードバック
* **総合評価**: 単体製品としての独立レビューページは限られるが、親プラットフォームであるGitHubはG2で約4.7/5.0、Capterraで4.5〜4.8/5.0と極めて高い評価を維持しており、Secret ScanningおよびPush Protectionはエンタープライズユーザーから高く評価されている。
* **ポジティブな評価**:
  * 「GitHubネイティブで組み込まれており、外部ツールを増やすことなく開発ワークフローに自然に溶け込む。」
  * 「プッシュ保護によって、誤ったAPIキーやトークンのコミットを履歴に残る前に防げる安心感が大きい。」
  * 「パブリックリポジトリで無料かつ自動的に動作し、パートナー連携による迅速な通知・失効が非常に頼もしい。」
* **ネガティブな評価 / 改善要望**:
  * 「プライベートリポジトリでの導入にはGitHub Secret Protection等の有料アドオンが必要になり、規模が大きいとコスト負担が重く感じられる。」
  * 「大規模なマルチ組織・エンタープライズ環境では、カスタムパターンや例外・バイパス設定の管理オーバーヘッドが発生する。」
  * 「パスワードなどの非構造化データで誤検知が発生するケースがある（AI専用モデルによる改善に期待する声が多い）。」
* **特徴的なユースケース**:
  * CIパイプラインでの外部スキャナ実行に先立つ最前線の防衛線（Shift Left）としての活用、および開発者・AIコーディングエージェントが生成した変更をマージ前に検査するガードレールとしての活用。

## **16. 直近半年のアップデート情報**

* **2026-12-23**: CrowdStrike（CID・Falconトークン）およびGoDaddyパーソナルアクセストークンの検出に対応。Buildkite、Cloudflare、Docker、Firebase、Flickr、GitLab、Siemens等のシークレットでプッシュ保護のデフォルトブロック対象を拡大。
* **2026-12-22**: Confluent向けのシークレット検出器を追加。エンタープライズ向けPublic Monitoring（公開モニタリング）で汎用パターン（Generic patterns）のアラート検知に対応。
* **2026-11-17**: Copilotのセキュリティレビュー専門エージェント（Copilot CLI、アプリセッション、SDK統合、PRレビュー）とGitHub Secret Scanningが統合され、開発者およびコーディングエージェント向けのオンデマンドスキャンに対応。
* **2026-11-09**: 完了済みのGitHub Actionsワークフローログ内に露出したシークレットを自動検出する機能を、GitHub Enterprise Cloud向けにパブリックプレビューとして提供開始。
* **2026-10-20**: カスタムパターン編集時の既存オープンアラート維持改善、Base64エンコードされたGitHubトークン（クラシック/ファイングレインドPAT、OAuth、GitHub Appユーザートークン）の失効アクション対応、dismissal-request Webhookへの `exemption_request.number` 追加、監査ログ `business` フィールドのEnterpriseスラッグ化（2026-11-12適用）を発表。
* **2026-10-07**: リークされたシークレット検出に特化したファインチューニング済みAIモデルを導入。AI検出パスワードアラート利用顧客を自動アップグレードし、プッシュ保護およびCopilotセキュリティレビュー（`/security-review`）への統合をプライベートプレビューで開始。
* **2026-07-15**: Resendをパートナーに追加し、APIclub等の新規検出器を追加。`secret_scanning_alert` Webhookペイロードに `secret_category` フィールドを追加し、デフォルトパターンと汎用パターンの識別を容易化。
* **2026-07-01**: エンタープライズ向け「Public Monitoring（公開モニタリング）」をパブリックプレビューとして開始。`github.com` のパブリック領域全体をリアルタイム監視し、自社エンタープライズに帰属する漏洩シークレットを検知可能に。
* **2026-06-17**: パートナーシークレットの検出カバレッジを拡大。Cloudsmith、Datadog、Elastic、GitLab（多数のトークン）、Meraki、Slack、Supabase、VolcEngineの新しいシークレット検出に対応。CloudflareやCockroach Labsなどの一部シークレットがプッシュ保護でデフォルトでブロックされるように。
* **2025年**: GitHub Advanced SecurityパッケージからSecret Scanning機能が独立・再編され、「GitHub Secret Protection」としての単独提供が開始された。

(出典: [GitHub Changelog](https://github.blog/changelog/))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | GitGuardian | TruffleHog | Gitleaks | Secretlint |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | シークレット検出 | ◎<br><small>パートナー/汎用/AI</small> | ◎<br><small>600種超・NHI対応</small> | ◎<br><small>800種超の検証対応</small> | ◯<br><small>正規表現+エントロピー</small> | ◯<br><small>プラグイン方式</small> |
| **未然防止** | プッシュ保護 / 事前防止 | ◎<br><small>GitHubネイティブ</small> | ◯<br><small>ggshield/フック</small> | ◯<br><small>フック/CI実行</small> | ◯<br><small>pre-commit/CI</small> | ◯<br><small>pre-commit/CI</small> |
| **高度な機能** | 有効性チェック | ◎<br><small>標準機能(有料)</small> | ◎<br><small>対応</small> | ◎<br><small>Live検証が強み</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **対応範囲** | マルチVCS / 外部ソース | △<br><small>GitHub専用</small> | ◎<br><small>多VCS・AI/MCP等</small> | ◎<br><small>Docker・S3・GCS等</small> | ◯<br><small>Git/ローカル/アーカイブ</small> | ◯<br><small>ローカルファイル全般</small> |
| **エコシステム** | パートナー自動通知 | ◎<br><small>自動連携エコシステム</small> | ◯<br><small>通知/修復ワークフロー</small> | △<br><small>商用版中心</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **コスト** | 導入コスト / OSS | ◯<br><small>公開は無料・非公開$19</small> | ◯<br><small>25名まで無料枠あり</small> | ◎<br><small>OSS無料</small> | ◎<br><small>OSS無料</small> | ◎<br><small>OSS無料</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **GitHub Secret Scanning** | GitHubネイティブのシークレット検出・プッシュ保護。 | 設定不要レベルの統合度、プッシュ保護、Public Monitoring、パートナー自動通知。 | GitHub専用。プライベートリポジトリは有償アドオン（$19/アクティブコミッター/月）が必要。 | GitHub中心の開発組織で、開発体験を損なわずに漏洩防止を徹底したい場合。 |
| **GitGuardian** | 600種超の検知・NHI管理・AI/MCP保護を備えた専用SaaS。 | マルチVCS対応、Honeytoken、MCPサーバー、自動修復プレイブックなど企業向け機能が豊富。 | 外部ツールの導入・運用コストと学習コストが発生。日本語UIは不十分。 | 複数VCSを跨ぐ一元管理や、AIエージェント設定・NHIまで含めた高度な管理が必要な場合。 |
| **TruffleHog** | 有効性検証（Liveキー検証）に強みを持つOSSスキャナー。 | 800種超の検証機能、Docker・S3・GCSなど多様なデータソース対応、OSSで無料。 | 企業向けの一元管理やプロバイダー自動通知は商用版・自前運用が必要。 | クラウドストレージやコンテナイメージを含め、OSSで深く監査したい場合。 |
| **Gitleaks** | 高速・軽量なOSSのGitシークレットスキャナー。 | 完全無料で導入しやすく、ベースライン機能やエンコード自動デコードに対応。 | 有効性チェックやパートナー連携は非対応。 | コストを抑えてpre-commitやCI/CDに軽量なチェックを組み込みたい場合。 |
| **Secretlint** | 誤検知抑制とカスタマイズ性に優れたOSSリンター。 | プロジェクト単位でのプラグイン設定が容易で、Node.js開発環境と親和性が高い。 | 有効性チェックや組織全体の一元管理機能はない。 | 誤検知を抑えつつ、特定プロジェクト単位で柔軟にlintルールを運用したい場合。 |

## **18. 総評**

* **総合的な評価**:
  GitHub Secret Scanningは、ソースコードおよび周辺ワークフローにおけるシークレット漏洩対策として、極めて完成度の高いネイティブ基盤である。プッシュ保護による未然防止とパートナー自動通知に加え、2026年にはPublic Monitoring、GitHub Actionsワークフローログのスキャン、専用AIモデル、Copilotセキュリティレビュー連携などへ大きく拡張された。プライベートリポジトリではGitHub Secret Protection（$19/アクティブコミッター/月）の有償アドオンが必要になる点は考慮すべきだが、GitHub環境における費用対効果は高い。
* **推奨されるチームやプロジェクト**:
  GitHubをメインのバージョン管理基盤として利用するすべてのチーム・組織。特にパブリックリポジトリを運用するオープンソースプロジェクトや、全社規模でプッシュ保護・バイパス統制・パブリック漏洩監視を標準化したいエンタープライズ組織に推奨される。
* **選択時のポイント**:
  GitHubに集約されている場合は第一の選択肢となる。一方で、GitLabやBitbucketなど他社VCSとの併用、AIエージェント設定・NHIの包括管理、あるいはS3・Dockerイメージ等の横断監査が必要な場合は、GitGuardianやTruffleHog、Gitleaksなどの併用・代替を検討するとよい。
