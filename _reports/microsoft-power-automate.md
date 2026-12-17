---
title: Microsoft Power Automate 調査レポート
tool_name: Microsoft Power Automate
tool_reading: マイクロソフト パワー オートメート
category: ワークフローエンジン
developer: Microsoft
official_site: https://powerautomate.microsoft.com/
date: '2026-01-26'
last_updated: '2026-12-17'
tags:
  - AI
  - RPA
  - iPaaS
  - ローコード
  - 自動化
description: Microsoft 365との強力な連携を特徴とする、ローコード/AIを活用したMicrosoftの包括的なワークフロー自動化・RPAソリューション。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: $15/月
  target_users:
    - ビジネスユーザー
    - IT部門
    - 開発者
  latest_highlight: 2026年12月にデスクトップ版Build 2612（依存関係タブ・式の自動補完・Power Fx評価アクション）を提供。2026年後半はAI自律修復やSQL/Oracleネイティブ接続、生成アクションが拡充
  update_frequency: 高
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 8
      reason: Microsoft 365, Azure等のMicrosoftエコシステムとのシームレスな連携は競合製品に対する最大の強み。
    - point: 5
      reason: 1,000を超える豊富な標準コネクタが提供されており、多くのサードパーティサービスと容易に連携できる。
    - point: 3
      reason: 類似のエンタープライズ向けRPAツールと比較して、ライセンスコストが比較的安価で導入しやすい。
  minus_points:
    - point: -3
      reason: 複雑なフローを構築する際の学習コストが高く、特にエラーハンドリングやデバッグが難しいとの指摘が多い。
    - point: -2
      reason: ライセンス体系が機能ごとに細分化されており、特に大規模導入時には最適なプランの選択が複雑になりがち。
  summary: Microsoftエコシステムとの親和性が非常に高く、コストパフォーマンスに優れた自動化ツールだが、高度な利用には学習が必要。
links:
  documentation: https://learn.microsoft.com/ja-jp/power-automate/
relationships:
  related_tools:
    - AI/ナビ搭載 業務自動化RPA RKシリーズ
    - UiPath
    - Zapier
    - Make
    - n8n
    - Workato
    - Microsoft 365 Copilot
---
# **Microsoft Power Automate 調査レポート**

## **1. 基本情報**

* **ツール名**: Microsoft Power Automate
* **ツールの読み方**: マイクロソフト パワー オートメート
* **開発元**: Microsoft Corporation
* **公式サイト**: [https://powerautomate.microsoft.com/](https://powerautomate.microsoft.com/)
* **関連リンク**:
  * ドキュメント: [https://learn.microsoft.com/ja-jp/power-automate/](https://learn.microsoft.com/ja-jp/power-automate/)
  * What's New: [https://learn.microsoft.com/en-us/power-automate/whats-new](https://learn.microsoft.com/en-us/power-automate/whats-new)
  * リリースノート: [https://learn.microsoft.com/en-us/power-platform/released-versions/power-automate](https://learn.microsoft.com/en-us/power-platform/released-versions/power-automate)
* **カテゴリ**: ワークフローエンジン
* **概要**: Microsoft Power Automateは、ローコードのアプローチとAIを組み合わせ、個人のタスクから組織全体の複雑なプロセスまで、幅広いワークフローを自動化・最適化するためのクラウドベースのサービスです。クラウド上のAPI連携（DPA）とローカルPC/VM上のUI操作自動化（RPA）を統合し、Microsoft 365およびPower Platform製品群との強力な連携を特徴とします。

## **2. 目的と主な利用シーン**

* **解決する課題**: 手動で時間のかかる反復的なビジネスプロセスを自動化し、ヒューマンエラーを削減。従業員がより創造的・戦略的な業務に集中できる環境を創出します。
* **想定利用者**: IT部門や開発者に限らず、現場のビジネスアナリストや一般のビジネスユーザーまで、幅広い層が利用できます（市民開発の促進）。
* **利用シーン**:
  * **日常業務の自動化**: 定期的なレポート作成と関係者へのTeams通知、メール添付ファイルの自動保存。
  * **データ連携**: 複数のシステム（例: SalesforceとSharePoint、Excel）間でのデータ同期と更新。
  * **承認プロセス**: 経費申請や休暇申請などの申請・承認ワークフローの電子化と自動化。
  * **レガシーシステム操作**: APIを持たない古い業務システムのデータ入力や抽出をRPA（デスクトップフロー）で自動化。
  * **インテリジェントな処理**: AI Builderや生成アクション（Generative actions）を活用し、受信した請求書や非構造化データから情報を抽出して会計システムに入力する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ビジネスユーザー"]
    A["メール受信・承認依頼を確認"]
    E["Teamsで完了通知を確認"]
  end
  subgraph CloudFlow["Power Automate (クラウド)"]
    B["トリガー検知・AIデータ抽出"]
    D["実行結果をDataverseへ記録"]
  end
  subgraph DesktopRPA["Power Automate for desktop (RPA)"]
    C["レガシー業務アプリへ自動入力"]
  end
  subgraph External["Microsoft 365 / 外部システム"]
    F["Teams通知を送信"]
  end
  A --> B
  B -->|"オンプレミスゲートウェイ経由で指示"| C
  C -->|"処理結果を返却"| D
  D --> F
  F --> E
```

* **代表的な流れ**: ユーザーが業務イベント（メール受信や申請など）を起点にクラウドフローを起動すると、クラウド側でAIによるデータ抽出や分岐処理を実行し、必要に応じてオンプレミスのデスクトップフロー（RPA）へ処理を引き渡してレガシーアプリを操作した後、結果を記録してTeams等でユーザーへ通知します。

## **3. 主要機能**

* **クラウドフロー (DPA)**: APIベースのコネクタを使用して、1,000以上のクラウドサービスやオンプレミスシステム間でワークフローを自動化します。トリガー（自動、インスタント、スケジュール）により開始されます。
* **デスクトップフロー (RPA)**: APIを持たないレガシーシステムやデスクトップアプリの操作を、UI操作の記録・再生によって自動化します。Power Automate for desktopを利用し、従来のシーケンシャル表示に加えてフローチャートデザイナービュー（プレビュー）にも対応しています。
* **生成アクション (Generative actions) / Agent flows連携**: クラウドフロー内で自然言語による目的の指示からAIランタイムが動的にアクション選択とパラメータ補完を行う「生成アクション（プレビュー）」や、Microsoft Copilot Studio上の「Agent flows」と連携した自律型業務自動化を構築できます。
* **AI Builder**: 専門知識なしでAIモデル（ドキュメント処理、エンティティ抽出、感情分析、翻訳、OCR等）を作成・利用し、クラウドおよびデスクトップフローにインテリジェンスを組み込めます。
* **ローカルLLM連携 (Invoke LLM)**: デスクトップフローからOllama等のローカルホストモデルを含む、OpenAIチャット完了API互換のLLMサーバーにプロンプトを直接送信できます。
* **Self-healing・AI支援UI修復**: 実行時にUIやウィンドウ・Web要素のターゲットが見つからない場合、AIがフォールバック機構で自己修復（Self-healing）を行うほか、壊れたセレクタに対してAIが代替案を提案して修復する支援機能を備えています。
* **プロセス/タスクマイニング**: 実際の業務ログやデスクトップ操作を分析し、プロセスのボトルネックや自動化可能な領域を特定・可視化します。
* **管理センターとガバナンス**: Power Platform管理センターおよびテナントインベントリ機能により、組織全体のフロー、コネクタ、ゲートウェイ、データ損失防止(DLP)ポリシーを一元管理できます。

## **4. 動作原理・システム構成**

Power Automateは、**クラウド完結型のオーケストレーション基盤（SaaS）**を中核としつつ、必要に応じて**ハイブリッド接続（オンプレミスデータゲートウェイ）**および**ローカル実行エージェント（Power Automate for desktop）**を組み合わせる分散アーキテクチャを採用しています。なお、Azure内部のマイクロサービス実装詳細は非公開ですが、公式ドキュメントで公開されている構成要素と通信フローは以下の通りです。

```mermaid
flowchart TB
  subgraph CloudLayer["クラウド基盤 (Microsoft Azure / Power Platform)"]
    Designer["Power Automate ポータル / デザイナー"]
    Engine["クラウドフロー実行エンジン"]
    Connectors["コネクタ基盤 (1000以上のAPI / カスタムコネクタ)"]
    Dataverse["Microsoft Dataverse (定義・ログ・状態管理)"]
    AI["AI Builder / 生成アクションランタイム"]
    Relay["Azure Relay (TLS 1.2 トンネル)"]
  end

  subgraph OnPremLayer["オンプレミス / ローカル環境"]
    Gateway["オンプレミスデータゲートウェイ"]
    PAD["Power Automate for desktop (RPAランタイム)"]
    LocalDB["社内DB (SQL Server / Oracle) ・レガシーアプリ"]
  end

  subgraph SaaSLayer["外部クラウドサービス"]
    M365["Microsoft 365 (Teams / SharePoint / Outlook)"]
    ThirdParty["サードパーティSaaS (Salesforce / Slack 等)"]
  end

  Designer -->|"フロー定義を保存"| Dataverse
  Engine -->|"定義・環境変数を参照"| Dataverse
  Engine -->|"AI推論・抽出"| AI
  Engine -->|"API呼び出し"| Connectors
  Connectors --> M365
  Connectors --> ThirdParty
  Engine -->|"RPA実行指示・DBクエリ"| Relay
  Gateway -->|"送信方向ポーリング (インバウンド開放不要)"| Relay
  Gateway -->|"ローカル実行指示"| PAD
  Gateway -->|"直接クエリ実行"| LocalDB
  PAD -->|"UI操作・ローカルLLM連携"| LocalDB
```

* **アーキテクチャ特性**: クラウドフローのスケジューリング、トリガー検知、状態管理、接続認証はすべてMicrosoft Azure上のマルチテナントSaaS基盤で実行されます。一方、ローカルPCや社内サーバー上の操作（デスクトップフロー）や社内DBアクセスは、ローカル側に導入したエージェントがクラウドからの指示を受け取るハイブリッド構成をとります。
* **主要コンポーネントとデータフロー**:
  * **Microsoft Dataverse**: ソリューション内のフロー定義、環境変数、接続参照、作業キュー、実行履歴メタデータを格納するリレーショナルデータ基盤として機能します。
  * **コネクタ基盤**: すべてのAPI通信はマネージドコネクタまたはOpenAPIベースのカスタムコネクタを経由し、OAuth 2.0等の資格情報を安全に分離して処理します。
  * **オンプレミスデータゲートウェイとAzure Relay**: クラウドから社内ネットワークへ接続する際、ファイアウォールのインバウンドポートを開放する必要がありません。ゲートウェイがAzure Relayに対してHTTPS（TLS 1.2）でアウトバウンドポーリングを行い、暗号化されたクエリやRPA実行指示を受信してローカルで実行します。
* **特筆すべき要素技術**:
  * **非アテンド型RPA実行基盤**: Hosted ProcessプランではMicrosoftが管理するAzure仮想マシン上でRPAを自動実行でき、動画ログ記録や自己修復セレクタにより実行の安定性を確保しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Microsoftの職場または学校アカウント（個人用Microsoftアカウントでも一部機能は利用可能）。
  * Webブラウザ（クラウドフロー利用時）。
  * Windows 10/11端末（デスクトップフロー利用時）。
* **サインアップ/アクセス**:
  * [make.powerautomate.com](https://make.powerautomate.com/) にアクセスし、サインインします。
* **デスクトップ版のインストール**:
  * クラウド上からインストーラーをダウンロードするか、Microsoft Storeから「Power Automate」をインストールします（Windows 11には標準搭載）。コンソール設定の「Updates」タブから更新状況の確認も可能です。
* **クイックスタート (クラウドフロー)**:
  1. 「作成」メニューから「自動化したクラウドフロー」を選択。
  2. トリガー（例：「新しいメールが届いたとき」）を選択。
  3. アクション（例：「チャットまたはチャネルでメッセージを投稿する」）を追加。
  4. 「保存」して「テスト」を実行し、動作を確認。

## **6. 特徴・強み (Pros)**

* **Microsoftエコシステムとの強力な連携**: Microsoft 365 (Teams, SharePoint, Excel)、Dynamics 365、Copilot Studio、Azureとのネイティブな統合が非常に強力で、既存の業務フローにシームレスに自動化を組み込めます。
* **豊富なコネクタとDBネイティブ接続**: 1,000を超える標準コネクタに加え、デスクトップ版でもSQL ServerやOracle Databaseへのネイティブ接続をサポートし、幅広いシステム連携が容易です。
* **コストパフォーマンス**: 主要なエンタープライズ向けRPAツールと比較してライセンスコストが安価であり、特にMicrosoft 365ライセンスに含まれる範囲（クラウドフローの基本機能）で始められるため、導入のハードルが低いです。
* **AI機能と自律修復の統合**: 生成アクションやAI Builderによるインテリジェントなデータ処理に加え、UI変更に伴うエラーを自動で修復するSelf-healing機能やローカルLLM連携など、最新のAI技術が統合されています。

## **7. 弱み・注意点 (Cons)**

* **学習コストと複雑さ**: 簡単なフローの作成は直感的ですが、条件分岐、ループ、式言語（Power Fx）、エラーハンドリングを含む複雑なフローを構築する際の学習コストは高いです。なお、2026年11月30日にクラウドフローおよびエージェントフローのデザイナー内Copilotペインが廃止（Retire）されており、自然言語ベースの高度なフロー設計は生成アクションやCopilot Studio側へ移行しています。
* **ライセンス体系の複雑さ**: 機能ごとにライセンスが細分化（ユーザー単位、ボット単位、従量課金、AIクレジット、アテンド型/非アテンド型等）されているため、自社の要件に最適なライセンスの組み合わせを理解し管理するのが難しい場合があります。
* **日本語対応**: UIやドキュメントは日本語化されていますが、一部の高度な機能、エラーメッセージ、コミュニティでの技術的な議論は英語が中心となる場合があります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **Power Automate Premium** | $15/ユーザー/月 | 個人ユーザー向け。クラウドフロー(DPA)とアテンド型デスクトップフロー(RPA)の作成・実行が無制限。プロセスマイニング機能およびDataverse容量を含む。 |
| **Power Automate Process** | $150/ボット/月 | 組織のコアプロセス向け。1ライセンスで1つの非アテンド型(Unattended)デスクトップフローを実行可能。ユーザー数無制限でクラウドフローを利用可能。 |
| **Power Automate Hosted Process** | $215/ボット/月 | 「Process」プランの内容に加え、MicrosoftがホストするAzure上のRPA実行環境(VM)が含まれる。インフラ管理が不要。 |
| **従量課金 (Pay-as-you-go)** | Azure従量課金 | Azureサブスクリプションと紐づけ、アクティブなクラウドフロー実行やデスクトップフロー実行回数に応じて月額課金。事前ライセンス購入が不要。 |
| **Standard (M365内包)** | 無料 (M365に含む) | 一部のMicrosoft 365プランに含まれる。標準コネクタを使用したクラウドフローの作成・実行が可能。プレミアムコネクタやRPAは利用不可。 |

* **課金体系**: ユーザー単位（Per User）、ボット/プロセス単位（Per Process）、およびAzure従量課金の組み合わせ。AI Builderクレジットや追加のDataverse容量は別途アドオンとなる場合があります。
* **無料トライアル**: Premiumプランの機能を試用可能な無料トライアルが提供されています。

## **9. 導入実績・事例**

* **導入企業**: Komatsu, Coca-Cola, Chevron, T-Mobile, Aon, Lumen Technologiesなど。
* **導入事例**:
  * **Coca-Cola**: 4,000以上のフローを作成し、請求書処理やサプライチェーン管理などの業務を自動化。
  * **T-Mobile**: 数百のシステムを連携させ、顧客対応プロセスを統合・自動化することで、対応時間を劇的に短縮。
* **対象業界**: 金融、製造、小売、ヘルスケア、公共機関など、Microsoft 365を導入しているあらゆる業界・規模の組織。

## **10. サポート体制**

* **ドキュメント**: Microsoft Learnにて、詳細な公式ドキュメント、チュートリアル、学習パスが日本語で提供されており、非常に充実しています。
* **コミュニティ**: [Power Platform Community](https://community.powerplatform.com/)（英語中心）や、日本のPower Platformユーザーグループなど、活発なコミュニティが存在します。
* **公式サポート**: Microsoft 365やPower Platformのライセンスに含まれる標準サポートに加え、Premierサポートなどの有償サポートプランが利用可能です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: カスタムコネクタを作成することで、OpenAPI (Swagger) 定義やPostmanコレクションをインポートし、任意のREST APIと連携可能です。また、Power PagesのServer Logicからクラウドフローを直接呼び出す連携にも対応しています。
* **外部サービス連携**: 1,000以上の認定コネクタが提供されています。
  * **Microsoft製品**: Office 365, SharePoint, Teams, Excel, Azure DevOps, Dynamics 365, Power Apps, Copilot Studio
  * **サードパーティ**: Salesforce, Google Workspace, ServiceNow, SAP, Adobe Creative Cloud, Dropbox, Slack, JIRAなど。Webhookベースのコネクタイベント待機にも対応。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Azure Functions** | ◎ | プロコードで作成したAPIをカスタムコネクタとして容易に呼び出し可能。 | Azureの知識が必要。 |
| **SQL Server / Oracle** | ◎ | クラウド版・デスクトップ版（Build 2609/2611以降）ともにネイティブ接続が可能で、オンプレミスゲートウェイも対応。 | 直接クエリ実行時のパフォーマンスや接続権限設計に注意が必要。 |
| **SharePoint** | ◎ | データソースとして最も親和性が高く、トリガーやアクションが充実している。 | リストのアイテム数制限（委任問題）に注意が必要。 |
| **Python** | △ | クラウド版では直接実行するアクションはない（デスクトップ版ではスクリプト実行可）。 | クラウドから使う場合はAzure Functions等でAPI化して呼び出す必要がある。 |

## **12. セキュリティとコンプライアンス**

* **認証**: Microsoft Entra ID（旧Azure AD）による統合認証。MFA（多要素認証）や条件付きアクセスに対応しており、高度なセキュリティを確保できます。デスクトップフローではポータルで作成したユーザーマッピング資格情報の取得（Get credential）にも対応しています。
* **データ管理**: データ損失防止 (DLP) ポリシーにより、コネクタの分類（ビジネス/非ビジネス/ブロック）を設定し、組織データの流出を防ぐことができます。データは暗号化されて保存・転送されます。
* **準拠規格**: ISO 27001, SOC 1/2/3, HIPAA, GDPR, FedRAMPなど、業界最多クラスのコンプライアンス基準に準拠しています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: モダンなWebベースのデザイナーと、Windowsアプリライクなデスクトップデザイナーを提供。2026年後半のアップデートにより、デスクトップ版ではグラフ型の「フローチャートデザイナービュー（プレビュー）」や、アクション単位のカスタム命名（`F2`）、式の自動補完・シンタックスハイライト、開発者ツール内のログ・ネットワークビューアが追加され、視認性とデバッグ効率が向上しています。
* **学習コスト**: シンプルな個人の自動化であれば数時間で習得可能ですが、変数の操作、式言語（Power Fx）、JSON解析、エラー処理などを含むエンタープライズレベルのフロー構築には、専門的なトレーニングや数週間の学習が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **ソリューションの使用と依存関係の確認**: フローやアプリを「ソリューション」内に作成することで、環境変数や接続参照を活用し、開発・テスト・本番環境への移行（ALM）をスムーズにする。デスクトップ版の「Dependencies」タブを活用して関連リソースを把握する。
  * **環境変数の活用**: 固定値（メールアドレス、サイトURL等）は環境変数として外出しし、変更に強くする（一括取得アクションの活用）。
  * **チャイルドフロー**: 複雑で大規模なフローは、再利用可能な「チャイルドフロー」に分割して管理する。
* **陥りやすい罠 (Antipatterns)**:
  * **個人アカウントへの依存**: チームで利用するフローを個人の「マイフロー」として作成・運用すると、退職時などに管理不能になるリスクがある（サービスプリンシパルやソリューション共有を利用すべき）。
  * **Apply to eachのネスト**: ループ処理の多重ネストはパフォーマンスを著しく低下させるため、可能な限りフィルタークエリやバッチ処理を活用する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2, Capterra (2026年時点の集計レビュー、検索結果より引用)
* **総合評価**: 4.4/5.0 (G2・1,000件超のレビュー)、4.4/5.0 (Capterra・約240件のレビュー)
* **ポジティブな評価**:
  * 「Microsoft 365環境（Teams, SharePoint, Outlook, Excel）との連携がシームレスで、手作業の反復タスクを大幅に削減できた」（G2/Capterraより引用）
  * 「既存のMicrosoft 365ライセンスに含まれている基本機能から始められるため、他社RPAツールと比べてコストパフォーマンスが高い」（Capterraより引用）
  * 「ノーコード・ローコードで非エンジニアでもワークフローを構築でき、インターフェースが改善され続けている」（G2より引用）
* **ネガティブな評価 / 改善要望**:
  * 「複雑なマルチステップのフローやエラーハンドリング、デバッグには高い学習コストがかかる」（G2/Capterraより引用）
  * 「エラーメッセージが曖昧で、原因特定に時間がかかることがある」（Capterraより引用）
  * 「プレミアムコネクタや非アテンド型RPAを追加すると、ライセンス体系が複雑でコストが膨らみやすい」（G2/Capterraより引用）
* **特徴的なユースケース**:
  * 毎日のWebサイトやメールからの情報収集結果をExcel・Dataverseにまとめ、AIで分析・要約してTeamsに自動投稿する業務自動化。

## **16. 直近半年のアップデート情報**

* **2026-12**: Power Automate for desktop Build 2612（v2.75.150.26331）リリース。フロープロパティに「Dependencies」タブを追加し、接続・環境変数・資格情報・作業キュー等の依存関係を一覧確認可能に。また、従来式言語フロー向けの式自動補完（シンタックスハイライト付）および「Evaluate Power Fx Expression」アクションを追加。
* **2026-11-30**: クラウドフローおよびエージェントフローのデザイナー内Copilotペインが正式に廃止（Retire）。今後は生成アクション（Generative actions）やCopilot Studio連携へ集約。
* **2026-11-10**: Power Automate for desktop Build 2611（v2.74.191.26302）リリース。コンソール内での「Share this flow」機能、開発者ツールのリアルタイム「Logs / Network」ビューア（最大10,000件・エクスポート対応）、Microsoft SQL Serverのネイティブ接続・接続テスト機能、AI Builderアクション拡張（エンティティ抽出・ドキュメント処理・OCR）を追加。
* **2026-10-15**: Power Automate for desktop Build 2610（v2.73.155.26278）リリース。既存デスクトップフローからのテンプレート作成機能、複数の環境変数を一括取得する「Retrieve environment variables」アクション、アクション単位のログ出力制御（有効/無効化）を追加。
* **2026-09-17**: Power Automate for desktop Build 2609（v2.72.183.26250）リリース。コンソール設定に「Updates」タブを追加したほか、Oracle Databaseのネイティブ接続サポート、アクションのカスタム命名（`F2`ショートカット）、「Set keyboard identifier」アクションを導入。また9月以降、Power Platformリリース計画が「AI at Work roadmap」へ統合され、テナントインベントリ（GA）やPower Pages Server Logicからのクラウドフロー呼び出しも拡充。
* **2026-08-19**: Power Automate for desktop Build 2608（v2.71.112.26212）リリース。ポータルのユーザーマッピング資格情報を取得する「Get credential」対応、AI Builderの感情分析・言語検出・翻訳アクション追加、ウィンドウ操作へのSelf-healing拡張と修復統計サマリーを追加。
* **2026-07-16**: Power Automate for desktop Build 2607（v2.70.184.26183）リリース。ノード型で分岐やループを可視化する「フローチャートデザイナービュー（プレビュー）」、AIが壊れたUIセレクタを修復提案する「AI-Assisted UI Automation Repair（プレビュー）」、UI要素イベントトリガー、PowerPointおよびPGP暗号化モジュールを追加。
* **2026-06-15**: Build 2606リリース。「Invoke LLM」アクションが追加され、Ollama等ローカルホストのLLMに直接プロンプトを送信可能に。また、変数を用いたUI/Web要素の動的セレクタ（Get UI/web control）が導入された。
* **2026-05-08**: Build 2605リリース。デスクトップフローに「Run Power App」アクション（プレビュー）が追加され、フローと連携するPower Appの直接起動が可能に。さらにバージョン比較機能が導入された。
* **2026-04-16**: Build 2604リリース。Webhookベースのコネクタ実行がサポートされ、承認応答などのイベントを待機可能になった。Self-healing機能が「ウィンドウが見つからない」エラーにも対応。
* **2026-03-05**: Build 2603リリース。AIを利用してUI要素が見つからない場合のエラーを自動修復する「Self-healing」機能（プレビュー）や、非アテンド型実行のビデオログ機能が追加。
* **2025-12-18**: デスクトップフローのアクションとして「SAP GUIのテーブルを操作する」がGA（一般提供開始）。SAPの自動化機能が大幅に強化。
* **2025-11-06**: クラウドフローデザイナーにブックマーク機能と複数フローの同時編集機能が追加され、大規模なフローの開発効率が向上。
* **2025-10-21**: プロセスマイニング機能において、プロセスの比較機能と根本原因分析の自動化機能がプレビューとして追加。

(出典: [Power Automate Release Notes](https://learn.microsoft.com/en-us/power-platform/released-versions/power-automate) / [What's new in Power Automate](https://learn.microsoft.com/en-us/power-automate/whats-new))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | UiPath | Zapier | Workato | Make |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 連携アプリ数 | ◎<br><small>1000+</small> | ◯<br><small>数百+</small> | ◎<br><small>8500+</small> | ◎<br><small>1000+</small> | ◎<br><small>1500+</small> |
| **カテゴリ特定** | RPA機能 | ◎<br><small>標準搭載</small> | ◎<br><small>業界最高峰</small> | ×<br><small>なし</small> | △<br><small>一部自動化可</small> | ×<br><small>なし</small> |
| **カテゴリ特定** | AIエージェント連携 | ◎<br><small>生成アクション・ローカルLLM</small> | ◎<br><small>高度な自律実行</small> | ◎<br><small>Zapier Agents/MCP</small> | ◎<br><small>Agent Studio</small> | ◎<br><small>Make AI Agents</small> |
| **エンタープライズ** | ガバナンス | ◎<br><small>M365統合</small> | ◎<br><small>高度な統制</small> | △<br><small>Enterpriseのみ</small> | ◎<br><small>強力</small> | △<br><small>Enterpriseのみ</small> |
| **非機能要件** | 日本語対応 | ◎<br><small>完全対応</small> | ◎<br><small>完全対応</small> | △<br><small>一部のみ</small> | ◯<br><small>UI対応</small> | △<br><small>一部のみ</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール** | M365完全統合のiPaaS+RPAハイブリッド。 | Microsoft製品との親和性、コストパフォーマンス、ローコードとAIの融合。 | 複雑なRPA処理や大規模な例外処理はUiPathに劣る場合がある。 | Microsoft 365中心の業務環境で、デスクトップとクラウド両方の自動化を低コストで実現したい場合。 |
| **UiPath** | RPA市場のリーダー。高度なAIエージェント機能と統制。 | 圧倒的なデスクトップ操作の安定性と機能の網羅性、日本語サポート。 | ライセンスが高額。習得難易度がやや高い。 | 大規模で複雑、かつミッションクリティカルな業務プロセスやエージェント自動化を全社展開する場合。 |
| **Zapier** | 手軽なSaaS連携ツールの代表格。AIエージェント統合も強力。 | 8,500以上の圧倒的な連携サービス数、直感的なUI、MCP等最新AI連携の速さ。 | RPA機能がない。複雑なエンタープライズ要件や高度な条件分岐には不向き。 | クラウドサービス間のデータ連携やAIエージェント構築を、非エンジニア主導で素早く安価に実現したい場合。 |
| **Workato** | セキュリティ重視のエンタープライズiPaaS。 | IT部門と業務部門の協業を促す機能、強力なセキュリティとガバナンス機能(SCIM 2.0等)。 | 導入コストが高い。学習コストが必要。 | 大企業で、セキュリティを担保しながら全社的なSaaS連携基盤やAIエージェント(Genies)を構築したい場合。 |
| **Make** | 視覚的で柔軟なワークフロー自動化ツール。 | 複雑なデータ処理や分岐を直感的に構築可能。ネイティブなAIエージェント機能。 | RPA機能がない。Zapierと比較すると学習コストがやや高い。 | 複雑なAPI連携やAIエージェントを、エンジニアと非エンジニアが協力して柔軟に構築したい場合。 |

## **18. 総評**

* **総合的な評価**:
  Microsoft Power Automateは、Microsoft 365エコシステムの中心に位置する自動化プラットフォームとして、比類のない利便性とコストパフォーマンスを提供しています。クラウドAPI連携（DPA）とデスクトップ操作（RPA）を単一のツールでカバーし、さらにAI（生成アクション、AI Builder、Self-healing、ローカルLLM連携）による支援が強力に組み込まれている点は、他ツールに対する大きなアドバンテージです。
* **推奨されるチームやプロジェクト**:
  Microsoft 365を利用しているすべての企業。特に、日常的な業務効率化を目指す個人から、部門間のプロセス連携を自動化したいチーム、レガシーシステムを含む全社的なDXを推進するIT部門まで幅広く推奨されます。
* **選択時のポイント**:
  組織がMicrosoft製品（Teams, SharePoint, Outlook等）をメインで使用している場合、Power Automateは間違いなく第一の選択肢です。逆に、Microsoft製品への依存度が低く、多種多様なSaaS連携が主目的であればZapierやWorkatoが、高度で複雑なRPA処理が必須であればUiPathが有力な比較対象となります。
