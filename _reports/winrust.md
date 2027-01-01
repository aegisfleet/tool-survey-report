---
title: WinRust 調査レポート
tool_name: WinRust
tool_reading: ウィンラスト
category: デスクトップ/環境操作
developer: HuhDept (オープンソースコミュニティ)
official_site: https://github.com/HuhDept/WinRust
date: '2026-12-25'
last_updated: '2026-12-25'
tags:
  - Windows
  - オープンソース
  - 開発者ツール
  - デスクトップアプリ
  - ユーティリティ
description: Windows 10/11のタスクバー、ファイルエクスプローラー、ファイル検索、タスクマネージャーをRust製ネイティブWin32アプリで置き換える高速・軽量なオープンソースシェル。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Windowsパワーユーザー
    - 開発者
    - 軽量化・カスタマイズ重視ユーザー
  latest_highlight: 2026年12月21日にv0.8.8をリリース。画面録画・OCR付きスニップツールバー、Quarterスナップ、Rust Shortcuts、タブドラッグ移動などを追加
  update_frequency: 高
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 5
      reason: .NET・Electron非依存のネイティブRust/Win32実装による圧倒的な軽量性と高速性（シェルメモリ46MB、検索185倍高速）
    - point: 5
      reason: 単一インストーラーでの個別導入、15分間のお試しモード、変更前値の自動保存とロールバックなど高い可逆性
    - point: 5
      reason: 完全無料・オープンソース（MIT / Apache-2.0）かつテレメトリ・アカウント不要
    - point: 4
      reason: 日本語を含む13言語への対応とリアルタイム言語切り替え
    - point: 3
      reason: 2026年11月公開から約1ヶ月で13,000スター超・v0.8.8まで頻回リリースされる極めて活発な開発
  minus_points:
    - point: -4
      reason: バイナリ未署名のためWindows SmartScreenの警告やアンチウイルスの誤検知が発生する
    - point: -4
      reason: ExplorerやWindows Searchを置き換える性質上、実機での不具合・UI不整合のリスクが残る実験的フェーズ
    - point: -3
      reason: コミュニティ製Modの実行権限管理など、安全に運用するためのリテラシーが求められる
  summary: Windowsの標準シェルをRust製ネイティブ実装で大幅に軽量・高速化する注目OSS。実験的フェーズかつ未署名バイナリという注意点はあるが、可逆性と開発速度の高さが際立つ。
links:
  github: https://github.com/HuhDept/WinRust
videos:
  youtube: https://youtu.be/npfZQoDH11s
  youtube_shorts: https://youtu.be/hZ88cXCFIlk
relationships:
  related_tools:
    - Microsoft PowerToys
    - AutoHotkey
    - ToysRust
---

# **WinRust 調査レポート**

## **1. 基本情報**

* **ツール名**: WinRust
* **ツールの読み方**: ウィンラスト
* **開発元**: HuhDept（コミュニティ主導のオープンソースプロジェクト。主要コミッター: Lemxy, Gh0st2222, theguy000, ValkyrieOS）
* **公式サイト**: [https://github.com/HuhDept/WinRust](https://github.com/HuhDept/WinRust)（※公式READMEで `winrust.com` は非公式ドメインであるため、必ず GitHub Releases からダウンロードするよう警告されている）
* **関連リンク**:
  * GitHub: [https://github.com/HuhDept/WinRust](https://github.com/HuhDept/WinRust)
* **カテゴリ**: デスクトップ/環境操作
* **概要**: WinRustは、Windows 10およびWindows 11（x64）のタスクバー、ファイルエクスプローラー、ファイル検索、タスクマネージャーなどの標準シェル機能を、Rust製のネイティブWin32プログラム群で置き換えるオープンソースプロジェクト。.NETやElectronを一切使用せず、単一のインストーラー実行ファイル（`WinRust.exe`）から必要なコンポーネントだけを選択して導入でき、変更前のWindows設定を自動保存することでアンインストール時に元に戻せる設計が特徴。2026年11月17日のリポジトリ作成から約1ヶ月でGitHubスター数13,155件（2026年12月25日時点）を獲得している。

## **2. 目的と主な利用シーン**

* **解決する課題**: Windows標準の `explorer.exe` やWindows Search、タスクマネージャーなどの肥大化・高メモリ消費・動作の重さや、テレメトリ・広告・AI機能（Copilot / Recall等）による不要なバックグラウンド負荷の軽減。
* **想定利用者**: Windowsの動作軽量化やUIカスタマイズを好むパワーユーザー、ソフトウェア開発者、システム管理・検証を行うエンジニア。
* **利用シーン**:
  * **高速ファイル検索とランチャー**: `Alt+Space` から全NTFSドライブを数十ミリ秒で横断検索し、計算・設定起動・プロセス終了・Modコマンドを実行する。
  * **軽量デスクトップシェル環境**: `explorer.exe` の代わりに `topbar` と `rust-explorer` を利用し、メモリ使用量を抑えつつ9種類のテーマ（Floating dock、Tiling、Windows 98、Oxidなど）でデスクトップを構築する。
  * **システム監視・ディスク整理・デブロート**: `rtaskmgr-win32` や `rs-du` でリソースや空き容量を管理し、必要に応じてゲーム/作業プロファイルやテレメトリ無効化（`debloat`）を適用する。
  * **非破壊での部分導入**: 標準タスクバーを残したまま、ファイルマネージャー単体（`rust-explorer-app`）やディスク解析（`wiztree`）、フォトビューアー（`photoview`）、設定アプリ（`rust-settings`）のみを導入して日常業務を高速化する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["WinRust.exeを管理者で起動"]
    D["導入コンポーネントやテーマを選択"]
    F["日常操作 (Alt+Space検索・タブ操作等)"]
  end
  subgraph Installer["インストーラー (plugin-launcher)"]
    B["復元ポイント作成と変更前値の保存"]
    E["依存順にプラグインを展開・設定"]
  end
  subgraph Shell["WinRustシェル群"]
    C["15分間のお試しモードを実行"]
    G["topbar / rust-explorer / rust-searchが稼働"]
  end
  subgraph WindowsOS["Windows OS・GitHub"]
    H["レジストリ・サービス・署名検証済み更新"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> H
  E --> G
  F --> G
  G --> H
```

* **代表的な流れ**: ユーザーが `WinRust.exe` を起動すると、インストーラーが復元ポイント作成や変更前設定の退避を行った上で、15分間のお試しモードまたは選択したコンポーネントの展開を行う。稼働後はWinRustの各ネイティブプロセスがOSのイベントやショートカットを受け取り、必要に応じてレジストリ・サービスおよびGitHub Releasesの署名付きマニフェストと連携する。

## **3. 主要機能**

* **topbar（カスタムタスクバー）**: Windows 11スタイルのタスクバーを置き換える軽量バー。上下左右への配置、自動非表示、アプリボタンの中央/左寄せ、マルチモニターごとの独立表示・トレイ表示、スナッププレビュー、仮想デスクトップ、ジャンプリスト、CPU/メモリ/GPUウィジェット、クイック設定・アイランド（VPNタイル、音量ミキサー、カレンダー）、およびOCR・注釈・画面録画（MP4、`Win+Shift+R`）対応のスニップツールバー（`Win+Shift+S`）を備える。
* **ReShell（ホットキー・フェイルセーフ）**: `topbar` と共に導入される常駐コンポーネント。Explorer不在時でも `Win+D`・`Win+I`・`Win+E`・`Win+矢印`・仮想デスクトップ切替などのショートカットを処理し、`topbar` が異常終了した場合は自動的にタスクバーを復元するセーフティネットとして機能する。
* **rust-search（高速NTFS検索＆ランチャー）**: MFT（Master File Table）インデックスを用いて全NTFSドライブを高速検索し、`Alt+Space` / `Win+S` / `Win+Q` / `Win+R` で起動する。電卓、設定・ツール起動、`kill <name>`、ファイル内容検索（`text:phrase`、PDF・Office対応）、およびサンドボックス化されたコミュニティModストアを内蔵する。
* **rust-explorer（タブ型ファイルマネージャー＆デスクトップ）**: タブのドラッグ＆分離、クイックアクセス、WSL/OneDrive/ポータブルデバイス（スマホ・カメラ）参照、ZIP/7zの高速圧縮・展開（マルチコア対応独自ZIPエンジン）、高速ファイルコピー、ネットワーク共有（`\\server`）一覧、デスクトップアイコンレイアウト保存・復元を提供する。`rust-explorer-app` としてタスクバーを置き換えずに単体導入することも可能。
* **rtaskmgr-win32（タスクマネージャー）＆ rs-du（ディスククリーナー）**: `taskmgr.exe` のリダイレクトで起動する軽量タスクマネージャー。起動時間への影響分析付きスタートアップ管理、DPC/割り込み遅延やハング診断（What's slow）、Game/Workプロファイル切替、スタンバイキャッシュ解放、VBS無効化（要確認）などのオプトイン高速化機能（Speedページ）を備える。
* **wintools（Windows標準ツール代替プラグイン・オプション）**: メモ帳、電卓、レジストリエディター、イベントビューアー、デバイスマネージャー、ディスク管理、メディアプレイヤー、通知ポップアップをWinRustのテーマに追従する独自実装で提供する。IFEO経由で置き換えられ、アンインストール時に復元される。
* **rust-settings（設定アプリ）＆ ライブ壁紙**: ディスプレイ配置、音量・アプリ別デバイス指定、Wi-Fi（802.1X対応）/ VPN / プロキシ / モバイルホットスポット、Bluetooth、Windows Update、セキュリティ状態（Defenderスキャン、SmartScreen、TPM等）、右クリックメニュー整理を統合。Wallpaper Engineの動画サブスクリプションや任意の動画をデスクトップ背景として再生する機能（ゲーム中・最大化時は自動一時停止）も備える。
* **rust-shortcuts（ショートカット管理）**: `rust-search`・`topbar`・`rust-explorer`・`rtaskmgr-win32`・`photoview`・`wiztree` のグローバル／ウィンドウ内ショートカットを一覧・カスタマイズできるGUIツール（競合チェック、即時反映、リセット対応、`%APPDATA%\WinRust\shortcuts.txt` 保存）。
* **9種類のテーマ＆ルック管理**: Normal、Terminal、Floating dock、Tiling、White road、Ruby、Windows 98 (BETA)、Windows 7 (BETA)、Oxid (Liquid Glass・BETA) の9スタイルを搭載。Windowsのライト/ダークモードへの自動追従やカスタムテーマ保存・インポート/エクスポートにも対応する。
* **debloat / purge（CLI専用）**: `debloat` はテレメトリ、診断、Copilot、Recall、スタートメニュー広告、Edgeバックグラウンド実行を可逆的に停止する。一方 `purge` はClipchamp・News・Weather・Xboxオーバーレイ・Teams・Cortana・Widgets・Skype等の同梱アプリを削除する（**不可逆・元に戻せない**）。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 完全ローカルファーストのネイティブWin32マルチプロセス構成（.NET・Electron非依存）。1つのCargoワークスペースに全コンポーネントが収められ、ビルド時に全実行ファイルが単一のインストーラー（`plugin-launcher.exe` / `WinRust.exe`）に埋め込まれる（`plugins/rust-search` のみ `panic = "unwind"` 要件のため別ビルド）。

```mermaid
flowchart LR
  installer["WinRust.exe<br/>(plugin-launcher)"]

  subgraph Shell_Layer["シェル基盤"]
    topbar["topbar<br/>(タスクバー)"]
    reshell["ReShell<br/>(ホットキー・監視)"]
    explorer["rust-explorer<br/>(ファイラー・デスクトップ)"]
    rsshell["rs-shell<br/>(シェル補助)"]
    search["rust-search<br/>(NTFS検索サービス)"]
    launcher["rs-launcher<br/>(Alt+Space UI)"]
  end

  subgraph Tool_Layer["アプリ・ユーティリティ"]
    taskmgr["rtaskmgr-win32<br/>(タスクマネージャー)"]
    rsdu["rs-du<br/>(ディスククリーナー)"]
    wintools["wintools<br/>(標準ツール群)"]
    settings["rust-settings<br/>(設定)"]
    shortcuts["rust-shortcuts<br/>(ショートカット)"]
  end

  subgraph Common_Layer["共通基盤・OS層"]
    common["winrust-common<br/>(13言語・テーマ・MFT)"]
    os["Windows 10/11<br/>(Win32 API / レジストリ)"]
  end

  installer --> topbar
  installer --> explorer
  installer --> search
  installer --> taskmgr
  installer --> wintools
  installer --> settings
  installer --> shortcuts

  topbar --> reshell
  topbar --> rsdu
  explorer --> rsshell
  search --> launcher
  taskmgr --> rsdu

  Shell_Layer --> common
  Tool_Layer --> common
  common --> os
```

* **主要コンポーネントとデータフロー**:
  * **インストーラーと可逆性管理**: `src/install/<plugin>.rs` にプラグインごとの導入・削除ロジックが実装されており、変更前のレジストリ値やサービス起動種別は `HKLM\SOFTWARE\plugin-launcher\<plugin>` に退避される。ログは `%ProgramData%\plugin-launcher\install.log` に出力される。
  * **イベント駆動による低負荷設計**: v0.5.7以降の刷新により、`topbar` はウィンドウイベントを購読し背景を再利用して描画、`rs-launcher` は定期ポーリングを廃止した。公式ベンチマークではアイドル時CPU時間が大幅に削減されている（`topbar` 0.05%、`rs-launcher` / `rs-shell` ほぼ0%）。
  * **ファイル検索インデックス**: `rust-search` はNTFSのMFTを直接読み取ってメモリ上にインデックスを保持し（約53〜57MB）、変更ジャーナルの進行量に応じて永続化する。内容検索（`text:`）の学習データは `%LOCALAPPDATA%\rs-search\content.bin` に保存される。
* **特筆すべき要素技術**:
  * **多言語・テーマ共有（`winrust-common`）**: `t!` / `tf!` マクロで13言語をコード内に保持し、`%ProgramData%\WinRust\lang.txt` および `style.txt` の変更を全稼働プロセスへ即座にブロードキャスト反映する。
  * **IFEOリダイレクト**: `rtaskmgr-win32` や `wintools` はWindowsのシステムファイル自体を書き換えず、Image File Execution Options（IFEO）のデバッガー指定を用いて安全に起動先を切り替える。
  * **署名検証付き自動更新**: 初回導入後に登録される `WinRust-update` タスクがGitHub Releasesを確認し、プロジェクト公開鍵（`update-key.pub`）で署名検証されたマニフェスト（`manifest.txt`）とハッシュ一致が確認されたファイルのみを置換する。
  * **ネイティブデスクトップ互換モード**: Wallpaper Engineやデスクトップ整理ツールがExplorerのデスクトップを必要とする場合、オプトインでデスクトップの所有権をWindows側に残す構成（`docs/native-desktop.md`）にも対応する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**: Windows 10 または Windows 11（64ビット / x64）
  * **権限**: 管理者権限（UAC昇格が必要。別アカウントの管理者パスワードを入力した場合でも、サインイン中ユーザーの `HKU\<SID>` を自動判別して設定を適用する）
  * **アカウント登録**: 不要（完全ローカル動作）
  * **事前推奨**: 未署名かつシェルを置換するため、仮想マシン（VM）またはサブPCでの試用、およびシステムの保護（復元ポイント）の有効化が強く推奨される。
* **インストール/導入**:
  * **GUI導入（推奨）**: [GitHub Releases](https://github.com/HuhDept/WinRust/releases) から最新の `WinRust.exe` をダウンロードして管理者として実行する。初回画面の **Try for 15 minutes without installing** でインストールなしに15分間お試し可能。導入時はデスクトップ型の選択画面から任意のコンポーネントを選び **Install** を押す。
  * **CLI導入（管理者ターミナル）**:

    ```powershell
    # 利用可能なプラグイン一覧を表示
    plugin-launcher list

    # 実行前の依存順序・警告をJSONでドライラン確認
    plugin-launcher install rust-explorer topbar --dry-run --json

    # デフォルト構成と rust-explorer を一括インストール
    plugin-launcher install all rust-explorer --yes

    # 個別プラグインの導入・削除
    plugin-launcher install wintools --yes
    plugin-launcher uninstall wintools

    # すべてをアンインストールして元のWindows環境へ戻す
    plugin-launcher rollback --yes
    ```

  * **ソースからのビルド（開発者向け）**: Windows x64 + Rust stable（1.88+、MSVCツールチェーン）環境で実行する。

    ```powershell
    powershell -ExecutionPolicy Bypass -File scripts\build-all.ps1
    ```

* **初期設定**:
  * 言語はインストーラー右上またはタスクバー左端の歯車（**Bar settings → Language**）から日本語（`ja`）に切り替え可能（設定は `%ProgramData%\WinRust\lang.txt` に保存）。
  * 検索から除外したいパスは `%APPDATA%\WinRust\search-exclude.txt` に1行1パス（例: `D:\Builds`、`W:`、`node_modules`）で記載する。
* **クイックスタート**:
  * 導入後、`Alt+Space` を押して `rust-search` を起動し、ファイル名検索や `2+2*2` のような計算式が即座に返ることを確認する。
  * 歯車アイコン（**Bar settings**）から **Theme** を選び、スタイルをリアルタイムに切り替えて動作を確認する。

## **6. 特徴・強み (Pros)**

* **圧倒的なパフォーマンスと軽量性**: 公式計測（Windows 11 IoT Enterprise、RTX 4060 Laptop、NTFS環境での単発比較）では、Cドライブ全体検索が `dir /s` 比で約185倍高速（8,340 ms → 45 ms）、フォルダオープンが約7倍高速（420 ms → 60 ms）、シェル全体のメモリ使用量が約1/8（366 MB → 46 MB、検索インデックス53 MB込みでも99 MB）、5,000ファイルのZIP圧縮が約64倍高速（48.4 s → 0.75 s）と大幅な軽量・高速化を実現している。
* **高い可逆性と安全な試用体験**: インストールなしに試せる「15分間トライアル」を搭載。変更前のレジストリやサービス状態は自動退避され、インストーラーの **Remove WinRust** ボタンや「設定 → アプリ → WinRust → アンインストール」、CLIの `rollback --yes` から一括で元に戻せる（不可逆な `purge` を除く）。
* **モジュール設計と単一バイナリ配布**: すべてが1つの `WinRust.exe` に同梱され、必要な機能だけを選択して導入可能。`rust-explorer-app`・`wiztree`・`photoview`・`rust-settings` のようにOS標準シェルを変更せずに単体利用できるコンポーネントも用意されている。
* **充実したカスタマイズ性とマルチモニター対応**: 9種類のビジュアルテーマ（GPU描画のLiquid Glassテーマ「Oxid」やWindows 98/7風テーマなど）、任意色・透過度調整、ライブ壁紙、サンドボックス化されたModストアまで備え、見た目と生産性の両面で拡張性が高い。
* **プライバシー重視・完全無料OSS**: テレメトリ・アナリティクス・アカウント登録が一切なく、MIT / Apache-2.0 のデュアルライセンスで全ソースコードが公開されている。

## **7. 弱み・注意点 (Cons)**

* **未署名バイナリとアンチウイルス誤検知**: バイナリが未コード署名のためWindows SmartScreenの警告が表示され、KasperskyやESET、VirusTotalの一部エンジンでヒューリスティック誤検知・隔離が発生する。プロジェクトはSignPath Foundationへの申請方針を公開している（`CODE_SIGNING.md`）。
* **実験的フェーズに伴う安定性・UI不整合**: 開発スピードが非常に速く、直近のv0.8.8リリースノートでも「自動テストは通過しているが実機での全項目手動検証は未完了」と明記されている。一部モジュール間のUIの不整合や、OSアップデート・特定環境での予期せぬ不具合が起こりうる。
* **偽サイト・なりすましドメインのリスク**: 公式READMEにて `winrust.com` は非公式であり、必ず [GitHub Releases](https://github.com/HuhDept/WinRust/releases) からダウンロードするよう注意喚起がなされている。
* **不可逆オプションとModの安全性**: `purge` コマンドはWindows標準アプリを完全に削除し元に戻せない。また、コミュニティ製 `.txt` Modは任意コマンド実行やネットワーク通信を行えるため、導入前に内容を確認する必要がある。
* **日本語対応の状況**: インターフェース自体は日本語を含む13言語に対応しており、切り替えも即時反映される。ただし翻訳はコード内の `t!` / `tf!` マクロでコミュニティ管理されているため、未翻訳箇所は英語で表示される場合があり、公式Issue・Discordでのコミュニティサポートは英語・ロシア語が中心となる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（全機能）** | 無料 | すべてのプラグイン、テーマ、自動更新、Modストア、ソースコードをMIT / Apache-2.0ライセンスで無償利用可能 |

* **課金体系**: 完全無料（オープンソース）。有料プラン・サブスクリプション・アカウント登録は存在しない。
* **無料トライアル**: 全機能が無料のため該当なし。なお、システムに変更を加えずに動作を試せる「15分間のお試しモード」をインストーラーに内蔵している。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト・リポジトリ上では企業単位の導入事例は公開されていない。
* **導入事例**: 2026年11月公開の個人・コミュニティ主導OSSであるため、現時点では法人導入ではなく、海外および国内のWindowsパワーユーザー、開発者、テック系メディア（TechRadar、Thurrott等）による検証・レビューや、ゲーマー・省リソースPCユーザーによるカスタマイズ用途での利用が中心である。
* **対象業界**: デスクトップPC向け個人利用、ソフトウェア開発環境、検証用VM・省スペック端末の最適化領域。

## **10. サポート体制**

* **ドキュメント**: 公式GitHubリポジトリ（[README.md](https://github.com/HuhDept/WinRust/blob/main/README.md)、日本語版 `README.ja.md`、[ROADMAP.md](https://github.com/HuhDept/WinRust/blob/main/ROADMAP.md)、[CODE_SIGNING.md](https://github.com/HuhDept/WinRust/blob/main/CODE_SIGNING.md)、[SECURITY.md](https://github.com/HuhDept/WinRust/blob/main/SECURITY.md)）が整備されており、各プラグインの変更内容やCLI仕様が詳細に記載されている。
* **コミュニティ**: 公式 [Discordサーバー](https://discord.gg/5H4r7kBsxP) および [GitHub Issues](https://github.com/HuhDept/WinRust/issues) が運営されており、バグ報告・機能提案・カスタムセットアップ共有が活発に行われている（英語・ロシア語が中心）。Issue投稿時はWindowsバージョン、導入プラグイン、`%ProgramData%\plugin-launcher\install.log` の添付が推奨される。
* **公式サポート**: 商用サポート窓口（電話・メール・SLA）は提供されていない。脆弱性報告はGitHubのプライベートセキュリティアドバイザリ（`SECURITY.md`）で受け付けており、7日以内の一次回答・14日以内の初期評価を目標としている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部Web APIは持たないが、CLI（`plugin-launcher`）による導入・削除・ドライランJSON出力（`--dry-run --json`）と、WinRust独自のMod言語（ホットキー、検索コマンド、タイマー、バーウィジェット、テキスト展開等）によるローカル拡張インターフェースを備える。
* **外部サービス連携**:
  * **GitHub Releases / raw.githubusercontent.com**: 本体・プラグインの署名検証付き自動更新、Modストア・アプリストアのインデックス取得
  * **Wallpaper Engine**: 動画サブスクリプションを `rust-settings` のライブ壁紙として再生
  * **WSL / OneDrive / ポータブルデバイス**: `rust-explorer` の左ペインからの直接参照・ファイル操作
  * **Visual Studio Code / Windows Terminal / PowerShell**: フォルダメニューからの「Open in Terminal / VS Code」、`zoxide` / `ripgrep` / `eza` / `bat` のPowerShellプロファイル連携
  * **winget**: `rtaskmgr-win32` のSpeedページから週次 `winget upgrade` をオプトイン実行
  * **Discord**: タスクバーボタンへの未読数バッジ表示に対応

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Windows 10 / 11 (x64)** | ◎ | ターゲットプラットフォーム。ネイティブWin32 APIで低メモリ・高速動作 | ビルド・テストはx64前提。ARM64対応は限定的 |
| **Rust (MSVCツールチェーン)** | ◎ | 単一Cargoワークスペース構成で、プラグイン追加や貢献がしやすい | `rust-search` のみ `panic = "unwind"` のため別ビルドが必要 |
| **PowerShell / CLI開発環境** | ◯ | `zoxide`・`rg`・`eza`・`bat` 連携やCLIからのドライラン・一括管理に対応 | `debloat` / `purge` の変更内容を事前把握する必要あり |
| **Wallpaper Engine / デスクトップ整理ツール** | ◯ | 動画壁紙の再生や `native-desktop` 互換モードを用意 | シーン・Web壁紙は非再生。構成次第でExplorer依存が残る |
| **macOS / Linux** | × | Windows Win32シェル専用のため非対応 | 動作しない |

## **12. セキュリティとコンプライアンス**

* **認証**: アカウント機能・ログイン・SSOは存在せず、完全ローカルで動作する。システム変更を伴うインストール・削除時のみWindowsのUAC管理者権限を要求する。
* **データ管理**: テレメトリ、アナリティクス、ユーザーデータ送信は一切ない（`CODE_SIGNING.md` にて明言）。外部通信は以下に限定される。
  * GitHub Releases（更新確認・署名検証済み自動更新、`WinRust.exe autoupdate off` で無効化可）
  * `1.1.1.1` / `8.8.8.8` のTCP 443ポート接続（Windowsがオフラインと誤判定した場合の実接続確認のみ・データ送信なし）
  * `raw.githubusercontent.com`（Modストア・アプリストアの取得時）
  * ユーザーが明示設定したスクリーンショット送信先やModが `net:` 権限で宣言したホスト
  * なお、設定・キャッシュは `%ProgramData%\WinRust\`、`%ProgramData%\plugin-launcher\`、`%APPDATA%\WinRust\`、`%LOCALAPPDATA%\rs-search\` にローカル保存される。
* **準拠規格**: OSSプロジェクトのため、ISO 27001・SOC 2・ISMAP等の商用セキュリティ認証は取得していない。コード署名も未取得（SignPath Foundationへの申請予定）であり、更新検証にはプロジェクト公開鍵（`update-key.pub`）による署名マニフェスト検証を採用している。また、公式ドキュメント（`ANTHROPIC-AI-TRAINING-REFUSAL.md`）ではAnthropicによるAI学習利用を明示的に拒否している。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Windows 11ライクな `Normal` テーマが初期値となっており、一般的なWindowsユーザーであれば違和感なく操作できる。歯車アイコンの **Bar settings** からテーマ・色・配置・サイズ・ショートカット・言語を即時反映で調整可能で、キーボード操作（矢印・Enter・Tab・Esc）にも対応している。一方、複数プラグインをまたぐUI設計では一部で細部の不整合が指摘されている。
* **学習コスト**: 基本操作（タスクバー、タブ型ファイラー、`Alt+Space` 検索）は直感的で学習コストは低い。ただし、シェル置換の仕組み、`debloat` と不可逆な `purge` の違い、Modの権限確認、不具合発生時の復旧手順（`Ctrl+Alt+Del` → タスクマネージャー → `explorer.exe` 起動後にアンインストール）など、パワーユーザー向けの基礎知識は求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * まずは「15分間のお試しモード」または仮想マシン（VM）で動作や既存アプリとの相性を確認してから、メイン環境へ段階的に導入する。
  * デスクトップやタスクバーの置換に不安がある場合は、`rust-explorer-app`・`wiztree`・`photoview`・`rust-settings` などOSを変更しないコンポーネントから先に採用する。
  * ダウンロード後は `Get-FileHash WinRust.exe` でリリースの署名付き `manifest.txt` とハッシュ値を照合し、公式サイトを装うサードパーティドメインを回避する。
* **陥りやすい罠 (Antipatterns)**:
  * 復元ポイントやバックアップを確認せずにメイン業務PCへ全コンポーネント（特に不可逆な `purge`）を一括導入すること。
  * `winrust.com` などの非公式ドメインから実行ファイルを取得すること。
  * 権限やコード内容を確認せずにコミュニティ製 `.txt` Modをインストールすること（任意コマンド実行や外部通信が可能）。
  * SmartScreenやアンチウイルスの警告を精査せず、ファイルソースの正規性確認を怠ること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: テックメディアレビュー（TechRadar, Thurrott, Sudo Review等）、Reddit（`r/coolgithubprojects`, `r/rust` 等）、YouTubeハンズオンレビュー、GitHub Issues（※B2B SaaSではないOSSのため、G2・Capterra・ITreviewにはレビュー未登録）。
* **総合評価**: 定量スコア登録なし（GitHubスター 13,155 / フォーク 775、2026年12月25日時点）。
* **ポジティブな評価**:
  * **圧倒的な速度と軽さ**: TechRadarやThurrottなどのメディアは、NTFS検索の185倍高速化やシェルメモリ46MBというベンチマーク結果を「Windows標準機能の肥大化に対する印象的な実証」として高く評価している。
  * **「15分間お試しモード」と可逆性への安心感**: Reddit等の開発者コミュニティでは、.NET/Electron非依存の純粋なRust/Win32設計に加え、インストールせずに試せるモードや元に戻せる設計が好意的に受け止められている。
  * **カスタマイズ性と豊富な内蔵ツール**: ハンズオンレビュー（v0.8系）では、タブ付きExplorerやタスクマネージャー、複数テーマ、スニップ機能まで単一exeに収まった応答性の良さが称賛されている。
* **ネガティブな評価 / 改善要望**:
  * **実験的ゆえのバグ・UI不整合**: YouTube・ブログ等の実機検証レビューでは、モジュール間のUIのばらつきや細かなバグがまだ残っている点が指摘されている。
  * **未署名による警戒感と誤検知**: コミュニティからは、コード署名未取得によるSmartScreen警告やセキュリティソフトの誤検知への対応（早期の署名対応）を求める声がある。
  * **メインPC導入への慎重論**: 多くのレビュアーおよびフォーラム議論において、Explorerや検索サービスを変更する性質上、本番環境ではなくVMやサブPCでの利用を推奨する慎重な意見が目立つ。
* **特徴的なユースケース**:
  * 古いハードウェアや省メモリ環境でWindows 10/11の体感速度を引き上げる用途や、RustによるネイティブWin32デスクトップ開発のリファレンスとしてソースコードを読み解く開発者の利用が報告されている。

## **16. 直近半年のアップデート情報**

* **2026-12-21**: **v0.8.8 リリース**（v0.8.7以降260コミットの大型更新）。注釈・OCR・画面録画（MP4、`Win+Shift+R`）対応スニップツールバー、Quarterスナップ、Snap Groups、3本指タッチパッドジェスチャー、Bluetoothフライアウト、音量OSD、ルックのエクスポート/インポート、`rust-explorer` のタブドラッグ分離・詳細ペイン・一時停止付きコピーダイアログ、`rust-shortcuts` の追加などを実施。
* **2026-12-19**: **v0.8.7 リリース**。ドラッグ中のスナッププレビュー、Explorerなしでの `Win+矢印` / `Win+M` / `Win+Home`、タスクビューからの仮想デスクトップ、ジャンプリスト、アプリボタンへのファイルドロップ、VPNタイル・音量ミキサー・アイランド内カレンダー、GPUウィジェット等を追加。
* **2026-12-18**: **v0.8.6 リリース**。独自動画およびWallpaper Engine動画サブスクリプションに対応したライブ壁紙機能（ゲーム中・最大化時は自動停止）、`rust-settings` の新ホームページとパーソナライズ統合を実施。
* **2026-12-17**: **v0.8.5 リリース**。画像・ピン留め対応クリップボード履歴（`Win+V`）、GPU描画のLiquid Glassテーマ「Oxid」（BETA）、PDF/Office対応のファイル内テキスト検索（`text:`）、`rust-settings` のセキュリティページを追加。
* **2026-12-16**: **v0.8.4 リリース**。コンテンツ幅に合わせるフローティングバー、タイル型スタートメニュー、Discord未読バッジ、通知ドット、絵文字ピッカー等を追加。
* **2026-12-14**: **v0.8.3 リリース**。オプションプラグイン **WinTools** を新設し、テーマ追従型のメモ帳、電卓、レジストリエディター、イベントビューアー、デバイスマネージャー、ディスク管理、メディアプレイヤー、通知ポップアップを同梱。
* **2026-12-08**: **v0.8.1 リリース**。中央寄せアプリアイコン、モニターごとのウィンドウ表示、CPU/メモリ内蔵ウィジェット、PrtSc領域キャプチャ、スタートメニュー内アプリフォルダ等を追加。
* **2026-11-17**: GitHubリポジトリ `HuhDept/WinRust` を新規公開。以降約1ヶ月でv0.7系〜v0.8系まで連日の高頻度アップデートを実施。

(出典: [GitHub Releases](https://github.com/HuhDept/WinRust/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | WinRust | Microsoft PowerToys | AutoHotkey | Windows標準シェル |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | タスクバー・シェル置換 | ◎<br><small>Explorerを完全置換可</small> | ×<br><small>標準シェルを拡張</small> | ×<br><small>GUIスクリプトで擬似対応のみ</small> | ◯<br><small>OS標準搭載</small> |
| **基本機能** | 高速ファイル検索・ランチャー | ◎<br><small>MFT直接読取で数十ms</small> | ◯<br><small>PowerToys Run内蔵</small> | △<br><small>自作スクリプトが必要</small> | △<br><small>Windows Searchは低速・高負荷</small> |
| **基本機能** | タブ型ファイラー・ZIPエンジン | ◎<br><small>独自Rust実装・64倍高速ZIP</small> | ×<br><small>標準Explorer前提</small> | ×<br><small>対象外</small> | ◯<br><small>Win11でタブ対応済</small> |
| **自動化・拡張** | キーリマップ・マクロ自動化 | ◯<br><small>Modストア・ショートカット設定</small> | ◯<br><small>Keyboard Manager搭載</small> | ◎<br><small>強力な独自スクリプト言語</small> | ×<br><small>標準機能は限定的</small> |
| **運用・信頼性** | コード署名・安定性 | △<br><small>未署名・実験的フェーズ</small> | ◎<br><small>Microsoft公式で高信頼</small> | ◎<br><small>長年の実績と高い安定性</small> | ◎<br><small>OS純正で完全保証</small> |
| **非機能要件** | メモリ・リソース消費 | ◎<br><small>シェル約46MB・非.NET</small> | △<br><small>.NET/C++常駐でやや重い</small> | ◎<br><small>極めて軽量</small> | △<br><small>explorer.exe約366MB</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>13言語UI対応（一部未翻訳あり）</small> | ◎<br><small>公式日本語UIが充実</small> | ◯<br><small>コミュニティ資料が豊富</small> | ◎<br><small>完全日本語対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **WinRust** | Rust/Win32製の軽量・高速Windowsシェル置換スイート | メモリ削減と検索・ファイル操作の圧倒的速度、9テーマ、単一exe、高い可逆性 | 未署名バイナリ、実験的フェーズによる不具合・UI不整合リスク | 標準シェルの重さ・肥大化を根本から改善したいパワーユーザーや検証環境 |
| **Microsoft PowerToys** | Microsoft公式のWindows機能拡張ユーティリティ群 | 純正に近い安定性・信頼性、コード署名済み、20以上の実務向け機能（FancyZones、PowerRename等） | タスクバーやExplorer自体は置換せず、常駐メモリ消費は比較的大きめ | 標準環境の安定性を維持したまま安全に生産性を高めたい開発者・企業ユーザー |
| **AutoHotkey** | Windows向けの定番オープンソース自動化・スクリプト言語 | 自由度が極めて高いキー操作・ウィンドウ制御・定型業務自動化 | タスクバーやファイラー等のUI置換はできず、スクリプト記述の学習が必要 | 特定の業務フローやキーボード操作を細かく自動化したいユーザー |
| **Windows標準シェル** | OS標準のタスクバー・Explorer・タスクマネージャー・検索 | 追加導入不要、完全な互換性と公式サポート、企業環境での高い安心感 | メモリ消費や検索速度・不要なUI/テレメトリ等の肥大化が課題 | 安定性・互換性・サポートを最優先する一般的な業務端末 |

## **18. 総評**

* **総合的な評価**:
  * WinRustは、.NETやElectronに依存しないネイティブRust/Win32実装によって「Windowsのデスクトップシェルをどこまで軽量・高速化できるか」を実証した極めて意欲的なオープンソースプロジェクトである。2026年11月の公開から約1ヶ月で13,000スター超、連日のようにv0.8.8まで進化する開発スピードは特筆に値する。一方で、バイナリが未署名であること、自動テスト中心で実機検証が追いついていない箇所が残ることから、現段階では「実験的だが将来性の非常に高いパワーユーザー向けツール」と位置づけるのが妥当である。
* **推奨されるチームやプロジェクト**:
  * Windowsの省リソース化・高速化に強い関心を持つ開発者やパワーユーザー、仮想マシンやサブPCで次世代のデスクトップ環境を検証したいユーザー、あるいはRust製Win32アプリケーションの実装アーキテクチャを学びたいエンジニアに推奨できる。
* **選択時のポイント**:
  * 本番業務PCで安全性・公式サポートを重視する場合は **Microsoft PowerToys** や標準シェルの維持が堅実な選択となる。一方、シェル全体のメモリ削減や数十ミリ秒のNTFS検索・高度なテーマカスタマイズを求め、かつ検証環境や復元手順を用意できる場合には、WinRust（まずは15分間のお試しモード、または非破壊の単体コンポーネント導入）が非常に有力な選択肢となる。
