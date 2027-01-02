---
title: MapLibre GL JS 調査レポート
tool_name: MapLibre GL JS
tool_reading: マップリブレ ジーエル ジェーエス / マップリーブル ジーエル ジェーエス
category: GIS/空間情報
developer: MapLibre (オープンソースコミュニティ)
official_site: https://maplibre.org/
date: '2027-01-02'
last_updated: '2027-01-02'
tags:
  - オープンソース
  - 開発者ツール
  - JavaScript
  - GIS
  - WebGL
description: WebGL2によるGPUアクセラレーションを活用し、ベクタータイルや3D地形・地球儀表示をブラウザ上で高速に描画するオープンソース（BSD-3-Clause）の地図ライブラリ。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Web・フロントエンド開発者
    - GISエンジニア
    - 企業・自治体
  latest_highlight: 2026年12月にv6.23.1をリリースし、3D建物（fill-extrusion）のアンビエントオクルージョンや環境光設定を追加
  update_frequency: 高
evaluation:
  score: 89
  base_score: 70
  plus_points:
    - point: 6
      reason: BSD-3-Clauseライセンスの完全オープンソースで、ベンダーロックインなく商用利用・セルフホストが可能
    - point: 5
      reason: WebGL2ベースの高速ベクタータイル描画、地球儀（Globe）投影、3D地形・建物表現、MLT対応など機能が極めて豊富
    - point: 4
      reason: v6系でESM専用化・WebGL2移行を完了し、月複数回ペースの活発なリリースが継続（GitHubスター1.2万超）
    - point: 4
      reason: AWS・Microsoft・MIERUNEなど大手・専門企業がスポンサーおよび採用実績を持ちガバナンスが強固
  minus_points:
    - point: -3
      reason: ライブラリ単体は描画エンジンのみで、タイルデータ配信やジオコーディング等のバックエンドは別途用意が必要
    - point: -2
      reason: 公式ドキュメントは英語中心で、v6のESM移行・WebGL2必須化により旧環境や既存バンドラー設定への対応が必要
  summary: Mapbox GL JSのオープンソースフォークから大きく進化したWeb地図描画の有力標準であり、無料かつ自由度の高い高性能地図アプリ開発に最適。
links:
  github: https://github.com/maplibre/maplibre-gl-js
  documentation: https://maplibre.org/maplibre-gl-js/docs/
relationships:
  related_tools:
    - Project PLATEAU
    - Google Maps Platform
---

# **MapLibre GL JS 調査レポート**

## **1. 基本情報**

* **ツール名**: MapLibre GL JS（npmパッケージ名: `maplibre-gl`）
* **ツールの読み方**: マップリブレ ジーエル ジェーエス / マップリーブル ジーエル ジェーエス
* **開発元**: MapLibre（コミュニティ主導のオープンソースプロジェクト。AWS・Microsoft・Meta・MIERUNEなどが支援・参画）
* **公式サイト**: [https://maplibre.org/](https://maplibre.org/)
* **関連リンク**:
  * GitHub: [https://github.com/maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js)
  * ドキュメント: [https://maplibre.org/maplibre-gl-js/docs/](https://maplibre.org/maplibre-gl-js/docs/)
  * MapLibre Style Specification: [https://maplibre.org/maplibre-style-spec/](https://maplibre.org/maplibre-style-spec/)
  * リリースノート一覧: [https://github.com/maplibre/maplibre-gl-js/releases](https://github.com/maplibre/maplibre-gl-js/releases)
* **カテゴリ**: GIS/空間情報
* **概要**: MapLibre GL JSは、WebブラウザおよびWebViewベースのアプリケーション上でインタラクティブな地図を表示するためのオープンソースTypeScriptライブラリです。2020年12月のMapbox GL JSの非OSSライセンス変更を契機にフォークされ、BSD-3-Clauseライセンスのもとでコミュニティ主導により継続開発されています。WebGL2によるGPUアクセラレーションを活用し、ベクタータイル、3D地形、地球儀（Globe）表示、高度なデータ駆動型スタイリングを高速に描画できます。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 商用地図SDK（Mapbox GL JS v2以降など）のライセンス制約や従量課金によるベンダーロックイン
  * DOMベースの2D地図ライブラリ（Leafletなど）では処理が重くなりやすい大量の地物・複雑なスタイル表現
  * オンプレミス・閉域網・独自クラウド環境での完全セルフホスト型WebGISの構築難易度
* **想定利用者**:
  * Webアプリケーション・フロントエンド開発者（React / Next.js / Vue / TypeScript等）
  * GIS・空間情報エンジニア、自治体・研究機関のデジタルツイン開発担当者
  * 物流・モビリティ・不動産・地図サービス事業者のプロダクト開発チーム
* **利用シーン**:
  * **独自デザインのインタラクティブ地図アプリ**: MapLibre Style Specificationを用いて色・フォント・ズーム別表現を自在に制御したブランド地図の埋め込み
  * **大規模空間データ・3D可視化**: deck.glや3D地形（Terrain）・3D建物（fill-extrusion）と組み合わせた都市デジタルツインや分析ダッシュボード
  * **セルフホスト型・閉域網GIS**: PMTilesやMartin、pg_tileservなどの自前タイル配信と連携し、外部商用APIへ依存しない地図システムの運用
  * **クラウド地図サービスとの組み合わせ**: Amazon Location ServiceやAzure Maps、MapTilerなどのタイルプロバイダの描画クライアントとしての利用

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["利用者・開発者"]
    A["地図画面を表示・操作"]
    E["描画された地図・情報を確認"]
  end
  subgraph App["Webアプリ (MapLibre GL JS)"]
    B["Mapを初期化しスタイル読込"]
    D["WebGL2でGPU描画・UI更新"]
  end
  subgraph Worker["Web Worker"]
    C2["タイル解析・ジオメトリ生成"]
  end
  subgraph TileServer["タイルサーバー・CDN"]
    C1["スタイルJSON・ベクタータイル配信"]
  end
  A --> B
  B --> C1
  C1 --> C2
  C2 --> D
  D --> E
```

* **代表的な流れ**: 利用者が地図画面を開いたりパン・ズーム操作を行うと、MapLibre GL JSがタイルサーバーやCDNからスタイルJSONとベクタータイルを取得し、Web Workerでデコード・ジオメトリ変換を行ったうえでメインスレッドのWebGL2レンダラーが高速描画します。

## **3. 主要機能**

* **GPUアクセラレーションによるベクタータイル描画**: WebGL2を用いてベクタータイル（MVT / MapLibre Tile）をクライアント側で高速に描画し、滑らかなパン・ズーム・回転・傾き（pitch）操作を実現します。
* **MapLibre Style Specification対応**: JSON形式の宣言的スタイル仕様と強力な式（Expressions）により、データ属性やズームレベルに応じた動的な色・サイズ・ラベル・フィルタ制御が可能です。
* **地球儀（Globe）投影とフォグ・大気表現**: メルカトル投影だけでなく地球儀（Globe）表示に対応し、v6.22.0では地形なしのGlobe・Mercator双方でのフォグ描画など表現力が強化されています。
* **3D地形・3D建物表現（Terrain / Fill-Extrusion）**: 標高タイルによる3D地形レンダリングに加え、建物の立体押し出し（fill-extrusion）やアンビエントオクルージョン、環境光（`light.ambient-color` / `light.ambient-intensity`）による陰影表現をサポートします。
* **多彩なデータソース対応**: Vector、Raster、Raster-DEM、GeoJSON、Image、Videoなど多様なデータソースに対応し、GeoJSONは内蔵の`geojson-vt`によりクライアント側でリアルタイムにタイル化されます。
* **カスタムプロトコル（`addProtocol`）**: PMTilesなど標準HTTP以外のタイル取得方式や、独自の認証・変換処理を組み込んだデータソースを容易に拡張できます。
* **カスタムWebGLレイヤーとdeck.gl連携**: `CustomLayerInterface`を通じてWebGL2コンテキストを共有し、deck.glやThree.jsなどの外部3D・可視化ライブラリと同一空間上にシームレスに重畳できます。
* **UIコンポーネントとインタラクション制御**: `Marker`、`Popup`、`NavigationControl`、`GeolocateControl`、`ScaleControl`、`AttributionControl`、`FullscreenControl`などの標準UI部品と柔軟な操作ハンドラを提供します。
* **国際化・双方向テキスト対応**: `bidi-js`と`tiny-sdf`等を活用し、日本語を含むCJK文字やRTL（右から左へ書く）言語のラベル配置・描画に対応します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 完全クライアントサイド完結型のWebGL2描画エンジン（ライブラリ）です。バックエンドサービス（タイルサーバー、ジオコーディング、ルート検索）とは疎結合に設計されており、HTTPS経由やカスタムプロトコル経由で取得したデータをブラウザ内で並列処理・描画します。

```mermaid
flowchart TB
  subgraph MainThread["ブラウザ メインスレッド"]
    API["Map API / UIコントローラ"]
    StyleMgr["スタイル管理 (Style / Expressions)"]
    Renderer["WebGL2 レンダラー / シェーダー"]
  end
  subgraph WorkerPool["Web Worker プール"]
    Fetcher["タイル取得・カスタムプロトコル"]
    Parser["MVT / MLT / GeoJSON 解析"]
    Layout["ジオメトリ生成・ラベル配置"]
  end
  subgraph External["外部データソース"]
    Tiles["ベクター・ラスター・DEMタイル"]
    Sprites["スプライト・フォントグリフ"]
  end
  API --> StyleMgr
  StyleMgr --> Renderer
  StyleMgr --> Fetcher
  External --> Fetcher
  Tiles --> Fetcher
  Sprites --> StyleMgr
  Fetcher --> Parser
  Parser --> Layout
  Layout --> Renderer
```

* **主要コンポーネントとデータフロー**:
  * `src/ui` / `src/camera`: ユーザーのドラッグ・ホイール・タッチ操作や`flyTo`などのカメラアニメーションを管理します。
  * `src/style`: スタイルJSONのパース、式（Expressions）の評価、データ変更に伴うレイヤー更新を統括します。
  * `src/source` / `src/tile`: ベクタータイルやGeoJSONソースの読み込み・キャッシュ・ズームレベル管理を行います。
  * `src/symbol` / `src/data`: Web Worker上で実行される重たい処理（PBF/MLTデコード、ポリゴン三角形分割、テキストの衝突判定・配置）を担当し、メインスレッドのフレーム落ちを防ぎます。
  * `src/webgl` / `src/render` / `src/shaders`: 生成された頂点バッファとテクスチャをWebGL2のシェーダーパイプラインへ転送し、60fpsを目標に画面へ描画します。
* **特筆すべき要素技術**:
  * **ESM専用ビルドとWebGL2必須化（v6系）**: v6.0.0以降、レガシーなUMDバンドルおよびWebGL1フォールバックが廃止され、モダンブラウザのWebGL2とESモジュール（`maplibre-gl.mjs`）に最適化されています。
  * **主要内部依存ライブラリ**: `@maplibre/maplibre-gl-style-spec`（スタイル仕様）、`@maplibre/geojson-vt`（GeoJSONタイル化）、`@maplibre/mlt`（次世代MapLibre Tile形式）、`earcut`（ポリゴン分割）、`gl-matrix`（行列計算）、`pbf`（Protocol Buffers解析）、`zustand`（状態管理）。
  * **CSP（Content Security Policy）改善**: v6のESM化に伴いワーカーが実URLベースで扱えるようになり、`worker-src blob:`に依存しない構成が取りやすくなりました（バンドラー利用時は`setWorkerUrl()`等の設定が必要）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js 16.14.0以上、npm 8.1.0以上（パッケージインストール時）
  * WebGL2対応のモダンブラウザ（v6系を使用する場合）
  * アカウント登録・クレジットカード登録は不要（ライブラリ単体利用時。外部商用タイルプロバイダを使う場合のみ各サービスのAPIキーが必要）
* **インストール/導入**:

  ```bash
  # pnpmを使用する場合（推奨）
  pnpm add maplibre-gl

  # npmを使用する場合
  npm install maplibre-gl
  ```

* **初期設定**:
  * CSSファイル（`maplibre-gl/dist/maplibre-gl.css`）を読み込み、地図を表示するコンテナ要素に明示的な幅・高さを指定します。
  * v6系はESM専用（`maplibre-gl.mjs`）のため、従来の`import maplibregl from 'maplibre-gl'`ではなく、`import * as maplibregl from 'maplibre-gl'`または名前付きインポート（`import { Map } from 'maplibre-gl'`）を使用します。
  * 商用タイルプロバイダや認証付きタイルサーバーを利用する場合は、スタイルURL等にプレースホルダーではなく環境変数経由でAPIキー（例: `<YOUR_API_KEY>`）を設定します。
* **クイックスタート**:

  ```html
  <!DOCTYPE html>
  <html lang="ja">
    <head>
      <meta charset="utf-8" />
      <link rel="stylesheet" href="https://unpkg.com/maplibre-gl@^6/dist/maplibre-gl.css" />
    </head>
    <body>
      <div id="map" style="width: 100%; height: 400px;"></div>
      <script type="module">
        import * as maplibregl from 'https://unpkg.com/maplibre-gl@^6/dist/maplibre-gl.mjs';

        const map = new maplibregl.Map({
          container: 'map',
          style: 'https://demotiles.maplibre.org/globe.json',
          center: [139.7671, 35.6812],
          zoom: 5
        });
      </script>
    </body>
  </html>
  ```

## **6. 特徴・強み (Pros)**

* **完全オープンソース・無料（BSD-3-Clause）**: 商用利用・改変・再配布を含めライセンス費用が不要で、MAU（月間アクティブユーザー）やマップロード数によるライブラリ課金の心配がありません。
* **高い描画性能とモダンな3D表現**: WebGL2とWeb Worker並列処理により大量のベクターデータを滑らかに描画でき、地球儀（Globe）投影、3D地形、アンビエントオクルージョン対応3D建物など表現力が高水準です。
* **強固なコミュニティと大企業の後ろ盾**: MapLibre組織のもとでオープンガバナンスが運用されており、AWS（Amazon Location Service）、Microsoft（Bing Maps / Azure Maps）、Meta、日本のMIERUNEなど多くの企業が支援・採用しています。
* **ベンダーロックインの回避と高い拡張性**: 特定の地図データプロバイダに縛られず、OpenStreetMapベースの自前タイルやPMTiles、商用タイルサービスを自由に切り替え・混在できます。
* **充実したTypeScript型定義と活発な開発**: ソースコード全体がTypeScriptで記述されており、v6系では月複数回のペースで機能追加・バグ修正・セキュリティ強化が継続しています。

## **7. 弱み・注意点 (Cons)**

* **地図データ・バックエンド機能は別調達**: MapLibre GL JS自体はクライアント側の描画エンジンであるため、ベースマップタイル、ジオコーディング、ルート検索、POI検索などは自前で構築するか外部サービスを契約する必要があります。
* **v6系の破壊的変更と旧環境非対応**: v6.0.0でWebGL1とUMDバンドルが廃止されたため、WebGL2非対応の古いブラウザ/端末や非モジュールスクリプト環境をサポートする必要がある場合は、v5系に固定する判断が必要です。
* **バンドラー環境でのWorker設定**: Vite・Webpack・esbuild・Rollup等でv6系を扱う際、環境によっては`setWorkerUrl()`によるワーカーURLの明示設定が求められます。
* **日本語ドキュメントの少なさ**: 公式ドキュメントやAPIリファレンス、マイグレーションガイドは英語が中心です。日本語の解説記事はQiita・Zenn等で豊富に存在しますが、最新のv6仕様に関しては公式英語資料の参照が必要です。
* **大量のクライアント側GeoJSON処理の限界**: 数十万件規模のポイントや巨大ポリゴンをそのままGeoJSONソースで渡すとメモリや初期化時間が逼迫するため、ベクタータイル化やPMTiles、deck.gl併用などの設計工夫が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版 (BSD-3-Clause)** | 無料 | 全機能利用可、商用利用可、セルフホスト可、利用量制限なし |
| **外部タイルプロバイダ連携（任意）** | 事業者ごとの従量課金/無料枠 | MapTiler / Amazon Location Service / Azure Maps / Stadia Maps等のデータ配信費用が別途発生 |

* **課金体系**: MapLibre GL JSライブラリ自体には一切課金がありません。タイル配信・ジオコーディング・ルート検索等の外部サービスを併用する場合のみ、そのサービスの課金体系（リクエスト数・データ転送量・MAU等）が適用されます。
* **無料トライアル**: 不要（永続無料）。デモ用途であれば公開の`https://demotiles.maplibre.org/`が利用可能です。

## **9. 導入実績・事例**

* **導入企業**: Amazon Web Services (AWS)、Microsoft、Meta、MIERUNE、MapTiler、komoot、JawgMaps、CalTopo、Radar、Mapme など。
* **導入事例**:
  * **AWS**: Amazon Location Serviceの推奨マップレンダラーおよびAWS Amplify Geoの基盤として採用されています。
  * **Microsoft**: Bing MapsおよびAzure MapsのWeb向け地図製品群で本番採用されており、パフォーマンス改善のコントリビューションも行われています。
  * **日本国内での活用**: シルバー・スポンサーである株式会社MIERUNEをはじめ、防災ハザードマップ、不動産情報サイト、自治体WebGIS、Project PLATEAU等の3D都市モデル関連ビューアーで幅広く利用されています。
* **対象業界**: クラウド・IT、物流・モビリティ、不動産、防災・自治体、アウトドア・ナビゲーション、データ可視化・BI分野など。

## **10. サポート体制**

* **ドキュメント**: 公式APIリファレンス、スタイル仕様書、多数のライブサンプル、v5→v6マイグレーションガイドが [maplibre.org/maplibre-gl-js/docs/](https://maplibre.org/maplibre-gl-js/docs/) に整備されています。
* **コミュニティ**: GitHub Issues / Discussionsに加え、OSMUS（OpenStreetMap US）Slackの`#maplibre`チャンネルが活発に運営されています。
* **公式サポート**: オープンソースプロジェクトのため企業向けの有償SLA窓口・電話サポートはありません（英語中心のコミュニティベース）。商用SLAが必要な場合は、MapTilerやMIERUNE等のパートナー企業による支援やマネージド地図サービスの利用が一般的です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `Map`クラスを中心とした包括的なTypeScript/JavaScript APIを提供し、イベント駆動・カスタムレイヤー・カスタムプロトコル拡張に対応しています。
* **外部サービス連携**:
  * **クラウド地図プラットフォーム**: Amazon Location Service、Azure Maps、MapTiler、Stadia Maps、JawgMaps、Protomaps（PMTiles）
  * **セルフホスト・タイルサーバー**: Martin、pg_tileserv、TileServer GL、Tegola
  * **可視化・空間解析ライブラリ**: deck.gl、Turf.js、Three.js
  * **GISエコシステム**: OpenStreetMap、OpenMapTiles、Project PLATEAU（変換後のタイル・GeoJSON連携）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **TypeScript / Vanilla JS (ESM)** | ◎ | ライブラリ本体がTypeScript製で型定義・サンプルが完備 | v6はESM専用（`import * as`または名前付きインポート） |
| **React / Next.js** | ◎ | `react-map-gl`（vis.gl）による高品質なバインディングが提供されている | SSR環境では動的インポート等でクライアント側のみ初期化が必要 |
| **Angular** | ◎ | `ngx-maplibre-gl`などの専用ラッパーがREADMEでも案内されている | MapLibre本体のv6破壊的変更に対するラッパー追従状況の確認が必要 |
| **Vue.js / Nuxt** | ◯ | 直接組み込みやコミュニティ製ラッパーで利用可能 | 公式ファーストパーティSDKはないため、ライフサイクル管理に留意 |
| **Flutter / モバイルWebView** | ◯ | WebView経由で動作するほか、ネイティブ向けには姉妹プロジェクト`MapLibre Native`が存在 | WebGL2非対応の旧型端末ではv5系またはMapLibre Nativeの採用が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: ライブラリ単体にはユーザー認証・SSO機能は含まれません。保護されたタイルサーバーやAPIへ接続する場合は、トークン付与や`transformRequest`フックによるヘッダー注入をアプリ側で実装します。
* **データ管理**: クライアントブラウザ内で動作し、ライブラリ自体が利用者の位置情報や操作ログをMapLibre開発元へ送信（テレメトリ収集）する仕組みはありません。データの保存場所・暗号化・プライバシー管理は、利用者が選定したタイル配信元およびアプリ側の構成に依存します。
* **準拠規格**: オープンソースライブラリ単体としてのSOC2・ISO27001・ISMAP等の認証取得はありません。一方、リポジトリレベルで継続的なセキュリティ強化が行われており、直近でもv5.24.2（2026年12月）およびv6.20.0（2026年11月）で信頼できないスタイルJSONに対するアトリビューションのサニタイズ、TileJSONバリデーション、`__proto__`汚染対策が強化されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: エンドユーザーにとっては、ベクタータイルならではの滑らかなズーム・回転・傾き操作と鮮明なテキスト描画により、ネイティブアプリに近い快適な操作体験が得られます。
* **学習コスト**: 基本的な地図表示・マーカー設置は数行のコードで開始できますが、MapLibre Style Specificationの式（Expressions）、Web Workerの設定、ベクトルタイル生成パイプラインの設計まで含めると中程度の学習コストが必要です。Mapbox GL JSの経験者であればほぼそのまま移行できます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 大規模データはクライアントに生のGeoJSONを読み込ませず、PMTilesやMartin等のベクタータイル配信、あるいはMLT（MapLibre Tile）形式を活用して初期表示とメモリ効率を最適化する。
  * React等のフレームワークでは、`map`インスタンスの生成・破棄をコンポーネントライフサイクルに合わせて厳密に管理し、不要な再レンダリングを避ける。
  * v6系への新規採用・移行では、ESMインポートおよび必要な場合の`setWorkerUrl()`設定を初期段階で組み込み、環境変数や`<YOUR_API_KEY>`等の安全な方法でプロバイダキーを管理する。
* **陥りやすい罠 (Antipatterns)**:
  * v6系で廃止されたUMD形式の`<script src=".../maplibre-gl.js">`や古いCSP向けバンドル（`maplibre-gl-csp.js`）を参照したままアップグレードしてしまうこと。
  * 信頼できない外部ソースのStyle JSONやTileJSONを無検証のまま読み込み、古いバージョン（サニタイズ強化前）で運用してしまうこと。
  * ブラウザのWebGLコンテキスト上限を考慮せず、単一ページ内に多数の`Map`インスタンスを同時に生成・放置してメモリリークを起こすこと。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/webdev, r/gis, r/reactjs）、StackShare、GitHubコミュニティの議論（※オープンソースライブラリのため、G2・Capterra・ITreviewには商用SaaSのようなレビュー登録・スコアは存在しません）。
* **総合評価**: 商用レビューサイトの星スコアはなし。技術コミュニティ（GitHubスター12,536 / 2027年1月時点）およびReddit・StackShareでは極めて高い評価を獲得しています。
* **ポジティブな評価**:
  * **コストと自由度**: 「Mapboxのライセンス変更・課金増加を回避し、セルフホストや他社タイルを自由に選べる定番の代替ライブラリ」（Redditより要約）。
  * **パフォーマンス**: 「WebGLによるベクタータイル描画が高速で、React/Next.jsやdeck.glと組み合わせたダッシュボード開発に適している」（StackShare・Redditより要約）。
  * **オープンガバナンス**: 「特定企業の都合に左右されず、AWSやMicrosoft等の支援もあるため長期採用しやすい」（GitHub・Redditより要約）。
* **ネガティブな評価 / 改善要望**:
  * **タイル準備の手間**: 「Mapboxのようにアカウント一つで完結せず、タイルサーバーやスタイル作成ツールを自分で選ぶ・構築する手間がある」（Redditより要約）。
  * **大量GeoJSONでの注意点**: 「肥大化したGeoJSONをそのまま扱うと重くなるため、PBF/ベクタータイル等のデータ最適化が不可欠」（Redditより要約）。
  * **破壊的変更への追従**: 「v6でのESM専用化やWebGL1廃止など、既存プロジェクトや周辺プラグインの移行作業が発生する」（GitHub・技術ブログより要約）。
* **特徴的なユースケース**:
  * 物流・フリート管理やIoTモニタリングのリアルタイム地図ダッシュボード、Amazon Location Service等のクラウド地図基盤のフロントエンド、および自治体の防災・都市計画向け3Dオープンデータビューアーでの採用が目立ちます。

## **16. 直近半年のアップデート情報**

* **2026-12-21**: **v6.23.1** — 中ズーム域でのGlobe地形上のシンボル・円描画の不具合を修正し、`visibility: hidden`要素内のコンパクトアトリビューション表示崩れを解消。
* **2026-12-18**: **v6.23.0** — 3D建物（`fill-extrusion`）の壁面アンビエントオクルージョン（強度・半径）および`light.ambient-color` / `light.ambient-intensity`の環境光設定をサポート。
* **2026-12-14**: **v5.24.2** — v5系メンテナンスリリース。信頼できないスタイルに対するアトリビューションのサニタイズ、TileJSONバリデーション、`__proto__`処理のセキュリティを強化。
* **2026-12-10**: **v6.22.0** — 地形データなしの状態でのGlobe投影・Mercator投影におけるフォグ（霧）描画に対応。
* **2026-12-04**: **v6.21.0** — レイヤーのフィルタ式で`pitch`および`bearing`を利用可能にし、`fill`レイヤーの角丸表現（`fill-rounded-corner-distance`）を追加。
* **2026-11-27**: **v6.20.0** — `*-layer-blend`に残りのW3Cブレンドモードを追加し、アトリビューションおよびTileJSONのサニタイズ処理を強化。
* **2026-11-17**: **v6.19.0** — `oklab()` / `oklch()`色空間および`interpolate-oklab` / `interpolate-oklch`式をサポート。
* **2026-11-11**: **v6.18.0** — `raster-layer-blend`および`{line,fill}-layer-blend`のレイヤーブレンドモードに対応。
* **2026-11-07**: **v6.17.0** — 欠損タイルを祖先タイルから切り出して補完する実験的`sparse`ベクターソースオプションを追加。
* **2026-07-22**: **v6.0.0** — メジャーバージョンアップ。ESM専用配布（`maplibre-gl.mjs`）への移行（UMD・CSP専用バンドル廃止）、WebGL2必須化、`styleimagemissing`の通知専用イベント化と`Map.setMissingStyleImageResolver`導入を実施。

(出典: [MapLibre GL JS GitHub Releases](https://github.com/maplibre/maplibre-gl-js/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | MapLibre GL JS | Google Maps Platform | Leaflet | OpenLayers |
|:---:|:---|:---:|:---:|:---:|:---:|
| **ライセンス・料金** | OSS / 無料利用 | ◎<br><small>BSD-3-Clause・完全無料</small> | △<br><small>商用従量課金（無料枠あり）</small> | ◎<br><small>BSD-2-Clause・完全無料</small> | ◎<br><small>BSD-2-Clause・完全無料</small> |
| **描画性能** | ベクタータイル / GPU描画 | ◎<br><small>WebGL2ネイティブ</small> | ◎<br><small>高速描画・高品質</small> | △<br><small>DOM/Canvas中心（プラグイン依存）</small> | ◯<br><small>Canvas/WebGLハイブリッド</small> |
| **3D・表現力** | 3D地形・地球儀・スタイル制御 | ◎<br><small>Globe・地形・詳細式対応</small> | ◎<br><small>3D建物・Photorealistic Tiles</small> | ×<br><small>標準非対応</small> | △<br><small>2D GIS中心</small> |
| **GIS標準対応** | WMS/WFS・投影法変換 | △<br><small>Web Mercator/Globe中心</small> | ×<br><small>専用プラットフォーム中心</small> | ◯<br><small>プラグイン含め広範囲</small> | ◎<br><small>極めて豊富</small> |
| **データ・API同梱** | 地図データ・検索・ルートAPI | ×<br><small>別途用意が必要</small> | ◎<br><small>POI・ストリートビュー等完備</small> | ×<br><small>別途用意が必要</small> | ×<br><small>別途用意が必要</small> |
| **導入容易性** | 学習コストの低さ | ◯<br><small>中程度（Style Spec習得）</small> | ◎<br><small>SDK・ドキュメント充実</small> | ◎<br><small>非常に軽量・容易</small> | △<br><small>APIが冗長で高難度</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **MapLibre GL JS** | Mapbox GL JS発のOSS WebGL2ベクター地図エンジン | 無料・高パフォーマンス・3D/Globe表現・大企業の支援 | タイルデータや検索APIは別調達が必要 | コストと自由度を重視しつつ、モダンで高性能なWeb地図を構築したい場合 |
| **Google Maps Platform** | Googleが提供する包括的な地図・位置情報クラウド基盤 | 世界最高峰のPOI・ストリートビュー・ルート検索精度 | 大規模利用時のコスト増、利用規約・データ制約 | 地図データ・検索・経路案内をワンストップで高品質に組み込みたい場合 |
| **Leaflet** | 軽量・シンプルな定番2D Web地図ライブラリ | 導入が極めて簡単、バンドルサイズが小さい、プラグイン豊富 | 大量データ描画性能やベクタータイル・3D表現に弱い | 小〜中規模の2D地図や店舗マップを素早く実装したい場合 |
| **OpenLayers** | 本格的なWebGIS向け高機能OSSライブラリ | WMS/WFS/GML/GeoTIFFや座標系変換への圧倒的対応力 | API設計が重厚で学習コストが高い | 学術・自治体・エンタープライズで多様なGIS標準フォーマットを扱う場合 |

## **18. 総評**

* **総合的な評価**:
  * MapLibre GL JSは、ライセンス変更に伴うフォークから完全に脱却し、WebGL2ベースの高性能ベクター地図描画エンジンとして業界の有力標準へ成長しました。2026年7月のv6.0.0によるESM専用化・WebGL2必須化以降も月複数回のペースで活発に進化しており、コスト効率・拡張性・表現力のバランスに優れています。
* **推奨されるチームやプロジェクト**:
  * ベンダーロックインを避けつつ高性能なカスタム地図を構築したいWeb開発チーム
  * AWS（Amazon Location Service）、Azure Maps、MapTiler、あるいはPMTiles等のセルフホスト構成を採用するプロダクト
  * 物流・不動産・防災・都市デジタルツイン（Project PLATEAU等との連携を含む）など、大量の空間データや3D表現を扱うプロジェクト
* **選択時のポイント**:
  * POIデータやストリートビュー、ジオコーディングまで一括で必要なら**Google Maps Platform**、極めてシンプルな2D地図なら**Leaflet**、専門的なGIS標準フォーマットや座標系変換が必須なら**OpenLayers**が適しています。一方、自由度とパフォーマンスを重視したモダンなベクターマップ／3D表現を求める場合、**MapLibre GL JS**は最有力候補となります。
