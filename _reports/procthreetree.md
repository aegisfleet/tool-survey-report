---
title: ProcThreeTree (TreeGen Studio) 調査レポート
tool_name: ProcThreeTree
tool_reading: プロック・スリー・ツリー / ツリージェン・スタジオ
category: 3Dモデル生成
developer: SamG-Coder
official_site: https://samg-coder.github.io/ProcThreeTree/
date: '2026-12-25'
last_updated: '2026-12-25'
tags:
  - オープンソース
  - 開発者ツール
  - 3D
  - WebGL
  - 自動化
description: ブラウザ上で2,137種の樹木・植物・岩・森林シーンをプロシージャル生成し、Unity・Unreal・Godot・Blender・Three.jsなどへエクスポートできるMITライセンスのオープンソースツール。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - ゲーム開発者
    - 3Dアーティスト
    - WebGL/Three.js開発者
  latest_highlight: 2026年12月のv2.24.0で切断面（年輪・心材・辺材）表現、Scene Designerのつる性・垂下植物ツール、228種の低木向けブランチカードに対応
  update_frequency: 高
evaluation:
  score: 88
  base_score: 70
  plus_points:
    - point: 8
      reason: 2,137種のプリセット、LOD・インポスター自動生成、Scene Designer、Shader Graphまでブラウザ完結で提供
    - point: 5
      reason: Unity・Unreal(Nanite対応)・Godot・Blender・GIANTS Engine・Roblox・Three.jsへの幅広い連携とオフライン版提供
    - point: 4
      reason: 日本語を含む17言語対応とMITライセンスによる商用利用のしやすさ
    - point: 4
      reason: WebMCP対応やローカルJS API、655KBのオンデバイスBERT-Tiny自然言語入力など先進的な機能群
  minus_points:
    - point: -3
      reason: 2026年12月公開の新興プロジェクトであり、エンタープライズ向けの公式SLA・長期サポート実績やレビューサイトの登録はまだ少ない
  summary: 商用ソフトに迫る多機能なプロシージャル植生・シーン生成環境を完全無料・MITライセンス・ブラウザ完結で提供する極めて完成度の高いOSSツール。
links:
  github: https://github.com/SamG-Coder/ProcThreeTree
  documentation: https://samg-coder.github.io/ProcThreeTree/docs/index.html
videos:
  youtube: https://youtu.be/NB5dgaaADbM
  youtube_shorts: https://youtu.be/2w-xz2tcFdg
relationships:
  related_tools:
    - Blender
    - Forma
    - GNM
---

# **ProcThreeTree (TreeGen Studio) 調査レポート**

## **1. 基本情報**

* **ツール名**: ProcThreeTree（アプリケーション名: TreeGen Studio / npmパッケージ名: `threejs-tree-gen`）
* **ツールの読み方**: プロック・スリー・ツリー / ツリージェン・スタジオ
* **開発元**: SamG-Coder（GitHub個人開発者、MITライセンスで公開）
* **公式サイト**: [https://samg-coder.github.io/ProcThreeTree/](https://samg-coder.github.io/ProcThreeTree/)
* **関連リンク**:
  * GitHub: [https://github.com/SamG-Coder/ProcThreeTree](https://github.com/SamG-Coder/ProcThreeTree)
  * ドキュメント: [https://samg-coder.github.io/ProcThreeTree/docs/index.html](https://samg-coder.github.io/ProcThreeTree/docs/index.html)
  * リリース一覧: [https://github.com/SamG-Coder/ProcThreeTree/releases](https://github.com/SamG-Coder/ProcThreeTree/releases)
* **カテゴリ**: 3Dモデル生成
* **概要**: ProcThreeTree（TreeGen Studio）は、Webブラウザ（WebGL2）上で樹木・低木・草花・農作物・シダ・菌類・岩・森林シーンをプロシージャル生成できる無料・オープンソースの3Dアセット制作スタジオです。すべてのジオメトリとPBRテクスチャはレシピ（パラメータとシード値）からローカル環境で生成され、外部サーバーへのアップロードなしで動作します。生成したアセットやシーンは、Unity、Unreal Engine（Nanite対応）、Godot、Blender、GIANTS Engine、Roblox Studio、Three.jsへ直接エクスポートできます。

## **2. 目的と主な利用シーン**

* **解決する課題**: 商用植生制作ソフト（SpeedTreeやPlantFactory等）は高額なサブスクリプション費用や学習コストが障壁となり、Blender等での手動制作ではLOD生成・風アニメーション・コライダー設定・インポスター作成に多大な工数がかかるという課題を、ブラウザ完結かつMITライセンスの統合環境で解決します。
* **想定利用者**: インディー〜中規模のゲーム開発者、3D環境アーティスト、WebGL/Three.jsエンジニア、建築ビジュアライゼーション制作者、AIエージェント連携を試みる技術者。
* **利用シーン**:
  * ゲームエンジン（Unity / Unreal Engine / Godot / Roblox）向けの軽量なLOD・ブランチカード・コライダー付き樹木や低木の量産。
  * Three.jsを用いたWeb3Dアプリやデジタルツインへの、風揺れアニメーション・深度インポスター付き森林の組み込み。
  * Scene Designerによる地形スカルプト、草地ペイント、垂下植物（ツタ等）の配置、ログ切断、ライティングを含む環境シーンの一括構築。
  * 自然言語（英語）での樹木指定やWebMCP経由でのAIブラウザエージェントによるパラメトリックな植生デザイン自動化。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["種別の選択・自然言語入力"]
    E["外観・LOD・エクスポート確認"]
  end
  subgraph Studio["TreeGen Studio (ブラウザ)"]
    B["レシピから形状・テクスチャ生成"]
    C["枝編集・ペイント・シーン配置"]
    D["LOD・インポスター・変換データ生成"]
  end
  subgraph Engine["ゲームエンジン / 外部ツール"]
    F["Unity・Unreal・Godot・Blender等へ取込"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがプリセット検索や自然言語プロンプトでベースモデルを選ぶと、ブラウザ内のTreeGen Studioがローカルでジオメトリとテクスチャを生成します。枝の描画・ペイント・地形や垂下植物の配置、LOD・インポスターのベイクを経てエクスポートを確認し、UnityやUnreal Engine、Godot、Blender、Three.jsなどの外部環境へ取り込みます。

## **3. 主要機能**

* **2,137種のプロシージャルモデルライブラリ**: 958種の樹木に加え、低木、花、農作物、シダ、菌類、岩、景観アセット（ミシガン在来植物や128種のニュージーランド植物コレクション等）を収録し、すべて編集可能なレシピとして提供します。
* **形状・枝・成長シミュレーション編集**: シード値、樹高、樹齢、枝の描画（Branch sketch）、剪定・台木設定、水・土壌・日照・風向き・肥料を考慮した経年成長シミュレーション、さらに切断面（樹皮・辺材・心材・年輪）を持つ切断・伐採表現（Cut trunk / Cut stems）を備えています。
* **自然言語からの樹木生成（Describe a tree）**: 655KBのファインチューニング済みGoogle BERT-Tinyモデル（Apache 2.0）をブラウザ内でローカル実行し、英語の説明文から幹・樹皮・葉のソースとシード値を自動設定できます（オフライン版でも動作）。
* **樹皮・葉のペイントとカスタムテクスチャ取込**: 3Dモデル上への直接ストローク投影や2D共有テクスチャ編集に対応し、ノーマルマップ等のマテリアルマップを自動生成します。PNG/JPEG/WebP形式の外部PBRテクスチャ（ノーマル、ハイト、ORMパック等）のインポートも可能です。
* **Shader Graphとスタイル表現**: ノードベースのシェーダーグラフを内蔵し、フォトリアルなPBRからアニメ調（セルシェーディング）まで表現を切り替えられます。JSONとGLSLのZIPエクスポートにも対応しています。
* **Scene Designer（シーン構築環境）**: 地形スカルプト、草地ペイント、森林配置、壁や棚から垂れ下がる10種の植物をペイントできるHanging plantsツール、丸太切断、ライティング設定まで1画面で行えます。
* **ビヘイビアのビジュアルスクリプティング**: 樹木やシーンに振る舞いを付与するブループリント機能を搭載し、Unity・Unreal Engine・Godot上でも動作する形で出力できます。
* **LOD・ブランチカード・インポスター・風揺れ**: モバイル/ゲーム/クローズアップ向けの自動LOD生成、228種の低木にも対応したブランチカード、深度インポスターのベイク、ボーン付きスケルタルメッシュおよびGPUインスタンシング向けの風揺れ・衝突判定カプセル（`createForestColliders`）生成をサポートします。
* **多彩なエクスポート形式とエンジン連携**: GLB、glTF、FBX、OBJ（+MTL）、USDZ、PLY、STL、BlenderCLI（`.ptt`）、Roblox Studio（GLBおよび編集可能ブロック`.rbxmx`）、スプライトシート、Leaf transforms（JSON）を出力でき、Unity/Unreal/Godot/Blender/GIANTS Engine向けプラグインやキットを提供します。
* **WebMCP対応とローカルJS API**: ブラウザのWebMCP API（`document.modelContext` / `navigator.modelContext`）に19種のツールを登録でき、対応ブラウザエージェントや `window.treeGenStudio` からモデル検索・編集・成長・風・LOD・インポスター・シェーダー操作を実行できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 完全クライアントサイド完結型（ローカルファースト）のWebアプリケーション兼npmライブラリ構成です。ViteでビルドされたWebアプリ（GitHub Pagesでホスティング）およびスタンドアロンHTML（オフライン版 `TreeGen.zip`）として動作し、サーバーサイドへのデータ送信は一切行われません。
* **主要コンポーネントとデータフロー**:
  * **レシピ・ルールエンジン**（`src/rules.js`, `src/catalog.js`, `src/designer.js`）: 種別定義とパラメータ・シード値を検証・解決し、再現性のある中間レシピを構築します。
  * **ジオメトリ・マテリアル生成層**（`src/tree.js`, `src/foliage.js`, `src/bark.js`, `src/cut-wood.js`, `src/hanging/`, `src/rocks/`）: 幹・枝・根・葉・花・切断面・垂下植物・岩のメッシュとプロシージャルPBRテクスチャをローカルで生成します。
  * **リアルタイム最適化・表現層**（`src/lod.js`, `src/impostor.js`, `src/wind.js`, `src/rig.js`, `src/colliders.js`, `src/shader/`）: 複数LOD、深度インポスター、スケルタルメッシュ、風アニメーション、森林空間インデックス付きコライダー、Shader Graph GLSLコンパイルを担当します。
  * **連携・エージェント層**（`src/webmcp.js`, `plugins/`, `scripts/bridge.js`）: ブラウザ内WebMCPレジストリやループバックブリッジを介して、AIエージェントや外部エンジンと構造化データ・バイナリを受け渡します。

```mermaid
flowchart TB
  subgraph Input_Layer["入力・制御層"]
    UI["Studio UI / Scene Designer"]
    Prompt["自然言語入力 (BERT-Tiny 655KB)"]
    Agent["WebMCP / ローカルJS API"]
  end

  subgraph Core_Engine["ProcThreeTree 生成エンジン (ローカル実行)"]
    Rules["レシピ・ルール解決"]
    Geo["形状生成 (樹木・草花・岩・切断面)"]
    Mat["テクスチャ・Shader Graph"]
    Opt["LOD・インポスター・風・コライダー"]
  end

  subgraph Output_Layer["出力・エンジン連携層"]
    Files["GLB / FBX / OBJ / USDZ / RBXMX等"]
    Plugins["Unity / Unreal / Godot / Blender / GIANTS"]
    ThreeJS["threejs-tree-gen (Three.js / WebGPU)"]
  end

  UI --> Rules
  Prompt --> Rules
  Agent --> Rules
  Rules --> Geo
  Rules --> Mat
  Geo --> Opt
  Mat --> Opt
  Opt --> Files
  Opt --> Plugins
  Opt --> ThreeJS
```

* **特筆すべき要素技術**:
  * **WebGL2 / WebGPU対応**: 標準ではThree.js（`0.187.0`）上のWebGL2レンダラーで動作し、`threejs-tree-gen/webgpu` エントリーポイントによるWebGPUサポートも備えています。
  * **オンデバイスML推論**: 英語テキストからの樹木レシピ推定には、655KBの軽量なファインチューニング済みBERT-Tinyモデルがバンドルされており、ネットワーク通信不要で動作します。
  * **空間インデックス付き森林コライダー**: `createForestColliders(forest, mode?)` により、カメラ移動やLOD変更時に再構築を行わず、近傍の幹・枝の衝突カプセルを高速にクエリできます。
  * **WebMCP標準への準拠**: リモートMCPサーバーや待ち受けポートを立てずに、ブラウザページ上で安全にツールレジストリを公開します（ファイルダウンロードにはユーザーの最終クリックが必要）。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Web版**: WebGL2対応ブラウザのみ（アカウント登録・クレジットカード登録不要）。
  * **ローカル開発版**: Node.js 22.12+ または 24、WebGL2対応ブラウザ。
* **インストール/導入**:
  * ブラウザ版は [https://samg-coder.github.io/ProcThreeTree/](https://samg-coder.github.io/ProcThreeTree/) を開くだけで即座に利用できます。
  * オフライン版は [GitHub Releases](https://github.com/SamG-Coder/ProcThreeTree/releases) から `TreeGen.zip` およびエンジン連携用の `TreeGen-Engines.zip` をダウンロードできます。
  * ローカルでスタジオを起動する場合:

  ```bash
  git clone https://github.com/SamG-Coder/ProcThreeTree.git
  cd ProcThreeTree
  npm ci
  npm run dev
  ```

  * Three.jsプロジェクトにライブラリとして組み込む場合（`v2.24.0` の例）:

  ```bash
  npm install three@0.187.0 https://github.com/SamG-Coder/ProcThreeTree/releases/download/v2.24.0/threejs-tree-gen-2.24.0.tgz
  ```

* **初期設定**:
  * APIキーや外部認証の設定は不要です。表示言語はブラウザ設定に自動追従し、両ワークスペースの **Settings → Language** から変更・保存できます（日本語を含む17言語に対応）。
* **クイックスタート**:
  * Three.jsでの最小コード例:

  ```js
  import { ThreeJSTreeGen } from 'threejs-tree-gen'

  const tree = new ThreeJSTreeGen({ species: 'English Oak', seed: 334, height: 10 })
  scene.add(tree)
  // アニメーションループ内で風揺れを更新
  tree.updateWind(elapsedSeconds, 0.5)
  ```

## **6. 特徴・強み (Pros)**

* **完全無料・MITライセンスでの商用利用**: コードだけでなく生成した樹木・植物・テクスチャ・シーンのすべてがMITライセンスでカバーされており、商用ゲームや映像制作にも自由かつ無償で利用できます（クレジット表記は任意）。
* **圧倒的なプリセット数と生成速度**: 2,137種のモデルを収録し、v2.23.0の最適化により典型的な樹木の生成時間がローカルテストで61msから33msへ高速化されています。
* **ゲーム制作パイプラインへの深い統合**: 単なるメッシュ出力にとどまらず、LOD、ブランチカード、深度インポスター、Unreal Nanite、Robloxの20,000トライアングル自動分割、GIANTS Engine `.i3d` コンバータ、コライダー生成まで実務要件を網羅しています。
* **プライバシー重視のローカル完結設計**: ジオメトリ生成、ペイント、BERT-Tinyによるプロンプト解析までブラウザ内で完結し、オフライン版ZIPも提供されます。
* **日本語UI対応とAIエージェント親和性**: 日本語を含む17言語にUIが対応しているほか、WebMCPツールパネルを標準搭載し、次世代のAI支援ワークフローを先取りしています。

## **7. 弱み・注意点 (Cons)**

* **プラグインのバージョン追従が必要**: v2.24.0で切断面表現用の3つ目のパーツ `cut` が追加されたように、仕様拡張時にはUnity/Unreal/Godot側のプラグインを同時に更新する必要があります（古いプラグインではインポート時にエラー停止）。また、BlenderCLI（`.ptt`）出力では切断面に樹皮が表示される制約が残っています。
* **自然言語入力は英語のみ**: 組み込みのBERT-Tinyモデルによる「Describe a tree」機能は英語プロンプト専用です。UIは日本語化されていますが、ライブラリ検索も英語の一般名・学名・タグを使用します。
* **プロジェクトの成熟度と歴史**: 2026年12月に公開されたばかりの新しい個人主導OSSであり、大規模スタジオでの長期運用実績やエンタープライズ向けSLAは確立されていません。
* **Blenderの表現再現の制約**: 風揺れアニメーション、カスタム樹皮シェーダー、エディタライティングはランタイム効果であるため、静的メッシュ形式（GLB/OBJ等）で他ツールへ移す際はシェーダー設定の再構築や専用プラグインの利用が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
| --- | --- | --- |
| **OSS / Web版 / オフライン版** | 無料 | 全機能（2,137モデル、Scene Designer、Shader Graph、全エクスポート形式、エンジン連携プラグイン、Three.jsモジュール）を制限なく利用可能（MITライセンス） |

* **課金体系**: 完全無料・オープンソース（課金なし）。
* **無料トライアル**: 全機能が最初から無償で利用できるため、トライアルやアカウント登録の概念はありません。

## **9. 導入実績・事例**

* **導入企業**: 公式サイトでの法人導入企業の公開事例なし。2026年12月公開の新規OSSプロジェクトのため、企業名ベースの公開事例はまだありません。
* **導入事例**: 公開事例なし。ただし、Unity 6、Unreal Engine 5.9、Godot 4.5+、Blender 5.2+の4エディタで同一の100本の木を再現したデモ動画や、Farming Simulator 25（GIANTS Engine）向けコンバータの活用、3D系メディア「3D人（3dnchu）」での紹介など、インディーゲーム・WebGL・CG制作分野での試用・検証が報告されています。
* **対象業界**: インディーゲーム開発、Web3D/メタバース制作、建築・景観ビジュアライゼーション、教育・シミュレーション。

## **10. サポート体制**

* **ドキュメント**: 公式サイト上でチュートリアル（最初の樹木・最初のシーン・エンジンへの出力）、ガイド、ライブラリ解説、APIリファレンス、トラブルシューティングまで体系的に整備されています（[ドキュメント](https://samg-coder.github.io/ProcThreeTree/docs/index.html)）。
* **コミュニティ**: [GitHub Issues](https://github.com/SamG-Coder/ProcThreeTree/issues) を中心に機能要望・不具合報告・コントリビューション（テスト追加等）が非常に活発に行われています。
* **公式サポート**: 商用サポート窓口（メール/チャット/電話/SLA）は提供されていません。不具合報告や質問はGitHub Issues（主に英語）経由となります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: npmモジュール `threejs-tree-gen` によるJavaScript API、ブラウザ内グローバルオブジェクト `window.treeGenStudio`、および19種のWebMCPツールレジストリを提供しています。また、`npm run bridge` によるローカルループバックブリッジで外部エンジンエディタから呼び出すことも可能です。
* **外部サービス・エンジン連携**:
  * Unity 6（専用プラグイン / シーンプロジェクト出力）
  * Unreal Engine 5.9（Nanite対応プラグイン / シーンプロジェクト出力）
  * Godot 4.5+（専用アドオン / シーンプロジェクト出力）
  * Blender 5.2+（専用アドオン / `.blend` シーン出力 / `.ptt` BlenderCLI）
  * GIANTS Engine / Farming Simulator 25（`.i3d` コンバータ `treegen_giants.py`）
  * Roblox Studio（GLB / `.rbxmx` 編集可能ブロック）
  * Three.js（`threejs-tree-gen` モジュール / Webプレイヤー）
  * WebMCP対応ブラウザエージェント

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
| --- | :---: | --- | --- |
| **Three.js (WebGL2 / WebGPU)** | ◎ | 公式npmモジュール `threejs-tree-gen` を提供し、風・LOD・森林コライダーを直接実行可能 | Three.js `0.187.0` 系へのバージョン依存に注意 |
| **Unity / Unreal Engine / Godot** | ◎ | 専用プラグイン・アドオン・シーン丸ごと出力（Nanite対応含む）を公式提供 | `cut` パーツ追加等の更新時はプラグイン側も要更新 |
| **Blender (5.2+)** | ◎ | アドオンおよび `.blend` 出力に対応 | BlenderCLI（`.ptt`）は切断面の木目表示が未対応 |
| **Roblox Studio** | ◯ | 20,000トライアングル自動分割GLBと編集可能ブロック `.rbxmx` に標準対応 | コリジョン設定はStudio側でインポート後に調整が必要 |
| **Python / その他カスタムエンジン** | ◯ | GLB/FBX/OBJ/USDZ/PLY/STLやJSON出力、GIANTS向けPythonスクリプトを完備 | 独自の風シェーダー等はターゲット側で再実装が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: クラウドアカウント、SSO、APIキー、2段階認証は不要です。ブラウザまたはローカルマシン上で完結する設計のため、認証情報の管理リスクがありません。
* **データ管理**: すべての生成処理・テキスト解析・ファイル出力はユーザーのローカル端末上で行われ、外部サーバーへのデータアップロードは行われません。プロジェクト共有URLを使う場合のみレシピデータがURLフラグメントに埋め込まれるため（64KiB上限）、共有時はレシピ自体と同等の扱いが必要です。WebMCP機能はデフォルトで信頼できるブラウザエージェントからの利用が前提となっており、任意スクリプト実行・ファイルシステムアクセス・外部ネットワーク通信・自動ダウンロードは許可されていません。リリース配布物にはSHA-256チェックサムが付与されています。
* **準拠規格**: 個人開発のクライアントサイドOSSであるため、ISO 27001・SOC 2・ISMAP等のエンタープライズ向け第三者認証は取得していません。ライセンスはMIT License（組み込みBERT-TinyモデルはApache 2.0）です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ブラウザを開くとすぐにプレビューキャンバスとパラメータパネルが利用でき、デスクトップだけでなくモバイル画面レイアウトにも配慮されています。プリセット検索、スライダー調整、3D上への直接ブランチ描画・ペイント、テーマ切替（クリスマス等）まで直感的に操作でき、日本語UIにも対応しています。
* **学習コスト**: 既存の2,137種プリセットを選んでサイズやシード値だけ調整してGLB出力する用途なら数分で習得できます。一方、Shader Graphのカスタム構築、ルートサイト（地形・プロップ）への根のフィッティング、エンジン別プラグイン連携、WebMCP自動化まで使いこなすには公式ガイドの参照が推奨されます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **用途に応じたLODプロファイル選択**: クローズアップ・映像用途は **Close-up · 3D**、ゲームやWeb用途は **Game** や **Mobile** とブランチカード（低木228種含む）を組み合わせ、ポリゴン数と描画負荷を抑えます。
  * **レシピJSONとシード値のバージョン管理**: メッシュの巨大バイナリだけでなく、軽量なレシピJSONをGit等で管理することで、後から樹齢・季節・LODレベルを変更して再生成できます。
  * **ラウンドトリップ確認とプラグイン同期**: エンジンへ持ち込む際は `TreeGen-Engines.zip` を本体リリースと同じバージョンに揃え、特にGodotでは高精度な配置が必要な場合にメッシュ圧縮を無効化してインポートします。
* **陥りやすい罠 (Antipatterns)**:
  * **古いプラグインで切断面付きモデルを読み込む**: v2.24.0以降の切断面（`cut` パーツ）を含むファイルは旧プラグインでエラーになるため、必ず最新版に更新します。
  * **OBJ形式の透過マップ取り違え**: OBJ出力時は `leaf-opacity.png` を不透明度マスクとして設定し、ダブルサイド・アルファクリッピングを有効にしないと葉が四角い板として描画されます。
  * **信頼できないエージェントへのWebMCP接続**: WebMCP有効時はブラウザ上のレシピをエージェントが読み書きできるため、必ず信頼できるエージェントのみを接続します。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、YouTube解説・デモコメント、国内CGメディア（3D人 / 3dnchu）、GitHubリポジトリ動向（2026年12月公開の新規OSSのため、G2・Capterra・ITreviewにレビューの登録なし）。
* **総合評価**: G2/Capterra/ITreview上のスコアは未登録。GitHubでは公開から約2週間（2026-12-11〜2026-12-25）で **1,522 Stars / 201 Forks** を獲得しており、コミュニティから極めて高い注目を集めています。
* **ポジティブな評価**:
  * **アクセシビリティの高さ**: ブラウザを開くだけですぐに使える点や、SpeedTree等の高額な商用ツールの無料・MIT代替として活用できる点が高く評価されています（YouTube・Reddit）。
  * **制作工数の大幅削減**: 自動LOD、ブランチカード、インポスター、ペイント、テライン構築まで備え、ゲームエンジンへのエクスポートがスムーズである点が好評です（3dnchu・YouTube）。
  * **活発なOSS開発と品質**: ほぼ毎日レベルで機能追加や実種ベースのデータ改善が行われており、Issueでの要望反映も非常に速い点が評価されています（GitHub）。
* **ネガティブな評価 / 改善要望**:
  * **一部種別の形状・カード品質の調整**: Issue上では、茂みの密度・葉の丸み・風による植物全体の揺れ方・特定樹種のブランチカード構成などに対する細かな改善要望が寄せられています（GitHub Issues）。
  * **エンジン間での細かい差異**: 切断面（`cut` パーツ）のBlenderCLI非対応や、他ツール取り込み時のアルファクリップ・メッシュ圧縮設定など、パイプライン固有の注意点が存在します（公式ドキュメント・CHANGELOG）。
  * **専用レビューの少なさ**: 公開直後のため、大規模商用タイトルでの長期運用フィードバックはまだ十分に蓄積されていません（Reddit・レビューサイト調査結果）。
* **特徴的なユースケース**:
  * 100本の同一シード樹木をUnity・Unreal・Godot・Blenderの4環境で横断比較するベンチマーク／パイプライン検証。
  * 既存のGIANTS Engine（Farming Simulator 25）MOD制作向けへの `.i3d` 変換ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-25**: ブランチカードの軽量化、樹冠の丸み改善、およびオープンIssueの修正をマージ（#88）。
* **2026-12-24**: Spawn MODのプロジェクトビルド対応と、風揺れ時に植物全体が弾んでしまう不具合の修正（#87）。
* **2026-12-23**: **v2.24.0 リリース**。切断面（樹皮・辺材・心材・年輪）を生成する Cut trunk / Cut stems、Scene Designerの **Hanging plants（垂下植物）** ツール、228種の低木向けブランチカード、高さによる葉の制限スライダー（Lowest/Highest leaves）を追加。生成した植物がMITライセンス対象である旨をREADMEに明記。
* **2026-12-22**: **v2.23.0 リリース**。100種のニュージーランド植物を追加し総モデル数が2,137種に到達。ツリー生成速度を大幅改善（ローカルテストで61ms→33ms）。
* **2026-12-22**: **v2.22.0 リリース**。ライブラリ全体のサムネイル・更新日・ポリゴン数を刷新し、多数の樹種・針葉樹・花果実・樹皮の品質修復と言語パック更新を実施。
* **2026-12-21**: **v2.21.0 リリース**。伐採後の萌芽（コピス／ポーラード）設定、分岐ブランチカード、竹プロポーション調整、PNG/JPEG/WebPカスタムPBRテクスチャ取込を追加。
* **2026-12-20**: **v2.20.0 リリース**。森林の空間インデックス付き衝突判定 `createForestColliders`、および **GIANTS Engine (Farming Simulator 25)** 用 `.i3d` コンバータを追加。

(出典: [GitHub Releases](https://github.com/SamG-Coder/ProcThreeTree/releases) / [CHANGELOG.md](https://github.com/SamG-Coder/ProcThreeTree/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | ProcThreeTree | SpeedTree | PlantFactory | Blender (Geometry Nodes) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **導入・コスト** | 無料 / OSS / 商用利用 | ◎<br><small>完全無料・MIT</small> | ×<br><small>有料サブスク</small> | △<br><small>有料ライセンス中心</small> | ◎<br><small>完全無料・GPL</small> |
| **導入・コスト** | ブラウザ完結動作 | ◎<br><small>WebGL2・インストール不要</small> | ×<br><small>デスクトップ専用</small> | ×<br><small>デスクトップ専用</small> | ×<br><small>デスクトップ専用</small> |
| **生成・表現** | 植物プリセットの豊富さ | ◎<br><small>2,137種標準収録</small> | ◯<br><small>ライブラリ別売等あり</small> | ◎<br><small>高精度な植物種</small> | △<br><small>標準は最小限</small> |
| **生成・表現** | ゲーム向け最適化 (LOD/風/インポスター) | ◎<br><small>自動生成を標準装備</small> | ◎<br><small>業界標準水準</small> | ◯<br><small>リアルタイム出力対応</small> | △<br><small>原則手動構築</small> |
| **生成・表現** | 映画・AAA実績と成熟度 | △<br><small>2026年12月公開</small> | ◎<br><small>AAA・VFX標準</small> | ◎<br><small>建築・映像実績豊富</small> | ◎<br><small>幅広い制作実績</small> |
| **連携・拡張** | 外部エンジンプラグイン | ◎<br><small>Unity/UE/Godot/Blender/Three.js</small> | ◎<br><small>UE/Unityに強固統合</small> | ◯<br><small>主要DCC/レンダラー対応</small> | ◯<br><small>汎用エクスポート中心</small> |
| **非機能要件** | 日本語UI対応 | ◯<br><small>17言語対応（検索は英語）</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | ◎<br><small>完全日本語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
| --- | --- | --- | --- | --- |
| **ProcThreeTree** | ブラウザ完結・MITライセンスのプロシージャル植生＆シーンスタジオ | 2,137モデル、LOD/インポスター/風/シーン編集/WebMCPまで完全無料 | 公開直後で長期実績・商用SLAがない | コストゼロで高品質な植生を即座に生成し、複数エンジンやThree.jsで活用したい場合 |
| **SpeedTree** | AAAゲーム・VFX業界標準の植生制作ツール | 圧倒的な実績、洗練されたノード編集、UE/Unityとの強固なランタイム統合 | 有料サブスクリプション、学習コストが高め | 予算と品質要求が高く、AAA規模の商用ゲーム・映画パイプラインで運用する場合 |
| **PlantFactory** | 植物学的精度を重視したデジタル植生制作ソフト | 建築ビジュアライゼーションや映像向けの極めて高いディテールと生態表現 | 高負荷になりやすく、オフラインレンダリング寄り | 建築パースや映画背景でフォトリアルな植物表現を追求する場合 |
| **Blender** | 統合型オープンソース3DCGソフトウェア | Geometry Nodesによる無限のカスタマイズ性と完全日本語・無料環境 | ゲーム向けLOD・風・カード化を自前で組む手間が大きい | 植生以外の3Dモデリングやアニメーションまで1つのソフトで完結させたい場合 |

## **18. 総評**

* **総合的な評価**:
  * ProcThreeTree（TreeGen Studio）は、2026年12月に公開されたばかりの新興プロジェクトでありながら、2,137種のモデルライブラリ、切断面や垂下植物を含むScene Designer、自動LOD・インポスター・コライダー、主要ゲームエンジン向けプラグイン、さらにはオンデバイス自然言語生成やWebMCP対応までを**ブラウザ完結・完全無料・MITライセンス**で統合した極めて完成度の高いツールです。
* **推奨されるチームやプロジェクト**:
  * 予算を抑えつつゲーム品質の植生アセットを効率よく制作したいインディーゲーム開発者、Three.js / WebGLで動的な森林・自然環境を構築するフロントエンドエンジニア、AIブラウザエージェントを活用したアセット生成ワークフローを検証したい技術チームに強く推奨できます。
* **選択時のポイント**:
  * 「導入コストゼロですぐに使える」「Unity/Unreal/Godot/Blender/Three.jsへ幅広く出力できる」点が最大の決め手になります。一方で、エンタープライズ向けの長期サポート契約やAAA制作での長年の検証実績が必須のプロジェクトでは、SpeedTreeやPlantFactoryなどの商用ツールと比較検討するのが適切です。
