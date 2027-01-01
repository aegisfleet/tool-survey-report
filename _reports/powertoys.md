---
title: Microsoft PowerToys 調査レポート
tool_name: Microsoft PowerToys
tool_reading: マイクロソフト パワートイズ
category: デスクトップ/環境操作
developer: Microsoft
official_site: https://learn.microsoft.com/en-us/windows/powertoys/
date: '2026-01-28'
last_updated: '2026-07-26'
tags:
  - Windows
  - オープンソース
  - ユーティリティ
  - 生産性
description: Windowsの機能を拡張し、パワーユーザーの生産性を向上させるためのシステムユーティリティスイート。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - パワーユーザー
    - 開発者
    - Windowsユーザー
  latest_highlight: 2026年6月にv0.100.2をリリース。Shortcut Guide V2の導入やZoomItのスクロールスクショなど多数の機能強化を実施
  update_frequency: 高
evaluation:
  score: 92
  base_score: 70
  plus_points:
    - point: 5
      reason: 純正に近い統合感と信頼性
    - point: 5
      reason: 20以上の豊富なユーティリティ機能
    - point: 5
      reason: 完全無料かつオープンソース
    - point: 3
      reason: 頻繁なアップデートと新機能の追加
    - point: 4
      reason: 日本語対応が充実
  minus_points: []
  summary: Windowsユーザーであれば必須級の、非常に強力かつ無料のユーティリティ群。
links:
  github: https://github.com/microsoft/PowerToys
  codewiki: https://codewiki.google/github.com/microsoft/PowerToys
  documentation: https://learn.microsoft.com/en-us/windows/powertoys/
relationships:
  related_tools:
    - Visual Studio Code
    - WinRust
    - ToysRust
---

# **Microsoft PowerToys 調査レポート**

## **1. 基本情報**

* **ツール名**: Microsoft PowerToys
* **ツールの読み方**: マイクロソフト パワートイズ
* **開発元**: Microsoft
* **公式サイト**: [https://learn.microsoft.com/en-us/windows/powertoys/](https://learn.microsoft.com/en-us/windows/powertoys/)
* **関連リンク**:
  * GitHub: [https://github.com/microsoft/PowerToys](https://github.com/microsoft/PowerToys)
  * CodeWiki: [https://codewiki.google/github.com/microsoft/PowerToys](https://codewiki.google/github.com/microsoft/PowerToys)
  * ドキュメント: [https://learn.microsoft.com/en-us/windows/powertoys/](https://learn.microsoft.com/en-us/windows/powertoys/)
* **カテゴリ**: 開発ユーティリティ / 生産性向上
* **概要**: Windowsのシェル体験を調整・効率化するためのユーティリティセット。ウィンドウ管理、キーボードショートカットの変更、画像のリサイズ、カラーピッカーなど、Windows標準にはない便利な機能を多数提供する。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * Windows標準機能だけでは足りない細かいカスタマイズ要望（ウィンドウ配置、一括リネーム等）
  * 複数のツールを別々にインストールする手間（オールインワンで提供）
* **想定利用者**:
  * 開発者、デザイナー
  * PC作業の効率化を求めるパワーユーザー
* **利用シーン**:
  * **FancyZones**: ウルトラワイドモニターでウィンドウを効率的に並べる
  * **PowerRename**: 大量のファイル名を正規表現を使って一括変更する
  * **Color Picker**: 画面上の色をすぐに取得し、HexやRGBコードをコピーする
  * **PowerToys Run**: キーボードから手を離さずにアプリ起動や計算を行う

## **3. 主要機能**

* **PowerToys Run**: Alt+Spaceで起動するランチャー。アプリ検索、ファイル検索、計算、単位変換などが可能。
* **FancyZones**: 複雑なウィンドウレイアウトを作成し、Shiftキーを押しながらドラッグすることでウィンドウをスナップできる。
* **Color Picker**: Win+Shift+Cで起動。画面上のあらゆる場所から色をスポイトし、クリップボードにコピーする。
* **Image Resizer**: エクスプローラーの右クリックメニューから画像を事前設定したサイズに一括リサイズする。
* **Keyboard Manager**: キーの再マッピングや、独自のショートカットキーを作成する。
* **PowerRename**: ファイル名の検索置換、正規表現対応の強力なリネームツール。
* **Always On Top**: Win+Ctrl+Tで、特定のウィンドウを常に最前面に表示する。
* **Text Extractor**: Win+Shift+Tで、画面上の画像や動画からテキストをOCRで抽出・コピーする。
* **Mouse Utilities**: マウスカーソルの位置を強調表示したり、クリックを可視化する（プレゼンテーションに便利）。
* **ZoomIt**: 画面の一部を拡大表示したり、スクロールスクリーンショットの取得やOCRスニッピングができるプレゼン・キャプチャツール。
* **Shortcut Guide**: 実行中のアプリやWindowsのショートカットキーを一覧表示するガイド（V2で大きく刷新）。
* **Awake**: PCのスリープ設定を変更することなく、一時的にスリープを無効化する。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのクライアントアプリケーション
* **主要コンポーネントとデータフロー**:
  * C++およびC# (.NET) で記述された複数のユーティリティが、バックグラウンドプロセスとして動作する。
  * `PowerToys.exe` がランナーとして各モジュール（FancyZones, PowerToys Runなど）を管理・起動する。
  * 設定データはローカルのJSONファイルとして保存される。
* **特筆すべき要素技術**:
  * **WinUI 3 / Windows App SDK**: モダンでネイティブなWindowsのUIを提供するフレームワーク。多くの設定画面や機能がこれに移行しつつある。
  * **UWP (Universal Windows Platform)**: 一部の機能やUIコンポーネントで利用。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Windows 10 v2004 (19041) 以降 または Windows 11
  * x64 または ARM64 アーキテクチャ
* **インストール/導入**:
  GitHubのリリースページからインストーラー（exe）をダウンロードするか、以下のコマンドを使用する。

  ```bash
  # Winget (推奨)
  winget install Microsoft.PowerToys --source winget

  # Microsoft Storeからもインストール可能
  ```

* **初期設定**:
  * インストール後、タスクトレイにアイコンが表示される。
  * 設定画面を開き、管理者モードでの実行（「常に管理者として実行」）を推奨（一部機能で必要）。
* **クイックスタート**:
  * `Alt + Space` を押して PowerToys Run を起動し、"Notepad" と入力してメモ帳を開いてみる。

## **6. 特徴・強み (Pros)**

* **Microsoft純正の安心感**: OS開発元が提供しており、Windowsとの親和性が非常に高い。
* **オールインワン**: 20以上の便利な機能が1つのアプリにまとまっており、個別にツールを探す必要がない。
* **オープンソース**: 透明性が高く、コミュニティ主導で活発に開発されている。完全無料。
* **モダンなUI**: Windows 11に準拠したFluent Designを採用しており、設定画面が美しく使いやすい。

## **7. 弱み・注意点 (Cons)**

* **リソース消費**: 全機能を有効にすると、バックグラウンドでのメモリ消費が増える可能性がある（不要な機能はオフにできる）。
* **更新頻度**: アップデートが頻繁（月1回以上）であり、その都度数百MBのダウンロードが発生する場合がある。
* **管理者権限**: 一部の機能（システム設定に関わるもの）は管理者権限でPowerToysを実行しないと動作しない場合がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Open Source** | 無料 | 全機能を制限なく利用可能 |

* **課金体系**: 完全無料（寄付等のオプションもなし）
* **無料トライアル**: 常時無料

## **9. 導入実績・事例**

* **導入企業**: 全世界のWindowsパワーユーザー、Microsoft社内、多くのIT企業で標準ツールとして利用されている。
* **導入事例**:
  * 開発者が「Environment Variables」機能を使って環境変数をGUIで管理。
  * プレゼンターが「Mouse Utilities」と「ZoomIt」を使ってデモをわかりやすく実施。
* **対象業界**: 業界問わず、Windows PCを使用する全ての業務環境。

## **10. サポート体制**

* **ドキュメント**: Microsoft Learn上に非常に詳細なドキュメント（日本語あり）が整備されている。
* **コミュニティ**: GitHub IssuesやDiscussionsが非常に活発。バグ報告や機能要望はここで行う。
* **公式サポート**: オープンソースプロジェクトであるため、GitHubコミュニティベースのサポートが主となる。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: PowerToys Runはプラグインアーキテクチャを採用しており、サードパーティが独自の検索プラグインを作成可能。
* **外部サービス連携**: 標準でOneNoteやVSCodeのワークスペース検索などが統合されている。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Windows App SDK** | ◎ | WinUI 3を採用しており、最新のWindowsアプリ開発の参考になる | 特になし |
| **.NET / C#** | ◎ | 主要コードベースはC#であり、拡張機能の開発がしやすい | 特になし |

## **12. セキュリティとコンプライアンス**

* **認証**: 特になし（ローカルアプリ）。
* **データ管理**: データは全てローカルに保存される。クラウドへのアップロードは基本的に行わない（設定のバックアップ等を除く）。
* **準拠規格**: MicrosoftのOSSポリシーに準拠。コード署名されたバイナリが配布されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Windows 11の設定アプリと統一されたデザインで、非常に直感的。各機能にショートカットガイドが表示される親切設計。
* **学習コスト**: 基本機能は直感的に使えるが、FancyZonesのカスタムレイアウト作成などは少し慣れが必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **不要な機能はオフにする**: 使わない機能をオフにすることで、リソース消費を抑え、ショートカットの競合を防ぐ。
  * **FancyZonesの活用**: 大きなモニターを使っている場合は、必ずFancyZonesで自分好みのグリッドを作成する。
* **陥りやすい罠 (Antipatterns)**:
  * **管理者権限なしでの運用**: 一部のウィンドウに対して操作が効かない場合があるため、可能な限り管理者として実行する設定を有効にする。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub Stars, 一般的な技術ブログ, SNS
* **総合評価**: 非常に高い (GitHub Stars 110k超)
* **ポジティブな評価**:
  * 「Windowsをインストールしたら最初に入れるアプリ」
  * 「FancyZonesがないと仕事にならない」
  * 「無料でこれだけの機能があるのは信じられない」
* **ネガティブな評価 / 改善要望**:
  * 「アップデートのたびに設定がリセットされることがあった（現在は改善傾向）」
  * 「機能が増えすぎて設定画面が複雑になってきた」
* **特徴的なユースケース**:
  * 「Text Extractor」を使って、Web会議の画面共有からコードやエラーメッセージをコピーする。

## **16. 直近半年のアップデート情報**

* **2026-06-26 (v0.100.2)**: 安定性の向上とバグ修正を実施。
* **2026-06-10 (v0.100.0)**: Shortcut Guide V2（刷新されたショートカットリファレンス）の追加、PowerToys Run向けDiskAnalyzerプラグイン対応、Workspaces UIの刷新。
* **2026-04-28 (v0.99.0)**: ZoomItでのスクロールスクリーンショットおよびOCRのサポート、Keyboard Managerの無効化や手動キー調整の対応、Command Palette Dockの導入。
* **2026-03-17 (v0.98.0)**: Keyboard Managerの刷新、Command Palette Dockの追加、CursorWrapの改善。
* **2026-02-10 (v0.97.2)**: Advanced Pasteのクラッシュ修正など、v0.97.0で特定された安定性の問題を修正。
* **2026-01-28 (v0.97.1)**: 安定性の向上とバグ修正。CursorWrapの改善。
* **2026-01-14 (v0.97.0)**: **CursorWrap**機能の追加（マルチモニター環境でカーソルを画面端から反対側に移動）。Command Paletteの改善。

(出典: [GitHub Releases](https://github.com/microsoft/PowerToys/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール (PowerToys) | ShareX | Listary / Wox |
|:---:|:---|:---:|:---:|:---:|
| **ランチャー** | アプリ/ファイル検索 | ◯<br><small>PowerToys Run</small> | × | ◎<br><small>高速・高機能</small> |
| **画面キャプチャ** | スクリーンショット | ◯<br><small>ZoomItで対応強化</small> | ◎<br><small>最強のキャプチャツール</small> | × |
| **ユーティリティ** | カラーピッカー | ◎<br><small>使いやすいUI</small> | ◯<br><small>機能はあるがUIが古い</small> | × |
| **ウィンドウ管理** | ウィンドウ配置 | ◎<br><small>FancyZones</small> | × | × |
| **文字認識** | OCR (テキスト抽出) | ◎<br><small>ZoomItやText Extractorで充実</small> | ◯<br><small>OCR機能あり</small> | × |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **PowerToys** | Windows純正の総合ユーティリティ | 圧倒的な機能数とOSとの親和性。ウィンドウ管理が強力。 | 1つ1つの機能は専門ツールに一歩譲る場合がある。 | Windowsユーザー全員。まずはこれを入れるべき。 |
| **ShareX** | キャプチャ＆共有特化 | スクリーンショット、録画、編集、アップロード機能が非常に強力。 | 設定が複雑でマニアック。ランチャー機能はない。 | 画面キャプチャや録画を頻繁に行う場合。PowerToysと併用が推奨。 |
| **Listary** | ファイル検索＆ランチャー | ファイルエクスプローラーとの統合が強力。検索が爆速。 | ランチャー機能以外は持たない。有料版がある。 | ファイル操作の効率を極限まで高めたい場合。PowerToys Runより検索が強力。 |

## **18. 総評**

* **総合的な評価**:
  Windowsを使う上で「入れておかない理由がない」と言えるほどの必須ツール。個々の機能は専用ツールに劣る場合もあるが（例：ランチャーはListaryの方が高機能）、これだけの機能を無料で、統一されたUIで提供している点は唯一無二。Microsoftが直接開発している安心感も大きい。
* **推奨されるチームやプロジェクト**:
  Windows環境で開発や作業を行う全てのチーム。特に大画面モニターを使用している環境や、効率化を重視するエンジニアチーム。
* **選択時のポイント**:
  まずはPowerToysを導入し、特定の機能（例：キャプチャやクリップボード管理）に不満がある場合のみ、専用ツール（ShareXなど）を追加で導入するスタイルが最も効率的。
