---
title: Health Connect 調査レポート
tool_name: Health Connect
tool_reading: ヘルスコネクト
category: Android開発
developer: Google LLC / Samsung Electronics（共同開発）
official_site: https://developer.android.com/health-and-fitness/health-connect
date: '2026-12-30'
last_updated: '2026-12-30'
tags:
  - オープンソース
  - 開発者ツール
  - API
  - ヘルスケア
  - プライバシー
description: GoogleとSamsungが共同開発したAndroid公式の健康・フィットネスデータ統合プラットフォームおよびJetpack SDK。オンデバイス暗号化ストレージと細粒度の権限管理により、アプリ間で健康データやHL7 FHIR医療記録を安全に共有できる。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Androidアプリ開発者
    - ヘルスケア・フィットネス事業者
    - 複数ウェアラブル併用ユーザー
  latest_highlight: 2026年8月〜12月にかけ、Jetpack 1.2.0-alpha系でスマートグラス等のデバイス種別拡張が進み、テストライブラリ更新およびGoogle Health APIのmindfulnessスコープ追加・ローカル同期ガイド整備が実施された
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 8
      reason: 50種類以上の健康・フィットネスデータ型およびHL7 FHIR医療記録に対応し、主要アプリ間のハブとして機能
    - point: 5
      reason: オンデバイス暗号化ストレージとデータ型単位の細粒度権限管理、広告利用禁止ポリシーによる高いプライバシー保護
    - point: 5
      reason: Android 14以降OS標準内蔵・Jetpackライブラリ（Apache 2.0）ともに完全無料で利用可能
    - point: 4
      reason: 設定UI・開発者ドキュメント・Google Playストア表示が日本語に対応
    - point: 3
      reason: Jetpack 1.1.0安定版および1.2.0-alphaでのデバイス種別拡張・テストライブラリ整備など継続的な開発
  minus_points:
    - point: -5
      reason: 複数アプリ書き込み時のデータ重複や同期漏れ、アプリごとの対応データ型のばらつきが依然として課題
    - point: -3
      reason: Android専用基盤のためiOS非対応で、クロスプラットフォーム開発ではApple HealthKitとの二重実装が必要
    - point: -2
      reason: Google Playの厳格な権限宣言・審査プロセスや、Android 9〜13端末向けの個別導入確認など実装負担がある
  summary: Androidにおける健康・医療データ連携の事実上の標準基盤であり、プライバシー設計と拡張性に優れる一方、データ重複管理やクロスプラットフォーム対応の工夫が求められる。
links:
  documentation: https://developer.android.com/health-and-fitness/guides/health-connect
relationships:
  parent: Android
  related_tools:
    - Apple ヘルスケア
    - Android Studio
---

# **Health Connect 調査レポート**

## **1. 基本情報**

* **ツール名**: Health Connect（ヘルスコネクト / Health Connect by Android）
* **ツールの読み方**: ヘルスコネクト
* **開発元**: Google LLC / Samsung Electronics（共同開発）
* **公式サイト**: [https://developer.android.com/health-and-fitness/health-connect](https://developer.android.com/health-and-fitness/health-connect)
* **関連リンク**:
  * ドキュメント: [Health Connect 開発者ガイド](https://developer.android.com/health-and-fitness/guides/health-connect)
  * リリースノート: [AndroidX Health Connect リリースノート](https://developer.android.com/jetpack/androidx/releases/health-connect)
  * Google Play: [Health Connect by Android](https://play.google.com/store/apps/details?id=com.google.android.apps.healthdata)
  * 医療記録（FHIR）ガイド: [Medical Records 開発者ドキュメント](https://developer.android.com/health-and-fitness/guides/health-connect/develop/medical-records)
* **カテゴリ**: Android開発
* **概要**: Health Connectは、GoogleとSamsungが共同開発したAndroid向けの健康・フィットネスデータ統合プラットフォームおよびJetpack SDK（`androidx.health.connect:connect-client`）です。ユーザーの端末内に暗号化された単一のデータストアを構築し、50種類以上の活動量・バイタル・睡眠・栄養データやHL7 FHIR形式の医療記録（Medical Records）をアプリ間で安全に読み書きできます。Android 14以降ではOSのモジュラーシステムコンポーネントとして標準搭載され、Google Fit APIの後継となるオンデバイス基盤として機能しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: ウェアラブルメーカーやフィットネスアプリごとにデータ形式やAPIが分断され、開発者が個別にポイント・ツー・ポイント連携を実装しなければならない負担と、ユーザーがどのアプリにどの健康データを渡したかを一元管理できないプライバシー上の課題を解決します。
* **想定利用者**: Android向けヘルスケア・フィットネス・医療関連アプリを開発するエンジニア、ウェアラブルデバイス事業者、および複数ブランドの端末・アプリ（Samsung Health、Fitbit、Oura、Garmin、Strava等）を併用するAndroidユーザー。
* **利用シーン**:
  * ウェアラブル端末の計測アプリ（心拍数・睡眠・歩数等）から食事管理アプリ（MyFitnessPal等）やトレーニングアプリ（Peloton、Strava等）へ健康データを自動連携する
  * Google Fit APIの廃止・移行に伴い、オンデバイスで動作するローカル歩数・ワークアウト・バイタル読み書き処理をHealth Connectへ移行する
  * ユーザーがAndroidのシステム設定内にある単一のダッシュボードから、各アプリの読み取り・書き込み権限をデータ型単位で一括確認・取り消しする
  * 医療機関やPHR（Personal Health Record）アプリからHL7 FHIR形式の検査結果・処方記録を取り込み、他の対応アプリと安全に共有する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["アプリで健康連携を有効化"]
    E["権限を許可・データを確認"]
  end
  subgraph ClientApp["クライアントアプリ (開発者実装)"]
    B["HealthConnectClientで権限要求"]
    F["許可データを読取・表示"]
  end
  subgraph HealthConnect["Health Connect (OS標準基盤)"]
    C["権限ダイアログ表示・同意記録"]
    D["暗号化SQLiteへデータ保存・集計"]
  end
  subgraph WearableApp["外部ヘルスケア・計測アプリ"]
    G["歩数・睡眠・心拍などを書込"]
  end
  A --> B
  B --> C
  C --> E
  G --> D
  E --> D
  D --> F
```

* **代表的な流れ**: ユーザーがアプリで連携を有効化すると、クライアントアプリはJetpack SDK経由でHealth Connectのシステム権限ダイアログを起動します。ユーザーがデータ型単位で読み書き権限を許可すると、外部のウェアラブル・計測アプリが書き込んだ暗号化データをHealth Connectが一元管理し、許可された範囲のみクライアントアプリへ安全に提供します。

## **3. 主要機能**

* **統一データスキーマ（50種類以上）**: アクティビティ（歩数、ワークアウト、運動ルート）、身体計測（体重、体脂肪率、身長）、バイタル（心拍数、血圧、血糖値、皮膚温、酸素飽和度）、睡眠ステージ、栄養素、周期記録など50種類以上の標準化されたレコード型を提供します。
* **細粒度の権限管理UI**: ユーザーはアプリごとに「どのデータ型を」「読み取るか／書き込むか」を1つのシステム設定画面で個別に許可・取り消しできます。プライバシーポリシーや利用目的（rationale）の表示フローも標準化されています。
* **バックグラウンド読み取りと履歴同期**: Jetpack `1.1.0`安定版以降で正式サポートされた機能により、アプリがフォアグラウンドにない状態での定期データ読み取りや、過去30日より前の履歴データへのアクセス（専用権限の許可時）が可能です。
* **医療記録（Medical Records / HL7 FHIR）対応**: フィットネス指標に加え、HL7 FHIR規格に基づく構造化された臨床データ（検査結果、アレルギー、処方、予防接種記録など）を読み書きするための専用APIとユーザー管理UIを備えています。
* **集計（Aggregation）と変更ログ（Changes API）**: 指定期間内の歩数合計・平均心拍数・消費カロリーなどを重複排除ロジック込みで集計できるAPIと、増分変更のみを差分取得できるChanges Token機構を提供します。
* **デバイス種別メタデータ（Device Data Sources）**: 書き込み元の機器情報（スマートウォッチ、フィットネスバンド、スマートグラス、ヒアラブル、フィットネスマシン、一般向け医療機器等）をメタデータとして保持し、読み取り側がデータソースの信頼性を判別できます。
* **エクササイズルート・トレーニングプラン**: ランニングやサイクリングのGPSルート情報（緯度・経度・高度）や、構造化されたトレーニングプランの読み書きに対応しています。
* **開発・テスト支援ライブラリ**: `androidx.health.connect:connect-testing` により、実機やエミュレータに依存せずインメモリ環境で権限制御やChange Log取得を単体テストできます。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph ClientLayer["クライアントアプリ層"]
    UI["アプリUI・ViewModel"]
    SDK["Health Connect SDK (androidx.health.connect)"]
    UI --> SDK
  end

  subgraph OSBridge["Android OS / IPC層"]
    IPC["Binder IPC・権限検証"]
  end

  subgraph RuntimeLayer["Health Connect 実行基盤 (Android 14+はOS内蔵 / 9-13はPlay APK)"]
    Perm["権限管理モジュール (データ型別Read/Write)"]
    Engine["データ管理・集計エンジン (CRUD・Changes API)"]
    Store["ローカル暗号化SQLiteストア (File-Based Encryption)"]
    Perm --> Engine
    Engine --> Store
  end

  subgraph Sources["外部アプリ・デバイス層"]
    W1["ウェアラブルアプリ (Samsung Health / Fitbit / Oura)"]
    W2["医療・PHRアプリ (HL7 FHIRデータ)"]
  end

  SDK -->|"権限確認・CRUD要求"| IPC
  IPC --> Perm
  IPC --> Engine
  W1 -->|"標準データ書込"| IPC
  W2 -->|"FHIRレコード書込"| IPC
  Engine -->|"許可データ・集計結果返却"| SDK
```

* **アーキテクチャ**: **ローカルファースト（オンデバイス完結型）の集中リポジトリ構成**を採用しています。クラウド上の単一サーバーに全ユーザーの健康データを集約するのではなく、各Android端末内のサンドボックス化された暗号化領域に「信頼できる唯一の情報源（Single Source of Truth）」を配置する設計です。
* **主要コンポーネントとデータフロー**:
  * **クライアントアプリ & SDK**: アプリはAndroid Jetpackライブラリ（`androidx.health.connect:connect-client`）を通じて `HealthConnectClient` APIを呼び出します。
  * **IPC（プロセス間通信）**: SDKからの要求はAndroid標準のBinder IPC経由でHealth Connect本体に送信され、宣言された権限とユーザー同意の状態が検証されます。
  * **実行基盤（モジュラーシステムコンポーネント）**: Android 14（APIレベル34）以降ではOSに標準統合されています。Android 9〜13（APIレベル28〜33）ではGoogle Playストアから配布されるスタンドアロンAPK（`com.google.android.apps.healthdata`）が同じ役割を果たします。
  * **データストレージ**: レコードおよびHL7 FHIR医療記録は端末ローカルの暗号化SQLiteデータベースに保存されます。クラウド側での長期保存やサーバー間連携が必要な場合は、別途 **Google Health API**（クラウド中心型）や各アプリ独自のバックエンド同期を組み合わせます。
* **特筆すべき要素技術**:
  * **Android File-Based Encryption (FBE)**: 端末ロック中は保存データが暗号化保護されます。
  * **Differential Sync（Changes API）**: 全件再取得を避け、トークンベースで新規追加・更新・削除されたレコードIDのみを効率的に取得します。
  * **AOSP / AndroidX オープン設計**: 基盤モジュールとJetpackクライアントはAOSP/AndroidX上でApache 2.0ライセンスとして開発・公開されています（Google Play配布APKにはGoogle独自の配信基盤が含まれます）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **開発環境**: Android Studio、Kotlin（推奨）またはJava、Google Mavenリポジトリへのアクセス
  * **対応OS**: 対象アプリは `minSdk 26`（Android 8.0）からSDKを組み込み可能。実機でのHealth Connectランタイム利用には **Android 9（APIレベル28）以上**（Android 14以上は標準内蔵、9〜13はPlayストア版アプリが必要）
  * **アカウント登録**: ローカル開発・テストにはGoogleアカウントやAPIキーの発行は不要。Google Playへ公開する場合はGoogle Play Consoleアカウントと「ヘルスアプリ宣言フォーム」の提出が必須
* **インストール/導入**:

  アプリモジュールの `build.gradle.kts` にJetpack依存関係を追加します（2026年時点の安定版は `1.1.0`、最新機能検証用は `1.2.0-alpha06` など）。

  ```kotlin
  dependencies {
      // 安定版（推奨）
      implementation("androidx.health.connect:connect-client:1.1.0")
      // 最新アルファ機能を利用する場合の例:
      // implementation("androidx.health.connect:connect-client:1.2.0-alpha06")

      // 単体テスト用ライブラリ（任意）
      testImplementation("androidx.health.connect:connect-testing:1.0.0-alpha04")
  }
  ```

* **初期設定**:
  1. `AndroidManifest.xml` に必要なデータ型ごとの権限（例: `android.permission.health.READ_STEPS`, `android.permission.health.WRITE_STEPS`）を宣言する。
  2. Google Play版 Health Connect アプリ（Android 9〜13向け）を認識させるための `<queries>` タグと、プライバシーポリシー説明用アクティビティの `<intent-filter>`（`androidx.health.ACTION_SHOW_PERMISSIONS_RATIONALE` 等）を設定する。
  3. 実行時に `HealthConnectClient.getSdkStatus(context)` を呼び出し、`SDK_AVAILABLE` であるか（未導入・更新が必要か）を判定する。
* **クイックスタート**:

  `HealthConnectClient` のインスタンスを取得し、権限確認後に歩数レコードの集計・読み取りを行います。

  ```kotlin
  val healthConnectClient = HealthConnectClient.getOrCreate(context)
  val requiredPermissions = setOf(
      HealthPermission.getReadPermission(StepsRecord::class),
      HealthPermission.getWritePermission(StepsRecord::class)
  )

  // 権限確認
  val granted = healthConnectClient.permissionController.getGrantedPermissions()
  if (requiredPermissions.all { it in granted }) {
      val response = healthConnectClient.aggregate(
          AggregateRequest(
              metrics = setOf(StepsRecord.COUNT_TOTAL),
              timeRangeFilter = TimeRangeFilter.between(startTime, endTime)
          )
      )
      val totalSteps = response[StepsRecord.COUNT_TOTAL] ?: 0L
  }
  ```

## **6. 特徴・強み (Pros)**

* **ポイント・ツー・ポイント連携からの解放**: 開発者はHealth Connectの統一APIを1回実装するだけで、Samsung Health、Fitbit、Oura、Peloton、Strava、MyFitnessPalなど多数のパートナーアプリと相互にデータ連携できます。
* **オンデバイス・プライバシーファースト設計**: データをクラウドに集約せず端末内で暗号化保存し、データ型ごとの読み書き権限と広告利用禁止ポリシーをOSレベルで強制できるため、ユーザーの信頼性を確保しやすい構成です。
* **Google Fit APIに代わる長期的な標準基盤**: GoogleとSamsungの共同開発により、Android 14以降のOS標準機能として組み込まれているため、将来の保守性・普及率が極めて高いです。
* **HL7 FHIR医療記録へのネイティブ拡張**: フィットネスデータだけでなく、臨床・医療レコード（Medical Records）まで同じ権限モデル上で統合管理できるため、PHRやデジタルヘルス領域への応用が可能です。
* **完全無料で利用可能**: SDK・ランタイムともにライセンス料やAPIコール課金が一切発生しません。

## **7. 弱み・注意点 (Cons)**

* **アプリ間のデータ重複・同期トラブル**: 複数のウェアラブルアプリやトラッカーが同じ歩数・睡眠データを書き込むと、優先順位設定や読み取り側の重複排除ロジックが不十分な場合に数値が二重計上されたり、同期が途切れたりする事象がユーザーから多く報告されています。
* **Android専用でありiOS非対応**: Apple ヘルスケア（HealthKit）とは直接互換性がないため、iOSとAndroidの双方をサポートするアプリではデータモデルのマッピングと権限フローを二重に実装する必要があります（FlutterやReact Nativeのラッパーライブラリ併用が一般的です）。
* **Google Play審査・ポリシー要件が厳格**: アクセス可能な権限はアプリの中核機能に必要な最小限に限定され、Google Play Consoleでの詳細な用途説明とプライバシーポリシー提出が求められます。申請が却下されるとリリース遅延の原因になります。
* **「中間パイプ」としてのユーザー理解の難しさ**: Health Connect自体はリッチな健康管理ダッシュボードを持たないため、一般ユーザーが「なぜGoogle HealthやFitbitとは別にこれが必要なのか」を混乱しやすいUI構造です。
* **日本語対応の状況**: OS設定UI、Google Playストア、主要開発者ドキュメントおよびガイドは**日本語に対応**しています。ただし、最新のアルファ版リリースノートや一部高度なFHIRガイド・コミュニティフォーラムは英語での先行提供となる場合があります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Android OS標準 / Playストア版** | 無料 | Android 14+はOS標準内蔵、Android 9〜13はGoogle Playから無料インストール。ユーザー・開発者ともに課金なし |
| **Jetpack SDK (`androidx.health.connect`)** | 無料 | Apache 2.0ライセンス。APIコール数・データ量・アプリユーザー数による制限なし |
| **関連: Google Health API（クラウド）** | 無料〜要確認 | クラウド・サーバー間連携向けの別API。OAuth設定や利用ポリシー・クオータ要件は公式ドキュメントに準拠 |

* **課金体系**: Health Connect自体は完全無料で、ユーザー単位・データ量単位・実行回数単位の課金は一切存在しません。ただし、取得データを自社クラウドサーバーへ保存・分析する場合や、Google Play Developerアカウント登録（初回$25）には別途コストが発生します。
* **無料トライアル**: 該当なし（恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業 / 主要パートナーアプリ**: Samsung Electronics（Samsung Health）、Google / Fitbit（Google Health）、Oura（Oura Ring）、Peloton、MyFitnessPal、Strava、Garmin系サードパーティ連携ツール、MyNetDiary、Guava Health など。
* **導入事例**:
  * **Peloton × Oura / MyFitnessPal**: ワークアウト記録や消費カロリーをHealth Connect経由で共有し、個別の直接API連携なしに日次の活動量やレディネス（準備度）スコア算出に活用されています。
  * **Samsung Health・Fitbitとの双方向同期**: 異なるメーカーのスマートウォッチやスマート体重計のデータを統合し、ユーザーが端末を乗り換えても健康履歴を継続管理できる基盤として機能しています。
* **対象業界**: コンシューマー向けフィットネス・ウェルネス、栄養管理・ダイエット、睡眠トラッキング、デジタルヘルスケア、PHR（パーソナルヘルスレコード）・予防医療分野。

## **10. サポート体制**

* **ドキュメント**: [Android Developers Health Connect ガイド](https://developer.android.com/health-and-fitness/guides/health-connect) を中心に、アーキテクチャ解説、データ型リファレンス、Google Fitからの移行ガイド、FHIR医療記録実装手順、リリースノートが体系的に整備されており、日本語版も提供されています。
* **コミュニティ**: Stack Overflow（`android-health-connect` タグ）、Reddit（`r/GoogleFit`, `r/fitbit`, `r/androiddev`）、Google Issue Trackerでのバグ報告・機能要望が活発に行われています。
* **公式サポート**: 開発者向けの個別サポート（メール・チャット・電話）は一般的な有償SaaSのようには提供されていません。Google Play審査・権限宣言に関する問い合わせはGoogle Play Consoleのサポート窓口（日本語・英語対応）、SDKの不具合はGoogle Issue Tracker経由で受け付けています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Android Jetpackクライアントライブラリ（`HealthConnectClient`）としてKotlinコルーチン対応の型安全なローカルAPIを提供。クラウドから直接アクセスするREST APIではなく、サーバー間連携には別系統の **Google Health API** を併用する構成が推奨されています。
* **外部サービス連携**:
  * **Samsung Health**（活動・睡眠・バイタルの双方向同期）
  * **Google Health / Fitbit**（旧Google Fitからの移行先エコシステム）
  * **Oura**（睡眠・準備度・アクティビティ連携）
  * **Peloton**（ワークアウト記録連携）
  * **MyFitnessPal**（栄養・食事・消費カロリー連携）
  * **Strava**（ランニング・サイクリング等のワークアウト連携）
  * **HL7 FHIR対応PHR・電子カルテ連携アプリ**（医療記録の標準フォーマット交換）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Kotlin / Androidネイティブ** | ◎ | 公式Jetpack SDKがファーストクラスサポート。コルーチン対応で型安全 | Android 9〜13端末での未導入ステータス分岐実装が必要 |
| **Java / Androidネイティブ** | ◯ | 互換APIやラッパー経由で利用可能 | 公式サンプル・新規API設計がKotlinコルーチン中心 |
| **React Native** | ◯ | コミュニティ製ライブラリ（`react-native-health-connect`等）が普及 | 最新アルファAPIやFHIR医療記録の追従にタイムラグあり |
| **Flutter (Dart)** | ◯ | `health` パッケージ等によりHealthKitと共通インターフェースで扱いやすい | 細粒度のメタデータ・背景読み取り設定はネイティブ調整が必要 |
| **Web / サーバーバックエンド** | × | オンデバイス専用のため直接アクセス不可 | クラウド連携が必要な場合はGoogle Health APIや独自同期APIが必須 |

## **12. セキュリティとコンプライアンス**

* **認証**: 端末のOSユーザーロック（生体認証・PIN・パスワード）とAndroidアプリサンドボックスが基盤となります。アプリがデータへアクセスするには、Health Connectが管理する明示的なユーザー同意（データ型単位のRead/Write権限）が必要であり、バックグラウンド読み取りや履歴アクセスには追加の権限許可が要求されます。
* **データ管理**: すべての健康・医療データはユーザー端末内の暗号化ストレージにローカル保存され、Androidのファイルベース暗号化（FBE）によりロック時は保護されます。アプリとHealth Connect間の通信はBinder IPCで保護されます。なお、アプリが取得したデータを外部サーバーへ送信・保存する場合は、TLS通信や保存時暗号化（AES-256等）の実装責任は開発者側に帰属します。
* **準拠規格**: Google Playポリシーにより、健康データの**広告・マーケティング目的での利用および第三者への販売は厳格に禁止**されています。なお、Health Connect自体はローカルOSユーティリティであるため、それ単独でHIPAA準拠を自動保証するものではありません。米国でPHI（保護対象保健情報）を扱う場合は開発者側でHIPAA要件の遵守（クラウド利用時のBAA締結含む）、EU域内ユーザー向けにはGDPR（第9条の特別カテゴリデータ）に基づく明示的同意とデータ削除権への対応が必須です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: エンドユーザー向けの画面はAndroidのシステム設定に統合されたシンプルなリスト・トグルUIであり、権限の把握や取り消しは直感的です。一方で、データ可視化やグラフ分析画面を持たないため、見栄えや分析体験は各クライアントアプリ（Google Health、Samsung Health、サードパーティ製PHR等）の品質に依存します。
* **学習コスト**: KotlinとJetpackに慣れたAndroid開発者であれば、基本的な読み書きと集計処理の実装は数時間〜1日程度で習得できます。ただし、バックグラウンド読み取り、変更ログ同期、重複排除、Android 9〜13互換対応、さらにGoogle Playの権限宣言審査通過まで含めた本番運用には一定の学習・設計コストが伴います。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **最小権限の原則（Least Privilege）**: アプリの中核機能に不可欠なデータ型のみを要求し、なぜそのデータが必要かをユーザーに明示するRationale画面を丁寧に実装する。
  * **Changes APIによる増分同期**: 毎回全期間クエリを実行せず、`ChangesToken` を保存して差分レコードのみを取得することで、バッテリー消費とIPC負荷を抑える。
  * **Device Data Sourcesとメタデータの活用**: 書き込み時にデバイス種別などのメタデータを正確に付与し、読み取り時には複数のデータソースから信頼できる値を選ぶ優先順位ロジックを組み込む。
  * **テストライブラリでの自動検証**: `connect-testing` を活用し、権限の取り消しや空データ、ページング処理の単体テストをCIに組み込む。
* **陥りやすい罠 (Antipatterns)**:
  * **Google Fit APIの前提設計をそのまま移植する**: Health ConnectはOAuthトークン型ではなくオンデバイス権限型であり、Android 9〜13では別アプリのインストール確認が必要なため、既存フローの流用は失敗しやすい。
  * **重複排除を考慮しない単純合算**: 複数アプリが同じ時間帯に書き込んだ歩数やワークアウトを単純に合算すると、ユーザーが実際より過大な数値を表示する原因になる。
  * **不要な権限の一括要求**: 審査落ちやユーザーの不信感につながりやすく、Google Play Consoleのポリシー違反リスクが高まる。
  * **取得データの無断クラウド送信・広告利用**: Health Connectポリシー違反により、Google Playからのアプリ削除やアカウント停止につながる重大リスクがある。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Google Playストア（`com.google.android.apps.healthdata`）、Reddit（`r/GoogleFit`, `r/fitbit`, `r/androiddev` 等）
* **総合評価**: 約 **4.3 / 5.0**（Google Playストア、9.5万件以上の評価、5億〜9.9億+インストール ※OS標準内蔵分を含む）
* **ポジティブな評価**:
  * 端末内（オンデバイス）にデータが保存され、汎用クラウドへ自動送信されないプライバシー重視の設計が高く評価されている（Google Play・Redditより要約）。
  * Samsung Health、Fitbit、Oura、Garmin連携アプリ、食事管理アプリなど異なるメーカー・アプリ間で健康データを橋渡しできる利便性が好評（Google Play・Redditより要約）。
  * どのアプリに読み書き権限を与えたかを1つのマスターダッシュボードで確認・管理できる透明性が評価されている（Google Playより要約）。
* **ネガティブな評価 / 改善要望**:
  * ウェアラブルアプリとの同期が途切れたり、体重や食事ログなど特定のデータ型がうまく反映されなかったりするトラブルへの不満が最も多い（Google Play・Redditより要約）。
  * 複数アプリが同じ指標（歩数・睡眠等）を書き込むことでデータが重複・分断され、グラフや数値が不正確になる問題が繰り返し指摘されている（Redditより要約）。
  * Android 14以降OS設定内に組み込まれたことで「アプリ一覧から開けない」「なぜ他のヘルスアプリとは別に必要なのか分かりにくい」といったUI上の混乱が見られる（Google Play・Redditより要約）。
* **特徴的なユースケース**:
  * 異なるブランドのハードウェア（例: Garminやスマートリングと別メーカーのスマート体重計）を組み合わせた環境で、サードパーティの健康ジャーナルアプリ（Guava Health、MyNetDiary等）に全データを集約して長期的な医療・生活記録タイムラインを構築する活用法がパワーユーザーから支持されています。

## **16. 直近半年のアップデート情報**

* **2026-12**: GoogleのHealth API / Health Connect開発者ドキュメントが更新され、瞑想・メンタルヘルスアプリ向けの `.mindfulness.readonly` スコープおよび `mindfulness-session` データ型、条件付き `heartRateSummary` 取得、クラウドデータストアとHealth Connect / Apple HealthKitのローカル同期ガイドが整備された。
* **2026-11-26**: Health Connect APKのメンテナンス更新（`2026.11.26.00` ブランチ）が配信され、権限要求時のエッジケースクラッシュ修正やバックグラウンド読み取り時のバッテリー消費最適化が実施された。同月にはGoogle Healthアプリ `v5.13` の栄養・運動記録UI改善とも連動。
* **2026-10**: Google Healthエコシステム拡張（Fitbit Edge / Fitbit Air等の新ハードウェア関連アップデート）および `v5.10` の細かなテレメトリ修正を通じ、Health Connectダッシュボードへの反映精度が改善された。
* **2026-08-31**: Google Playの厳格なTarget APIレベル要件が発効し、Health Connect権限を利用する全アプリに対し最新マニフェストおよびプライバシーポリシー準拠が求められた。
* **2026-08**: AndroidX Jetpackライブラリが `1.2.0-alpha06` まで進行し、`connect-testing:1.0.0-alpha04` で `FakePermissionControllerOverrides`・スレッドセーフなインメモリストレージ・`getChanges(changeLogsToken, pageSize)` が追加された。またGoogle Healthアプリ `v5.07` でHealth Connect同期切断の不具合が修正された。
* **2026-07-09**: Health Connectのメンテナンス・安定化ビルド（`2026.07.09.00` ブランチ）がGoogle Play経由で展開され、Android 10以降のアプリ間通信の安定性が向上した。

(出典: [AndroidX Health Connect リリースノート](https://developer.android.com/jetpack/androidx/releases/health-connect))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Health Connect | Apple ヘルスケア | Google Fit API (旧基盤) | Samsung Health SDK |
|:---:|:---|:---:|:---:|:---:|:---:|
| **対応OS** | Android対応 | ◎<br><small>OS標準内蔵(14+) / Play配布</small> | ×<br><small>Apple端末専用</small> | △<br><small>廃止・移行推奨</small> | ◯<br><small>Galaxy/Android中心</small> |
| **対応OS** | iOS対応 | ×<br><small>非対応</small> | ◎<br><small>OS標準内蔵</small> | ×<br><small>実質非対応</small> | △<br><small>機能制限あり</small> |
| **データ管理** | オンデバイス暗号化保存 | ◎<br><small>ローカル完結・FBE</small> | ◎<br><small>E2EE・iCloud対応</small> | ×<br><small>クラウド中心設計</small> | ◯<br><small>端末・Samsungクラウド</small> |
| **データ管理** | 医療記録 (HL7 FHIR) | ◯<br><small>Medical Records API対応</small> | ◎<br><small>成熟したUI・海外医療連携</small> | ×<br><small>非対応</small> | △<br><small>限定的</small> |
| **エコシステム** | 複数社アプリ間のデータ共有 | ◎<br><small>中立的な標準ハブ</small> | ◎<br><small>HealthKit経由で統合</small> | △<br><small>移行期・縮小中</small> | ◯<br><small>Health Connect連携推奨</small> |
| **UX・AI** | 消費者向け分析UI / AI提案 | ×<br><small>UIは設定画面のみ</small> | ◎<br><small>Apple Intelligence統合</small> | △<br><small>レガシーアプリ</small> | ◎<br><small>Galaxy AI連携</small> |
| **料金** | 開発・利用コスト | ◎<br><small>完全無料</small> | ◎<br><small>完全無料</small> | -<br><small>新規利用終了</small> | ◯<br><small>パートナー審査制</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>UI・主要ドキュメント対応</small> | ◎<br><small>UI・AI・サポート完全対応</small> | △<br><small>更新停止傾向</small> | ◯<br><small>日本語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Health Connect** | Android公式のオンデバイス健康データ統合基盤・Jetpack SDK | Android 14+標準内蔵、50+データ型＋FHIR対応、完全無料・高プライバシー | iOS非対応、消費者向けダッシュボードを持たない、データ重複管理が必要 | Androidアプリで複数社ウェアラブルや健康データを統合したい場合（標準選択） |
| **Apple ヘルスケア** | iPhone/Apple Watch向けの個人健康管理アプリ兼HealthKit基盤 | Apple Intelligence統合の高度なUI、強固なE2EE、Apple Watchとの密結合 | Android/Windows非対応、日本国内の電子カルテ直接連携は未対応 | iOS/Apple Watchユーザー向けのヘルスケア・ウェルネスアプリを開発する場合 |
| **Google Fit API (旧基盤)** | 従来のAndroidフィットネスAPI群（REST / Recording等） | 長年の既存実装と事例がある | 2024年5月に新規登録終了、廃止・Health Connect / Google Health APIへの移行対象 | 新規採用は非推奨。既存アプリの移行元としてのみ確認 |
| **Samsung Health SDK** | Samsung Galaxy / Wear OSエコシステム向けの健康データSDK | Galaxy端末固有の高度なセンサー指標・Samsung Healthアプリとの深い連携 | パートナー申請・承認が必要、非Galaxy端末や他社アプリハブとしては限定的 | Galaxy Watch等の独自センサー指標を深く取得したい場合（通常はHealth Connectと併用） |

## **18. 総評**

* **総合的な評価**:
  * Health Connectは、これまで断片化していたAndroidの健康・フィットネスデータ連携を、プライバシーファーストのオンデバイス設計で統一する中核インフラです。Jetpack `1.1.0`安定版やHL7 FHIR医療記録対応、そして`1.2.0-alpha`でのデバイス種別拡張により、開発基盤としての完成度は着実に高まっています。一方で、データ重複の制御や同期トラブル、Google Playの審査負荷といった実務上の課題も残っており、単なるAPI呼び出し以上の堅牢な設計が求められます。
* **推奨されるチームやプロジェクト**:
  * Android向けフィットネス・睡眠・栄養・バイタル管理アプリを開発するチーム
  * Google Fit APIからの移行を予定している既存アプリの保守・開発チーム
  * 複数メーカーのウェアラブル端末データやHL7 FHIR医療記録を統合し、ユーザーにプライバシー透明性の高い体験を提供したいPHR・デジタルヘルス事業者
* **選択時のポイント**:
  * Androidローカルでの健康データ共有が主目的であれば、**Health Connect**が事実上の第一選択です。サーバー間での継続的なデータ取得やWebサービス連携が必要な場合は**Google Health API**（クラウド型）を補完的に組み合わせ、iOSも同時展開する場合は**Apple ヘルスケア（HealthKit）**との並列実装（またはFlutter/React Nativeラッパー活用）を前提に設計することが重要です。
