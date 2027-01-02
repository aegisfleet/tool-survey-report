---
title: ToysRust 調査レポート
tool_name: ToysRust
tool_reading: トイズラスト
category: デスクトップ/環境操作
developer: Iago Estévez (iagoesteevezz)
official_site: https://toysrust.iagoestevez.com/
date: '2027-01-02'
last_updated: '2027-01-02'
tags:
  - Windows
  - オープンソース
  - 開発者ツール
  - ユーティリティ
  - 生産性
description: Microsoft PowerToysの42のWindowsユーティリティをRustで単一の軽量プロセスに再実装し、設定ファイル互換のままドロップイン置換を実現するオープンソースツール。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Windowsパワーユーザー
    - 開発者
    - 軽量化・省メモリ重視ユーザー
  latest_highlight: 2027年1月1日にv0.8.1をリリース。Paste with AIのカスタムアクション保存・ショートカット実行、Command Paletteの拡張ドック表示、チェコ語対応（計17言語）などを追加
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: 42のユーティリティを単一プロセス・待機時約3.6 MB（ディスク約9 MB）の圧倒的な軽量設計で提供
    - point: 4
      reason: Microsoft PowerToysの設定ファイル（JSON）と互換性を持ち、そのままドロップイン置換が可能
    - point: 4
      reason: MITライセンスで無料・テレメトリなし、GitHub Actionsでのビルド来歴証明と全リリースVirusTotalスキャンを実施
    - point: 4
      reason: 日本語UI・日本語READMEを含む17言語に対応
    - point: 3
      reason: v0.1.0公開から短期間でv0.8.1まで到達する極めて活発な開発・改善ペース
  minus_points:
    - point: -4
      reason: 個人開発の新興プロジェクトであり、今後のPowerToys本家アップデートへの継続追従に不確実性がある
    - point: -3
      reason: 新規リリースバイナリのためWindows SmartScreenや一部セキュリティソフトで警告が出る場合がある
    - point: -2
      reason: 64ビットWindows 11のみサポート（Windows 10未検証）で、PowerToysとの同時起動には非対応
  summary: PowerToysのメモリ消費と複数プロセス構成を劇的に軽量化しつつ設定互換を保つ注目株だが、長期保守性とSmartScreen警告への配慮が必要。
links:
  github: https://github.com/iagoesteevezz/toysRust
  documentation: https://github.com/iagoesteevezz/toysRust/blob/main/docs/utilities.md
videos:
  youtube: https://youtu.be/wrkHAacS6s4
  youtube_shorts: https://youtu.be/f1hVQnerY1c
relationships:
  related_tools:
    - Microsoft PowerToys
    - WinRust
    - AutoHotkey
---

# **ToysRust 調査レポート**

## **1. 基本情報**

* **ツール名**: ToysRust
* **ツールの読み方**: トイズラスト
* **開発元**: Iago Estévez（GitHub: `iagoesteevezz`）
* **公式サイト**: [https://toysrust.iagoestevez.com/](https://toysrust.iagoestevez.com/)
* **関連リンク**:
  * GitHub: [https://github.com/iagoesteevezz/toysRust](https://github.com/iagoesteevezz/toysRust)
  * ドキュメント: [https://github.com/iagoesteevezz/toysRust/blob/main/docs/utilities.md](https://github.com/iagoesteevezz/toysRust/blob/main/docs/utilities.md)
* **カテゴリ**: デスクトップ/環境操作
* **概要**: Microsoft PowerToysのユーティリティ群をRustで再実装した、軽量なドロップイン置換ツール。FancyZones、Command Palette、PowerToys Run、Color Picker、Peek、PowerRenameなどを含む42のWindowsユーティリティを、単一の常駐プロセス・約9 MBのバイナリ（待機時プライベートメモリ約3.6 MB）で提供する。PowerToysと同一の設定ファイル（`%LOCALAPPDATA%\Microsoft\PowerToys`）を読み書きするため、既存のレイアウトやショートカットを引き継いでそのまま移行できる。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * Microsoft PowerToysの複数バックグラウンドプロセス起動によるメモリ消費（実測255 MB超）とディスク占有（1 GB超）を大幅に削減したいという課題。
  * PowerToysの操作感や設定資産（ゾーン配置、リマップ設定、ショートカット）を失わずに、省リソース・テレメトリなしの環境へ移行したいというニーズ。
* **想定利用者**:
  * メモリ消費や起動負荷を抑えたいWindows 11パワーユーザー・開発者
  * ノートPCのバッテリー持ちや低スペック環境でPowerToys相当の機能を使いたいユーザー
  * マイクミュートやオーディオ切替など、実用的な追加ユーティリティもまとめて導入したいユーザー
* **利用シーン**:
  * **省メモリでのウィンドウ管理**: FancyZonesやWorkspaces（仮想デスクトップ対応）、Always On Top、Active Windowを組み合わせて、マルチモニターやウルトラワイド環境を快適に整える。
  * **キーボード中心の高速ランチャー運用**: Command PaletteやPowerToys Run（コミュニティ製プラグインおよびEverything連携対応）でアプリ起動・ファイル検索・計算を即座に行う。
  * **オンライン会議・配信・プレゼンの補助**: ToysRust独自のMute Microphone（`Win+Shift+A`）、Audio Switch（`Ctrl+Alt+F11` / `F7`）、Keys On Screen（`Win+Shift+K`）やZoomItを活用する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["PowerToysを終了しToysRustを起動"]
    E["ショートカット・Quick Accessで各機能を実行"]
  end
  subgraph ToysRust["ToysRust (常駐プロセス)"]
    B["PowerToys互換設定を読み込み"]
    C["有効ユーティリティのみフック・登録"]
    D["必要時のみ子プロセスでUI・ランチャー起動"]
  end
  subgraph Windows["Windows 11 OS"]
    F["Win32 API・Direct2D・Compositionで処理"]
    G["UI終了後にメモリをOSへ全返却"]
  end
  A --> B
  B --> C
  C --> E
  E --> D
  D --> F
  F --> G
```

* **代表的な流れ**: ユーザーがPowerToysを終了してToysRustを起動すると、常駐プロセスが既存のPowerToys設定JSONを読み込み、有効化されたユーティリティだけフックを登録する。設定画面やランチャー等のUIは操作時のみ同一実行ファイルの子プロセスとして起動し、閉じるとメモリがOSへ完全に返却される。

## **3. 主要機能**

ToysRustはPowerToys互換機能と独自機能5つを含む、計42のユーティリティを搭載している（v0.8.1時点）。

* **ToysRust独自ユーティリティ（5種）**: PowerToys本家にない機能として、画面端の操作でタスクビューやロック等を呼び出す **Hot Corners**、全マイクを一括ミュートする **Mute Microphone**（`Win+Shift+A`）、再生・録音デバイスを切り替える **Audio Switch**（`Ctrl+Alt+F11` / `F7`）、アクティブウィンドウを枠線で強調し周囲を暗転させる **Active Window**（`Win+Ctrl+Shift+F`）、押したショートカットを画面に表示する **Keys On Screen**（`Win+Shift+K`）を搭載。
* **ウィンドウ管理（FancyZones / Workspaces / Always On Top / Window Hopper / Grab And Move / Crop And Lock）**: ゾーン分割スナップ（ブラウザプロファイル・Webアプリ別のゾーン記憶対応）、仮想デスクトップを考慮したワークスペース一括起動、最前面固定、同一アプリ内ウィンドウ切替（`Alt+`キー）、`Alt+`ドラッグやタッチ操作での移動・リサイズ、ウィンドウ切り抜き表示を提供。
* **ランチャー（Command Palette / PowerToys Run）**: `Win+Alt+Space`のCommand Paletteは拡張機能ドック表示、画像付きクリップボード履歴、計算履歴、Everything連携ファイル検索に対応。`Alt+Space`のPowerToys Runは20種の組み込みプラグインに加え、コミュニティ製.NETプラグイン（.zip導入・別プロセス分離実行）にも対応。
* **色・OCR・計測・プレゼン支援（Color Picker / Text Extractor / Screen Ruler / ZoomIt / Shortcut Guide）**: 画面色の取得・形式変換、Windows OCRによる画面テキスト抽出、ピクセル計測、画面ズーム・描画・録画、Windowsおよび40以上のアプリのショートカット一覧表示（日本語検索対応）。
* **キーボード・マウス支援（Keyboard Manager / Quick Accent / Advanced Paste / Mouse Without Borders / マウスユーティリティ7種）**: キー・ショートカットのリマップ、アクセント文字入力、プレーンテキスト/Markdown/JSON変換や任意AI連携（Paste with AI）を備えた貼り付け機能、複数PC間でのマウス・キーボード・クリップボード共有、Find My Mouse・Mouse Highlighter・Cursor Wrap等の7種マウス補助。
* **ファイル操作・エクスプローラー拡張（Peek / PowerRename / Image Resizer / File Locksmith / New+ / File Explorer add-ons）**: `Space`キーでのファイルプレビュー（HTML/Markdown/PDF/SVGはWebView2利用）、正規表現一括リネーム（`$PARENT_FOLDER_NAME`対応）、画像一括リサイズ、ファイルロック元プロセス特定、テンプレート新規作成、SVG/Markdown/PDF/STL等のサムネイル・プレビュー表示。
* **システム・ディスプレイ管理（Power Display / Light Switch / Awake / Hosts File Editor / Environment Variables / Registry Preview / Command Not Found）**: DDC/CIによるモニター輝度・コントラスト・音量調整および仮想的な接続/切断、時刻・日の出日の入・外部モニター接続に応じたライト/ダークテーマ切替、スリープ抑止（トレイアイコンおよびショートカット対応）、hosts/環境変数/`.reg`エディタ、WinGet提案PowerShellモジュール。
* **統合設定・バックアップ・診断（13ページ構成のSettings）**: ショートカット競合一覧、日次/週次自動バックアップと1ファイルエクスポート、USB持ち運び用のポータブルモード（`ToysRust-data`フォルダ）、プライバシー設定（履歴クリア・ネットワーク通信確認）、自動修復付き診断レポート出力を搭載。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Resident["常駐プロセス (toysrust.exe / 単一メッセージループ)"]
    TRAY["通知領域アイコン・Quick Access"]
    HOOK["低レベル入力フック (有効機能のみ)"]
    MODS["常駐モジュール (src/modules, src/input)"]
    IPC["PowerToys互換 名前付きイベント"]
  end

  subgraph OnDemand["オンデマンド子プロセス (同一exeを再起動)"]
    UI["Settings / Editors (src/settings_ui, src/editors)"]
    LAUNCH["Command Palette / PowerToys Run"]
    PEEK["Peek (HTML/MD/PDF/SVGのみWebView2利用)"]
  end

  subgraph ExtHost["外部連携・拡張プロセス"]
    DLL["File Explorer拡張DLL (toysrust_explorer.dll)"]
    DOTNET["Runコミュニティプラグインホスト (別プロセス / 必要時のみ)"]
    AI["任意AIサービス (Ollama / LM Studio / Gemini / OpenAI等)"]
  end

  subgraph Storage["設定ストレージ"]
    JSON["PowerToys互換JSON (%LOCALAPPDATA%/Microsoft/PowerToys)"]
    OWN["ToysRust固有設定 (ToysRust/settings.json)"]
    PORT["ポータブルモード (ToysRust-data/)"]
  end

  TRAY --> MODS
  HOOK --> MODS
  MODS --> IPC
  MODS --> UI
  MODS --> LAUNCH
  MODS --> PEEK
  LAUNCH --> DOTNET
  UI --> AI
  MODS --> JSON
  MODS --> OWN
  MODS --> PORT
  DLL --> JSON
```

* **アーキテクチャ**: **単一常駐プロセス＋オンデマンド子プロセス型**のネイティブWin32アプリ。常駐部分は1プロセス・1メッセージループ・1トレイアイコンで動作し、無効化されているユーティリティはメモリ・フック・ウィンドウを一切確保しない。
* **主要コンポーネントとデータフロー**:
  * **常駐コア（`src/modules`, `src/input`）**: キーボード・マウスフック、ホットコーナー、オーディオ切替、FancyZones、Awake、Light Switch等を管理。
  * **オンデマンドUI（`src/settings_ui`, `src/ui`, `src/run`, `src/cmdpal`, `src/peek`, `src/editors`, `src/workspaces`）**: 設定画面やランチャー、各エディタは同じ`toysrust.exe`を別プロセスとして起動するため、ウィンドウを閉じた瞬間にすべてのメモリがOSに解放される。
  * **Explorer拡張（`explorer/`）**: リリースバイナリ内に`toysrust_explorer.dll`を同梱し、起動時に同一ディレクトリへ展開してプレビュー・サムネイル機能を提供する。
  * **設定互換レイヤー**: PowerToysと同一フォルダ（`%LOCALAPPDATA%\Microsoft\PowerToys`）のJSONおよび名前付きイベントを利用。ToysRust固有オプションは同フォルダ内の`ToysRust\settings.json`へ保存され、未知のPowerToys設定キーは破壊せず保持する。
* **特筆すべき要素技術**:
  * **Rust 2024 edition + `windows` crate（v0.101）**: .NET、WinUI、Electron等を排除し、Direct2D、DirectWrite、DirectComposition、Windows Compositionで直接描画（Mica / アクリル / ガラス質感をサポート）。
  * **WebView2の最小限利用**: ブラウザエンジンを利用するのはPeekでのHTML/Markdown/PDF/SVGプレビュー時のみ（インストール済みの場合）。
  * **オラクル比較テスト**: `oracle/`にPowerToys本家（C# / C++）の出力結果を記録し、Color Pickerの色フォーマット変換やFancyZonesのレイアウト・移動判定を自動テスト（400件超）で突合している。
  * **最適化ビルド設定**: `Cargo.toml`の`[profile.release]`で`opt-level = "s"`, `lto = "fat"`, `codegen-units = 1`, `panic = "abort"`, `strip = true`を指定し、約8〜9 MBの単一バイナリを実現。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS**: 64ビット版 Windows 11（x64 / ARM64対応）。Windows 10は未検証。
  * **アカウント登録**: 不要（無料・テレメトリなし）。
  * **注意点**: Microsoft PowerToysと同時起動はできないため、起動前にPowerToysをトレイアイコンから終了しておく必要がある。
* **インストール/導入**:
  1. [GitHub Releases（最新）](https://github.com/iagoesteevezz/toysRust/releases/latest) から `toysrust-<version>-x64.exe`（ARM環境は `-arm64.exe`）をダウンロードする。
  2. 実行ファイルを開き、必要に応じて `Settings › Updates` から「Install on this computer」を選択する（管理者権限不要で `%LOCALAPPDATA%\Programs\ToysRust` へインストール）。
  3. コマンドラインからインストール/アンインストールする場合は以下を実行する（サイレント導入も可能）。

  ```powershell
  # ユーザー領域へインストール
  toysrust.exe --install

  # 対話なし（サイレント）インストール
  toysrust.exe --install --quiet

  # アンインストール（設定は保持）
  toysrust.exe --uninstall
  ```

  ソースからビルドする場合（Visual Studio・管理者権限不要）:

  ```bash
  winget install MartinStorsjo.LLVM-MinGW.UCRT
  rustup toolchain install stable-x86_64-pc-windows-gnullvm
  . ./env.sh
  cargo build --release
  ```

* **初期設定**:
  * 既存PowerToysユーザーの場合、設定・ゾーン・ショートカットは自動引き継ぎされる（ただしCommand Palette設定のみPowerToysアンインストール時に消えるため、必要なら `%LOCALAPPDATA%\Packages\Microsoft.CommandPalette_8wekyb3d8bbwe\LocalState` を `%LOCALAPPDATA%\Microsoft.CmdPal` へ事前コピーする）。
  * 言語設定（初期値は英語）は `Settings › Startup and language` で日本語へ変更可能。
  * USB持ち運び時はインストールせず、`Settings › Backup and restore` で **Portable mode** を有効化する。
* **クイックスタート**:
  * 通知領域（タスクトレイ）のToysRustアイコンをクリックするとQuick Accessが開き、各ユーティリティのオン/オフや設定画面へ即座にアクセスできる。
  * 初回起動時はロゴのキャラクター「Bricky」によるガイドツアーで主要機能と独自機能を確認できる。

## **6. 特徴・強み (Pros)**

* **圧倒的な省メモリ・軽量設計**: 公式ベンチマーク（Windows 11 Pro / Ryzen 5 7600X環境、15ユーティリティ有効時）において、PowerToysが4プロセス・255 MB（ディスク1,062 MB）を使用するのに対し、ToysRustは1プロセス・プライベートメモリ3.6 MB（ディスク約9 MB、5スレッド）で動作する。
* **設定互換によるシームレスな移行と切り戻し**: PowerToysと同じ設定フォルダ・JSONフォーマットを使用するため、移行もPowerToysへの復帰も設定を壊さず即座に行える。
* **5つの実用的な独自ユーティリティ**: Hot Corners、Mute Microphone、Audio Switch、Active Window、Keys On Screenといった、Windows日常操作で需要の高い機能を標準で統合している。
* **透明性の高いリリース・ビルド運用**: 全リリースをGitHub Actions上でビルドして来歴証明（`gh attestation verify`で検証可能）を付与し、公開前にVirusTotalスキャン結果をリリースノート末尾へ掲載している。
* **日本語を含む17言語対応とモダンなUI**: Direct2D/Compositionによるネイティブ描画で、Mica/アクリル/ガラス材質やOLED向け黒背景、カスタムアクセントカラーに対応しつつ、日本語UIと日本語READMEを完備している。

## **7. 弱み・注意点 (Cons)**

* **Windows SmartScreen・誤検知警告の可能性**: 新興の単独配布`.exe`であるため、初回実行時にWindows SmartScreenで「Windows によって PC が保護されました」と表示される場合があり、一部環境ではセキュリティソフトの誤検知リスクが報告されている（SignPath.ioによるコード署名ポリシーは掲げられているが、利用時は必ず公式GitHub Releasesから取得しSHA-256・来歴証明を確認する必要がある）。
* **新興プロジェクトならではの保守・追従リスク**: 2026年12月末に公開された個人開発中心のプロジェクトであり、Microsoftが継続的に更新するPowerToys本家の新機能・仕様変更へ長期的に追従し続けられるかは今後の動向次第である。
* **PowerToys本家との完全互換・一部制約**: 64ビットWindows 11専用（Windows 10は未検証）であり、PowerToysとの同時起動には対応していない。また、PowerToys Runのコミュニティプラグイン利用時は別途.NETランタイム（約90 MB）のダウンロードが必要になり、PeekのHTML/PDF/SVG表示はWebView2ランタイムに依存する。
* **AI機能・外部連携の注意点**: Advanced Pasteの「Paste with AI」はデフォルトオフで、クラウドAIを利用する場合はユーザー自身のAPIキーが必要。また、コード生成にClaude Codeを広く活用した開発手法であるため、今後の大規模改修や複雑なエッジケース修正の品質を注視する必要がある。
* **日本語対応の状況**: UIおよび公式READMEは日本語に対応している（`assets/lang/ja.json`、`docs/readme/README.ja.md`）。ただし、`docs/utilities.md`の詳細ガイドや`CHANGELOG.md`、GitHub Issuesは英語表記であり、Text Extractor（OCR）で日本語を読み取るにはWindows標準の日本語OCR言語パックが必要となる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **無料（MITライセンス）** | 無料 | 全42ユーティリティ、制限なし、アカウント登録不要、テレメトリなし、商用・個人利用可 |
| **スポンサー支援（任意）** | 任意 | GitHub Sponsors / Buy Me a Coffeeを通じた開発支援（機能差なし） |

* **課金体系**: 完全無料（オープンソース / MITライセンス）。
* **無料トライアル**: 全機能を無期限で無料利用できる。

## **9. 導入実績・事例**

* **導入企業**: 公開事例なし（2026年12月末に公開された個人・コミュニティ主導の新興OSSプロジェクトのため）。
* **導入事例**: 公開後数日でGitHubスター980超を獲得し、Trendshift、Pureinfotech、BornCity、Reddit（r/SideProject等）で「PowerToysの超軽量Rust代替」として紹介され、パワーユーザーや開発者の個人環境での試用・フィードバックが広がっている。
* **対象業界**: 特定業界に限らず、Windows 11を日常的に利用するソフトウェア開発者、クリエイター、リモートワーカー、省リソース環境を重視する個人ユーザー。

## **10. サポート体制**

* **ドキュメント**: 英語・日本語ほか多言語のREADME（[docs/readme/README.ja.md](https://github.com/iagoesteevezz/toysRust/blob/main/docs/readme/README.ja.md)）、全42機能の英語ガイド（[docs/utilities.md](https://github.com/iagoesteevezz/toysRust/blob/main/docs/utilities.md)）、更新履歴（[CHANGELOG.md](https://github.com/iagoesteevezz/toysRust/blob/main/CHANGELOG.md)）を整備。
* **コミュニティ**: [GitHub Issues](https://github.com/iagoesteevezz/toysRust/issues) にてバグ報告・機能要望を受け付けている。アプリ内の「Diagnostics」機能から個人情報（ユーザー名・PC名）を除外した診断レポートを生成し、Issueに貼り付け可能。
* **公式サポート**: 商用サポート窓口は提供されておらず、GitHub Issuesを通じたコミュニティベース（原則英語）の対応となる。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部公開Web APIはないが、Windows側のPowerToys互換名前付きイベントおよびJSON設定ファイル、`--settings-dir` / `--awake` などのCLI引数による制御・連携をサポート。
* **外部サービス連携**:
  * **Everything**: 起動中はPowerToys RunおよびCommand Paletteのファイル検索バックエンドとして自動連携。
  * **PowerToys Runコミュニティプラグイン**: 既存の.NETプラグイン（`.zip`または既存プラグインフォルダ）を別プロセスで読み込み可能。
  * **AIサービス（Paste with AI / デフォルトオフ）**: ローカルモデル（Ollama、LM Studio）およびクラウドLLM（Google Gemini、OpenAI、OpenRouter、OpenAI互換API）と連携可能。APIキーはWindows資格情報マネージャーに保存される。
  * **WinGet**: Command Not Foundモジュールにより、PowerShellで未インストールコマンドのWinGetパッケージを提案。
  * **Windows標準機能連携**: WebView2（Peek）、Windows OCR（Text Extractor）、Windows資格情報マネージャー（APIキー管理）、File Explorerシェル拡張（PowerRename等）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Windows 11（x64 / ARM64）** | ◎ | ネイティブWin32・Direct2D/Composition実装で超軽量・高速動作 | 初回起動時にSmartScreen警告が表示される場合がある |
| **Microsoft PowerToys（移行元）** | ◎ | 同一JSON設定・ショートカットを共有し、設定を壊さず行き来可能 | 同時起動不可。Command Palette設定のみ事前コピー推奨 |
| **Rust / LLVM-MinGW** | ◎ | Visual Studio・管理者権限なしでソースからビルド可能 | `.NET 10 SDK`がない場合、Runプラグインホストは同梱されない |
| **PowerToys Run .NETプラグイン** | ◯ | 既存`.zip`やプラグインフォルダをそのまま別プロセス実行可能 | 初回利用時に.NETランタイム（約90 MB）の自動取得が発生 |
| **Windows 10** | △ | Win32ベースだが公式に未検証 | 一部APIやMica/Composition表現で不具合の恐れ |
| **macOS / Linux** | × | Win32・Windows API専用設計のため非対応 | 代替ツールの利用が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: アプリ自体のアカウント認証やSSOは不要。Paste with AIでクラウドAIを利用する場合のAPIキーは、平文設定ファイルではなく**Windows資格情報マネージャー（Credential Manager）**に安全に保存される。
* **データ管理**:
  * **テレメトリ・データ収集なし**: 個人データや利用統計の送信は一切行わない。
  * **外部通信の限定**: デフォルトの外部通信はGitHub Releasesへの日次アップデート確認のみ（オフ可能）。それ以外の通信は、ユーザーが明示的に有効化・操作した場合（Mouse Without Borders、ランチャーでのWeb検索、Paste with AI、Runプラグイン用の.NET初回取得）に限定される。
  * **リリース検証**: GitHub Actions上でタグコミットからビルドし、`gh attestation verify`で検証可能なビルド来歴証明を付与。さらにVirusTotalで全リリースファイルをスキャンし、結果をリリースノートに公開している。
  * **コード署名**: SignPath.io（SignPath Foundation証明書）による無料コード署名ポリシーを公開している。
* **準拠規格**: SOC2、ISO27001、GDPR認証等のエンタープライズ規格取得に関する公式記載はない（ローカル完結型OSSツールのため）。ライセンスはMIT（一部Microsoft PowerToysからの移植コードを含み、`THIRD-PARTY-NOTICES.md`に記載）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Windows 11のMica・アクリル・ガラス質感に調和したモダンなネイティブUIを採用。Quick Access（3〜5列設定可）から各機能のオン/オフをワンクリックで切り替えられ、13ページに整理されたSettingsは変更済み設定の抽出やショートカット競合検索にも対応している。日本語を含む17言語表示（アラビア語はRTL対応）で視認性も高い。
* **学習コスト**: PowerToys経験者であれば設定・ショートカットが共通のため学習コストはほぼゼロ。初めて利用する場合でも、初回ツアー（「Bricky」ガイド）と統一されたショートカット管理画面により短時間で習得できる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **公式配布元からの検証付き導入**: 必ずGitHub Releasesからダウンロードし、SHA-256ハッシュおよび `gh attestation verify` で正規ビルドであることを確認する。
  * **既存環境からの安全な移行**: PowerToysアンインストール前にCommand Paletteの設定（`LocalState`フォルダ）を退避しておく。検証目的でPowerToysと並行テストする場合は、`toysrust.exe --settings-dir <フォルダ>` で設定を分離し、ショートカットの衝突を避ける。
  * **ポータブル運用と自動バックアップ**: 複数PCで統一環境を使いたい場合はポータブルモードや1ファイルエクスポート機能を活用し、万が一の破損時に備えて自動バックアップを有効にする。
* **陥りやすい罠 (Antipatterns)**:
  * **PowerToysとの同時起動**: 同一の名前付きイベント・ショートカットを奪い合うため、ToysRustはPowerToys起動中は動作しないよう制御されている。
  * **一般ユーザー権限で管理者ウィンドウを操作しようとする**: WindowsのUIPI仕様により、管理者権限で動くアプリ上ではショートカットやスナップが効かない。必要に応じて `Settings › Startup and language` で管理者起動を有効化する。
  * **Power DisplayのDDC/CI不具合への見落とし**: 一部のモニターが不正なDDC/CIデータを返すとWindowsカーネルクラッシュの原因となる可能性がある（ToysRust側には次回起動時の自動オフ機構がある）。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/SideProject等）、Pureinfotech、BornCity、Trendshift（新興OSSのため、G2・Capterra・ITreviewへの登録はなし）。
* **総合評価**: 定量スコア登録なし（公開後数日でGitHubスター980超、Trendshiftランクイン）。
* **ポジティブな評価**:
  * **驚異的な軽さと省メモリ**: 「PowerToysの複数プロセスで数百MB消費する問題が、約6〜9 MBの単一実行ファイル・待機時数MBに劇的に改善された」と高く評価されている（Reddit / Pureinfotech / BornCityより要約）。
  * **設定互換の手軽さ**: 既存のFancyZonesレイアウトやショートカットをそのまま読み込めるドロップイン設計が「移行のハードルを大幅に下げている」と好評（Pureinfotech / BornCityより要約）。
  * **テレメトリなし・独自追加機能**: テレメトリを完全排除した姿勢に加え、ホットコーナーやマイク一括ミュート等の実用的ユーティリティが喜ばれている（Redditより要約）。
* **ネガティブな評価 / 改善要望**:
  * **SmartScreen・Defenderの警告**: 初期ビルドを中心に、署名状況や新規バイナリ特性からWindows SmartScreenやDefenderが警告・検疫した事例が報告されており、信頼性検証の重要性が指摘されている（Reddit / BornCity / Pureinfotechより要約）。
  * **長期メンテナンスへの懸念**: 「Microsoftが絶えず更新するPowerToysに、個人開発プロジェクトが追従し続けられるのか」という持続可能性に対する慎重な意見が見られる（Pureinfotechより要約）。
  * **一部高度な機能・プラグインの差異**: 初期バージョン時点では本家の全拡張・挙動と完全同一ではない点が注意点として挙げられていた（v0.8.x系でRunプラグインやPaste with AI対応が急速に進展中）（BornCityより要約）。
* **特徴的なユースケース**:
  * 既存PowerToysのメモリ消費を嫌って常駐ユーティリティを削っていたユーザーが、ToysRustへ置き換えることで40以上のユーティリティを気軽に常駐させるケース。
  * 開発者や配信者が、Keys On Screen・Mute Microphone・Audio Switchを1つの軽量ツールに集約するケース。

## **16. 直近半年のアップデート情報**

2026年12月28日の初版（v0.1.0）公開以来、連日ペースで極めて活発なアップデートが継続している。

* **2027-01-01（v0.8.1）**: Paste with AIのカスタムプロンプト保存・個別ショートカット実行（PowerToys互換）を追加。Command Paletteの拡張ドックライブ表示と実行中拡張の自動検出、Advanced Pasteの画像付きクリップボード履歴、Awakeの時限ショートカット（30分/1時間/2時間）、チェコ語対応（計17言語）を実装。
* **2027-01-01（v0.8.0）**: PowerToys Runでのコミュニティ製.NETプラグイン読み込み（別プロセス分離）、Advanced Pasteの「Paste with AI」（Ollama/LM Studio/Gemini/OpenAI対応、初期オフ）、Light Switchの外部モニター接続連動テーマ切替、ポータブルモード、Power Displayのモニター仮想接続/切断、Everything検索連携、Workspacesの仮想デスクトップ対応を追加。
* **2026-12-31（v0.7.0）**: アラビア語（RTL対応）・ロシア語・韓国語・繁体字中国語など8言語を追加（計16言語）。Light Switchの全画面/特定アプリ待機、Grab And Moveのタッチ・タッチパッド対応、FancyZonesのブラウザプロファイル/Webアプリ別ゾーン記憶を実装。
* **2026-12-30（v0.6.0）**: 設定画面（Settings）を13ページに拡充。ショートカット一覧・競合検出、日次/週次自動バックアップ・復元・1ファイルエクスポート、プライバシー・診断レポート、OLED黒背景・カスタムアクセントカラー、PowerRenameの`$PARENT_FOLDER_NAME`対応などを追加。
* **2026-12-29（v0.5.0）**: 独自機能5種（Hot Corners、Mute Microphone、Audio Switch、Active Window、Keys On Screen）を追加。ARM64ビルドを正式提供し、Command PaletteやPowerToys Runの検索・操作性を強化。
* **2026-12-28（v0.3.3）**: GitHub Actionsによる公式ビルド・来歴証明（`gh attestation verify`）およびVirusTotal自動スキャン・レポート掲載のリリースフローを導入。
* **2026-12-28（v0.1.0）**: 初回リリースを公開。

出典: [ToysRust GitHub Releases](https://github.com/iagoesteevezz/toysRust/releases) / [CHANGELOG.md](https://github.com/iagoesteevezz/toysRust/blob/main/CHANGELOG.md)

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | ToysRust | Microsoft PowerToys | WinRust | AutoHotkey |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本・性能** | 待機時メモリ効率 | ◎<br><small>約3.6 MB（単一プロセス）</small> | △<br><small>255 MB超（複数プロセス）</small> | ◎<br><small>Rust製ネイティブで軽量</small> | ◎<br><small>スクリプト依存で極軽量</small> |
| **基本・性能** | ディスク使用量 | ◎<br><small>約9 MB（単一exe）</small> | △<br><small>1 GB超</small> | ◎<br><small>軽量バイナリ</small> | ◎<br><small>数MB程度</small> |
| **機能網羅性** | ユーティリティ統合度 | ◎<br><small>42種（独自5種含む）</small> | ◎<br><small>公式20種以上＋継続拡張</small> | ◯<br><small>シェル置換＋補助機能中心</small> | △<br><small>単体機能は自作が必要</small> |
| **互換・拡張** | PowerToys設定互換 | ◎<br><small>同一JSONを直接読み書き</small> | ◎<br><small>本家フォーマット</small> | ×<br><small>独自構成</small> | ×<br><small>非対応</small> |
| **自動化** | キー・操作カスタマイズ | ◯<br><small>Keyboard Manager・Hot Corners</small> | ◯<br><small>Keyboard Manager</small> | △<br><small>Rust Shortcuts中心</small> | ◎<br><small>任意マクロ・GUIを自在に構築</small> |
| **信頼・保守** | 企業サポート・長期安定性 | △<br><small>個人開発の新興OSS</small> | ◎<br><small>Microsoft公式・活発なOSS</small> | △<br><small>コミュニティ主導の新興OSS</small> | ◎<br><small>長年の実績と巨大コミュニティ</small> |
| **環境対応** | Windows 10対応 | △<br><small>未検証（Win11専用設計）</small> | ◎<br><small>Windows 10/11公式対応</small> | ◎<br><small>Windows 10/11対応</small> | ◎<br><small>幅広く対応</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>UI・README日本語対応（詳細文書は英語）</small> | ◎<br><small>UI・公式ドキュメント完備</small> | ◯<br><small>コミュニティ情報あり</small> | ◯<br><small>日本語コミュニティ記事多数</small> |

※ 競合ツールの情報は本リポジトリ内の `_reports/powertoys.md`・`_reports/winrust.md`・`_reports/autohotkey.md` および公式情報と照合して評価。

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **ToysRust** | PowerToysをRustで再実装したドロップイン互換ツール | 圧倒的な省メモリ・小容量、設定互換、独自5機能、テレメトリなし | 個人開発で新興、Win11専用、SmartScreen警告の可能性 | PowerToysの設定を維持したままメモリ負荷・ディスク容量を削減したい場合 |
| **Microsoft PowerToys** | Microsoft公式のWindows拡張ユーティリティ群 | 純正の信頼性、Windows 10/11公式サポート、日本語ドキュメントの充実 | 複数プロセスによるメモリ消費と1 GB超のディスク占有 | 企業PCなどコード署名・Microsoft公式の信頼性を最優先する場合 |
| **WinRust** | タスクバーやエクスプローラー等のWindowsシェルをRustで置換 | シェル自体を軽量化・刷新でき、スニップ・録画等も統合 | PowerToysとは目的・設定体系が異なる | PowerToys的ユーティリティではなく、Windowsのシェル体験そのものを刷新したい場合 |
| **AutoHotkey** | Windows自動化に特化したスクリプト言語 | あらゆるキーボード・マウス操作や定型業務を自在に自動化可能 | GUI標準機能は少なく、独自構文の学習が必要 | 既成ユーティリティでは実現できない高度な独自マクロや業務自動化を組みたい場合 |

## **18. 総評**

* **総合的な評価**:
  * ToysRustは、「PowerToysの便利さはそのままに、重さだけを解消する」という明確な課題意識をRust + ネイティブWin32 APIで実装した注目度の高いオープンソースツールである。42のユーティリティを待機時約3.6 MB・約9 MBの単一バイナリに凝縮しつつ、既存PowerToysの設定JSONと互換性を保っている完成度は際立っている。一方で、公開直後の個人開発プロジェクトゆえの長期保守性や、SmartScreen警告への配慮は依然として重要な評価ポイントとなる。
* **推奨されるチームやプロジェクト**:
  * 個人開発者やWindows 11パワーユーザーで、PowerToysのメモリ消費・常駐プロセス数を抑えたい環境。
  * マイク一括ミュート、オーディオデバイス切替、Hot Corners、Keys On Screenを1つの軽量常駐アプリに統合したいリモートワーカーや配信・登壇用途。
* **選択時のポイント**:
  * 企業支給PCで厳格なセキュリティポリシー・Microsoft公式署名・Windows 10互換が必須の場合は **Microsoft PowerToys** を選択すべきである。
  * 個人のWindows 11環境で、省リソース・テレメトリなし・設定互換のドロップイン移行を重視するなら **ToysRust** が極めて有力な選択肢となる（導入時は公式GitHub Releasesからの取得とハッシュ・来歴証明の確認を徹底すること）。
