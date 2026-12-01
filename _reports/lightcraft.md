---
title: "LightCraft 調査レポート"
tool_name: "LightCraft"
tool_reading: "ライトクラフト"
category: "画像編集"
developer: "ArtCraft"
official_site: "https://getartcraft.com/apps/lightcraft"
date: "2026-12-01"
last_updated: "2026-12-01"
tags:
  - "オープンソース"
  - "画像編集"
  - "Rust"
  - "エージェント"
  - "デスクトップアプリ"
description: "Pure Rustでゼロから構築された、高速・ローカルファーストの非破壊写真ライブラリ管理およびRAW現像アプリケーション。MCPサーバーを内蔵しAIエージェントからのエンドツーエンド操作にも対応。"

quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料"
  target_users:
    - "写真家"
    - "デザイナー"
    - "AIエージェント開発者"
  latest_highlight: "2026年11月28日にv0.22.0をリリース（craft-gainmap統合やXMP/サイドカーのセキュリティ強化）"
  update_frequency: "高"

evaluation:
  score: 79
  base_score: 70
  plus_points:
    - point: 5
      reason: "MIT / Apache-2.0のオープンソースで完全無料、アカウント登録やテレメトリなしのローカルファースト設計"
    - point: 4
      reason: "Pure Rust + wgpuによる32-bit float広色域パイプラインと高速なネイティブ動作（WASM対応含む）"
    - point: 4
      reason: "組み込みMCPサーバー・CLI・JSON制御チャネルによりAIエージェントから全機能を自動操作可能"
    - point: 3
      reason: "日本語UI対応および2026年秋以降の極めて活発な開発・リリース頻度"
  minus_points:
    - point: -4
      reason: "開発初期段階であり、UIの安定性や一部カメラのRAWカラープロファイル精度に課題が残る"
    - point: -3
      reason: "AIデノイズや顔認識など一部高度機能は外部モデルの別途セットアップが必要で、成熟度でDarktable等に劣る"
  summary: "圧倒的な軽量さとMCP連携という先進性を備えた次世代OSS RAW現像ツールだが、プロ用途の成熟度・安定性は発展途上。"

links:
  github: "https://github.com/storytold/lightcraft"

relationships:
  parent: "Craft Apps"
  related_tools:
    - "ArtCraft"
    - "GIMP"
    - "Affinity"
---

# **LightCraft 調査レポート**

## **1. 基本情報**

* **ツール名**: LightCraft
* **ツールの読み方**: ライトクラフト
* **開発元**: ArtCraft（GitHub組織名: storytold）
* **公式サイト**: [https://getartcraft.com/apps/lightcraft](https://getartcraft.com/apps/lightcraft)
* **関連リンク**:
  * GitHub: [https://github.com/storytold/lightcraft](https://github.com/storytold/lightcraft)
  * スイート一覧: [https://getartcraft.com/apps](https://getartcraft.com/apps)
  * コミュニティ (Discord): [https://discord.gg/artcraft](https://discord.gg/artcraft)
* **カテゴリ**: 画像編集
* **概要**: LightCraftは、ArtCraftが展開するクリエイティブアプリ群「Craft Apps」の一つとしてPure Rustでゼロから構築された、オープンソースの非破壊写真ライブラリ管理およびRAW現像アプリケーションです。アカウント登録やクラウド接続、サブスクリプションを一切必要としないローカルファースト設計を採用しており、macOS・Windows・LinuxのネイティブアプリおよびWebAssembly（WASM）として動作します。さらに、Model Context Protocol（MCP）サーバーとCLIを標準内蔵し、AIエージェントによる写真のセレクト（カリング）、現像、書き出しの自動化にも対応しています。

## **2. 目的と主な利用シーン**

* **解決する課題**: Adobe Lightroomなどの商用RAW現像ソフトにおける高額なサブスクリプション課金、クラウド同期の強制、重い動作（Electronや肥大化したランタイムへの依存）、およびAIエージェントによる自動操作インターフェースの欠如を解決する。
* **想定利用者**: 個人・プロの写真家、クリエイター、ローカル環境でのプライバシーを重視するユーザー、および画像処理ワークフローを自動化したいAIエージェント開発者。
* **利用シーン**:
  * 旅行や撮影イベントで大量に撮影したRAWデータの取り込み・レーティング・セレクト（カリング）
  * 非破壊パイプラインを用いた露出・ホワイトバランス・カラーグレーディング・トーンカーブ調整
  * ClaudeなどのMCP対応AIエージェントに指示を出し、バッチ現像やコンタクトシートPDF生成を自動化

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["撮影写真・RAWフォルダを指定"]
    E["現像結果・書き出し画像を確認"]
  end
  subgraph Agent["AIエージェント"]
    B["MCP経由で写真検索・カリング指示"]
    D["露出・色調補正と書き出しを実行"]
  end
  subgraph App["LightCraft本体"]
    C["32-bit float非破壊パイプラインで現像"]
  end
  subgraph Storage["ローカルストレージ"]
    F["XMPサイドカー・書き出しファイルを保存"]
  end
  A --> B
  B --> C
  C --> D
  D --> F
  F --> E
```

* **代表的な流れ**: ユーザーがローカルの写真フォルダやRAWファイルを指定すると、GUIまたはMCP経由のAIエージェントがLightCraftのコマンドレジストリを呼び出してカリングや現像パラメータを適用します。LightCraft内部のGPU/CPUパイプラインが非破壊でプレビュー・書き出しを生成し、元のRAWファイルを一切変更せずにXMPサイドカーや各種画像フォーマットとしてローカルストレージへ保存します。

## **3. 主要機能**

* **非破壊RAW現像（Light / Color / Effects / Tone Curve）**: 露出・コントラスト・ハイライト/シャドウ・ホワイトバランス・自然な彩度・8バンドカラーミキサー・3ウェイカラーグレーディング・トーンカーブ・テクスチャ・明瞭度・かすみ除去・粒状感などをすべて非破壊で調整可能です。
* **広範なRAWフォーマット対応**: DNG、CR2、CR3（ロスレスCRX Bayer / C-RAW）、ARW、NEF、Fujifilm RAF（BayerおよびX-Trans）、Panasonic/Leica RW2/RWL、Pentax PEF、Olympus ORF（非圧縮）、Samsung SRWなどの独自クリーンルームデコーダを内蔵しています。
* **仮想化ライブラリ・カリング機能**: 数万枚規模でも滑らかに動作する仮想化グリッドビュー、スマートアルバム、スタック、仮想コピー、星評価・フラグ・ラベル、比較ビュー（Compare）/サーベイビュー（Survey）、および検索クエリフィルタを提供します。
* **高度なマスキング・レタッチ**: ブラシ、線形グラデーション、放射状グラデーション、輝度/カラー範囲マスクに加え、スポット除去・修復・クローン（PatchMatchベースの非生成塗りつぶし）、赤目/ペット目補正に対応します（オプションのSAM 3モデル導入でオブジェクト選択も可能）。
* **HDR編集・フォトマージ**: ヘドルーム制限付きのHDR編集とゲインマップJPEG・PQ/HLG AVIF・float TIFF等への書き出しに対応し、HDR合成（自動位置合わせ・ゴースト除去）およびパノラマ合成（球面・円筒・遠近法）を備えます。
* **AIエージェント連携（MCPサーバー / CLI / 制御チャネル）**: すべてのUI操作やスライダー調整が一貫したコマンドIDにマッピングされており、`lightcraft-cli mcp`（ヘッドレスモードまたは起動中アプリへの接続モード）やJSON-lines制御チャネル経由で外部AIから全自動操作できます。
* **多彩な書き出しとプリント/スライドショー**: JPEG、PNG、TIFF、フラットPSD、WebP、AVIF、JPEG XL、DNGへのバッチ書き出し、リネームテンプレート、透かし（ウォーターマーク）、コンタクトシートPDF出力、スライドショー再生・動画/PDF書き出しをサポートします。
* **オフラインジオタグ・人物（People）ビュー**: GPXトラックログからの自動タグ付けやGeoNamesデータセットによるオフライン逆ジオコーディング、XMP顔領域の編集およびオプションモデルによる自動顔検出・認識に対応します。

## **4. 動作原理・システム構成**

LightCraftはC/C++依存やElectronを排除した **Pure Rust製のローカルファースト・シングルバイナリ（およびWebAssembly）アーキテクチャ** を採用しています。

```mermaid
flowchart TB
  subgraph InputLayer["入力・制御層"]
    UI["ネイティブUI / Web UI (WASM)"]
    CLI["CLI (lightcraft-cli)"]
    MCP["MCPサーバー (JSON-RPC 2.0 / stdio)"]
    Ctrl["JSON-lines制御チャネル (TCP 7980等)"]
  end

  subgraph CoreLayer["エンジン・コマンド層"]
    Reg["統一コマンドレジストリ (engine.execute)"]
    Lib["ライブラリ管理 (クラッシュ耐性Op Log + スナップショット)"]
  end

  subgraph PipelineLayer["シーン参照現像パイプライン (32-bit float)"]
    RawDec["Pure Rust RAWデコーダ (Linear Rec.2020変換)"]
    ColorSci["知覚色空間演算 (OkLCh / Bradford色順応)"]
    Wgpu["wgpuコンピュートカーネル (Metal / Vulkan / DX12)"]
    Cpu["CPUフォールバック (1/255精度で完全一致)"]
  end

  subgraph StorageLayer["永続化・出力層"]
    Orig["オリジナルRAW (読み取り専用・不変)"]
    Sidecar["XMPサイドカー / .lcpreset / ディスクキャッシュ"]
    Export["書き出し (JPEG / AVIF / JXL / DNG / PDF)"]
  end

  UI --> Reg
  CLI --> Reg
  MCP --> Reg
  Ctrl --> Reg
  Reg --> Lib
  Lib --> RawDec
  Orig --> RawDec
  RawDec --> ColorSci
  ColorSci --> Wgpu
  ColorSci --> Cpu
  Wgpu --> Export
  Cpu --> Export
  Lib --> Sidecar
```

* **アーキテクチャ**: 完全ローカル完結型のネイティブクライアントアプリケーション（macOS・Windows・Linux）であり、同一のRustコードベースからWebAssembly（`wasm32-unknown-unknown` + OPFS/IndexedDB + Web Worker）へもコンパイル可能です。
* **主要コンポーネントとデータフロー**:
  * **統一コマンドレジストリ**: メニュー、キーボードショートカット、CLI、TCPループバックのJSON-lines制御チャネル、およびMCPサーバーのすべてが同一のコマンドディスパッチ層を経由し、操作は1ステップ単位でアンドゥ（Undo）可能です。
  * **シーン参照32-bit floatパイプライン**: 読み込んだRAWデータは線形広色域空間（Linear Rec.2020）へマッピングされ、カラーグレーディングや彩度調整は知覚的色空間であるOkLChで計算されます。これによりハイライトのロールオフがフィルムのように滑らかになり、シャドウ持ち上げ時のハロー（輪郭の滲み）を抑制します。
  * **クラッシュ耐性のある永続化**: 元の画像ファイルは一切書き換えず、編集履歴は追記型オペレーションログ（Op Log）とスナップショット、およびXMPサイドカーとして保存されます。
* **特筆すべき要素技術**:
  * **`wgpu` コンピュートカーネルとCPUフォールバック**: Metal（macOS）、Vulkan（Linux）、DirectX 12（Windows）を統一的に扱う `wgpu` により、24MP RAWのスライダー操作を数ミリ秒単位で再描画します。GPUが利用できない環境やヘッドレスCI環境では自動的にマルチコアCPUフォールバックへ切り替わり、GPU出力と1/255精度で一致するアルゴリズム的等価性がテストで保証されています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * 対応OS: macOS、Windows（x86/x64/ARM64）、Linux（AppImage / `.deb` / `.rpm` / Nix）、またはモダンWebブラウザ（WASM版）
  * ソースビルドの場合: Rust 1.95以降（日本語・中国語グリフを含める場合は `storytold/craft-fonts` リポジトリも取得）
  * アカウント登録・クレジットカード登録: 不要
* **インストール/導入**:
  公式サイト（[getartcraft.com/apps/lightcraft](https://getartcraft.com/apps/lightcraft)）または [GitHub Releases](https://github.com/storytold/lightcraft/releases) から各OS向けインストーラー（DMG、MSI、AppImage、deb、rpm等）をダウンロードしてインストールします。ソースからビルド・起動する場合は以下のコマンドを実行します。

  ```bash
  git clone https://github.com/storytold/lightcraft.git
  cd lightcraft
  cargo run --release -p lightcraft
  ```

  Nix環境では `nix run github:storytold/lightcraft` でフォント同梱のデスクトップ版を直接起動できます。
* **初期設定**:
  * 初回起動時に `~/Pictures/LightCraft Library` にデフォルトライブラリが作成され、デモ写真とともにすぐ利用を開始できます。
  * 日本語UIへ切り替える場合は、メニューの **Settings → General → Language** から **日本語** を選択します（即時反映）。
* **クイックスタート（CLI / MCPサーバー連携の例）**:
  CLI単体でのテストレンダリングや、Claude Code等のMCPクライアントへの登録もコマンド一つで完了します。

  ```bash
  # メモリ上の一時デモセッションでアプリを起動（ディスク書き込みなし）
  cargo run --release -p lightcraft -- --memory

  # CLIから1枚だけRAW現像してJPEG出力
  cargo run --release -p lightcraft-cli -- render photo.dng -o out.jpg --set light.exposure=0.5

  # MCPサーバーをビルドしてヘッドレス登録する例
  cargo build --release -p lightcraft-cli
  claude mcp add lightcraft -- "$PWD/target/release/lightcraft-cli" mcp ~/Pictures/shoot
  ```

## **6. 特徴・強み (Pros)**

* **完全無料・オープンソースかつプライバシー徹底**: MITまたはApache-2.0のデュアルライセンスで提供され、サブスクリプションやログイン、テレメトリ送信が一切なく、手元のマシンだけで完結します。
* **Pure Rust + `wgpu` による圧倒的な軽量性と高速性**: インストーラーサイズがコンパクトで起動も高速であり、Electronベースや従来型の重い写真管理ソフトと比べて軽快に動作します。
* **AIエージェント（MCP / CLI）ファーストの設計**: 画像編集ソフトでありながら全操作がコマンドIDとJSONパラメータで統一されており、ClaudeなどのAIエージェントに大量のセレクトや現像・PDF出力を委譲できます。
* **マルチプラットフォーム＋ブラウザ（WASM）対応**: デスクトップ3大OSに加え、同一のRust製UIとエンジンがWebAssemblyとしてブラウザ上でも動作します。

## **7. 弱み・注意点 (Cons)**

* **ソフトウェアの成熟度・安定性が発展途上**: 2026年秋に公開されたばかりの非常に若いプロジェクトであるため、一部の高度な操作でUIの挙動が不安定になったり、クラッシュや細かなバグに遭遇する可能性があります。
* **カメラごとのRAWカラー再現性・レンズプロファイルが未完成**: 主要メーカーのRAWデコードには対応しているものの、Adobe LightroomやCapture Oneが長年蓄積してきたカメラ機種別プロファイルやレンズ固有補正データベースの網羅性にはまだ差があります。
* **高度なAI機能には別途モデル導入が必要**: AIノイズ除去（Bayer限定）、SAM 3によるオブジェクト選択、自動顔検出・認識といった機能は初期バイナリに重みが同梱されておらず、設定画面等からユーザー自身でモデルを取得・配置する必要があります。
* **日本語対応の状況**: アプリケーションのUIは**Settings → General → Language**から「日本語」へ切り替え可能（公式リリースビルドには日本語フォントも同梱）ですが、GitHub上の技術ドキュメント（`docs/*.md`）や開発議論は英語中心です。また、ソースビルド時に `craft-fonts` を指定しないと日本語が豆腐（文字化け）になる点に注意が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **LightCraft（OSS / デスクトップ・Web版）** | 無料 | MIT / Apache-2.0ライセンス。全機能が制限なし・アカウント登録不要で利用可能。 |
| **ArtCraft Studio（別サービス・参考）** | 有料プランあり（Basic / Pro / Max） | ※同じArtCraftが提供するクラウド型生成AIスタジオ（`getartcraft.com`）の料金体系であり、LightCraftのローカル利用には不要。 |

* **課金体系**: 完全無料（オープンソースソフトウェア）。ユーザー数や書き出し枚数による制限もありません。
* **無料トライアル**: トライアル期間という概念はなく、永続的に無料で利用できます。

## **9. 導入実績・事例**

* **導入企業**: 特定のエンタープライズ企業による公式導入事例は公開されていません。
* **導入事例**: 公開直後からGitHub上で16,000スター以上を獲得し、個人の写真愛好家による脱Adobeサブスクリプションの実験や、開発者によるMCPサーバー連携（AIエージェントによる自動レタッチ・バッチ処理）の検証事例がSNSやYouTube、技術ブログで多数報告されています。
* **対象業界**: 個人クリエイター、写真愛好家、オープンソースコミュニティ、およびAIエージェント・クリエイティブ自動化を研究する開発者領域。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の [README.md](https://github.com/storytold/lightcraft#readme) および `docs/` 配下（`mcp.md`、`raw-parity.md`、`ai-masks.md`、`denoise.md`、`faces.md`、`web.md`、`roadmap.md` 等）に機能仕様やビルド手順が詳細にまとめられています。
* **コミュニティ**: [ArtCraft公式Discordサーバー](https://discord.gg/artcraft) や [GitHub Issues / Pull Requests](https://github.com/storytold/lightcraft/issues) にて非常に活発なやり取りが行われています。
* **公式サポート**: オープンソースプロジェクトのため有償の法人向けSLAサポート窓口はなく、GitHub IssuesおよびDiscordコミュニティを通じたベストエフォートでのサポートとなります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部REST APIではなく、ローカルプロセス制御用の **MCPサーバー（JSON-RPC 2.0 over stdio）**、**TCP JSON-lines制御チャネル**（`--control 7980`）、および **CLI（`lightcraft-cli`）** が提供されています。
* **外部サービス・標準フォーマット連携**:
  * **Claude / 各種MCPクライアント**: `lightcraft-cli mcp` によりAIアシスタントと直接連携
  * **Adobe Lightroom / Camera Raw (XMP / `.lrcat` zip)**: XMPサイドカーの読み書き、`crs:` 現像設定およびLightroomカタログバックアップzipからのインポートに対応
  * **GeoNames / GPX**: GPXトラックログとオフラインGeoNamesデータセットを用いた位置情報タグ付け
  * **SAM 3 / AIデノイズ・顔認識モデル**: 設定から追加可能なローカル推論モデル群
  * **Nix Flakes**: `github:storytold/lightcraft` による宣言的環境構築・オーバーレイ連携

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Rust (Cargo / Nix)** | ◎ | Pure Rust製のため `cargo` や `nix` で直接ビルド・拡張・テストが可能 | Rust 1.95以降が必要で、フルビルドはメモリ消費が大きい |
| **MCP対応AIエージェント (Claude等)** | ◎ | `lightcraft-cli mcp` によりヘッドレス・GUI接続の双方で完全自動制御可能 | 破壊的操作や大量バッチ実行時はライブラリバックアップを推奨 |
| **Webブラウザ (WASM / WebGPU)** | ◯ | 同一UIがブラウザ上で動作し、OPFS/IndexedDBに永続化可能 | WebGPU対応やSafari/Firefoxでの検証は一部開発中 |
| **Python / Node.js等の汎用スクリプト** | ◯ | `lightcraft-cli run` のJSON入出力やTCP制御チャネル経由で容易に自動制御可能 | 専用言語SDKはなくCLI/JSON-RPC呼び出しとなる |

## **12. セキュリティとコンプライアンス**

* **認証**: ユーザーアカウントやログイン機能自体が存在せず、完全にオフライン・ローカルで動作します（SSOや2段階認証の対象外）。
* **データ管理**: すべての写真データ・ライブラリDB（Op Log）・XMPサイドカーはユーザーのローカルストレージ（Web版ではブラウザのOPFS/IndexedDB）に保存され、外部サーバーへのアップロードやテレメトリ送信は行われません。近年もXMP名前空間パースの上限設定やシンボリックリンク経由の不正ファイル読み込み防止（regular-file限定・バイト上限付き読み込み）などのセキュリティ強化が継続的に実施されています。
* **準拠規格**: クラウドSaaSではなくローカルOSSアプリケーションであるため、SOC2やISO27001などの認証取得情報は公式サイトで公開されていません。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Adobe Lightroom Classicを意識した、左側のライブラリ/プリセットパネル、中央のルーペ/グリッドビュー、下部のフィルムストリップ、右側の現像スライダーパネルという王道のダークルームレイアウトを採用しています。日本語を含む18言語のUI切り替えに対応し、キーボードショートカットも充実しています。
* **学習コスト**: Lightroom等のRAW現像ソフトを使ったことがあるユーザーであれば直感的に操作でき、学習コストは低めです。一方で、CLIやMCPサーバーを使ったエージェント自動化の構築にはJSONパラメータやコマンドIDの理解が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **MCPの2モード使い分け**: 大量の撮影データの自動セレクトや一括書き出しにはオーバーヘッドのないヘッドレスモード（`lightcraft-cli mcp <DIR>`）を使い、視覚的な微調整をAIに確認させたい場合は `--connect 127.0.0.1:7980` で起動中アプリに接続してスクリーンショット確認付きで運用するのが効果的です。
  * **XMPサイドカーの自動保存活用**: XMPサイドカーを併用することで、万が一ライブラリ設定を変更・移行する場合でも現像パラメータやレーティングを他ツールと共有・保全できます。
* **陥りやすい罠 (Antipatterns)**:
  * **バックアップなしでの本番運用**: まだv0.x系の急速開発フェーズにあるため、大切な本番撮影データを唯一無二の保存先として読み込むのではなく、元のRAWデータのバックアップを維持した上で利用することが推奨されます。
  * **低メモリ環境での並列リリースビルド**: Linux環境等で `cargo build --release` を並列実行するとリンク時にメモリ不足（OOM）を起こすことがあるため、ソースビルド時は `CARGO_BUILD_JOBS=1` 等のメモリ抑制オプションを利用してください。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News、Reddit（`r/AskPhotography` 等）、テック系メディア・ブログレビュー（G2・Capterra・ITreview等のBtoBレビューサイトには未掲載）
* **総合評価**: スコア未集計（新興OSSプロジェクトのためレビューサイト上の数値評価はなし）
* **ポジティブな評価**:
  * 「Adobeのサブスクリプションから解放されるローカルファーストの設計と、75MB未満に収まる軽量なネイティブ動作が魅力的」（テックメディア・YouTubeレビュー）
  * 「32-bit floatのシーン参照パイプラインや、MCPサーバーによるAIエージェント対応など、現代的な設計思想が詰め込まれている」（技術系ブログ・開発者コミュニティ）
  * 「GitHub上での開発スピードとコントリビューションの活発さが驚異的」（Hacker News）
* **ネガティブな評価 / 改善要望**:
  * 「AI支援開発で急速に作られた影響か、基本ショートカットの不具合や予期せぬクラッシュなど、ソフトウェアとしての安定性・磨き込みがまだ足りない」（Hacker News）
  * 「DarktableやRawTherapeeといった成熟したOSSと比べると、カメラごとのRAWカラーマッチングや基本的なレンダリング品質にまだ荒さがある」（Reddit `r/AskPhotography`）
  * 「商業写真などの本番ワークフローでLightroomを今すぐ完全に置き換えるには時期尚早」（フォトグラファー系レビュー）
* **特徴的なユースケース**:
  * 写真編集そのものだけでなく、「MCPサーバー経由でClaude等のAIエージェントに自分の写真ライブラリを自律的に整理・現像・テストさせる」という、従来の現像ソフトにはなかったプログラマブルな使い方が開発者層の間で注目されています。

## **16. 直近半年のアップデート情報**

* **2026-11-28**: **v0.22.0** リリース。`craft-libs` の `craft-gainmap` 統合によるゲインマップ計算の共通化、XMPパース時の名前空間宣言数制限、トークン展開やサイドカー読み込み時のセキュリティ強化、ブラシマスクの負荷上限設定などを実施。
* **2026-11-12**: **v0.21.1** リリース。RAWプレビュー走査や損失JPEGタイルのメモリ・計算予算制限、通常のファイル経由での上限付き読み込みなど、エンジンおよびパーサーの堅牢性・セキュリティを強化。
* **2026-11-11**: **v0.21.0** リリース。Lightroomカタログバックアップ（`.lrcat` zip）からの直接インポート機能、サーベイビュー（Survey）での写真比率に合わせたタイル配置とアニメーション改善、プリセットzip展開時の安全性向上を実施。
* **2026-11-09**: **v0.20.0** リリース。カタログインポート時の反転マスク（inverted Lightroom masks）対応、DxOデモザイク済みFujifilm DNGのケルビンホワイトバランス対応などを追加。
* **2026-11-06**: **v0.19.0** リリース。`craft-libs` の `crw` 統合、Web版ベンチマーク（`?bench`）のインメモリ隔離、Square Gridのバッジ表示改善などを実施。
* **2026-11-03**: **v0.18.0** リリース。ソフトウェアGPUアダプタ（lavapipe / WARP）でのGPU等価性テスト実行対応やヒストグラム境界処理の修正を実施。

(出典: [GitHub Releases - storytold/lightcraft](https://github.com/storytold/lightcraft/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | LightCraft | Adobe Lightroom | Darktable | RawTherapee | GIMP |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 非破壊RAW現像 | ◯<br><small>32-bit floatパイプライン</small> | ◎<br><small>業界標準の完成度</small> | ◎<br><small>高度なシーン参照処理</small> | ◎<br><small>精密な現像パラメータ</small> | △<br><small>外部プラグイン経由</small> |
| **写真管理** | カタログ・カリング | ◯<br><small>仮想グリッド・比較/サーベイ</small> | ◎<br><small>大規模管理に定評</small> | ◯<br><small>ライトテーブル機能</small> | △<br><small>ファイルブラウザ中心</small> | ×<br><small>単体画像編集に特化</small> |
| **自動化・AI** | AIエージェント(MCP)連携 | ◎<br><small>MCPサーバー・CLI標準内蔵</small> | ×<br><small>非対応（独自AI機能のみ）</small> | △<br><small>Luaスクリプト対応</small> | △<br><small>CLIバッチ処理のみ</small> | △<br><small>Script-Fu / Python-Fu</small> |
| **導入コスト** | 料金・ライセンス | ◎<br><small>完全無料・OSS</small> | ×<br><small>月額サブスク必須</small> | ◎<br><small>完全無料・OSS</small> | ◎<br><small>完全無料・OSS</small> | ◎<br><small>完全無料・OSS</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>UI日本語対応（公式版）</small> | ◎<br><small>UI・ドキュメント完備</small> | ◯<br><small>UI日本語対応</small> | ◯<br><small>UI日本語対応</small> | ◎<br><small>UI・ドキュメント充実</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **LightCraft** | Pure Rust製の高速・ローカルファーストなRAW現像・管理ツール | 非常に軽量、MCP/CLIによるAI自動化、ブラウザ(WASM)動作、完全無料 | 若いプロジェクトで安定性やカメラプロファイル精度が発展途上 | 軽量なLightroom風OSSを試したい場合、AIエージェントから写真現像を自動化したい場合 |
| **Adobe Lightroom** | 商用RAW現像・写真管理のデファクトスタンダード | 圧倒的なカラー再現性、カメラ/レンズプロファイル、AI機能、クラウド同期 | 高額なサブスクリプション費用、動作の重さ、クローズド仕様 | プロの商業写真現場や、確実な品質と安定性を最優先する場合 |
| **Darktable** | 長年の実績を持つOSSのバーチャルライトテーブル＆現像ソフト | 非常に高度な画像処理モジュール、豊富なカメラ対応、完全無料 | UIが独特で学習コストが高い、MCP等のAIエージェント連携はない | 無料かつ高い現像品質・細かな制御を求める上級者 |
| **RawTherapee** | 緻密なアルゴリズム調整に強みを持つOSS RAW現像ツール | デモザイクやシャープニング等の画質追求力が高い、完全無料 | 写真ライブラリ管理機能が弱い、UIが複雑 | カタログ管理よりも1枚ごとの精密なRAW現像画質を重視する場合 |
| **GIMP** | レイヤー合成やレタッチに強みを持つOSS画像編集ソフト（v3.0以降非破壊編集対応） | 高度なピクセル編集・合成・プラグイン生態系、完全無料 | RAW現像や大量写真管理は不得意 | RAWの大量現像ではなく、Photoshop的な合成・レタッチ作業を行いたい場合 |

## **18. 総評**

* **総合的な評価**:
  * LightCraftは、肥大化・クラウド化が進む商用RAW現像ソフトに対し、「Pure Rust・ローカルファースト・32-bit floatパイプライン・WASM対応・MCP標準内蔵」という極めて現代的な設計で真っ向から挑む野心的なオープンソースプロジェクトです。開発速度は目覚ましく、実用的な機能群を急速に揃えつつありますが、現時点ではUIの安定性やカメラごとの厳密な色再現において成熟した競合に譲る部分もあり、発展途上のツールとして評価するのが妥当です。
* **推奨されるチームやプロジェクト**:
  * サブスクリプションに縛られずローカル環境で軽快にRAW現像を楽しみたい個人クリエイター・写真愛好家、およびMCPサーバーを活用して「AIによる自動カリング・自動現像・コンタクトシート生成」などの次世代ワークフローを構築したいエンジニアや研究チーム。
* **選択時のポイント**:
  * プロの商業撮影で即戦力の安定性・色再現性を求める場合はAdobe LightroomやDarktableが第一選択肢となりますが、「軽量なRust製ネイティブアプリ」「AIエージェントからのプログラマブルな操作性」「ブラウザ上での動作」といった独自の強みに価値を見出す場合、LightCraftは他にはない魅力的な選択肢となります。
