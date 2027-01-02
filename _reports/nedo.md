---
title: NeDO 調査レポート
tool_name: NeDO
tool_reading: ネド
category: 機械学習フレームワーク
developer: Dalian University of Technology / NVIDIA
official_site: https://zhoujingyu.com/nedo/
date: '2027-01-02'
last_updated: '2027-01-02'
tags:
  - AI
  - オープンソース
  - 開発者ツール
  - Python
  - ローカルAI
description: 陰的オイラー法の増分ポテンシャルを教師なし学習した約11万パラメータのGNNで反復最小化し、高速かつ貫通ゼロの布・変形体物理シミュレーションを実現する学習型反復ソルバー。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 物理シミュレーション研究者
    - CG・VFXエンジニア
    - ロボティクス開発者
  latest_highlight: 2026年12月下旬にCUDA Graphによる学習時接触クエリ高速化、高速衝突バックエンド、梁の再現性ベンチマークを相次いで追加
  update_frequency: 高
evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 8
      reason: 約11万パラメータの軽量GNNでVBD比2桁・Newton比4桁低い残差と貫通ゼロを両立し、単一GPUでリアルタイム超のシミュレーションを実現
    - point: 5
      reason: 教師データ不要の完全教師なし学習（RTX 4090単体で約48〜98分で収束）と、複数層衣服・体積弾性体・ロボット操作・位相変化への高い汎化性能
    - point: 5
      reason: Apache License 2.0のOSS公開で、公開後1ヶ月足らずでGitHubスター約2,900超とBlender・Houdini・WebGPU等の活発なコミュニティ移植が形成
    - point: 3
      reason: CUDA Graph対応や高速衝突バックエンド統合など、2026年12月の公開以降も極めて高頻度な開発が継続
  minus_points:
    - point: -3
      reason: 公式スタンドアロン実装はLinux + NVIDIA GPU（CUDA 12）前提であり、Apple SiliconやAMD GPU等ではコミュニティ移植版が必要
    - point: -2
      reason: 公式ドキュメント・論文・コミュニティ情報は英語中心で、日本語ドキュメントや日本語UIは未整備
    - point: -2
      reason: 実ゲーム等へのリアルタイム組み込みでは、1衣装あたり約10〜12msの負荷（60FPS予算の大部分）となる点が課題として報告されている
  summary: 教師なし・超軽量モデルで貫通ゼロと圧倒的な収束速度・汎化性能を両立した画期的な学習型物理ソルバー。公式実装の環境制約やゲーム向け最適化は今後の課題だが、研究・CG・ロボティクス分野での実用価値は極めて高い。
links:
  github: https://github.com/zhojyu/nedo
  documentation: https://arxiv.org/abs/2612.31513
relationships:
  related_tools:
    - PyTorch
    - NVIDIA SimReady Assets
    - Blender
    - ComfyUI
---

# **NeDO 調査レポート**

## **1. 基本情報**

* **ツール名**: NeDO（Neural Deformable Optimizer）
* **ツールの読み方**: ネド
* **開発元**: Dalian University of Technology / NVIDIA（Jingyu Zhou, Chenyang Zhou, Junjie Cao, Miles Macklin, Anka He Chen）
* **公式サイト**: [https://zhoujingyu.com/nedo/](https://zhoujingyu.com/nedo/)
* **関連リンク**:
  * GitHub: [https://github.com/zhojyu/nedo](https://github.com/zhojyu/nedo)（Apache License 2.0 / 2027年1月時点で約2,891 Stars・326 Forks）
  * ドキュメント（論文）: [arXiv:2612.31513](https://arxiv.org/abs/2612.31513) / [PDF](https://zhoujingyu.com/nedo.pdf)
  * 関連統合: [Newton-Neural PR #8 (`SolverNeDO`)](https://github.com/newton-physics/newton-neural/pull/8)
  * デモ動画: [YouTube](https://www.youtube.com/watch?v=L8yE6wU7ZVw)
* **カテゴリ**: 機械学習フレームワーク
* **概要**: NeDO（Neural Deformable Optimizer）は、布（クロス）や体積弾性体（ソフトボディ）などの物理シミュレーション向けに設計された学習型反復ソルバーである。シミュレーション結果を一度に予測する従来のワンショット型ニューラル手法とは異なり、陰的オイラー法の増分ポテンシャルを反復的に最小化する更新ステップを約11万パラメータの軽量GNN（グラフニューラルネットワーク）で予測する。これにより、DAT（Divide and Truncate）等の数値的な貫通回避処理を反復間に組み込みながら、単一GPU上で貫通ゼロ（penetration-free）かつ高速なシミュレーションを実現している。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の数値ソルバー（Newton法やVBDなど）は計算コストが高く、高解像度メッシュや極端な剛性比・質量比で収束悪化や発散（NaN）を起こしやすい。一方、従来の学習ベース（ワンショット型）シミュレータは反復収束ができず、1フレームあたり数百〜数千件の自己交差・貫通を蓄積しやすいという課題を抱えていた。NeDOはこの両者の弱点を、「物理の増分ポテンシャルを学習型オプティマイザで反復最小化する」アプローチで解消する。
* **想定利用者**: 物理シミュレーション・コンピュータグラフィックス（CG）研究者、VFX・3DCGエンジニア、ロボティクス／フィジカルAI開発者、ゲーム・インタラクティブコンテンツ開発者。
* **利用シーン**:
  * 多層衣服（ジャケット・シャツ・スカート等）の激しい人体モーションに対する貫通ゼロのクロスシミュレーション
  * ロボットアーム（Franka等）による布の折りたたみ・把持・操作タスクの高速シミュレーション
  * 四面体メッシュによる体積弾性体（ソフトボディ）、縫い合わせ（stitching）、塑性変形、引き裂き・破壊などの物理実験
  * ブラウザ（WebGPU）やBlender・Houdini・Maya・Unreal Engine 5・Unity 6等でのインタラクティブ検証・ベイク（コミュニティ移植版を活用）

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー・研究者"]
    A["シーン設定と重みを指定"]
    E["動画確認・Blender出力"]
  end
  subgraph Solver["NeDOソルバー"]
    B["増分ポテンシャルと勾配を計算"]
    C["GNNで頂点更新量を予測"]
  end
  subgraph Collision["衝突・描画基盤"]
    D["DAT貫通回避・接触更新"]
    F["PyVista・Blenderへ出力"]
  end
  A --> B
  B --> C
  C --> D
  D -->|"反復収束まで実行"| B
  D -->|"ロールアウト保存"| F
  F --> E
```

* **代表的な流れ**: ユーザーがシーン設定（YAML）と事前学習済み重み（`checkpoints/2026-12-05.pt`）を指定して推論を実行すると、NeDOソルバーが勾配計算とGNNによる頂点更新を繰り返し、各反復間に衝突・貫通回避処理（DAT）を挟むことで貫通ゼロの状態を維持しながら結果を出力する。

## **3. 主要機能**

* **勾配ベースの学習型反復ソルバー**: 現在および直前の増分ポテンシャルの勾配と過去の更新量のみを入力として頂点位置の更新量を出力する。実行時に材料パラメータ、レスト形状、明示的なヘッセ行列への依存を必要としない。
* **貫通ゼロ（Penetration-Free）の衝突処理統合**: 各反復の出力が通常の最適化状態として扱えるため、Newton由来のDAT（Divide and Truncate）による貫通回避処理や接触更新を反復ループ内に直接組み込める。
* **完全教師なし学習（Self-Supervised / Unsupervised）**: 教師ソルバーや事前計算されたシミュレーションデータを一切用いず、陰的オイラー法の増分ポテンシャルそのものを損失関数として学習する。
* **超軽量モデルと短時間学習**: ネットワークは約11万パラメータ（公式WebGPUデモ表記では114K params、9D GNN）と極めて小さく、単一GPU（RTX 4090）上で50万ステップの学習が約48分47秒（論文掲載の最適化前計測では98分）、VRAM約9〜10GBで完了する。
* **未学習シナリオへの高い汎化性能**: 単層衣服15アセットと56種の人体モーションのみで学習されているにもかかわらず、再学習なしで多層衣服、縫い合わせエネルギー、塑性変形、体積弾性体（四面体メッシュ）、ロボット操作、位相変化（引き裂き・貫通・ガラス破砕）に汎化する。
* **計算予算に応じた精度制御（Anytime性）**: 少ない反復回数（例: 5回）で高速に動作させたり、反復回数を増やして（例: 20〜30回）数値的収束へ近づけたりと、速度と精度のトレードオフを柔軟に調整できる。
* **選択可能な衝突検出バックエンド**: 標準の `counting` バックエンドに加え、`fast-collision-detection` を統合した高速衝突バックエンド（`--collision-backend hybrid` / `fcd`）を選択可能。
* **非連結メッシュ向けスケーリング（Per-component Scaling）**: 互いに分離した複数オブジェクトを含むシーンで勾配スケールが干渉するのを防ぐ `scale_scope` オプションを搭載。
* **CUDA Graph・NVIDIA Warpによる高速実行**: 推論ループおよび学習時の接触クエリにNVIDIA WarpとCUDA Graphリプレイを活用し、GPUカーネル起動オーバーヘッドを最小化する。
* **レンダリング・Blenderエクスポート機能**: `render.py`（PyVista + imageio-ffmpeg）による動画出力に加え、`render_blender.py` によるアニメーション付きBlenderシーン（`.blend` + `rollout_cache/`）出力に対応。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Config_Layer["入力・設定層"]
    YAML["シーン設定 (config.yaml)"]
    Weights["事前学習済み重み (2026-12-05.pt)"]
    Mesh["メッシュ・モーション (SMPL / OBJ)"]
  end
  subgraph Core_Loop["NeDO反復最適化ループ (NVIDIA Warp / CUDA Graph)"]
    Energy["エネルギー・勾配計算<br>(弾性・接触・縫合)"]
    GNN["軽量GNN (約114K params)<br>width=96, depth=1"]
    Scale["適応的スケーリング<br>(global / per-component)"]
    DAT["衝突検出・DAT貫通回避<br>(Body BVH / Broad-phase)"]
  end
  subgraph Output_Layer["出力・可視化層"]
    Rollout["ロールアウト結果"]
    PyVista["動画レンダリング (render.py)"]
    Blender["Blender出力 (render_blender.py)"]
  end
  YAML --> Energy
  Mesh --> Energy
  Weights --> GNN
  Energy -->|"現在・過去の勾配"| GNN
  GNN -->|"更新方向"| Scale
  Scale -->|"頂点位置更新"| DAT
  DAT -->|"次反復へ"| Energy
  DAT -->|"ステップ確定"| Rollout
  Rollout --> PyVista
  Rollout --> Blender
```

* **アーキテクチャ**: ローカルGPU実行型のスタンドアロンPythonライブラリ（PyTorch + NVIDIA Warp）。物理エネルギー評価・衝突検出・GNN推論のすべてがGPU上で完結する設計。
* **主要コンポーネントとデータフロー**:
  * `nedo/energy/`: 弾性エネルギー（三角形メッシュ・四面体メッシュ）、接触エネルギー、縫合（stitching）制約などのポテンシャルおよび勾配を計算。
  * `nedo/nn/`: 約11万パラメータのコンパクトなGNN（`config.yaml` デフォルト: `width: 96`, `depth: 1`, `initial_scale: 0.0001`）。勾配履歴と過去更新量から最適化ステップを出力。
  * `nedo/collision/`: Broad-phase、Body BVH、およびNewtonから移植されたDAT（Divide and Truncate）による貫通回避処理。
  * `nedo/solver/`: 反復ソルバー制御とCUDA Graphキャプチャ・リプレイ。
  * `nedo/train/`: 増分ポテンシャルを直接最小化する教師なし学習ループ、データセット管理、SMPLヘルパー。
* **特筆すべき要素技術**:
  * **Gradients-Only Formulation**: 物理法則の増分ポテンシャル勾配と更新履歴に処理を限定することで、材料定数やメッシュ構造（三角形／四面体／縫い合わせ等）の変化に対する高い汎化性を獲得。
  * **NVIDIA Warp + CUDA Graph**: 物理カーネルをWarp（v1.18.0）で実装し、反復ループや接触クエリをCUDA Graph化することでPythonのディスパッチオーバーヘッドを排除。
  * **WebGPU対応（公式デモページ）**: プロジェクトページ上ではブラウザのWebGPU上で114KパラメータのGNNとDATを含むシミュレーションがライブ動作する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * 検証済みOS・ハードウェア: Linux + NVIDIA GPU（CUDA 12）
  * 環境管理: Conda（Python 3.14.8 / PyTorch 2.14.1+cu126 / NVIDIA Warp 1.18.0+cu12）
  * アカウント登録・クレジットカード登録は不要（学習時のみSMPLモデルのダウンロード登録が必要）
* **インストール/導入**:

  ```bash
  git clone https://github.com/zhojyu/nedo.git
  cd nedo

  conda env create -f environment.yml
  conda activate nedo

  # 動画レンダリング用の任意依存関係
  python -m pip install pyvista imageio-ffmpeg
  ```

* **初期設定**:
  * 事前学習済み重み `checkpoints/2026-12-05.pt` はリポジトリ構成に含まれる。
  * サンプル実行用に `nedo-examples.zip` をリポジトリ直下と同階層（`workspace/nedo-examples/`）に配置する。
  * 独自学習を行う場合は、HOOD・ContourCraft・VTO-Dataset・SMPLを `workspace/datasets/` に配置し、`python prepare_data.py --config train.yaml` を実行してキャッシュを生成する。
* **クイックスタート**:

  ```bash
  # 2層衣服の階段昇降シミュレーション推論と動画レンダリング
  python infer.py --config examples/configs/two-layers.yaml --weights checkpoints/2026-12-05.pt --output outputs/two-layers
  python render.py outputs/two-layers

  # Blenderシーンへのエクスポート（任意）
  blender -b -P render_blender.py -- outputs/two-layers

  # 教師なし学習の実行（RTX 4090で約48分・VRAM約9〜10GB）
  python train.py --config train.yaml --output outputs/train
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的な収束速度とリアルタイム超の性能**: 同一ウォールクロック時間でVBDより2桁、Newton法より4桁低い残差を達成。45.4K三角形の2層衣服（`Δt = 1/300 s`）において、5反復で64.98 eff. FPS、20反復で28.40 eff. FPSを単一GPUで記録している。
* **貫通ゼロ（Penetration-Free）の高い堅牢性**: ワンショット型学習手法（ContourCraft、SENC、ClothTransformer等）が激しい動作で数千〜数万件の交差やOOMを起こす中、NeDO（20反復）は自己接触・層間接触・人体接触のすべてで交差数0を維持する。
* **驚異的なパラメータ効率と学習コストの低さ**: 既存手法（HOOD: 5.15M / 24時間以上、ContourCraft: 8.52M / 48時間以上、ClothTransformer: 140.90M / 300時間以上）に対し、約0.11Mパラメータ・単一RTX 4090で約48〜98分という桁違いの軽さで学習できる。
* **未学習の物理現象へのゼロショット汎化**: 単層衣服のみで学習しているにもかかわらず、四面体ソフトボディ、縫い合わせ制約、塑性変形、ロボットによる布操作、さらには破断・破壊といった位相変化に再学習なしで対応可能。
* **爆発的なコミュニティエコシステム**: 公開（2026年12月6日）から1ヶ月足らずで、WebGPU、Blender、Houdini、Maya/Bifrost、ComfyUI、Unreal Engine 5、Unity 6、Godot 4.7、Bevy、Isaac Sim、Apple Silicon（Metal/MLX）など多数の移植・連携プロジェクトが登場している。

## **7. 弱み・注意点 (Cons)**

* **公式実装の環境依存**: スタンドアロン版はLinux + NVIDIA GPU（CUDA 12.6）を前提としており、Windows・macOS・AMD GPU環境での公式検証は十分ではない。他プラットフォームではコミュニティ移植版（`NeDO-Metal`、`nedo-strix`、`warp-on-metal`、WebGPU版等）の利用が必要になる。
* **反復回数不足時の発散リスク**: 激しい動作（例: Breaking 27.4K三角形）では、反復数が5回と少なすぎる場合にNaNへ発散するケースがあり、シーンに応じた反復予算（例: 20回）の設定が不可欠となる。
* **実ゲームへの直接組み込みコスト**: Reddit等の開発者検証では、ベーススタックで1衣装あたり約10〜12msのフレーム時間を要するとの報告があり、ゲームロジックや描画を含む60FPS（16.6ms）予算内での多数キャラクター同時シミュレーションにはさらなる最適化（量子化・専用コンピュートシェーダー化等）が求められる。
* **日本語対応の状況**: 公式サイト・論文・README・Issue等の情報は英語のみであり、日本語の公式ドキュメントやUIは提供されていない。
* **学習データセットの準備手順**: 推論のみであれば即座に実行できるが、再学習を行うにはSMPL（要アカウント登録）、HOOD、ContourCraft、VTO-Datasetなど複数の外部データセットを手動でダウンロード・配置する必要がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版（Apache License 2.0）** | 無料 | 推論・学習・商用利用を含め、全ソースコードと事前学習済み重みが無料で公開 |

* **課金体系**: 完全無料のオープンソースソフトウェア（実行に必要なGPU計算資源の電気代・クラウドGPU利用料は利用者負担）。
* **無料トライアル**: 該当なし（全機能を無償で利用可能。公式サイト上のWebGPUインタラクティブデモはインストール不要で試用可能）。

## **9. 導入実績・事例**

* **導入企業**: Dalian University of Technology および NVIDIA の共同研究として開発され、物理エンジン [Newton（`newton-neural`）](https://github.com/newton-physics/newton-neural/pull/8) への統合（`SolverNeDO`）が進行中。また、企業・コミュニティによる公開デモとしてVercelによる `Vercel NeDO Store`、DimensionLabによる `DimensionLab Frontier`、FS Studioによる破壊・剛体連成テストシーンなどがプロジェクトページに掲載されている。
* **導入事例**:
  * **Vercel NeDO Store**: NeDO Web SimとThree.jsを用いたWebGPU上のインタラクティブ衣装ストアショーケース。
  * **DimensionLab Frontier**: 三角形・四面体・ロッド混合拡張による手術シーン・ワイヤーハーネス・クラッシュダミーエアバッグのシミュレーション。
  * **Snapchat Lens（Cloth / Soft Body）**: ONNXエクスポートにより、ボディトラッキング衝突付き布シミュレーションやソフトボディをモバイル上で約30 FPS動作させた事例。
  * **ovnedo / NDM Gym**: NVIDIA Isaac Sim拡張やロボティクス向け強化学習・操作ベンチマークでの活用。
* **対象業界**: 3DCG・VFX制作、ファッション・バーチャル試着（CAD/パターン設計）、ロボティクス・フィジカルAI、医療・自動車等のエンジニアリングシミュレーション、ゲーム・AR/VR。

## **10. サポート体制**

* **ドキュメント**: 公式プロジェクトページ（[zhoujingyu.com/nedo](https://zhoujingyu.com/nedo/)）、GitHubのREADME、arXiv論文（[2612.31513](https://arxiv.org/abs/2612.31513)）が提供されている。APIリファレンス専用の独立ドキュメントサイトはまだ整備されていない。
* **コミュニティ**: GitHub Issues / Pull Requestsが極めて活発に運用されており、X（Twitter）やReddit（`r/unrealengine`、`r/TopologyAI`、`r/comfyui`等）、Hacker Newsでも技術議論や移植プロジェクトの共有が盛ん。
* **公式サポート**: 商用サポート窓口（メール・チャット・電話）は設けられておらず、GitHub Issuesを通じたコミュニティベースのやり取りが中心（対応言語は英語）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST APIやSaaS APIは公式提供されていない（PythonライブラリおよびCLIスクリプト `infer.py` / `train.py` / `render.py` として提供）。コミュニティにより `NeDO-API` が開発されている。
* **外部サービス・ツール連携**:
  * **Newton (`newton-physics/newton-neural`)**: `SolverNeDO` としての公式統合がPR #8で進行中（剛体・関節構造を含む汎用ダイナミクスへの拡張）。
  * **Blender**: 公式エクスポートスクリプト（`render_blender.py`）に加え、`NeDO Blender`、`newton-blender`、`BlenNedo`、`Flexora` など多数のコミュニティアドオンが存在。
  * **Autodesk Maya / Bifrost**: コミュニティ製GPUソルバー `NeDO Bifrost`。
  * **Houdini**: `NeDO Houdini (Nuuuuk)`、`NeDO Houdini (Squidbean)` などのVellum風デジタルアセット。
  * **ComfyUI**: `NeDO (T8) for ComfyUI` ノードによる布・弾性体シミュレーションとMP4/NPZエクスポート。
  * **ゲームエンジン**: `UENedo`（Unreal Engine 5）、`NeuralClothUnity`（Unity 6）、`NeDO for Godot` / `nedogodot`（Godot 4.7）、`nedo_bevy`（Bevy/wgpu）。
  * **ロボティクス**: `ovnedo`（NVIDIA Isaac Sim拡張）、`NDM Gym`。
  * **WebGPU / Three.js**: `NeDO Web Sim`、`three-drape`、`TinyNeDO`、`NeDO Wardrobe`、`Dresser Studio`。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python / PyTorch / NVIDIA Warp (Linux + CUDA)** | ◎ | 公式リファレンス環境。CUDA Graphによる最高性能と教師なし学習コードが完備 | Python 3.14.8 / CUDA 12.6など特定バージョンの依存関係管理が必要 |
| **WebGPU / Three.js** | ◯ | 公式サイトデモや多数のコミュニティライブラリ（`NeDO Web Sim`等）によりブラウザ上で動作 | WGSLコンピュートシェーダーでの実装はコミュニティ主導で、大規模メッシュは負荷が高い |
| **Blender / Houdini / Maya** | ◯ | 公式Blender出力スクリプトや、PyTorch/CUDA不要のコミュニティアドオンが豊富 | アドオンごとの成熟度やバージョン互換性にばらつきあり |
| **Apple Silicon (Metal / MLX)** | △ | `NeDO-Metal` や `warp-on-metal` 等のコミュニティ移植が存在 | 公式サポート対象外であり、最新コミットの機能追随にラグが生じる場合がある |
| **AMD GPU / CPUのみ** | △ | `nedo-strix`（Vulkan/wgpu）や `nedo-full-cpu` 等の移植版が利用可能 | 学習用途および大規模・高速推論にはNVIDIA GPUが事実上必須 |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル実行型OSSライブラリのため、ログイン・SSO・2段階認証等の仕組みは不要（学習用外部データセットのうちSMPLの取得時のみ、提供元のアカウント登録が必要）。
* **データ管理**: 推論・学習ともにローカルGPU環境（または利用者自身のクラウド環境）で完結するため、メッシュやモーションデータが外部サーバーへ送信されることはない。テレメトリ送信機構もコードベースに含まれていない。
* **準拠規格**: OSSライブラリ単体としてのISO 27001、SOC 2、GDPR、ISMAP等の取得はない。ライセンスは **Apache License 2.0** であり、商用利用・改変・再配布の自由度が高い（ただし、学習・サンプルに用いられるSMPLや一部データセットには各自の利用規約が適用されるため注意が必要）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 公式スタンドアロン実装はCLIベース（YAML設定ファイル + Pythonスクリプト）であり、GUIは備えていない。一方で、公式サイトにはOrbit/Pull操作・反復回数・ダンピング・剛性をリアルタイムに変更できる直感的なWebGPUデモが用意されているほか、コミュニティ製アドオンによりBlender等の慣れたGUIからも利用可能になっている。
* **学習コスト**: サンプル推論の実行自体はConda環境の構築とコマンド1行で完了するため低い。ただし、独自の物理エネルギー関数・衝突条件のカスタマイズや再学習を行うには、陰的オイラー法の増分ポテンシャル、NVIDIA Warpカーネル、SMPLデータ形式に関する基礎知識が必要となる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **シーンの激しさに応じた反復回数調整**: 静穏な動作や軽量検証では5〜10反復で高速にプレビューし、激しいフロアワーク（Breakdancing等）や高密度な多層衣服では20〜30反復を設定して発散を防ぎつつ貫通ゼロを維持する。
  * **非連結メッシュでの `scale_scope` 活用**: 複数の分離した布や物体が混在するシーンでは、`per-component` スケーリングを設定して物体間の勾配干渉を回避する。
  * **高速衝突バックエンドの併用**: 大規模メッシュや高密度な自己接触を扱う場合は、`--collision-backend hybrid` または `fcd` の利用を検討する。
  * **事前学習済み重みの積極利用**: まずは単層衣服で学習済みの `2026-12-05.pt` でゼロショット汎化性能を検証し、特殊な物理モデルで精度が不足する場合のみ独自データで教師なし学習を行う。
* **陥りやすい罠 (Antipatterns)**:
  * **反復回数を下げすぎる**: 激しい変形に対して5反復など極端に少ない反復数を使うと、NaN発散を起こしやすくなる。
  * **学習データセットのライセンス混同**: NeDO本体のコードはApache-2.0だが、SMPLや一部サンプルアセット（HOOD、ContourCraft、Codim-IPC等）は研究目的限定などの別ライセンスが課される場合があるため、商用製品にそのまま組み込まないよう注意が必要。
  * **未最適化のPythonスタックでゲーム実行を試みる**: リアルタイムゲームでは公式PyTorch/Warpスタックをそのまま載せるのではなく、ONNXエクスポートや専用Compute Shader / C++/CUDA移植版を検討する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit（`r/unrealengine`、`r/TopologyAI`、`r/comfyui`）、X（Twitter）
* **総合評価**: G2、Capterra、ITreviewへの登録はない（2026年12月公開の新規OSS研究プロジェクトのため）。SNS・開発者コミュニティでは非常に高い注目を集め、公開直後から多数の派生実装が報告されている。
* **ポジティブな評価**:
  * 「物理を完全に捨ててブラックボックス化するのではなく、物理の厳密な勾配を保ったままボトルネックである反復更新だけを軽量NNに任せるアプローチが画期的」（Hacker Newsの議論より要約）
  * 「単層衣服のみで学習した110Kパラメータのモデルが、ソフトボディ・ガラス破砕・ロボット操作にまでそのまま汎化するのは衝撃的」（Reddit / Xより要約）
  * 「RTX 4090単体・1時間未満の教師なし学習で再現できるアクセシビリティの高さが、多くの個人開発者やコミュニティによるBlender/UE5/WebGPU移植を加速させている」（X / GitHubエコシステムより要約）
* **ネガティブな評価 / 改善要望**:
  * 「Unreal Engine 5等で実ゲーム向けに試したところ、1衣装あたり約10〜12msかかり、60FPS予算ギリギリのため、カットシーンのベイクやプレビュー用途以外ではさらなる最適化が必要」（Reddit `r/unrealengine` より要約）
  * 「公式リファレンス環境がLinux + NVIDIA CUDA 12依存で、Apple SiliconやWindowsユーザーはコミュニティの移植版に頼らざるを得ない」（GitHub / SNSより要約）
  * 「激しい動きでは反復数が少ないとNaNになることがあり、安定性と速度のチューニングが依然として求められる」（ベンチマーク・コミュニティ検証より要約）
* **特徴的なユースケース**:
  * Claude Code等のAIコーディング支援ツールを活用し、公開後数日でUE5・Unity 6・WebGPU等へのコンピュートシェーダー移植やプロトタイプ実験を行う動きがコミュニティ内で活発に報告されている。
  * Snapchat Lens Studio上でONNX変換したNeDOをモバイル端末の約30 FPSクロス／ソフトボディシミュレーションに組み込むなど、エッジ・AR分野での応用も始まっている。

## **16. 直近半年のアップデート情報**

* **2026-12-30**: リポジトリのコピーライト表記を更新し、READMEを最新化（2026-12-29〜30）。
* **2026-12-28**: PR #25により、カンチレバー梁の再現性および反転セル（inverted cells）を評価するベンチマーク（`beam-robustness`）を追加。あわせてFrankaロボットのサンプル更新と学習時の1-ring衝突フィルタ適用を実施。
* **2026-12-25**: PR #24により、DATリフレッシュ時の慣性予測器進行およびコンポーネント横断的影響のデモ（`component-refresh`）を追加。twistサンプルのデフォルト時間刻みを `1/300` に統一。
* **2026-12-24**: PR #19で学習時の接触クエリに対するCUDA Graphリプレイ対応を追加。PR #22で高速衝突バックエンド（`fast-collision`）を統合、PR #23で非連結メッシュ向け `per-component` スケーリング（`disconnected-blocks`）を追加、PR #21でWindowsキャッシュパスを修正。
* **2026-12-14**: 変形体（deformable body）シミュレーションを公開し、新しい衝突バックエンドを追加。
* **2026-12-13**: PR #14により、ロールアウト結果をアニメーション付きBlenderシーンへ書き出す `render_blender.py` を追加。
* **2026-12-10**: PR #13（Warp Graph保持）およびPR #7（CPU接触勾配の修正）をマージ。
* **2026-12-08**: 教師なし学習コード（`train.py`、`prepare_data.py`）を公開。
* **2026-12-06**: 簡易版スタンドアロン実装をGitHub上で公開し、X（Twitter）で発表。
* **2026-12-04**: 論文（arXiv:2612.31513）および公式デモ動画を公開。

（出典: [GitHub zhojyu/nedo コミット履歴](https://github.com/zhojyu/nedo/commits/main/) / [NeDO 公式プロジェクトページ](https://zhoujingyu.com/nedo/)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | NeDO | VBD | GIPC | ContourCraft | ClothTransformer |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **精度・安定性** | 貫通ゼロ（Penetration-Free） | ◎<br><small>DAT統合で0交差</small> | △<br><small>反復不足で接触交差</small> | ◎<br><small>IPCバリアで厳密回避</small> | ×<br><small>数百〜数千件交差</small> | ×<br><small>数万件交差・発散</small> |
| **速度** | 実効FPS（2層45K tris） | ◎<br><small>28.4〜65.0 FPS</small> | ◯<br><small>4.7〜12.1 FPS</small> | ×<br><small>0.28 FPS</small> | △<br><small>0.25〜11.65 FPS</small> | ◎<br><small>53.58 FPS（途中破綻）</small> |
| **学習効率** | モデルサイズ・学習時間 | ◎<br><small>0.11M / 48〜98分</small> | -<br><small>学習不要</small> | -<br><small>学習不要</small> | △<br><small>8.52M / 48時間以上</small> | ×<br><small>140.90M / 300時間以上</small> |
| **汎化性** | 未学習の弾性体・位相変化 | ◎<br><small>ゼロショットで対応</small> | ◎<br><small>物理ソルバーのため汎用</small> | ◎<br><small>物理ソルバーのため汎用</small> | ×<br><small>学習分布外に弱い</small> | ×<br><small>学習分布外に弱い</small> |
| **収束性** | 計算予算に応じた精度制御 | ◎<br><small>反復回数で調整可能</small> | ◯<br><small>反復回数で調整可能</small> | ◎<br><small>厳密収束を保証</small> | ×<br><small>ワンショット固定</small> | ×<br><small>ワンショット固定</small> |
| **非機能要件** | 日本語ドキュメント・UI | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> |

※ 数値ベンチマーク（Two layers 45.4K triangles）はすべて [NeDO 公式プロジェクトページ](https://zhoujingyu.com/nedo/) 掲載の比較測定値に基づく。

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **NeDO** | 物理の増分ポテンシャルを教師なし学習した超軽量GNNで反復最小化する学習型ソルバー | 高速・貫通ゼロ・超軽量（0.11M）・高いゼロショット汎化性能 | 激しい動作で反復不足時にNaNの恐れ、公式実装はCUDA 12依存 | - |
| **VBD (Vertex Block Descent)** | 頂点ブロック降下法による古典的GPU物理ソルバー | 学習不要で実装が明快、物理的汎用性が高い | 収束速度でNeDOに約2桁劣り、激しい動作でNaN発散する場合がある | ニューラル推論を含めたくない純粋な数値ソルバー環境 |
| **GIPC** | GPU加速されたIPC（Incremental Potential Contact）ベースの厳密数値ソルバー | 厳密な貫通ゼロ保証と高い数値的信頼性 | 計算コストが極めて重く（0.13〜0.28 FPS）、リアルタイム用途には不向き | オフライン映画制作・厳密な工学検証で速度より絶対精度を優先する場合 |
| **ContourCraft** | クロスシミュレーション向けの学習ベース（ワンショット型）手法 | `Δt = 1/30 s` の通常動作では比較的軽量（11.65 FPS） | 自己交差・層間交差が多数残り、`1/300 s` では速度・安定性が大幅低下 | 既存データセット・パイプラインとの互換性が最優先となる研究比較用途 |
| **ClothTransformer** | 大規模Transformerを用いた衣服シミュレーション予測モデル（140.90M params） | フレームレート自体は高速（Two layersで53.58 FPS） | 学習コストが莫大（300時間以上）、大量の交差や激しい動作でのOOM発生 | 大規模事前学習モデルの挙動比較研究 |

## **18. 総評**

* **総合的な評価**:
  * NeDOは、従来の数値ソルバーの「遅い・収束しにくい」という制約と、従来のワンショット型AIシミュレータの「貫通が蓄積する・汎化しない」という制約を、**わずか約11万パラメータの教師なし学習型反復オプティマイザ**によって同時に突破した画期的なプロジェクトである。Apache License 2.0での公開直後から、NVIDIA Newtonへの統合検討やWebGPU/Blender/UE5/Godot等への多様な移植が一気に進んでおり、物理AI・リアルタイムCG分野における重要なマイルストーンとなっている。
* **推奨されるチームやプロジェクト**:
  * 貫通ゼロと高速性を両立したいクロス・ソフトボディシミュレーションの研究チームやVFXパイプライン
  * 布操作・柔軟物インタラクションを高速に回したいロボティクス・フィジカルAI開発チーム
  * WebGPU・Blender・Houdini・Isaac Sim等でインタラクティブな物理デモやプロトタイプを構築したいクリエイター・開発者
* **選択時のポイント**:
  * 「オフラインで絶対的な数値厳密性のみを求める」なら **GIPC**、「学習済みモデルやPython/CUDA依存を完全に排除したい」なら **VBD** 等の古典的ソルバーが適する。一方、**単一GPUでリアルタイム超の速度・貫通ゼロ・未知の物理現象への柔軟な汎化性能**を求める場合、NeDOは最有力候補となる。実ゲーム組み込みを検討する場合は、フレーム予算（約10〜12ms/衣装の報告あり）とプラットフォーム互換性を事前検証した上で、C++/CUDAやCompute Shader移植版の活用を推奨する。
