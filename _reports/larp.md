---
title: LarpCity (larp) 調査レポート
tool_name: larp
tool_reading: ラープ / ラープシティ
category: 言語ランタイム/実行環境
developer: LarpCity コミュニティ
official_site: https://github.com/larpcity/larp
date: '2026-12-10'
last_updated: '2026-12-10'
tags:
  - オープンソース
  - 開発者ツール
  - Windows
  - Linux
  - ゲーム互換レイヤー
description: Xbox Series X|S向けタイトルをユーザー所有のゲームファイルからWindows (D3D12) およびLinux/Proton上でネイティブ実行するためのGPL-3.0オープンソース互換レイヤー
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - PCゲーマー
    - 開発者
    - OSSコントリビューター
  latest_highlight: 2026年12月にv1.3.0をリリースし、スコープ付きシェーダーキャッシュキー導入やWindows AMD・Linux/Protonの安定版統合を実現
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: エミュレーションではなくx86-64ネイティブ実行とD3D12直接変換により高いパフォーマンスを実現
    - point: 5
      reason: DLSS・FSR・DittoSR・Streamline FGなど最新のGPUアップスケーラーとフレーム生成に幅広く対応
    - point: 4
      reason: 完全無料・GPL-3.0-or-laterのオープンソースで、公開直後から14,000超のGitHubスターを集める活発な開発体制
    - point: 3
      reason: Windows NVIDIA/AMD・Linux/Proton対応に加え、DualSense HIDのネイティブサポートを搭載
  minus_points:
    - point: -3
      reason: UI（F10メニュー）や公式ドキュメントが英語中心で、日本語対応が限定的
    - point: -3
      reason: 初回起動時の大規模パイプラインコンパイルやGPU/VRAM容量に応じた設定調整など、導入・運用の学習コストが高い
  summary: Xbox SeriesタイトルをPC上でネイティブ動作させる革新的なOSS互換レイヤーだが、VRAM管理やシェーダーキャッシュ調整などの技術的理解が求められる
links:
  github: https://github.com/larpcity/larp
  documentation: https://github.com/larpcity/larp/blob/main/docs/setup-and-quickstart.md
relationships:
  related_tools:
    - Wine
    - NX2Apple
---

# **LarpCity (larp) 調査レポート**

## **1. 基本情報**

* **ツール名**: LarpCity (`larp`)
* **ツールの読み方**: ラープ / ラープシティ
* **開発元**: LarpCity コミュニティ（CNFによるオリジナル `larp` および `VIctory` を基盤としたコミュニティ主導プロジェクト）
* **公式サイト**: [https://github.com/larpcity/larp](https://github.com/larpcity/larp)
* **関連リンク**:
  * GitHub: [https://github.com/larpcity/larp](https://github.com/larpcity/larp)
  * ドキュメント: [Setup & Quick Start Guide](https://github.com/larpcity/larp/blob/main/docs/setup-and-quickstart.md)
  * ミラー（Codeberg）: [https://codeberg.org/gamingwithhomie/larp/releases](https://codeberg.org/gamingwithhomie/larp/releases)
* **カテゴリ**: 言語ランタイム/実行環境
* **概要**: LarpCity (`larp`) は、Xbox Series X|S向けに開発されたタイトルを、ユーザー自身が用意したゲームファイルを用いてWindows（Direct3D 12）およびLinux/Proton上でネイティブ実行するためのオープンソース互換レイヤーです。CNFによるオリジナル `larp`（コミット `1c2a608`）や `VIctory` を基盤にコミュニティが機能拡張したプロジェクトであり、ゲームファイルや著作物・アセットは一切含まず、システムAPIおよびGPUコマンドの変換ランタイムのみを提供します。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のコンソールエミュレータはCPU命令の動的再コンパイルやハードウェア全体のソフトウェア模倣による大きなオーバーヘッドを伴うのに対し、`larp` はx86-64バイナリのネイティブ実行とXboxシステムAPI（HLE）・D3D12.Xコマンドストリームの直接変換により、PC環境で高い実行効率とメモリ最適化（Series S / Series Xプロファイル選択）を実現します。
* **想定利用者**: 自身が所有するXbox Series対応タイトルのファイルをPC環境で検証・プレイしたいPCゲーマー、グラフィックス互換レイヤーやD3D12/DXILシェーダー変換技術を研究・開発するエンジニア、OSSコントリビューター。
* **利用シーン**:
  * Windows（NVIDIA GeForce / AMD Radeon / Intel Arc）およびLinux/SteamOS（Proton + `vkd3d-proton`）環境での対象タイトルのネイティブ実行
  * `series-s.cmd` / `series-x.cmd` や `stream_budget` を用いた8GB〜32GB VRAM環境別のメモリ最適化検証
  * DLSS・AMD FSR・DittoSR・NVIDIA Streamline Frame Generation・Reflex・HDR10を組み合わせたPC向け高フレームレート描画の実現
  * Raw Inputマウス操作・キーボード割り当て（`controls.ini`）やDualSenseアダプティブトリガー等のPC入力デバイス統合

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["game_scarlett_master.exe とゲームデータを配置"]
    B["configure.cmd と series-s/x.cmd で起動"]
    F["操作入力・F10メニューで画質調整"]
  end
  subgraph Larp["LarpCity (larp.exe)"]
    C["x86-64イメージ読込とHLEシステムAPI提供"]
    D["DXBC/DXILシェーダー変換とPSOキャッシュ構築"]
    E["D3D12.XコマンドをホストD3D12へ変換"]
  end
  subgraph HostGPU["ホストOS・GPUドライバ"]
    G["Agility SDK / DLSS / FSR / Streamline実行"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> G
  G --> F
  F -->|"入力イベント・設定反映"| C
```

* **代表的な流れ**: ユーザーが所有するゲームフォルダを `configure.cmd` で指定し、VRAM容量に応じたランチャー（`series-s.cmd` / `series-x.cmd`）を実行すると、`larp.exe` が実行バイナリをメモリ上に展開してXbox系API（HLE）とシェーダー変換・D3D12.Xコマンド変換を行い、ホスト側のGPUドライバ（NVIDIA/AMD/IntelまたはProton）を通じて画面出力と入力処理を実行します。

## **3. 主要機能**

* **x86-64ネイティブイメージローダー (`larp-loader` / `larp-pe`)**: XboxタイトルのPE32+実行ファイルをプロセス内でネイティブ実行し、COFFインポート解決や命令デコード（`iced-x86`）によるランタイムパッチを適用します。
* **XboxシステムAPI高水準エミュレーション (`larp-hle`)**: タイトルがインポートするXboxシステムAPI、ファイルI/O、オーディオデコード（Opus / XMA2サンプルレート変換）、スレッド・同期プリミティブをWindows APIへ橋渡しします。
* **D3D12.XからホストD3D12への変換 (`larp-gpu`)**: コンソール固有のD3D12.XコマンドストリームやGPUメモリ管理（D3D12 Memory Allocator統合）をホストPCのD3D12（Agility SDK 1.620.2対応）へ変換します。
* **スコープ付きシェーダー変換・パイプラインキャッシュ (`larp-shader` / `larp-pipeline`)**: Xbox用シェーダーコンテナ（DXBC/DXILおよびプリコンパイル済みGFX10）をホスト用DXILへ変換し、v1.3.0以降では各シェーダーが使用する変換コード単位でキャッシュキーをスコープ化することで、アップデート時の不要な再コンパイルを削減します。
* **ホットPSOレジデンシー管理 (`drawn-pipelines.txt`)**: 実際の描画に使用されたパイプラインのみを記録し、2回目以降の起動時に優先してメモリ常駐させることで、16GB〜32GB RAM環境での走行時ヒッチを抑制します（4 GiBのコミット上限ガード付き）。
* **マルチGPU・OSチャネル対応**: Windows NVIDIA向け安定版に加え、AMD Radeon向け固有回避策（`LARP_HEAP_FIRST_LANE`, `LARP_COMPILER_GUARD` 等）やLinux/Proton・Intel Arc Bシリーズ向けビルドを提供します。
* **多様なアップスケーラーとフレーム生成統合**: NVIDIA DLSS（Render Preset指定 `LARP_DLSS_PRESET`）、AMD FSR、DittoSR、MVFG、NVIDIA Streamline FG（`LARP_FG_BACKEND=streamline`）、Reflex低遅延、HDR10出力、露出スライダーを `F10` メニューまたは環境変数で制御できます。
* **PC入力・DualSense HIDネイティブ対応**: Raw Inputによる1:1マウスカメラ操作、カスタム `controls.ini`、DualSense / DualSense Edge / DualShock 4のUSB/Bluetooth HID直結（ハプティクス・アダプティブトリガー・ライトバー）およびPlayStation/PC/Xboxボタンプロンプト切替を備えます。
* **組み込み診断・設定CLIツール**: NVIDIAドライバのシェーダーヒープ上限を引き上げる `larp nv-profile`、個人情報パスをマスクしてログを収集する `larp zip-logs`、起動タイミングを解析する `larp startup-report` を搭載しています。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph InputData["ユーザー提供データ (リポジトリ外)"]
    GameExe["game_scarlett_master.exe / RPFアーカイブ"]
  end
  subgraph LarpRuntime["larp.exe ランタイム (Rustワークスペース)"]
    Loader["larp-loader / larp-pe<br>(PE32+解析・ネイティブ実行)"]
    HLE["larp-hle / larp-game<br>(Xbox APIエミュレーション・タイトル固有パッチ)"]
    Shader["larp-shader / larp-pipeline<br>(DXBC/GFX10→DXIL変換・キャッシュ)"]
    GPU["larp-gpu / larp-formats<br>(D3D12.X変換・テクスチャ/音声処理)"]
  end
  subgraph HostLayer["ホストOS・グラフィックス層"]
    D3D12["Windows D3D12 / Agility SDK 1.620.2"]
    Upscale["DLSS / FSR / DittoSR / Streamline FG"]
    Linux["Linux Proton + vkd3d-proton"]
  end
  GameExe --> Loader
  Loader --> HLE
  HLE --> GPU
  GPU --> Shader
  Shader -->|"変換済みDXIL / PSOキャッシュ"| GPU
  GPU --> D3D12
  GPU --> Upscale
  D3D12 -->|"Proton環境"| Linux
```

* **アーキテクチャ**: ローカル完結型のネイティブ互換レイヤー（Rust 2024 Editionベースのマルチクレート構成、グローバルアロケータに `mimalloc` を採用）。クラウド通信に依存せず、すべてローカルPC上で完結します。
* **主要コンポーネントとデータフロー**:
  * **PE/ローダー層 (`larp-pe`, `larp-loader`)**: `object` クレートと `iced-x86` を用いてゲーム本体のPE32+イメージを解析・ロードし、プロセス内で直接x86-64コードを実行します。
  * **HLE・ゲーム固有層 (`larp-hle`, `larp-game`, `larp-formats`)**: コンソールのシステムコール、圧縮データ（`zlib-rs` によるSIMD高速化）、音声（`opus-pure`）、入力（Raw Input / XInput / DualSense HID）を処理します。
  * **シェーダー・GPU層 (`larp-shader`, `larp-pipeline`, `larp-gpu`)**: `cache\shaders\` にCPU側の変換結果を保存し、`cache\pipelines\blobs-*` にGPUアダプタ・ドライババージョン・PIXモード単位でスコープ化されたドライバPSOバイナリをキャッシュします（PR #376による衝突防止設計）。
* **特筆すべき要素技術**:
  * **ハードウェア非対称へのランタイムゲート**: `is_amd()` や `on_wine()` による実行時判定を徹底し、Windows NVIDIAの安定動作を壊さずにAMD固有のワークアラウンド（`WaveReadLaneFirst` スカラー化や `amdxc64.dll` コンパイラガード）やProton向け最適化を切り替えます。
  * **ソースツリー汚染防止**: `larp-core` にゲームデータが誤ってリポジトリ内に配置されないよう監視するガード機構を備えています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**: Windows 10/11 x64（Visual C++ 2015–2022 x64 再頒布可能パッケージ必須）または Linux / SteamOS（Proton + `vkd3d-proton` 環境）。
  * **ハードウェア**: Direct3D 12 Enhanced Barriers対応GPU（VRAM 8GB以上推奨、6GB環境は制限付き）。
  * **アカウント登録**: 不要（GitHub Releasesからパッケージをダウンロードして利用）。ただし、**ユーザー自身が正規に用意した展開済みゲームフォルダ**（`game_scarlett_master.exe`、`.rpf` ファイル、`data\ttdb\graphics\ttdb_graphics.ttpf` を含む）が別途必須です。
* **インストール/導入**:
  * **推奨（バイナリパッケージ利用）**: GitHub Releasesから環境に合った **`...-FULL.zip`**（例: `larp-v1.3.0-windows-FULL.zip`、AMD向けは `-windows-amd-FULL.zip`、Linux向けは `-linux-FULL.zip`）をダウンロードして展開します（ソースコードのZIP単体では `shader-replace\` や `dlss\` / `fsr\` / `D3D12\` が含まれないため動作しません）。
  * **ソースからビルドする場合（開発者向け）**: Rust (`stable` 1.88+)、Visual Studio 2022 C++ Build Tools、Windows 10/11 SDK (`dxc.exe`) を用意し、以下を実行したうえで `target\release\larp.exe` をFULLパッケージの `Larp\bin\` へコピーします。

  ```powershell
  $env:RUSTUP_TOOLCHAIN = 'stable'
  cargo test --workspace
  cargo build --release -p larp
  ```

* **初期設定**:
  1. `Larp\configure.cmd` を実行し、ゲームフォルダを選択して `game-dir.txt` を生成します。
  2. **NVIDIA GPUユーザーの場合**: デフォルトの512 MiBシェーダーヒープ制限によるクラッシュ（`exit -2005270523`）を防ぐため、管理者PowerShellで以下を実行します（12GB以上のVRAMは `2048`、8〜10GBは `1024`）。

  ```powershell
  & "C:\path\to\Larp\bin\larp.exe" nv-profile --mb 2048
  ```

  3. ノートPC等（デュアルGPU環境）では、Windowsのグラフィックス設定で `Larp\bin\larp.exe` を「高パフォーマンス」の専用GPUに割り当てます。
* **クイックスタート**:
  * VRAM 16GB以上は `series-x.cmd`、8〜12GB以下は `series-s.cmd` を実行して起動します。初回起動時は9万〜10.5万件のパイプラインコンパイル（10〜30分程度）が完了するまで入力が意図的にロックされるため、完了を待ってから操作を開始します。

## **6. 特徴・強み (Pros)**

* **ネイティブ実行による高いパフォーマンス**: エミュレータではなくx86-64命令をそのまま実行し、D3D12.XをPCのD3D12へ直接変換するため、従来のコンソールエミュレーションと比較してCPUオーバーヘッドが小さく高いフレームレートを引き出せます。
* **豊富なアップスケーラーと最新GPU機能の統合**: DLSS（プリセット選択可）、FSR、DittoSR、Streamlineフレーム生成、Reflex、HDR10など、PCゲーミング向けの最新描画技術を柔軟に組み合わせて利用できます。
* **スコープ付きシェーダーキャッシュと高速アップデート**: v1.3.0のスコープ付きキャッシュキーおよび `drawn-pipelines.txt` により、アップデート時の再翻訳範囲を最小限に抑え、2回目以降の起動におけるスタッターを大幅に軽減します。
* **活発なコミュニティと透明性**: 公開後短期間で14,000以上のGitHubスターを獲得し、NVIDIA・AMD・Intel Arc・Linux/Protonの各環境向けに日次レベルでバグ修正や機能追加が進んでいます。

## **7. 弱み・注意点 (Cons)**

* **導入・チューニングのハードルが高い**: ゲームデータの事前展開、`nv-profile` によるレジストリ/ドライバプロファイル調整、`series-s`/`series-x` や `stream_budget` の見極めなど、一般ユーザーには技術的なハードルが高い側面があります。
* **初回起動時の長い待機時間と安定性の課題**: 初回起動時のシェーダー/パイプラインコンパイルに10〜30分を要するほか、特定のVRAM負荷や高解像度設定下でのクラッシュ・VRAM不足が報告されており、継続的なアップデート適用が前提となります。
* **日本語対応状況**: リポジトリの `locales/` には11言語（`de`, `en`, `es`, `fr`, `it`, `pl`, `pt-BR`, `ru`, `tr`, `zh-CN`, `zh-TW`）が収録されていますが、`ja.json` は含まれておらず、CLI出力・`F10` メニュー・公式ドキュメントはいずれも英語中心で日本語サポートはありません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版 (GPL-3.0-or-later)** | 無料 | すべての機能・ソースコード・ビルド済みバイナリ（Windows/Linux）を無償で利用可能。商用サポートや有償プランは存在しない |

* **課金体系**: 完全無料（GPL-3.0-or-laterライセンス）。ただし、動作させる対象ゲームのファイル自体はユーザーが別途正当に所有している必要があります。
* **無料トライアル**: 該当なし（全機能が恒久的に無料）。

## **9. 導入実績・事例**

* **導入企業**: 一般企業・法人向けの商用製品ではないため、公式に公表された法人導入事例はありません。
* **導入事例**: 2026年12月5日のリポジトリ公開以降、PCゲーミングおよびリバースエンジニアリング・グラフィックス技術コミュニティにおいて急速に普及し、GitHub上で14,000以上のスター・2,200以上のフォークを記録しています。Windows（RTX 30/40/50シリーズ、AMD Radeon RX 6000/7000/9000シリーズ、Intel Arc Bシリーズ）やSteam Deck（Linux/Proton）での動作検証・パフォーマンス最適化事例が多数共有されています。
* **対象業界**: コンシューマー向けPCゲーミングコミュニティ、グラフィックスAPI/シェーダー変換技術の研究・開発者コミュニティ。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の `docs/` 配下に、リリース解説（`releases.md`）、クイックスタート（`setup-and-quickstart.md`）、クラッシュコード別のトラブルシューティング（`troubleshooting-and-crashes.md`）、入力・MODガイド（`controls-and-input.md`）、FAQ（`faq.md`）、環境変数リファレンス（`environment-variables.md`）が体系的に整備されています（英語）。
* **コミュニティ**: [GitHub Discussions (Q&A)](https://github.com/larpcity/larp/discussions)、[GitHub Issues](https://github.com/larpcity/larp/issues)（バグ報告用）、および [Fluxerコミュニティチャンネル](https://fluxer.gg/AIsq2bg7) が活発に運用されています。また、GitHubが利用できない場合のバックアップとしてCodebergミラーやRadicle P2Pミラーも提供されています。
* **公式サポート**: コミュニティ主導のOSSプロジェクトであるため、企業による有償SLAやメール・電話での公式サポート窓口はありません。不具合報告時は `larp zip-logs` で生成したログアーカイブをGitHub Issuesへ添付する形式が推奨されています。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / 拡張機構**: Web APIとしての提供はありませんが、CLIサブコマンド（`run`, `nv-profile`, `startup-report`, `zip-logs`, `config`）および50種類以上の `LARP_*` 環境変数・`options.ini`・`controls.ini`・`user.env` による細かな制御インターフェースを備えています。また、`mods\` フォルダに `.dll` / `.asi` ファイルを配置するMOD/トレーナーローダー機能を持ちます。
* **外部連携ソフトウェア・ランタイム**:
  * **NVIDIA Streamline / DLSS / Reflex** (`sl.interposer.dll`, `nvngx_dlss.dll`, `nvngx_dlssg.dll`)
  * **AMD FidelityFX Super Resolution (FSR)** (`amd_fidelityfx_loader_dx12.dll`)
  * **DittoSR / OptiScaler / MFG Unlocker**（外部フレーム生成・アップスケーラー連携）
  * **Microsoft Direct3D 12 Agility SDK** (`D3D12Core.dll` 1.620.2)
  * **SDL3** (`SDL3.dll`: Switch Pro、8BitDo等の汎用コントローラー連携用オプション)
  * **Valve Proton / vkd3d-proton**（Linux / SteamOS実行基盤）
  * **Tracy Profiler**（`tracy` フィーチャー有効ビルド時のフレーム・スレッド計測）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Windows 10/11 + NVIDIA GeForce (RTX)** | ◎ | 安定版（Stable）の主対象環境。`nv-profile` やDLSS/Streamline FG/Reflexが最適化されている | 8GB VRAM環境では `series-s.cmd` と `stream_budget` の調整が必須 |
| **Windows 10/11 + AMD Radeon** | ◯ | v1.3.0より安定版パッケージを統合。RDNA向けスカラー化やコンパイラガードを内蔵 | 8GBカードでのメモリ制約やドライバ（`amdxc64.dll`）依存の回避設定が必要な場合あり |
| **Linux / SteamOS (Proton + vkd3d-proton)** | ◯ | 専用Linuxビルドを提供し、XDG準拠パス（`~/.local/share/larp` 等）でのデータ分離に対応 | Streamline等の一部Windows専用機能の挙動がネイティブ環境と異なる場合がある |
| **Windows + Intel Arc (B-series等)** | △ | 専用テストビルド（`-arc-rc`）の提供を開始し対応を拡大中 | 検証段階のプレリリース中心であり、NVIDIA環境に比べ事例が少ない |
| **macOS / ARM64環境** | × | Windows x86-64 + D3D12前提の互換レイヤーのため非対応 | 動作対象外 |

## **12. セキュリティとコンプライアンス**

* **認証**: ユーザーアカウントやクラウド認証機能は存在せず、すべてローカル環境で動作します。外部DLL連携においては、`LARP_STREAMLINE_VERIFY`（デフォルト有効）により `sl.interposer.dll` のロード前にAuthenticode署名を検証する仕組みを備えています。
* **データ管理**: ゲームデータ、セーブデータ（`data\`）、キャッシュ（`cache\`）はすべてローカルディスク上に保存され、外部サーバーへのテレメトリ送信は行いません。診断用の `larp zip-logs` コマンドは、ログファイル内のWindows/Linuxユーザープロファイルパスを自動的にマスクしてプライバシーを保護します。また、`larp-core` によりゲームデータがソースコードツリー内に混入しないようチェックが行われます。
* **準拠規格**: ライセンスは **GPL-3.0-or-later** に準拠しています。コンシューマー/OSSプロジェクトであるため、SOC2、ISO27001、GDPR認証等のエンタープライズ向けコンプライアンス規格の取得はありません（公式サイト/リポジトリに商用規格の記載なし）。また、リポジトリ自体は著作権保護されたゲームファイルやプロプライエタリSDKバイナリを一切含まないクリーンな構成を維持しています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 基本的な起動は `.cmd` バッチファイル（`configure.cmd`, `series-s.cmd`, `series-x.cmd`）から行うCUI/スクリプト中心の構成ですが、ゲーム起動後は `F10` キーでオーバーレイメニューを呼び出し、アップスケーラー、フレーム生成、露出、キーコンフィグ等をリアルタイムに調整できます。起動時には進捗バー付きでパイプラインコンパイル状況が可視化されます。
* **学習コスト**: 中〜高。単なるダブルクリックで完結する一般的なPCゲームとは異なり、VRAM容量に応じたプロファイル選択、`options.ini` でのストリーミング予算調整、クラッシュコード（`0x887A0005` 等）のログ解析、キャッシュ仕様（NONE / PARTIAL / FULL）の理解など、PCハードウェアとD3D12に関する一定の知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **FULLパッケージとUPDATEパッケージの使い分け**: 初回は必ず `...-FULL.zip` を展開し、バージョンアップ時は `...-UPDATE.zip` を上書き展開することで、セーブデータ（`data\`）と翻訳済みシェーダーキャッシュ（`cache\`）を保持したまま安全に更新できます。
  * **VRAM容量に合わせた `series-s.cmd` の積極活用**: 8GB〜12GBのミドルレンジGPUでは `series-x.cmd` に固執せず、`series-s.cmd` と `stream_budget = 2500` を組み合わせることで安定したフレームペーシングを得られます。
  * **`user.env` / `launch.ps1` のバックアップ**: v1.3.0系では `UPDATE.zip` 展開時に `bin\launch.ps1` が上書きされるため、カスタム環境変数を設定する場合は内容を控えておくか、`v1.3.1-rc` 以降で導入された `user.env` を活用します。
* **陥りやすい罠 (Antipatterns)**:
  * **`larp.exe` の直接起動やソースZIPのみでの実行**: `shader-replace\` や環境変数（`LARP_DLSS_PATH` 等）が欠落し、起動直後のエラーや画面暗転の原因になります。必ずランチャー経由で実行してください。
  * **アップデート時の安易な `cache\` フォルダ削除**: v1.3.0以降、キャッシュは自動的・段階的に無効化・再利用される設計になっており、毎回 `cache\` を手動削除すると毎回10〜30分の全パイプライン再コンパイルが発生します。
  * **SteamやDS4Windowsの同時起動**: DualSense等のコントローラー入力をSteam InputやDS4Windowsが奪い、ゲーム側で認識されなくなるトラブルが多発します。プレイ時はこれらを終了しておくことが推奨されます。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（PCゲーミング・ハードウェア関連スレッド）、GitHub Discussions / Issues（なお、BtoB SaaS向けレビューサイトであるG2、Capterra、ITreviewにはOSSゲーム互換レイヤーという性質上、登録がありません）。
* **総合評価**: 定量スコア（5点満点等）の集計サイトへの掲載はありませんが、GitHub上で公開後数日で14,000超のスターを獲得しており、コミュニティから極めて高い関心と技術的評価を集めています。
* **ポジティブな評価**:
  * 「8〜12GBクラスのGPUでも `series-s` プリセットと適切な `stream_budget` 設定により、エミュレーションでは不可能なほど滑らかなフレームペーシングで動作する」（Redditより要約）
  * 「`nv-profile` コマンドの組み込みにより、NVIDIA Profile Inspectorを手動設定する手間とミスがなくなった」（GitHub Discussionsより要約）
  * 「v1.3.0のスコープ付きシェーダーキャッシュや `drawn-pipelines.txt` により、アップデート後の待ち時間や運転中のヒッチが劇的に改善した」（コミュニティフィードバックより要約）
* **ネガティブな評価 / 改善要望**:
  * 「初回起動時の9万〜10万件超のパイプラインコンパイルに10〜30分かかる点や、NPC密集シーンでのFPS低下が厳しい」（Redditより要約）
  * 「VRAM 8GB以下の環境や特定の解像度設定でランダムなGPUハング・クラッシュが発生することがあり、バージョン更新ごとの検証が必要」（Reddit・GitHub Issuesより要約）
  * 「UIやドキュメントが英語のみで、環境変数やiniファイルの調整項目が多く初心者には難解」（コミュニティ議論より要約）
* **特徴的なユースケース**:
  * ハイエンドPC（RTX 4090/5090等）での4K・Streamline DLSSフレーム生成による高リフレッシュレート検証だけでなく、Steam Deck（Linux/Proton）やミドルスペックPCで `series-s` プロファイルとFSR/DittoSRを組み合わせて省メモリ動作させるケースが広く試みられています。

## **16. 直近半年のアップデート情報**

* **2026-12-09**: **LarpCity v1.3.1-rc.3（プレリリース）** — RTX 4090/5090クラスで発生していた3840x2160・最高画質設定時の起動クラッシュ（`#4585`）を修正。`play.log` にプロセスのコミットメモリ出力を追加（rc.2では `user.env` 対応、10GB未満GPU向けFPS低下修正のデフォルト有効化などを実施）。
* **2026-12-09**: **LarpCity v1.3.0（安定版）** — **スコープ付きシェーダーキャッシュキー**を導入し、アップデート時に変更されたシェーダーのみを再翻訳する仕組みへ刷新。`v1.2.1` 以来となるWindows AMD RadeonおよびLinux/Protonの安定版パッケージを統合リリース。Streamline DLSSフレーム生成時の車両バンパー・ホイールちらつき修正（`#3838`）や、8GB AMDカード向けVRAM削減、約30分プレイ後の記述子テーブル境界外クラッシュ修正を実施。
* **2026-12-07**: **LarpCity v1.2.4 / v1.2.3** — Windows NVIDIA向けビルドの安定化、ビルド識別表記の統一（ウィンドウタイトルへの `LarpCity vX.Y.Z` 表示）、入力・音声関連の修正を順次反映。
* **2026-12-05**: **リポジトリ公開（CNF `1c2a608` からのコミュニティフォーク発足）** — オリジナルのCNFビルドを `stock-original` ブランチとして保全しつつ、LarpCityとしての拡張開発（`VIctory` / `Darner` の知見統合、DualSense HID、Streamline統合、`nv-profile` 等）を開始。

(出典: [GitHub Releases (larpcity/larp)](https://github.com/larpcity/larp/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | larp | Wine | NX2Apple | WSL |
|:---:|:---|:---:|:---:|:---:|:---:|
| **実行方式** | ネイティブバイナリ変換・実行 | ◎<br><small>x86-64直接実行＋D3D12変換</small> | ◎<br><small>Windows APIをPOSIXへ変換</small> | ◎<br><small>Apple Silicon向け変換ビルド</small> | ◯<br><small>軽量VM＋Linuxカーネル</small> |
| **グラフィックス** | 最新GPUアップスケーラー統合 | ◎<br><small>DLSS/FSR/DittoSR/Streamline</small> | ◯<br><small>DXVK/vkd3d-proton経由</small> | ◯<br><small>Metal変換</small> | △<br><small>WSLg経由（用途限定）</small> |
| **対応範囲** | 汎用アプリケーション対応 | ×<br><small>特定Xbox Seriesタイトル特化</small> | ◎<br><small>膨大なWindowsアプリに対応</small> | △<br><small>対応Switchタイトル限定</small> | ◎<br><small>汎用Linux環境を提供</small> |
| **ライセンス** | オープンソース・無料利用 | ◎<br><small>GPL-3.0-or-later（完全無料）</small> | ◎<br><small>LGPL-2.1（完全無料）</small> | ◎<br><small>OSS（完全無料）</small> | ◎<br><small>WSL本体OSS化（無料）</small> |
| **非機能要件** | 日本語対応・情報充実度 | △<br><small>英語中心（ja未収録）</small> | ◯<br><small>日本語情報・コミュニティ豊富</small> | △<br><small>英語コミュニティ中心</small> | ◎<br><small>Microsoft公式日本語ドキュメント</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **larp** | Xbox Series向けタイトルをWindows D3D12/Linux Proton上でネイティブ動作させる互換レイヤー | 高いネイティブ実行性能、DLSS/FSR/Streamline FG対応、VRAM別のメモリ最適化 | 特定コンソールタイトル特化、初回パイプラインコンパイルが長い、日本語未対応 | Xbox SeriesタイトルのPC上でのネイティブ動作・グラフィックス検証を行いたい場合 |
| **Wine** | Linux/macOS上でWindowsアプリを動作させる汎用互換レイヤー（Protonの基盤） | 30年以上の歴史と幅広いアプリ互換性、エミュレーションなしの軽量動作 | 個別アプリごとのWinetricks調整など知識が必要 | LinuxやmacOS上で汎用的なWindowsソフトやPCゲームを動かしたい場合 |
| **NX2Apple** | Nintendo SwitchのゲームをiOS/iPadOS向けにネイティブパッケージ化するビルドツール | エミュレータ不要のネイティブ実行、GUIアプリ提供による手軽さ | 対応タイトルがプロファイルに依存、iOS環境限定 | iPhone/iPad上でNintendo Switchタイトルのネイティブ動作を試したい場合 |
| **WSL** | Windows上でLinux環境をシームレスに実行するMicrosoft公式サブシステム | 完全なLinuxシステムコール互換、Windowsとの高い統合性と公式サポート | ゲーム向けD3D12互換レイヤーではなく開発・インフラ用途が中心 | Windows環境で汎用的なLinux開発・サーバー運用環境を構築したい場合 |

## **18. 総評**

* **総合的な評価**:
  * LarpCity (`larp`) は、従来のCPUエミュレーションの枠を超え、x86-64ネイティブ実行とD3D12.XからホストD3D12への直接変換をRust製ランタイムで実装した極めて野心的なオープンソース互換レイヤーです。v1.3.0で導入されたスコープ付きシェーダーキャッシュや、DLSS/FSR/Streamlineフレーム生成・DualSense HIDへの手厚い対応により、実用性とパフォーマンスが急速に高まっています。一方で、初回起動時の長いコンパイル時間やVRAM容量に応じた細かなチューニングが必要である点には注意が必要です。
* **推奨されるチームやプロジェクト**:
  * 自身が所有するXbox SeriesタイトルのPC環境での動作検証・パフォーマンス計測を行いたいパワーユーザーやPCゲーマー。
  * Direct3D 12、DXBC/DXILシェーダー変換、HLEシステムコール実装といった低レイヤーのグラフィックス・システムプログラミングを研究・コントリビュートしたいRust/C++/HLSLエンジニア。
* **選択時のポイント**:
  * 汎用的なWindowsアプリのLinux実行が目的であれば **Wine**、Linux開発環境が必要であれば **WSL**、iOS上でのSwitchタイトル動作が目的であれば **NX2Apple** が適しています。**larp** はあくまで「ユーザー自身のファイルを用いたXbox SeriesタイトルのPCネイティブ実行」に特化しているため、前提となるゲームデータと十分なスペックのPC（VRAM 8GB以上推奨）を用意できる場合に最適な選択肢となります。
