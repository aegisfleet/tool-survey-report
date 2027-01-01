---
title: TVerRec 調査レポート
tool_name: TVerRec
tool_reading: ティーバーレック
category: メディアクライアント
developer: dongaba
official_site: https://github.com/dongaba/TVerRec
date: '2027-01-02'
last_updated: '2027-01-02'
tags:
  - オープンソース
  - 自動化
  - ダウンローダー
  - 動画
  - MCP
description: TVerの番組をキーワード・出演者・ジャンル指定で一括自動保存し、ブラウザー再生やMCP経由のAI連携にも対応するクロスプラットフォームOSSツール
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 一般ユーザー
    - 開発者
    - ホームラボ運用者
  latest_highlight: 2027年1月1日にv4.0.0/v4.0.1をリリースし、ブラウザー版GUIへの一新・番組再生機能・MCP経由のAI連携に対応
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 6
      reason: TVer特化のキーワード一括保存・配信終了順ダウンロード・整合性検証・自動整理の完成度が高い
    - point: 5
      reason: v4.0でブラウザーGUI・視聴管理・Tailscale連携・MCP経由のAI連携まで統合
    - point: 5
      reason: UI・ドキュメント・診断メッセージを含め完全日本語対応
    - point: 4
      reason: MITライセンスの完全無料OSSでWindows・macOS・Linux・Dockerに対応
    - point: 2
      reason: 2027年1月時点でも活発なメンテナンスと迅速な不具合修正を継続
  minus_points:
    - point: -4
      reason: TVer側の仕様変更やyt-dlp/ffmpegの更新差異に依存し、障害時の自己保守が必要になる場合がある
    - point: -3
      reason: 起動・検索・ダウンロード等の利用状況統計の外部送信を停止する設定がない
  summary: TVer番組の自動保存からブラウザー視聴・AI連携までを一気通貫で備えた高機能なOSSだが、仕様変更への追従や統計送信の仕様に留意が必要
links:
  github: https://github.com/dongaba/TVerRec
  documentation: https://github.com/dongaba/TVerRec/wiki
relationships:
  related_tools:
    - yt-dlp
    - FFmpeg
    - NewPipe
    - GreenVideo
---

# **TVerRec 調査レポート**

## **1. 基本情報**

* **ツール名**: TVerRec
* **ツールの読み方**: ティーバーレック
* **開発元**: dongaba（個人開発・MITライセンスOSS）
* **公式サイト**: [https://github.com/dongaba/TVerRec](https://github.com/dongaba/TVerRec)
* **関連リンク**:
  * GitHub: [https://github.com/dongaba/TVerRec](https://github.com/dongaba/TVerRec)
  * ドキュメント（Wiki）: [https://github.com/dongaba/TVerRec/wiki](https://github.com/dongaba/TVerRec/wiki)
  * Docker Hub: [https://hub.docker.com/r/dongaba/tverrec](https://hub.docker.com/r/dongaba/tverrec)
* **カテゴリ**: メディアクライアント
* **概要**: TVerRecは、民放公式テレビ配信サービス「TVer」の番組を、番組名・出演タレント・ジャンル・マイページ登録などの条件で自動収集・一括ダウンロード保存するためのオープンソース支援ツールです。PowerShell 7を基盤とし、内部でyt-dlpとFFmpegを連携させてCMなしの動画保存・サムネイル/字幕埋め込み・整合性検証・フォルダ自動整理を行います。2027年1月リリースのv4.0系では、全OS共通のブラウザー操作GUI、保存番組の視聴管理、Tailscale経由の他端末アクセス、さらにMCP（Model Context Protocol）によるAI連携機能まで統合されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: TVerの配信番組には視聴期限があり、見逃し配信を後からまとめて視聴したい場合や、毎回手動で番組を探して保存する手間を解消します。また、保存後のファイル破損チェックやフォルダ整理、視聴済み番組の片付けといった運用負担も自動化します。
* **想定利用者**: 見逃し配信を定期保存したい一般ユーザー、自宅サーバーやNAS上でDockerコンテナを常時稼働させるホームラボ運用者、PowerShellやMCPを通じて自動化・AI連携を行いたい開発者。
* **利用シーン**:
  * 好きなドラマやバラエティ、出演タレント名をキーワード登録し、毎回の新着放送を自動で全話保存する
  * 保存済みの番組をPCやiPad・スマートフォンのブラウザーから続き再生し、見終わった番組だけをアーカイブ先フォルダへまとめて移動する
  * Docker上で定時ループ実行し、配信終了が近い番組から優先的に取得・整合性検証・フォルダ整理を無人運用する
  * ClaudeやChatGPTなどのAIクライアントとMCP接続し、稼働状況の確認、エラー原因の診断、字幕からの場面検索、削除候補の提案を対話形式で依頼する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["キーワード登録・実行指示"]
    F["保存番組の視聴・提案の承認"]
  end
  subgraph TVerRec["TVerRec (GUI / コア処理)"]
    B["番組検索・重複判定・キュー作成"]
    D["整合性検証・フォルダ整理・配信"]
  end
  subgraph External["外部サービス (TVer / yt-dlp / FFmpeg)"]
    C["動画ストリーム・字幕取得"]
  end
  subgraph AI["AIクライアント (任意・MCP連携)"]
    E["状況確認・字幕検索・整理提案"]
  end
  A -->|"設定・操作"| B
  B -->|"DL実行 (配信終了順)"| C
  C -->|"MP4・字幕・サムネイル"| D
  D -->|"ブラウザー再生・一覧"| F
  D -->|"MCP経由で状態提供"| E
  E -->|"提案・回答"| F
```

* **代表的な流れ**: ユーザーがキーワードや操作をTVerRec（ブラウザー版GUIまたはCUI）に指示すると、TVerRecが履歴と対象外リストを照合して配信終了の近い番組からyt-dlp/FFmpegへ処理を渡します。保存後の動画はFFmpegで整合性検証・自動整理されたうえでブラウザー再生に供され、任意でMCP接続したAIクライアントが状況確認や整理の提案（削除等はユーザー承認後に実行）を行います。

## **3. 主要機能**

* **条件指定の一括自動ダウンロード（全録対応）**: 番組名、出演タレント、ジャンル、放送局、TVerマイページ登録番組、特集URLなどを`conf/keyword.conf`やGUIで登録し、新着番組を定期的に一括保存できます。キーワードとジャンルの組み合わせ、予告・解説放送版などの除外、再配信の除外、全番組保存（全録）にも対応します。
* **リスト作成・個別ダウンロード**: 条件に合う番組をいったん`db/list.csv`に出力して手動で選別してから保存するリスト方式や、エピソードURLを指定して1本だけ保存する個別ダウンロードに対応しています。
* **高速並列取得と配信終了順キュー**: 複数番組の同時並列ダウンロードにより高速な保存が可能（開発者環境では1Gbps回線で1Gbps相当）。配信終了が近い番組から優先して取得するスケジューリングを行います。
* **サムネイル・字幕の埋め込みと修復**: 番組のサムネイル画像とTVerの字幕データを動画ファイルへ埋め込み、必要に応じて`.srt`形式でも保存できます。表示時間が0秒になる字幕（0秒字幕）を一括修復する機能（`repair_subtitle`）も備えます。
* **整合性検証と不要ファイル自動整理**: FFmpegでダウンロード済み動画を最後まで読み込んで破損有無を検証し、破損時は履歴を「失敗」に戻して次回周回で自動再取得します。不要ログ・作業ファイル・空フォルダの削除、ゴミ箱保持日数（`$script:trashRetentionDays`）設定、放送局/番組/シリーズID別フォルダへの自動移動にも対応します。
* **統一ブラウザー版GUIと初回セットアップウィザード**: v4.0.0でWindows専用の旧WPF GUIを廃止し、Windows・macOS・Linux・Docker共通のブラウザー操作UIに一新しました。初回起動時のウィザードでフォルダ指定・環境診断・番組選びを案内し、設定ファイルの直接編集なしで導入できます。
* **保存番組のブラウザー再生・視聴管理**: ブラウザー上で保存番組の検索・絞り込み・続きからの再生が可能で、視聴済み番組だけを移動先フォルダへまとめて移せます。Netflixの視聴履歴CSVをブラウザー内で読み込み、一致する番組を一括視聴済みにする機能も搭載しています。
* **Tailscale連携による他端末アクセス**: 既定では無効ですが、Tailscaleと組み合わせることでiPadやスマートフォンから外出先でも番組視聴や操作が可能です。端末ごとに「番組を見る」「AIとつなぐ」「操作と設定」の権限を個別許可できます。
* **MCP経由のAI連携**: Claude Desktop（`TVerRec.mcpb`）、ChatGPT、Grok Build、LM StudioなどのAIクライアントとMCPで接続し、稼働状況・エラー・空き容量の確認、番組検索、1本ダウンロード、字幕からの場面検索、あらすじ・目次生成、字幕翻訳、設定や整理の提案を依頼できます。
* **自己診断・スケジュール制御・自動更新**: 実行環境の問題と対処法を表示する診断機能（`diagnose`）、曜日・時間帯での実行停止、動作中のスリープ防止と終了後シャットダウン、yt-dlp/ffmpegの自動更新、GeoIP回避用プロキシ指定、デスクトップ通知（Toast）を備えます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのクロスプラットフォーム構成（PowerShell 7スクリプト群＋内蔵ローカルWebサーバー）です。画面層（ブラウザー版GUI / CUI / MCP窓口）、処理層（`src/*.ps1`）、関数層（`src/functions/*.ps1`）の3層に分離されており、GUIから実行してもコマンドラインから実行しても同一のダウンロード処理（`Invoke-VideoDownload`）が呼ばれます。

```mermaid
flowchart TB
  subgraph Client_Layer["操作・クライアント層"]
    Browser["ブラウザーUI<br>(PC / iPad / スマホ)"]
    CLI["CUIスクリプト<br>(win/cui, unix/cui)"]
    AIClient["AIクライアント<br>(Claude / ChatGPT / LM Studio等)"]
  end
  subgraph Core_Layer["TVerRec コア層 (PowerShell 7)"]
    WebGUI["Webサーバー・API<br>(src/gui/gui_web.ps1)"]
    MCP["MCPブリッジ<br>(src/gui/mcp_bridge.ps1)"]
    Proc["処理スクリプト<br>(loop / download / validate / move)"]
    Func["共通・TVer関数群<br>(src/functions/*.ps1)"]
  end
  subgraph Engine_Layer["外部バイナリ・保存層"]
    YTDLP["yt-dlp<br>(動画・字幕取得)"]
    FFMPEG["FFmpeg<br>(整合性検証・結合・字幕処理)"]
    Storage["設定・DB・動画ストレージ<br>(conf/, db/, 保存先・移動先)"]
  end
  subgraph External_Layer["外部サービス"]
    TVer["TVer API・配信サーバー"]
  end
  Browser -->|"HTTP / Tailscale"| WebGUI
  AIClient -->|"MCP (/mcp)"| MCP
  MCP --> WebGUI
  WebGUI --> Proc
  CLI --> Proc
  Proc --> Func
  Func --> TVer
  Func --> YTDLP
  Func --> FFMPEG
  Func --> Storage
  YTDLP --> TVer
```

* **主要コンポーネントとデータフロー**:
  * **`conf/`**: `keyword.conf`（取得条件）、`ignore.conf`（除外条件）、`user_setting.ps1`（ユーザー設定）、`system_setting.ps1`（既定値）を管理します。
  * **`db/`**: `history.csv`（ダウンロード履歴・検証状態）、`list.csv`（リスト方式用）、`download_stats.csv`（統計情報）などのローカルCSVデータを保持します。各工程（ダウンロード→不要削除→検証→移動）は工程間で直接メモリ共有せず、`db/history.csv`とフォルダ状態を介して疎結合に連携します。
  * **`bin/`**: OSごとに格納された`yt-dlp`および`ffmpeg`バイナリを配置し、起動時・定期実行時に自動更新されます。
  * **ループ処理フロー**: `loop.ps1`（または`cui/start_tverrec`）が「一括ダウンロード → 不要ファイル削除 → 整合性検証 → 動画移動 → 待機（既定60分）」を繰り返し実行します。
* **特筆すべき要素技術**:
  * **二重ダウンロード防止**: ダウンロード開始前に`db/history.csv`を読み直して「未検証」行を先行記録する設計により、複数インスタンスや別マシンからの同一番組の二重取得を抑制します。
  * **マルチOS互換のファイル名正規化**: Windows・macOS・Linux間で禁止文字や長大パス、絵文字、macOS SMB環境での濁点/半濁点正規化（NFD/NFC）の差異を吸収するクリーニング機構を備えています。
  * **安全設計のMCP連携**: `gui_web_mcp_functions.ps1`および`mcp_bridge.ps1`を介して外部AIに構造化操作を公開しますが、番組削除・除外リスト変更・設定変更などの破壊的操作はAIが「提案」するのみで、ユーザーがWeb UI上で承認しない限り実行されません。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **PowerShell Core 7以降**（Windows標準のWindows PowerShell 5.1では動作しません。WindowsやHomebrew導入済みmacOS、Debian/Ubuntu系Linuxでは起動時に導入を案内）
  * **外部ツール**: `yt-dlp`および`ffmpeg`は初回起動時に自動でダウンロード・配置されます（v4.0.0以降、32ビット環境を除くmacOS/LinuxではPythonと`pycryptodomex`の手動インストールが不要）
  * **アカウント登録**: 不要（TVerのマイページ番組を取得したい場合のみ認証情報を設定）
  * **任意**: 外出先やiPad/スマホから利用する場合は[Tailscale](https://tailscale.com/download)を導入
* **インストール/導入**:
  * **通常版（ZIP展開）**: [GitHub Releases](https://github.com/dongaba/TVerRec/releases)から最新安定版（`TVerRec-4.0.1.zip`等）をダウンロードして任意のフォルダに展開します。
  * **Docker版**: 公式イメージを利用して起動できます。

  ```bash
  # Dockerイメージの取得例
  docker pull dongaba/tverrec:latest
  ```

* **初期設定**:
  * **Windows**: `win/TVerRec.cmd`を実行
  * **macOS / Linux**: `unix/TVerRec.sh`を実行
  * 初回起動するとブラウザー版GUIのセットアップウィザードが開き、保存先フォルダの指定、動作診断、キーワード登録を画面の案内だけで完了できます。
* **クイックスタート**:
  * GUIの「番組を選ぶ」画面で保存したい番組名やタレント名を登録し、「ダウンロード」タブから一括ダウンロードまたはループ実行を開始します。
  * コマンドラインで連続稼働させる場合は、`win/cui/start_tverrec.cmd`（macOS/Linuxは`unix/cui/start_tverrec.sh`）を実行します。環境チェックのみ行う場合は`diagnose`スクリプトが利用できます。

## **6. 特徴・強み (Pros)**

* **TVer特化の圧倒的な自動化範囲**: 検索・保存だけでなく、配信終了順キュー、重複防止、破損検証と自動再取得、字幕修復、フォルダ整理、視聴済み移動まで、テレビ録画レコーダーに近い運用を完結できます。
* **v4.0での統合ブラウザーUXとマルチ端末対応**: Windows/macOS/Linux/Dockerで同一のブラウザーGUIを利用でき、保存番組の続き再生やダウンロード速度（Mbps）・実行中プロセスツリーの可視化、Tailscale経由のモバイル視聴に対応しています。
* **実用性と安全性を両立したMCP AI連携**: AIから自然言語で状況確認・字幕検索・番組目次作成などを行える一方、削除や設定変更は必ず画面確認を経由させる安全設計になっています。
* **完全日本語対応と充実したWiki**: README、Wiki、GUI、診断メッセージまで日本語で丁寧に整備されており、英語ドキュメントを読む負担がありません。
* **完全無料・MITライセンスのOSS**: 機能制限や広告がなく、Docker Hubでも25,000回以上プルされるなど実利用実績が豊富です。

## **7. 弱み・注意点 (Cons)**

* **外部サービス仕様変更への依存**: TVer側の配信方式・認証・GeoIPチェックの変更や、`yt-dlp` / `ffmpeg` のバージョンアップ差異によって一時的にダウンロードが失敗する場合があります（実際に2025年3月には暫定対応版が連続リリースされています）。
* **利用統計の外部送信を停止できない**: 改善目的で起動・検索・ダウンロード・検証などのタイミングで`hits.sh`およびGoogleアナリティクスへ統計情報（OS・PowerShellバージョン、設定項目の主な値、IPアドレスおよび`ip-api.com`から推定した地域・緯度経度・郵便番号、PCごとのID）が送信され、オプトアウト設定は用意されていません。
* **利用上の節度と規約・著作権への配慮**: 過度な一括取得はTVerサーバーへの負荷やアクセス制限リスクを伴います。個人的な私的利用の範囲に留め、権利関係・配信サービスの利用規約を確認して自己責任で運用する必要があります。
* **TS形式ファイルのブラウザー再生非対応**: ブラウザー版GUIの「番組を見る」画面では、TS形式の動画ファイルは再生できません。
* **v3.xからの移行時の破壊的変更**: v4.0.0ではWindows専用GUIと`Setting.cmd`が廃止され、CUI起動スクリプトが`cui/`配下へ移動しているため、タスクスケジューラやcronを登録済みの場合はパス変更が必要です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（全機能）** | 無料 | MITライセンス。機能制限・広告なし。全プラットフォーム・Dockerで利用可能 |
| **GitHub Sponsors（任意支援）** | 任意 | 開発者dongaba氏への任意のスポンサーシップ（機能差なし） |

* **課金体系**: 完全無料（オープンソースソフトウェア）
* **無料トライアル**: 該当なし（全機能を無期限・無料で利用可能）。なお、外出先アクセスに利用する[Tailscale](https://tailscale.com/)は別会社のサービスであり、個人の非商用利用では無料プランが利用できます。

## **9. 導入実績・事例**

* **導入企業**: 個人利用・ホームラボ向けツールのため、法人での公開導入事例はありません。
* **導入事例**: GitHubリポジトリは280超のスター、Docker Hub公式イメージ（`dongaba/tverrec`）は25,000回以上のプル数を記録しており、自宅PCやNAS/Linuxサーバー上でTVer番組の自動アーカイブ環境を構築するユースケースで広く利用されています。
* **対象業界**: 特定業界向けではなく、個人の録画・視聴環境自動化およびセルフホストメディア運用の分野で利用されています。

## **10. サポート体制**

* **ドキュメント**: 公式の[GitHub Wiki](https://github.com/dongaba/TVerRec/wiki)が非常に充実しており、「やりたいことから探す」「GUI版の使い方」「CUI版の使い方」「AIから使う」「ほかの端末から使う」「Dockerコンテナ」「TVerRecの動作と作り」「うまく動かないとき」などが日本語で体系化されています。英語版README（`README.en.md`）も用意されています。
* **コミュニティ**: [GitHub Issues](https://github.com/dongaba/TVerRec/issues)および[GitHub Discussions](https://github.com/dongaba/TVerRec/discussions)が主な質問・要望・不具合報告の場です。GUI内の「困ったときは」機能から質問時に貼り付ける診断情報を収集できます。
* **公式サポート**: 商用ツールではないため、専任のメール・チャット・電話サポート窓口はありません。開発者およびコミュニティによるGitHub上での対応（日本語・英語）となります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 外部アプリ向けの一般公開REST API仕様書は提供されていませんが、v4.0.0以降はローカルWebサーバー上にAI連携用の**MCP（Model Context Protocol）エンドポイント**（`/mcp`）を備えています。
* **外部サービス連携**:
  * **TVer**: 番組検索、情報取得、マイページ・特集連携、動画・字幕取得
  * **yt-dlp**: 動画ストリーム・字幕の実際のダウンロードエンジン（`bin/`で自動管理）
  * **FFmpeg**: 整合性検証、メタデータ/字幕埋め込み、フォーマット処理（`bin/`で自動管理）
  * **Tailscale**: 自宅LANやインターネットへ直接公開せず、自端末間を暗号化接続してスマホ/iPadからGUI・再生・MCPへアクセス
  * **AIクライアント（MCP連携）**: Claude Desktop（`TVerRec.mcpb`）、ChatGPT、Grok Build、LM Studioなど
  * **Netflix**: 視聴履歴CSVをブラウザー内で読み込み、一致する保存番組を一括視聴済み化
  * **Docker**: 公式コンテナイメージ（`dongaba/tverrec`）でLinuxサーバーやNASへ展開
  * **プロキシサーバー**: 日本国外からのGeoIPチェック回避用プロキシ設定に対応

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Windows + PowerShell 7** | ◎ | 最も利用者が多く、Toast通知の進捗表示やウィザード導入が充実 | Windows PowerShell 5.1では動作不可 |
| **Docker (Linux / NAS)** | ◎ | 公式イメージが用意され、24時間無人運用や環境分離に最適 | 一部のホスト連携機能（Tailscale経由の端末利用手順など）に制約あり |
| **macOS / Linux (PowerShell 7)** | ◯ | v4.0でPython/pycryptodomex手動導入が不要になり導入が容易 | macOSのSMB共有では過去バージョンで文字コード問題があったため最新版利用が必須 |
| **MCP対応AIクライアント** | ◯ | `TVerRec.mcpb`等で簡単に接続でき、字幕検索や運用確認が強力 | リモート端末から「操作と設定」権限を許可しない等の運用注意が必要 |
| **32ビットOS環境** | △ | 一部動作対象外または追加環境構築が必要 | v4.0のPython不要化対象外 |

## **12. セキュリティとコンプライアンス**

* **認証**: TVerRec自体はローカル実行ツールのため独自のクラウドログインはありません。他端末から利用する場合はTailscale経由の端末単位許可制を採用しており、許可した端末ごとに「番組を見る」「AIとつなぐ」「操作と設定」の3段階で権限を分離できます。TVerマイページ用の認証情報はUI上でマスク表示され、AI（MCP）側からは認証情報やフォルダの絶対パスを参照できないよう制限されています。
* **データ管理**: ダウンロードした動画、履歴（`db/history.csv`）、統計（`db/download_stats.csv`）、設定（`conf/`）はすべてローカル環境に保存されます。Netflix視聴履歴CSVもブラウザー内のみで処理され外部送信されません。一方で、改善目的の利用状況統計（処理種別、バージョン、OS/CPU、言語・タイムゾーン、IPアドレスと`ip-api.com`から推定した地域情報、主な設定値、PC識別ID）が`hits.sh`とGoogleアナリティクスに送信され、停止オプションはありません。
* **準拠規格**: 個人開発のOSSであり、SOC 2・ISO 27001・ISMAPなどの企業向け認証は取得していません。品質・セキュリティの自動検査として、GitHub Actions上でPSScriptAnalyzer、DevSkim、CodeFactor、Codacyが運用されています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: v4.0で一新されたブラウザー版GUIは「ダウンロード」「番組を見る」「統計」のタブ構成で分かりやすく、ダウンロード速度（Mbps）や実行中プロセス（yt-dlp/ffmpegの親子関係・経過時間）をリアルタイム確認できます。スマートフォン幅ではメニューが右上ボタンに折りたたまれ、iPad縦向き等でも快適に操作できます。
* **学習コスト**: ブラウザーGUIと初回セットアップウィザードにより、一般ユーザーでも設定ファイルを直接編集せずに使い始められます。一方で、Dockerでの常時稼働、正規表現や高度な除外設定、Tailscale連携、TVer仕様変更時のトラブルシューティングを行うには一定のIT知識が役立ちます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **まずは少数キーワードから開始する**: 全録や大量キーワードをいきなり有効にせず、本当に見たい番組名・出演者から登録して負荷とディスク使用量を確認する
  * **ループ実行と整合性検証をセットで運用する**: `validate_video`を動かすことで、途中失敗した「未検証」行が自動的に再取得対象へ戻る
  * **シリーズID付与オプションの活用**: 同名のドラマとアニメが混在する場合は、v4.0.1で追加された`$script:addSeriesIdToDir = $true`を検討する
  * **外出先アクセスはTailscaleに限定する**: ポート開放やインターネットへの直接公開は避け、Tailscaleで必要な端末と最小権限だけを許可する
* **陥りやすい罠 (Antipatterns)**:
  * **他端末AIに「操作と設定」権限を渡す**: 公式Wikiでも警告されている通り、他端末のAI連携では「操作と設定」を許可せず、閲覧・提案中心に留める
  * **v3.xのパスや設定ファイルをそのまま前提にする**: v4.0ではCUIスクリプトが`cui/`フォルダに移動しているため、cronやタスクスケジューラを更新し忘れると自動実行が停止する
  * **Windows標準のPowerShell 5.1で実行しようとする**: PowerShell Core 7以降が必須である点に注意する
  * **公式以外の配布サイトからダウンロードする**: 公式配布元はGitHub（`dongaba/TVerRec`）とDocker Hub（`dongaba/tverrec`）の2つのみであり、非公式紹介サイト等からの入手は避ける

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub Issues / Discussions、個人技術ブログ（note、sasapurin.com等）。なお、G2、Capterra、ITreviewには登録がありません。
* **総合評価**: BtoBレビューサイト上の平均スコアはありません（OSS）。GitHubリポジトリでは281スター、Docker Hubでは25,969プル（2027-01-02時点）を獲得しています。
* **ポジティブな評価**:
  * 「見逃したドラマやバラエティをまとめて保存でき、キーワード登録だけで自動収集してくれるため手間がかからない」（技術ブログより要約）
  * 「オープンソースで定期的・迅速にアップデートされ、TVer側の仕様変更への追従が早い」（技術ブログ・コミュニティより要約）
  * 「v4.0でWindows専用GUIからブラウザー版に統一され、再生・視聴管理やAI連携まで1つで完結する点が便利」（GitHubリリース・Discussions反応より要約）
* **ネガティブな評価 / 改善要望**:
  * 「TVer側の仕様変更や`yt-dlp`のバージョン不具合により、『ダウンロードの終了を待機しています』のまま止まる・エラーになることがある」（note記事・GitHub Issuesより要約）
  * 「過度な全自動一括ダウンロードを行うとアクセス制限を受ける恐れがあるため、個人利用の範囲で節度ある運用が必要」（技術ブログより要約）
  * 「v4.0更新直後に旧`user_setting.ps1`の不要行が原因で起動できないケースや、スクリプト配置場所変更に伴う移行手間がある」（GitHub Discussions #349より要約、v4.0.1で修正済み）
* **特徴的なユースケース**:
  * 自宅のNASや省電力ミニPC上でDocker版を常時稼働させ、家族がiPadやスマートフォンからTailscale経由で視聴・管理する「プライベート見逃しレコーダー」としての利用。

## **16. 直近半年のアップデート情報**

* **2027-01-01（v4.0.1）**: 番組フォルダ名にTVerシリーズIDを付与する設定`$script:addSeriesIdToDir`を追加。ブラウザー版GUIにダウンロード速度（Mbps）表示、キーワードごとの配信中番組数表示、処理待機中インジケーターを追加。「AIとつなぐ」の対応AIにGrok BuildとLM Studioを追加し、スマホ幅のメニュー折りたたみ改善やv4.0.0移行時に旧設定行で起動できない不具合（#349）を修正。
* **2027-01-01（v4.0.0）**: 大型メジャーバージョンアップ。Windows専用GUIを廃止し全OS・Docker共通のブラウザー版GUIに一新。保存番組のブラウザー再生・続き再生・Netflix視聴履歴取り込み・視聴済み移動、Tailscale経由の他端末アクセス、MCPによるAI連携（状況確認・番組検索・字幕検索・整理提案）、初回セットアップウィザード、macOS/LinuxでのPython/`pycryptodomex`不要化、配信終了順キューと高速化、多数のデータ損失・二重DL不具合修正、CUIスクリプトの`cui/`フォルダ移動を実施。
* **2026-10-24（v3.4.9）**: TVer番組URLからエピソードIDを抽出する`Get-EpisodeIDFromURL`を追加。macOS/Linuxで`pycryptodomex`未導入時の起動時警告、起動時のPowerShell新バージョン案内、字幕管理・ファイル移動の改善と各種不具合修正を実施。

（出典: [GitHub Releases](https://github.com/dongaba/TVerRec/releases)、[CHANGELOG.MD](https://github.com/dongaba/TVerRec/blob/master/CHANGELOG.MD)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | TVerRec | yt-dlp | NewPipe | GreenVideo |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | TVer特化の自動一括保存 | ◎<br><small>キーワード/全録/履歴管理</small> | △<br><small>単発・URLリスト中心</small> | ×<br><small>TVer非対応</small> | ×<br><small>TVer非対応</small> |
| **基本機能** | 対応動画サイト数 | △<br><small>主にTVer特化</small> | ◎<br><small>数千サイト対応</small> | ◯<br><small>YouTube等複数対応</small> | ◎<br><small>1,000以上対応</small> |
| **操作性** | GUI・ブラウザー操作 | ◎<br><small>全OS共通Web GUI</small> | ×<br><small>CLIのみ</small> | ◎<br><small>Android専用アプリ</small> | ◯<br><small>Web画面のみ</small> |
| **視聴・管理** | 保存動画の再生・視聴管理 | ◎<br><small>続き再生・視聴済み移動</small> | ×<br><small>別途プレーヤー必要</small> | ◯<br><small>アプリ内再生・DL対応</small> | △<br><small>解析後のオンライン再生</small> |
| **拡張・自動化** | AI連携 (MCP) | ◎<br><small>標準MCPブリッジ搭載</small> | △<br><small>外部スキル等が必要</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **プラットフォーム** | クロスプラットフォーム | ◎<br><small>Win/Mac/Linux/Docker</small> | ◎<br><small>Win/Mac/Linux等</small> | ×<br><small>Android限定</small> | ◎<br><small>ブラウザー完結</small> |
| **運用・信頼性** | 整合性検証・自動再取得 | ◎<br><small>FFmpeg検証と履歴連携</small> | △<br><small>ダウンロード時のみ</small> | ×<br><small>簡易DL</small> | ×<br><small>非対応</small> |
| **非機能要件** | 日本語対応 | ◎<br><small>UI・Wiki完全日本語</small> | △<br><small>英語中心</small> | ◯<br><small>UI日本語対応</small> | △<br><small>日本語UI未対応</small> |
| **ライセンス** | オープンソース・無料 | ◎<br><small>MIT・完全無料</small> | ◎<br><small>Unlicense・完全無料</small> | ◎<br><small>GPL・完全無料</small> | △<br><small>無料・非OSS</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **TVerRec** | TVer特化の自動録画・視聴管理・AI連携OSS | キーワード全自動保存、検証・整理、Web再生、MCP連携まで統合 | TVer以外の汎用サイト向けではない。統計送信あり | TVer番組を定期的に自動保存・管理し、PCやスマホから視聴したい場合 |
| **yt-dlp** | 数千サイト対応の業界標準CLIダウンローダー | 圧倒的な対応サイト数、細かいフォーマット・メタデータ制御 | CLI必須で視聴管理や自動スケジュールUIを持たない | TVer以外の多数のサイトを手動・自作スクリプトから柔軟に取得したい場合 |
| **NewPipe** | Android向けの軽量・プライバシー重視クライアント | 広告なし・バックグラウンド再生・Google非依存 | Android専用でTVer非対応 | Android端末でYouTubeやSoundCloud等を手軽に視聴・保存したい場合 |
| **GreenVideo** | インストール不要のWeb動画ダウンローダー | 1,000以上のサイトにブラウザーだけで無料対応 | 非OSSで日本語UI未対応、自動化・TVer録画運用は不可 | 単発でSNS等の動画をソフトウェア導入なしで保存したい場合 |

## **18. 総評**

* **総合的な評価**:
  * TVerRecは、PowerShell 7・yt-dlp・FFmpegという実績ある要素技術を組み合わせ、TVer番組の「収集・保存・検証・整理・視聴・AI連携」までを一気通貫で自動化した非常に完成度の高いOSSツールです。特に2027年1月リリースのv4.0系では、全プラットフォーム統一のブラウザー版GUIやTailscale経由の他端末視聴、安全性を配慮したMCP連携が加わり、単なるダウンローダーから「個人向け見逃し配信レコーダー」へと大きく進化しています。一方で、TVer側の仕様変更への依存と、オプトアウト不可の利用状況統計送信については事前に理解したうえで採用すべきです。
* **推奨されるチームやプロジェクト**:
  * 個人・家庭内でのTVer番組自動アーカイブ環境を構築したいユーザー
  * 自宅NASやLinuxサーバー（Docker）で24時間無人のメディア録画・視聴環境を運用したいホームラボユーザー
  * MCP対応AIクライアント（Claude / ChatGPT / LM Studio等）と自宅メディアライブラリを連携させたい開発者
* **選択時のポイント**:
  * TVerに特化した自動収集・破損検証・ブラウザー視聴まで手間なくまとめたいならTVerRecが有力な第一選択となります。反対に、YouTubeなど多様な動画サイトを横断して取得したい場合は`yt-dlp`、インストール不要の単発利用なら`GreenVideo`、Android上でのYouTube等クライアント利用なら`NewPipe`を選択するのが適切です。
