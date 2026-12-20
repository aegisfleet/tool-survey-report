---
title: bdzbridge (RecBridge) 調査レポート
tool_name: bdzbridge
tool_reading: ビーディーゼットブリッジ / レックブリッジ
category: メディアクライアント
developer: hiroaki0923
official_site: https://github.com/hiroaki0923/bdzbridge
date: '2026-12-20'
last_updated: '2026-12-20'
tags:
  - オープンソース
  - 自動化
  - API
  - Python
  - Swift
description: Sony BDZ レコーダーおよび USB HDD 録画対応 BRAVIA 向けの、LAN 内完結型番組表・録画予約ブリッジ（iOS アプリ RecBridge + FastAPI サーバー + PWA + Android TV ヘルパー）。2027年3月に終了する Video & TV SideView の代替として機能する。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Sony BDZ・BRAVIA 所有者
    - セルフホスト志向の開発者
    - 個人ユーザー
  latest_highlight: 2026年12月15日に v0.6 をリリースしリモコン画面を追加。直近の main では視聴予約やテレビ録画再生にも対応中
  update_frequency: 高
evaluation:
  score: 83
  base_score: 70
  plus_points:
    - point: 5
      reason: 2027年3月終了予定の Video & TV SideView を LAN 内完結で代替する実用性と独自性
    - point: 4
      reason: iOS アプリ・Android TV ヘルパー・FastAPI サーバー・PWA の多層構成かつ高い日本語ドキュメント品質
    - point: 4
      reason: MIT ライセンスで完全無料、開発が極めて活発（直近3ヶ月で v0.1 から v0.6 まで継続リリース）
    - point: 3
      reason: クラウド・外部サーバー・解析ツール非依存でプライバシー保護に優れる
  minus_points:
    - point: -3
      reason: Sony 非公式のため動作確認機種が限られ（BDZ-FBT4100 / XRJ-65X95K 中心）、DTCP-IP 保護下のスマホ再生には非対応
  summary: Video & TV SideView 終了後の実用的な代替となる、プライバシー重視かつ開発が非常に活発な OSS ブリッジ。
links:
  github: https://github.com/hiroaki0923/bdzbridge
relationships:
  related_tools:
    - Tailscale
---

# **bdzbridge (RecBridge) 調査レポート**

## **1. 基本情報**

* **ツール名**: bdzbridge（アプリ名称: RecBridge）
* **ツールの読み方**: ビーディーゼットブリッジ / レックブリッジ
* **開発元**: hiroaki0923（個人開発）
* **公式サイト**: [https://github.com/hiroaki0923/bdzbridge](https://github.com/hiroaki0923/bdzbridge)
* **関連リンク**:
  * GitHub: [https://github.com/hiroaki0923/bdzbridge](https://github.com/hiroaki0923/bdzbridge)
  * App Store: [https://apps.apple.com/jp/app/recbridge/id6812831646](https://apps.apple.com/jp/app/recbridge/id6812831646)
  * 動作報告ページ: [https://blog.hiroaki.jp/recbridge/compatibility/](https://blog.hiroaki.jp/recbridge/compatibility/)
* **カテゴリ**: メディアクライアント
* **概要**: bdzbridge（アプリ名: RecBridge）は、Sony BDZ ブルーレイレコーダーおよび USB ハードディスク録画に対応したソニーのテレビ（BRAVIA）向けの番組表・録画予約ブリッジです。2027年3月にサービス終了が予定されているソニー公式アプリ「Video & TV SideView」の代替として開発され、レコーダー自身が受信した8日分の番組表、UPnP 予約サービス、テレビの Scalar Web API を LAN 内完結で利用します。iOS/iPadOS アプリ（App Store 配布）、Android TV 用「RecBridge ヘルパー」、FastAPI サーバー + Svelte 5 PWA、開発中の Android アプリで構成されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 2027年3月30日に終了予定のソニー公式アプリ「Video & TV SideView」に代わる、外部クラウドやアカウント登録に依存しない番組表閲覧・録画予約・録画管理手段の提供。
* **想定利用者**: Sony BDZ レコーダーや録画対応 BRAVIA テレビを所有する家庭ユーザー、および家庭内サーバーでキーワード自動予約を常時運用したい開発者・セルフホスト愛好家。
* **利用シーン**:
  * スマートフォンやタブレット（iPhone / iPad）から8日分の番組表を閲覧し、外出先では「送信待ち」キューを経由して録画予約を登録する。
  * レコーダーのない家庭で、BRAVIA に「RecBridge ヘルパー」を導入し、テレビの番組表から USB HDD への録画予約を行う。
  * 家庭内サーバー上の FastAPI + PWA を常時稼働させ、キーワード自動予約と録画監視をブラウザから管理する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["番組表閲覧・予約操作"]
    F["結果確認・リモコン操作"]
  end
  subgraph Client["RecBridge アプリ / PWA"]
    B["番組表キャッシュ参照・要求生成"]
    E["一覧更新・送信待ちキュー処理"]
  end
  subgraph Helper["RecBridge ヘルパー (BRAVIA)"]
    C["TvProvider から番組表を配信"]
  end
  subgraph Device["Sony BDZ / BRAVIA 本体"]
    D["EPG 提供・UPnP/Scalar Web API 実行"]
  end
  A --> B
  B -->|"番組表取得 (ヘルパー利用時)"| C
  C -->|"JSON 番組表・局ロゴ"| B
  B -->|"予約・再生・リモコン指示"| D
  D -->|"実行結果・録画一覧"| E
  E --> F
```

* **代表的な流れ**: ユーザーが RecBridge アプリまたは PWA から番組表閲覧や予約操作を行うと、アプリがローカルキャッシュを参照しつつ、必要に応じて RecBridge ヘルパー（ポート 8780）や Sony BDZ・BRAVIA 本体（ポート 64220 / 60151 / 80）へ LAN 内で直接リクエストを送信し、実行結果や一覧更新を画面へ反映します。

## **3. 主要機能**

* **8日分の番組表閲覧（リスト / 表モード）**: レコーダーの `EPG_*_FILE.dat` または RecBridge ヘルパー経由で地デジ・BS・CS・BS4K・CS4K の番組表を取得し、リスト表示およびピンチ伸縮対応の表（グリッド）モードで閲覧できます。
* **録画予約・変更・削除・視聴予約**: UPnP `X_ScheduledRecording`（BDZ）および Scalar Web API（BRAVIA）を通じて、単発・毎週の録画予約登録・変更・削除が行えます。直近の `main` ブランチではテレビの視聴予約にも対応が進んでいます。
* **外出先でのオフライン閲覧と「送信待ち」予約キュー**: 端末内に番組表をキャッシュして外出先でも閲覧可能。外出先で入れた予約は「送信待ち」として保持し、次回自宅 LAN 接続時に自動送信します。
* **おまかせ・まる録 / キーワード自動予約**: iOS アプリからレコーダー本体の「おまかせ・まる録」条件を登録・削除可能。サーバー + PWA では番組表更新ごとに独自ルールで自動予約する機能も備えます。
* **録画管理と「テレビで再生」**: レコーダーやテレビの USB HDD 内の録画一覧表示・保護・削除に対応。レコーダーの録画は「テレビで再生」指示（一時停止・再開・停止）が可能です。
* **リモコン画面（0.6 以降）**: アプリのどのタブからでも開ける仮想リモコンを提供し、レコーダーとテレビを切り替えて本体へ直接キー操作を送信できます。
* **RecBridge ヘルパー（0.5 以降）**: Android TV 版 BRAVIA に導入することで、レコーダーが無くてもテレビが受信した番組表を HTTP/JSON（ポート 8780）でスマートフォンへ配信します。
* **Wake-on-LAN と自動再接続**: 省電力状態や LAN から消えたレコーダーを Wake-on-LAN で起こしてから接続し、DHCP による IP アドレス変更にも追従します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: クラウドサーバーを持たない完全ローカルファースト構成です。iOS アプリ（および開発中 Android アプリ）は機器と直接通信する P2P/LAN 直結型、サーバー + PWA は FastAPI が家庭内ブリッジとして常駐するクライアント・サーバー型を採用しています。

```mermaid
flowchart TB
  subgraph Clients["クライアント層"]
    IOS["iOS / iPadOS アプリ (SwiftUI)"]
    AND["Android アプリ (開発中 / Compose)"]
    PWA["PWA (Vite + Svelte 5)"]
  end
  subgraph Bridge["ブリッジ・共有層"]
    KIT["RecorderKit / RecBridgeModel (Swift)"]
    SRV["FastAPI サーバー (bdzbridge / Python)"]
  end
  subgraph HomeLAN["家庭内 LAN 機器"]
    BDZ["Sony BDZ レコーダー (:64220 UPnP / :60151 EPG)"]
    TV["Sony BRAVIA テレビ (:80 Scalar Web API)"]
    HLP["RecBridge ヘルパー (:8780 HTTP/JSON)"]
  end
  IOS --> KIT
  AND -->|"swift-java 経由"| KIT
  PWA -->|"/api/v1 (同一オリジン)"| SRV
  KIT -->|"SOAP / HTTP"| BDZ
  KIT -->|"JSON-RPC / IRCC"| TV
  KIT -->|"Bearer 認証 HTTP"| HLP
  SRV -->|"SOAP / HTTP"| BDZ
  HLP -.->|"TvProvider 読み取り"| TV
```

* **主要コンポーネントとデータフロー**:
  * **RecorderKit / RecBridgeModel（Swift）**: UI を持たない共通コア層。プロトコル処理、EPG デコーダ、HTTP クライアント、端末内キャッシュを担い、iOS アプリと開発中の Android アプリ（`swift-java` 経由）で共有されます。
  * **FastAPI サーバー（`server/`）+ PWA（`web/`）**: Python 3.12 以上と FastAPI / Uvicorn で構成され、API（`/api/v1`）とビルド済み PWA（`web/dist`）を配信し、番組表キャッシュ・SSDP/スキャンによるレコーダー探索・キーワード自動予約を実行します。
  * **RecBridge ヘルパー（`helper/`）**: BRAVIA（Android TV 7.0 以降）上で動作する Kotlin 製アプリ。Android の `TvProvider` からチューナー由来の局・番組・局ロゴのみを抽出し、最新1世代のスナップショットとして保持・配信します。
* **特筆すべき要素技術**:
  * **EPG ファイル復号**: Sony BDZ が `:60151//EPG_*_FILE.dat` で公開するバイナリを全バイト `0x9D` で XOR し、連結 zlib ストリームを展開して `@SRV` / `@DAY` 構造（big-endian、UTF-8）を解析します。
  * **UPnP SOAP と直列化**: `:64220` の `X_ScheduledRecording` / `X_PvrControl` サービスを `X-AV-Client-Info` ヘッダー付き SOAP で呼び出し、機器側の 503 を避けるため要求を直列化します。
  * **BRAVIA Scalar Web API**: `:80/sony/<service>` へ JSON-RPC を送信し、PIN 登録で取得した Cookie（`auth=...`）や IRCC リモコンコマンドを扱います。
  * **DTCP-IP 非接触**: 録画番組のスマホ視聴（配信保護領域）には一切触れず、相互運用に必要なメタデータ・予約・制御 API のみに限定しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **iOS アプリ**: iOS 17 / iPadOS 17 以降、対応 Sony BDZ または BRAVIA と同一 LAN 環境。アカウント登録やクレジットカードは不要です。
  * **サーバー + PWA**: Python 3.12 以降、`uv`、Node.js（`web/` ビルド用）。
  * **RecBridge ヘルパー**: Android TV 7.0 以降の BRAVIA（本体ストレージに空きが必要）。
* **インストール / 導入**:
  * **iOS アプリ**: App Store（RecBridge）からインストールします。自分でビルドする場合は XcodeGen を使用します。

  ```bash
  brew install xcodegen
  cd app && xcodegen generate && open BDBridge.xcodeproj
  ```

  * **サーバー + PWA**:

  ```bash
  cd web
  npm install && npm run build
  cd ../server
  uv sync --group dev
  cp .env.example .env
  # .env 内の BDZBRIDGE_API_TOKEN を任意のトークン値へ設定する
  uv run python -m bdzbridge
  ```

* **初期設定**:
  * **iOS アプリ**: 初回起動時に「レコーダーとテレビを探す」で電源オン状態の BDZ を選択します。テレビは画面に表示される4桁の番号で登録し、ヘルパーを使う場合は6桁の番号で登録します。
  * **サーバー + PWA**: `http://127.0.0.1:8000/` を開き、設定した API トークンを入力して LAN 内のレコーダーを探索・選択します。LAN 内の他端末から使う場合は `BDZBRIDGE_BIND_HOST=0.0.0.0` を設定します。
* **クイックスタート**:
  * 実機が無い場合でも、iOS アプリの「サンプルデータで試す」で架空データを用いた番組表・予約画面の動作を即座に確認できます。サーバー起動後は `/docs` で OpenAPI ドキュメントを対話的に試せます。

## **6. 特徴・強み (Pros)**

* **完全ローカル完結とプライバシー保護**: 開発者サーバー、解析ツール、広告、クラッシュ収集、アカウント登録を一切持たず、すべての通信が家庭内 LAN の機器間で完結します。
* **Video & TV SideView 終了後の現実的な代替**: 2027年3月の公式アプリ終了に向けて、番組表閲覧・予約・録画整理・リモコン操作まで実用レベルで再現しています。
* **高い拡張性とサーバー連携**: 単体で完結する iOS アプリに加え、FastAPI + PWA による常時稼働サーバーと REST API（OpenAPI 公開）を備えており、自動化やホームラボ統合が容易です。
* **プロトコル解析ドキュメントの充実**: `docs/` 配下に `xsrs-api.md`、`epg-format.md`、`bravia-api.md`、`api.md` と言語非依存の検証ベクタ（`docs/port/`）が整備されており、移植や保守性が極めて高いです。
* **MIT ライセンスによる無料公開**: ソースコード全体が MIT ライセンスで公開されており、App Store 版も無料で入手できます。

## **7. 弱み・注意点 (Cons)**

* **録画番組のスマホ視聴に非対応**: DTCP-IP 保護領域を扱わない方針のため、録画番組をスマートフォン画面でストリーミング視聴する機能はありません（「テレビで再生」のみ対応）。
* **動作確認機種が限定的**: 開発・実機確認は主に BDZ-FBT4100（2021年）および BRAVIA XRJ-65X95K（2022年・Android 12）が中心です。機種によっては番組表非対応や `TvProvider` 非公開（例: KJ-55X9300C で番組0件の報告）の場合があります。
* **非公式ソフトウェア特有の制約**: ソニー公式サポートはなく、ファームウェア更新等で動作が変わる可能性があります。また、録画削除など取り消せない操作は実機に直接反映されます。
* **Android 版アプリは未配布**: `android/` は開発中であり、現時点で配布されているアプリは iOS / iPadOS 版とテレビ向けヘルパーのみです。
* **日本語対応状況**: UI・ドキュメント・リリースノート・プライバシーポリシーのすべてが日本語で提供されており、日本国内の地上デジタル / BS / CS 放送環境を前提に設計されています。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS / App Store 版（RecBridge / bdzbridge）** | 無料 | MIT ライセンスのオープンソース。iOS/iPadOS アプリ、RecBridge ヘルパー、FastAPI サーバー + PWA のすべてを無料で利用可能 |

* **課金体系**: 完全無料（アプリ内課金・サブスクリプション・広告なし）。
* **無料トライアル**: 全機能が無料のため該当なし。

## **9. 導入実績・事例**

* **導入企業**: 個人・家庭向けプロジェクトのため、法人導入事例は公開されていません。
* **導入事例**: 公式の[動作報告ページ](https://blog.hiroaki.jp/recbridge/compatibility/)および GitHub Issues において、BDZ-FBT4100・BDZ-EW1100・BDZ-ZW1500・BRAVIA XRJ-65X95K・KJ-55X9300C など複数の Sony 機器での検証報告が蓄積されています。
* **対象業界**: 家庭向け AV 機器運用、パーソナル自動化、ホームラボ領域。

## **10. サポート体制**

* **ドキュメント**: GitHub リポジトリの `README.md`、`app/README.md`、`helper/README.md`、`docs/`（API リファレンス、各機器プロトコル仕様、免責事項、プライバシーポリシー）が非常に充実しています。
* **コミュニティ**: GitHub Issues（バグ報告・機能要望・機種別検証）および互換性報告ページが窓口となっています。Slack / Discord 等の公式コミュニティは公開されていません。
* **公式サポート**: 個人開発のため SLA 付き公式サポートはありません。問い合わせ窓口は GitHub Issues およびプライバシーポリシー記載のサポートメール（`recbridge.support@gmail.com`）、対応言語は日本語中心です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: FastAPI サーバーが `/api/v1` 配下に JSON REST API を公開しており、`docs/api.md`、`docs/openapi.json`、起動時の `/docs`（Swagger UI）で仕様を確認できます。RecBridge ヘルパーもポート `8780` で HTTP/JSON API（`/ping`, `/v1/pair`, `/v1/info`, `/v1/channels`, `/v1/guide/{bt}`, `/v1/logos/{bt}`）を提供します。
* **外部サービス連携**:
  * クラウド SaaS（Slack、Google Workspace 等）との標準連携はありません。
  * 外部アクセスには **Tailscale** などの VPN 経由での接続が推奨されています。
  * 機器側プロトコルとして UPnP / SOAP（Sony BDZ）、Scalar Web API / IRCC（Sony BRAVIA）、Wake-on-LAN（電源復帰）と連携します。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Swift / SwiftUI (iOS 17+)** | ◎ | `RecorderKit` と `RecBridgeModel` がネイティブ実装済みで App Store 版も提供 | 実機テストや自己署名には XcodeGen・Apple アカウントが必要 |
| **Python 3.12+ (FastAPI / uv)** | ◎ | サーバー本体（`bdzbridge`）が採用しており、OpenAPI 仕様とテスト完備 | LAN 外へ直接公開せず VPN 併用が必須 |
| **Svelte 5 / Vite (PWA)** | ◯ | `web/` に公式 PWA が同梱されており同一オリジンで動作 | 更新時は `npm run build` とサーバー再起動が必要 |
| **Kotlin / Android (Compose / TV)** | ◯ | ヘルパーは正式リリース済み。スマホ版も `swift-java` 連携で開発中 | スマホ版 Android アプリはまだ未配布 |

## **12. セキュリティとコンプライアンス**

* **認証**:
  * レコーダー（BDZ）自体の LAN API は無認証ですが、MAC アドレスと `X-AV-Client-Info` による機器登録方式で制御されます。
  * FastAPI サーバーの API は `Authorization: Bearer <BDZBRIDGE_API_TOKEN>` によるトークン認証を全エンドポイントに必須としています。
  * RecBridge ヘルパーはテレビ画面に表示される6桁番号でのペアリングにより Bearer トークンを発行し、5回失敗すると10分間ロック（HTTP 429）します。認証情報そのものは保存せず照合用の値のみを保持します。
* **データ管理**: すべてのデータは家庭内 LAN 内のレコーダー・テレビ・利用者端末内に保存され、開発者サーバーや第三者への送信はありません。RecBridge ヘルパーはチューナー由来の局・番組・局ロゴのみを保存し、視聴履歴やおすすめは読みません。
* **準拠規格**: 個人開発のオープンソースソフトウェアのため、ISO27001 / SOC2 / ISMAP 等の認証取得はありません。LAN 外への直接公開は非推奨と明記されており、外出先からのサーバー利用は Tailscale 等の VPN 経由が推奨されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: iOS アプリはリストモード・表モード（ピンチ伸縮対応）の番組表、iPad 向けの横並びレイアウト、どのタブからでも開ける右下リモコンボタンなど、日常使いに配慮した設計です。
* **学習コスト**: iOS アプリは画面の案内に従って機器探索とPIN登録を行うだけで完結するため学習コストは低めです。一方、サーバー + PWA やヘルパーの ADB 導入を行う場合は、Python / Node.js / ADB の基礎知識が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 外出先からサーバー + PWA を利用する場合は、ポート開放ではなく Tailscale などの VPN を経由して安全に接続する。
  * レコーダー本体の「おまかせ・まる録」とサーバー側の「自動予約」を使い分け、サーバー停止時も確実に録りたい番組は本体側へ登録する。
  * Android TV のヘルパーは、数か月未使用による権限自動削除を防ぐため「アプリの権限を自動的に削除」をオフにしておく。
* **陥りやすい罠 (Antipatterns)**:
  * レコーダーやブリッジサーバーをインターネットへ直接ポート開放してしまう（機器 API が無認証のため厳禁）。
  * RecBridge ヘルパーを USB メモリーや外部 HDD ストレージにインストールしてしまう（Android の起動通知を受け取れず自動起動しない）。
  * 録画の削除や予約変更をアプリ上の確認なしに行い、取り消せない実機操作を誤って実行する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub リポジトリ（Issues / スター・フォーク状況）、App Store 公開情報、価格.com 等の言及を調査。
* **総合評価**: BtoB 向けレビューサイト（G2、Capterra、ITreview）への登録はありません。GitHub では 2026年12月20日時点で 11 スター・2 フォーク・オープン Issue 15 件と小規模ながら実機検証のやり取りが活発です。
* **ポジティブな評価**:
  * Video & TV SideView のサービス終了アナウンスを受け、公式終了後の現実的な受け皿として注目されている（価格.com 等の関連スレッド・検索情報より要約）。
  * 完全ローカル動作でアカウント登録や広告・課金がなく安心して使える点が評価されている（App Store 情報より要約）。
  * 機種ごとの互換性報告ページや GitHub Issues への対応が迅速で、非対応機種の特徴（EPG 取得可否や `TvProvider` の挙動）もドキュメントへ反映されている（GitHub リポジトリより要約）。
* **ネガティブな評価 / 改善要望**:
  * 録画番組のスマホ視聴（DTCP-IP）に対応していない点は、公式アプリからの移行者にとって制限となる（README・仕様より要約）。
  * 2015年以前の旧型 BRAVIA（例: KJ-55X9300C）ではヘルパーから番組データを取得できないなど、機種差による制約がある（`helper/README.md` の報告より要約）。
  * Android 版スマホアプリは開発中で未配布のため、現状は iOS / iPadOS またはブラウザ（PWA）が必要となる（README より要約）。
* **特徴的なユースケース**:
  * レコーダーを所有せず、BRAVIA + 外付け USB HDD のみの環境で RecBridge ヘルパーを組み合わせてスマホ予約を実現する構成。

## **16. 直近半年のアップデート情報**

* **2026-12-20**: `main` ブランチにて PR #256（視聴予約の開始時刻読み取り精度の改善）をマージ。直前にも Android / iOS の視聴予約対応・放送中局への切り替え・テレビ録画再生・リモコン機能拡張が連続して進行。
* **2026-12-15**: `v0.6` をリリース（App Store 配信版）。どのタブからでも開けるリモコン画面（レコーダー / テレビ切替対応）を追加。
* **2026-12-07**: `helper-v0.1.2`（RecBridge ヘルパー 0.1.2）を公開。
* **2026-12-05**: `v0.5.1` および `helper-v0.1.1` をリリース。
* **2026-11-29**: `v0.5` および `helper-v0.1.0` をリリース。BRAVIA 向け「RecBridge ヘルパー」を追加し、レコーダーのない環境でもテレビ番組表からの予約が可能に。iPad の分割レイアウトにも対応。
* **2026-10-01**: `v0.3.1` をリリース。
* **2026-09-28**: `v0.3` をリリース。
* **2026-09-20**: `v0.2` をリリース。
* **2026-09-17**: `v0.1` を初回タグリリース（リポジトリ作成は 2026-09-15）。

(出典: [GitHub Releases](https://github.com/hiroaki0923/bdzbridge/releases) / [GitHub タグ一覧](https://github.com/hiroaki0923/bdzbridge/tags))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | bdzbridge (RecBridge) | Video & TV SideView | Mirakurun / EPGStation |
|:---:|:---|:---:|:---:|:---:|
| **基本機能** | Sony BDZ 番組表・予約 | ◎<br><small>EPG・UPnP 直結</small> | ◎<br><small>公式対応（2027年3月終了）</small> | ×<br><small>別途チューナー必要</small> |
| **録画視聴** | DTCP-IP スマホ視聴 | ×<br><small>非対応（テレビ再生のみ）</small> | ◎<br><small>有料プラグイン等で対応</small> | ◯<br><small>TS 配信・HLS 等に対応</small> |
| **プライバシー** | クラウド非依存 / OSS | ◎<br><small>MIT・完全 LAN 完結</small> | ×<br><small>公式クラウド前提</small> | ◎<br><small>OSS・セルフホスト</small> |
| **自動化** | キーワード自動予約・API | ◎<br><small>本体連携 + FastAPI</small> | ◯<br><small>おまかせ連携等</small> | ◎<br><small>柔軟なルール・REST API</small> |
| **非機能要件** | 導入の手軽さ | ◯<br><small>App Store から導入可</small> | ◎<br><small>公式アプリ導入のみ</small> | △<br><small>チューナー・カード環境構築必須</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **bdzbridge (RecBridge)** | Sony BDZ / BRAVIA 専用の非公式 LAN ブリッジ（iOS + サーバー + PWA + ヘルパー） | 完全無料・OSS・クラウド非依存・充実したプロトコル文書 | DTCP-IP スマホ視聴不可、確認機種が限定的、Android アプリ未配布 | Video & TV SideView 終了後も既存の BDZ / BRAVIA をスマホや API から操作したい場合 |
| **Video & TV SideView** | ソニー公式のテレビ・レコーダー連携アプリ | 広範な公式機種対応と DTCP-IP 視聴機能 | 2027年3月30日にサービス終了予定 | 終了までの期間、公式の宅外視聴・連携機能を使いたい場合 |
| **Mirakurun / EPGStation** | PC チューナー向けのオープンソース録画サーバー基盤 | 柔軟な配信・エンコード・自動録画ルール | Sony BDZ を直接制御できず、ハードウェア構築が必要 | 市販家電レコーダーではなく PC ベースで録画環境をゼロから構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * bdzbridge（RecBridge）は、2027年3月の「Video & TV SideView」終了という明確な課題に対し、完全ローカル完結・MIT ライセンス・クラウド非依存という誠実かつ堅牢な設計で応えた実用性の高いプロジェクトです。プロトコル解析ドキュメントとテスト基盤の丁寧さが際立っており、個人開発ながら 2026年9月の公開からわずか3ヶ月で v0.6 とヘルパーアプリまで到達した開発速度は特筆に値します。
* **推奨されるチームやプロジェクト**:
  * Sony BDZ レコーダーや録画対応 BRAVIA を所有し、公式アプリ終了後も iPhone / iPad やブラウザから番組表閲覧・予約管理を続けたい個人ユーザー。
  * ホームラボで FastAPI + PWA を常時稼働させ、Tailscale 等の VPN と組み合わせて家庭内 AV 機器を API 経由で自動管理したい開発者。
* **選択時のポイント**:
  * 「スマホで録画番組を直接視聴したい（DTCP-IP）」という要件には非対応である点と、自宅の機種が対応・確認済みかどうか（特にヘルパー利用時の BRAVIA 世代差）を事前に確認することが重要です。番組表・予約・録画整理・リモコン操作が主目的であれば、現状最も有力なオープンソース選択肢の一つです。
