---
title: iDroid 調査レポート
tool_name: iDroid
tool_reading: アイドロイド
category: OS/プラットフォーム
developer: tiann (weishu) / iDroid Authors
official_site: https://idroid.run/
date: '2026-12-15'
last_updated: '2026-12-15'
tags:
  - オープンソース
  - Android
  - iOS
  - 開発者ツール
  - 互換レイヤー
description: Android端末上でroot化やROM焼き・CPUエミュレーションなしに、未改変のiOSユーザースペースを通常アプリとしてネイティブ実行するオープンソースプロジェクト。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - モバイル開発者
    - システム・カーネル研究者
    - Androidパワーユーザー
  latest_highlight: 2026年12月14日にv0.8をリリース。iOS内Wi-Fi表示・Share拡張でのIPAインストール・アプリ日本語対応・macOS実験機能の大幅強化を実施。
  update_frequency: 高
evaluation:
  score: 80
  base_score: 70
  plus_points:
    - point: 8
      reason: CPUエミュレーションを用いないARM64ネイティブ実行とikernelによるXNUシステムコール翻訳の高い技術的完成度
    - point: 5
      reason: 完全無料・GPL-3.0のオープンソースであり、root化やブートローダーアンロック不要で通常アプリとして動作
    - point: 4
      reason: v0.8での日本語UI対応を含め、リリース間隔が非常に短く開発が極めて活発
    - point: 3
      reason: reims-vgpuとmetal2vulkanにより、対応GPUでは最大120 FPSのハードウェアアクセラレーションを実現
  minus_points:
    - point: -4
      reason: 8GB以上のRAM（推奨）や約50GBの空きストレージ、LSE命令対応ARM64など動作要件のハードルが高い
    - point: -4
      reason: App Storeの暗号化アプリは動作せず未暗号化IPAのみ対応であり、一部GPU・端末で互換性制約が残る
    - point: -2
      reason: 初回起動時に約11GBのAppleファームウェアの取得と展開・事前準備が必要
  summary: Android上でiOSをネイティブ実行する画期的な互換レイヤーだが、高いハードウェア要件と未暗号化IPA限定という開発途上の制約がある。
links:
  github: https://github.com/tiann/iDroid
  documentation: https://github.com/tiann/iDroid/blob/main/docs/architecture.md
videos:
  youtube: https://youtu.be/N2wVvq1xdVs
  youtube_shorts: https://youtu.be/VC_z1DANA9U
relationships:
  related_tools:
    - Wine
    - Android
    - DroidDeck
    - NX2Apple
    - dockur/windows
---

# **iDroid 調査レポート**

## **1. 基本情報**

* **ツール名**: iDroid
* **ツールの読み方**: アイドロイド
* **開発元**: tiann (weishu) / iDroid Authors（KernelSUの開発者として知られるTian "weishu"氏が中心となって開発）
* **公式サイト**: [https://idroid.run/](https://idroid.run/)
* **関連リンク**:
  * GitHub: [https://github.com/tiann/iDroid](https://github.com/tiann/iDroid)
  * ドキュメント: [https://github.com/tiann/iDroid/blob/main/docs/architecture.md](https://github.com/tiann/iDroid/blob/main/docs/architecture.md)
* **カテゴリ**: OS/プラットフォーム
* **概要**: iDroidは、ARM64アーキテクチャのAndroid端末上で、root権限やブートローダーのアンロック、CPUエミュレーションを必要とせず、通常のAndroidアプリケーションとして未改変のiOSユーザースペース（iOS 27.2.1など）をネイティブ実行するオープンソースプロジェクトです。軽量なXNU互換バイナリ `ikernel` がLinuxの `seccomp` を用いてiOSのシステムコールをインターセプト・変換し、さらに `reims-vgpu` と `metal2vulkan` によってMetalグラフィックスをVulkan経由で描画します。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来、Android端末上でiOS環境やiOSアプリを動作させるには、低速なCPUエミュレーションや特殊なカーネル改変・専用デバイスが必要であり、実用的な速度や手軽さで動かすことは困難でした。iDroidは同じARM64命令セットを共有する特性を活かし、通常のAndroidアプリ内のサンドボックスだけでiOS環境を起動・切り替え可能にします。
* **想定利用者**:
  * モバイルアプリ開発者・QAエンジニア（未暗号化 `.ipa` / `.tipa` ビルドの動作確認）
  * OSカーネル・システムコール互換レイヤーの研究者
  * Androidパワーユーザー（実験的なマルチOS体験、watchOS/iPadOS/macOS検証）
* **利用シーン**:
  * **Android端末上でのiOS環境起動**: 端末を再起動したりROMを書き換えたりせず、アプリを開くだけで数十秒〜1分以内にiOSのホーム画面やSafari、設定アプリを利用する。
  * **未暗号化IPAアプリのテスト実行**: 自社開発アプリやテスト用の未暗号化 `.ipa` / `.tipa` ファイルを共有メニューからiDroidへ渡してインストール・検証する。
  * **ARM64 Linux / Docker環境でのヘッドレス・Web検証**: `ghcr.io/tiann/idroid:latest` イメージを用い、ARM64サーバーやApple Silicon Mac上のDockerからWebビューア経由でiOS環境を起動・テストする。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["iDroidアプリを起動"]
    E["ホーム画面・iOSアプリを操作"]
  end
  subgraph App["iDroidアプリ (ikernel / fwprep)"]
    B["端末要件を確認・ファームウェア準備"]
    D["seccompでシステムコール翻訳・画面表示"]
  end
  subgraph External["Appleサーバー / Android OS・GPU"]
    C["Apple CDNからIPSW取得・Vulkanで描画"]
  end
  A --> B
  B -->|"初回セットアップ時"| C
  C -->|"展開済みrootfsと描画出力"| D
  D --> E
```

* **代表的な流れ**: ユーザーがiDroidアプリを起動すると、初回は `fwprep` が端末要件（ARM64 LSE命令・カーネル・空き容量）を確認したうえでAppleのサーバーから必要なIPSWコンポーネントを取得・展開します。起動後は `ikernel` がiOSプロセスのシステムコールを捕捉してAndroidのLinuxカーネル・Vulkan GPUへ橋渡しし、ユーザーは通常アプリと同じ感覚でiOSを操作できます。

## **3. 主要機能**

* **root不要・通常アプリとしてのiOS起動**: Androidのシステム領域やデータ領域に手を加えず、通常のAPKとしてインストールしてiOSのホーム画面（SpringBoard）や `launchd` 以降のユーザースペースを起動できます。アプリを閉じたりタスクを切り替えたりしてもAndroid環境は無傷のまま維持されます。
* **CPUエミュレーションなしのネイティブ実行**: ホストとゲストが同じARM64アーキテクチャであることを活かし、命令変換を行わずに物理CPU上でiOSバイナリを直接実行します。初回セットアップ後の再起動は1分未満で完了します。
* **Metal-to-Vulkanハードウェアグラフィックス**: `reims-vgpu` および `metal2vulkan` を介してiOSのMetalコマンドをAndroidのVulkan APIに変換し、対応GPUでは最大120 FPSでの描画を実現します。非対応GPUやAndroid 10環境ではCPUソフトウェアレンダリングへ自動フォールバックします。
* **未暗号化IPA / TIPAのインストール機能**: Androidの共有メニュー（「Install in iOS」）や、v0.8で追加されたiOS内拡張「iDroid Assistant」を通じて、未暗号化の `.ipa` / `.tipa` ファイルをiOSホーム画面へ直接インストールできます（App Storeの暗号化アプリは非対応）。
* **センサー・オーディオ・入力デバイスの統合**: フルスクリーンのタッチ操作、カメラカットアウト対応、エッジスワイプ、音量キー、ハプティクス、スピーカー音声出力に加え、加速度・ジャイロ・磁気センサー情報をiOSのHIDイベントとして供給します。
* **ネットワーク共有とWi-Fiステータス同期**: Android側のインターネット接続（DNS含む）をiOSアプリ・デーモンへ共有しつつ、iOS側で待ち受けるサービスはループバックに隔離します。v0.8からはAndroidのWi-Fi接続状態・電波強度もiOS側のコントロールセンターや設定画面に反映されます。
* **マルチデバイス環境（実験的対応）とDocker実行**: iPhone向けiOSに加え、watchOS（Apple Watch Series 9相当）、iPadOS、macOS（外付けディスプレイやscrcpy経由でのデスクトップ操作）の実験的サポート、さらにARM64 Linux / Apple Silicon Mac向けの公式Dockerイメージを提供しています。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカル完結型のユーザースペース互換レイヤー（カーネル置換型）。ハイパーバイザーやCPUエミュレータを用いず、静的リンクされたC++20製ARM64バイナリ `ikernel` がAppleのXNUカーネルの役割を代替します。
* **主要コンポーネントとデータフロー**:
  * **Androidアプリ（Java / Native）**: アプリ固有データ領域（`/data/user/0/dev.idroid.panel/files`）にファームウェアを保持し、`ikernel`・`fwprep`・`gpu-host` をネイティブライブラリとして同梱・起動します。各iOSプロセスはAndroidアプリ配下の子プロセス（`fork`）として実行されます。
  * **`ikernel`（`kernel/`）**: ゲストの `dyld`・dyld shared cache・Mach-O実行ファイルをメモリにマッピングし、ゲストが発行する `svc #0x80` 命令をLinuxの `seccomp` フィルタでトラップします。BSDシステムコール、Machトラップ、Mach IPC（ポート・権利・メッセージ・MIG）、`kqueue`/`kevent`、pthread workqueue、IOKitをLinux側へ変換します。プロセス間共有状態（ポート、プロセステーブル、IOSurface等）は単一の共有メモリアリーナ上に保持されます。
  * **`tools/fwprep`（Go + cgo）**: Apple CDNまたはローカルIPSWから取得したAEAアーカイブ・APFSイメージを展開し、dyld shared cacheのスライド0へのリベース、スレッドポインタ読み取り書き換え、ISA互換命令（PAuth無効化、`-ldar`、`-nopauth`、`-nolse2`）の適用、デバイストリーからのIOKitレジストリ（`registry.bin`）生成、Dataボリューム初期化を一貫して行います。
  * **GPUスタック（`gpu/host`）**: iOS内の `reims-graphics.bundle`（Metalドライバ）からIOKit経由で渡された描画要求を、`ikernel` がUnixソケット経由で別プロセス `gpu-host`（`libreims_vgpu.so` + `metal2vulkan`）へ転送し、Vulkanで描画した結果を `AHardwareBuffer` 経由でコピーレスにアプリの画面レイヤーへ表示します。

```mermaid
flowchart TB
  subgraph AndroidApp["Androidアプリサンドボックス (dev.idroid.panel)"]
    subgraph Guest["iOSユーザースペース (各iOSプロセス = Linuxプロセス)"]
      AppProc["iOSアプリ / SpringBoard / launchd"]
      MetalBundle["Metalドライバ (reims-graphics.bundle)"]
    end
    subgraph KernelLayer["XNU互換レイヤー (ikernel)"]
      Seccomp["seccompトラップ (svc #0x80)"]
      Shm["共有メモリアリーナ (Mach IPC / IOSurface)"]
    end
    subgraph HostLayer["ホスト・描画層"]
      GpuHost["gpu-host (reims-vgpu / metal2vulkan)"]
      Panel["PanelView / AHardwareBuffer / Audio"]
    end
  end
  Linux["Android Linuxカーネル / Vulkanドライバ"]

  AppProc -->|"システムコール / IOKit"| Seccomp
  Seccomp -->|"BSD / Mach / HID変換"| Linux
  Seccomp <--> Shm
  MetalBundle -->|"IOKit呼び出し"| Seccomp
  Seccomp -->|"ソケット通信 (--gpu)"| GpuHost
  GpuHost -->|"Vulkan描画出力"| Linux
  GpuHost -->|"ゼロコピーフレーム転送"| Panel
```

* **特筆すべき要素技術**:
  * **Linux `seccomp` + 共有メモリアリーナ**: カーネルモジュールやroot権限を使わずに `svc #0x80` をユーザー空間で捕捉し、Machファイルポートには `SCM_RIGHTS` や `pidfd_getfd` を活用してLinuxのファイル記述子を正確に受け渡します。
  * **事前パッチ + 実験的命令トラップ（`isa_compat.cpp`）**: `arm64e` のPointer Authentication（PAuth）キーを無効化して実行するほか、RCpcやJSCVTを欠くCPU向けには共有キャッシュ展開時に命令書き換えを行い、残余の未対応命令はトラップしてソフトウェア処理します。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **プロセッサ**: LSEアトミック命令（Armv8.1以上）に対応したARM64プロセッサ（Cortex-A73/A53等の旧世代コアは非対応）。
  * **カーネル**: PAuth非搭載端末はLinux 4.19以降、PAuth搭載端末はLinux 5.13以降（またはAndroid 5.10 GKIなどPACキー制御をバックポートしたカーネル）。
  * **メモリ・ストレージ**: RAM 6GB以上（8GB推奨、4GBは実験的対応）、空きストレージ約50GB（ローカルIPSW利用時は約39GB）。
  * **アカウント**: 不要（アプリ内でAppleの公開サーバーからIPSWを取得）。
* **インストール/導入**:
  * **Android端末の場合**: [GitHub Releases](https://github.com/tiann/iDroid/releases) から最新の `iDroid-v*.apk` をダウンロードしてサイドロードします。
  * **Docker（ARM64 Linux / Apple Silicon Mac）の場合**:

  ```bash
  docker run --rm -it \
    --platform linux/arm64 \
    --security-opt seccomp=unconfined \
    -p 127.0.0.1:8080:8080 \
    -v idroid-data:/data \
    ghcr.io/tiann/idroid:latest
  ```

* **初期設定**:
  * Androidアプリ起動後、初回セットアップガイドが端末の互換性チェックを自動実行します。
  * ガイドの指示に従い、Androidの「子プロセス制限（Phantom Process Limit）」の解除およびバックグラウンド実行の許可を行います（iOSは多数のデーモンプロセスを起動するため必須）。
  * 「Download」（約11GBをApple CDNからレジューム対応ダウンロード）または端末上のローカルIPSWファイルを選択し、約2分間の「Prepare（展開・パッチ処理）」を実行します。
* **クイックスタート**:
  * 準備完了後「Boot iOS」を実行します。初回起動はAppleロゴ画面で数分かかりますが、2回目以降は1分未満でiOSのホーム画面が起動します。Docker利用時は起動後にブラウザで `http://127.0.0.1:8080` を開きます。

## **6. 特徴・強み (Pros)**

* **圧倒的な導入の手軽さと安全性**: Android端末のブートローダーアンロックやroot化、カスタムROM焼きを一切必要とせず、単なるAPKのインストールだけで完結します。失敗してもアプリを削除すればAndroid環境を汚しません。
* **エミュレーション不要のネイティブ速度**: ARM64 CPU上で命令変換なしに実行されるため、従来のアーキテクチャエミュレータ（QEMU等）とは一線を画すレスポンスと起動速度（1分未満）を実現しています。
* **充実したハードウェア連携と日本語UI**: タッチ、オーディオ、各種モーションセンサー、カメラ（実験的）まで統合されており、v0.8からはAndroidアプリUI・設定画面・セットアップガイドが日本語に対応しています。
* **驚異的な開発スピードとマルチフォームファクタ展開**: 公開からわずか数日でv0.1からv0.8まで到達し、Adreno/Mali/PowerVRの幅広いGPU対応や、iOSだけでなくwatchOS・iPadOS・macOS・Docker対応まで急速に拡張しています。

## **7. 弱み・注意点 (Cons)**

* **App Storeの暗号化アプリが動作しない**: 入手・インストールできるのは開発者向けやテスト用の未暗号化 `.ipa` / `.tipa` ファイルに限られ、通常のApp Storeからダウンロードした暗号化アプリは実行できません。
* **高いハードウェア要件とストレージ消費**: 推奨RAM 8GB以上、空きストレージ約50GB（ローカルIPSW使用時でも約39GB）を消費し、LSEアトミック命令を持たない古いミドル〜エントリー向けSoCでは動作しません。
* **GPU互換性とAndroidジェスチャーの競合**: 一部のMali・PowerVR・SnapdragonモデルではGPUアクセラレーションが制限されCPU描画にフォールバックする場合があります。また、Androidのシステムナビゲーションジェスチャー（画面下端スワイプ等）がiOSのホーム操作と競合することがあります（設定でナビゲーションバー固定やフローティングボタン等で回避可能）。
* **日本語対応の状況**: iDroidアプリ側のUI・設定・ガイドはv0.8で日本語に対応し、iOSゲスト側もAndroidの言語設定に追従して日本語表示が可能ですが、GitHub上の技術ドキュメントやトラブルシューティング情報は主に英語（一部中国語リリースノート併記）で提供されています。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **オープンソース版 (GPL-3.0)** | 無料 | GitHub ReleasesのAPKおよびDockerイメージ、全ソースコードが完全無料で利用可能 |

* **課金体系**: なし（完全無料・オープンソースプロジェクト）。
* **無料トライアル**: 該当なし（全機能が無料で提供）。
* **補足**: ファームウェアとして利用されるiOSソフトウェア自体はAppleの著作物であり、その利用ライセンスの遵守は利用者自身の責任となります（iDroidリポジトリ自体はAppleのソフトウェアを含みません）。

## **9. 導入実績・事例**

* **導入企業**: 公開事例なし（個人・コミュニティ主導の研究および開発者向けオープンソースプロジェクトとして公開直後のため、企業での公式導入事例は報告されていません）。
* **導入事例**: GitHub公開（2026年12月9日）から6日間で12,900以上のスター・1,400以上のフォークを獲得し、Pixelシリーズ（Tensor G1〜G4）、Xiaomi、Galaxy、Motorola、OnePlusなど多様なAndroid端末での動作確認・GPU互換性検証がコミュニティ主導で活発に進められています。
* **対象業界**: モバイルOS研究、セキュリティ・互換レイヤー開発、クロスプラットフォーム開発者コミュニティ。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内に詳細な技術ドキュメント群が整備されています（`README.md`、`KNOWN-ISSUES.md`、`docs/architecture.md`、`docs/building.md`、`docs/development.md`、`gpu/README.md`、`docs/gpu/`）。
* **コミュニティ**: [GitHub Issues](https://github.com/tiann/iDroid/issues)（バグ報告・GPUトラッキング）および [GitHub Discussions](https://github.com/tiann/iDroid/discussions) にて開発者・ユーザー間で活発に情報交換が行われています。アプリ内の「設定 → ログを共有」機能から診断用ZIPをワンタップで出力できます。
* **公式サポート**: 商用サポート窓口（メール・電話・SLA等）はなく、コミュニティベースのベストエフォート対応です。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: エンドユーザー向けのREST API等は提供していませんが、`ikernel` のコマンドラインオプションや環境変数（`--gpu`、`--system-env`、`--only` 等）、Androidの `adb` / `run-as` 連携用スクリプト群が開発者向けに整備されています。
* **外部サービス連携**:
  * **Apple CDN**: 初回セットアップ時のIPSWファームウェア取得
  * **Androidシステム共有（Intent）**: `.ipa` / `.tipa` ファイルの受け渡し・インストール
  * **iOS Share Extension（iDroid Assistant）**: iOS内Filesアプリ等からのIPAインストール連携
  * **Vulkan / Mesa Turnip / PanVK**: 端末の標準Vulkanドライバや外部アドオンVulkanドライバとの連携
  * **scrcpy**: macOS実験モードにおけるPC画面へのフルスクリーン出力・キーボード/マウス転送連携
  * **Docker（GHCR）**: `ghcr.io/tiann/idroid:latest` によるコンテナ実行とWebビューア（ポート8080）連携

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Android (ARM64 + LSE, Android 11+)** | ◎ | `ikernel` のネイティブ動作に加え、Vulkan 1.3+対応GPUでハードウェア描画が可能 | 子プロセス制限の解除と約50GBのストレージ確保が必要 |
| **Qualcomm Adreno GPU (Snapdragon系)** | ◎ | Adreno 840等で検証済み。Adreno 740向けにはMesa Turnipドライバも同梱 | Snapdragon 7 Gen 4など一部ドライバ要件を満たさないモデルあり |
| **ARM Mali / PowerVR GPU** | ◯ | Mali-G715/G925/G78やPowerVR C/Dシリーズで動作実績が拡大中 | 一部機能欠如による制約や、初回パイプラインコンパイル時の引っかかりあり |
| **ARM64 Linux / Apple Silicon Mac (Docker)** | ◯ | 公式Dockerイメージにより実機Androidなしで `ikernel` とWebビューアを実行可能 | `--security-opt seccomp=unconfined` と8GB以上のDocker VMメモリ割り当てが必要 |
| **x86_64 PC / エミュレータ** | × | CPUアーキテクチャが異なるため、`ikernel` によるネイティブ実行の前提を満たさない | ARM64エミュレータ上でもCPU描画となり非常に低速 |

## **12. セキュリティとコンプライアンス**

* **認証**: エンタープライズ向けのSSOや2段階認証機能はありません（個人端末上のローカル実行アプリのため）。iOS側のパスコードロックはデフォルトで無効化されています（`-lockscreen` で有効化可能）。
* **データ管理**: iOSのルートファイルシステムやデータはAndroidアプリのプライベートデータ領域にローカル保存されます。iOS内の待ち受けポートはループバックインターフェースに隔離されており、外部ネットワークへ直接公開されません。位置情報権限を要求しないため、Wi-FiのSSID名もAndroid側で伏せられます（v0.8）。
* **準拠規格**: ISO27001やSOC2などの認証取得に関する記載は公式サイトで公開されていません。なお、ソースコード自体はクリーンルームポリシーとDCO（Developer Certificate of Origin）に基づきGPL-3.0等で管理されており、Appleのソフトウェアやファームウェアをリポジトリ内に一切含まない構成となっています。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 初回起動時はステップバイステップのセットアップガイドが端末の対応可否・メモリ・ストレージを色分けして自動診断するため、専門知識がなくても導入の成否を直感的に判断できます。v0.8からは日本語UIやフローティングクイックボタン、設定項目のヘルプ表示も整備され、操作性が大きく向上しています。
* **学習コスト**: 一般ユーザーがビルド済みAPKから試す場合の学習コストは低めですが、Androidの「開発者向けオプション」での子プロセス制限解除や、未暗号化IPAの用意、端末特有のGPU設定（Turnip切り替えやリフレッシュレート調整）を行うにはある程度の技術知識が求められます。ソースからビルドする場合はmacOS（Xcode）とAndroid NDK・Rust・Go環境の両方が必要です。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Android開発者向けオプションの事前調整**: 初回ガイドの案内に従い、Androidのバックグラウンド子プロセス数制限（Phantom Process Limit）を確実に解除しておくことで、iOS側デーモンの強制終了を防げます。
  * **ローカルIPSWの活用**: 通信量を節約したい場合や再構築を繰り返す場合は、端末上のローカルIPSWを指定することでダウンロード時間を省き、必要空き容量も約39GBに抑えられます。
  * **GPU負荷に応じた設定調整**: 発熱やフレーム落ちが気になる場合は、v0.7.1以降の設定でリフレッシュレートを `60 Hz` に固定したり、Rendering qualityを `Auto` にしたり、v0.8のカメラ機能オフスイッチでメモリ消費を抑制します。
* **陥りやすい罠 (Antipatterns)**:
  * **App Storeアプリの動作を期待する**: 暗号化された商用App Storeアプリは復号できないため動作しません。必ずテスト用・開発用の未暗号化 `.ipa` / `.tipa` を使用してください。
  * **旧バージョンの不具合を抱えたまま上書きする**: リリースノートで「再インストール推奨」と明記された破壊的変更（例: v0.1→v0.2）や、再準備が必要な修正（例: v0.8のLSE2非対応CPU向け修正）の際は、必要に応じて「Delete a system」や再準備を実施することが推奨されます。
  * **ログ取得前のアプリ再起動**: 不具合報告時は、iDroidを再起動するとログが上書きされるため、問題発生直後にアイコン長押し→「設定」→「ログを共有」からZIPを保存してください。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（r/hackios, r/hackernews, r/AndroidHelp）、Hacker News、GitHub Discussions / テックメディア報道（G2・Capterra等のBtoBレビューサイトには未登録）
* **総合評価**: BtoBレビューサイト上の数値スコアは未掲載（公開直後のOSSプロジェクトのため）。GitHub上では公開6日間で12,900超のスターを獲得し、技術コミュニティから極めて高い注目を集めています。
* **ポジティブな評価**:
  * 「エミュレーションやroot化なしで、通常のAndroidアプリを開くだけでiOSが1分以内に起動する技術的離れ業は、『iOS版のWine』と呼ぶにふさわしい」（Reddit / Hacker Newsの反響より要約）
  * 「Adreno GPU搭載機ではMetal-to-Vulkan変換により驚くほど滑らかに動作し、スワイプ操作やSafari、音声出力まで動く完成度に驚いた」（コミュニティテスターの感想より要約）
  * 「v0.6〜v0.8にかけての数日間で、Wi-Fi表示・Mali/PowerVR対応・macOS実験対応・日本語対応まで次々と実装される開発速度が凄まじい」（GitHub Discussionsの反応より要約）
* **ネガティブな評価 / 改善要望**:
  * 「約50GBの空き容量と8GB以上のRAMが必要で、手持ちの古い端末や一部SoCではLSE命令不足で起動すらできない」（テックメディア・コミュニティ検証より要約）
  * 「App Storeの通常アプリ（暗号化済み）が動かないため、現状は日常使いのiPhone代替ではなく、あくまで開発者・愛好家向けの実験ツールという位置づけ」（レビュー記事より要約）
  * 「Androidの戻るジェスチャーやナビゲーションバーとiOSの画面端スワイプが干渉しやすい点や、特定アプリでのネットワーク・GPU描画の不具合がまだ残っている」（KNOWN-ISSUES・ユーザー報告より要約）
* **特徴的なユースケース**:
  * KernelSU開発者の手による低レイヤー技術のショーケースとして、ARM64端末でのシステムコール互換性検証や、scrcpyと組み合わせたモバイル端末上のmacOS実験デスクトップ環境としての試用が注目されています。

## **16. 直近半年のアップデート情報**

* **2026-12-14 (v0.8)**: iOS内でのWi-Fi接続状態・信号強度表示、Share拡張「iDroid Assistant」によるiOS内からのIPA/TIPAインストール、ストレージ解放用の「Delete a system」、Pixel 6（Mali-G78）等向け限定的GPUアクセラレーション、カメラ無効化スイッチ、アプリUIの日本語対応、macOS実験機能の大幅強化（直接タッチ操作・scrcpy/外部ディスプレイ対応・JIS/ISOキーボード対応）を実施。
* **2026-12-13 (v0.7.1)**: PAuth非搭載端末でのLinux 4.19+対応、6GB RAM端末でのチェック通過、iOSの言語・地域・ダークモードのAndroid設定追従、音量キー同時押しでのスクリーンショット、超広角カメラ対応、リフレッシュレート設定（Auto/60Hz/30Hz）、ファームウェア準備時間の20〜38%高速化、v0.7で発生したMetalバンドル権限問題の修正を実施。
* **2026-12-12 (v0.6)**: Mali（G715/G925等）およびPowerVR（C/Dシリーズ）へのGPU対応拡大、iPadOS・Apple Watch（watchOS）・macOSの実験的サポート追加、ARM64 Linux / Apple Silicon Mac向けの公式Dockerイメージ（`ghcr.io/tiann/idroid`）公開、ファームウェアダウンロードの並列化（6接続）による高速化を実施。
* **2026-12-11 (v0.5)**: ハプティクス・モーションセンサー（加速度/ジャイロ/磁気）対応、右端スワイプでのホーム戻り、Safari白画面/黒画面やFlutterアプリ黒画面の修正、音声再生（音楽・動画）修正を実施。
* **2026-12-10 (v0.3)**: インターネット接続・DNS解決対応（SafariでのWeb閲覧が可能に）、PAuth/RCpc/JSCVT非搭載プロセッサ対応、ローカルIPSWファイルからのインストール（約39GB）対応を実施。
* **2026-12-09 (v0.1)**: 初回リリース。root不要の通常AndroidアプリとしてiOS 27.2.1ユーザースペースのホーム画面起動、Adreno 840でのVulkan描画、未暗号化IPAのインストール機能を公開。

(出典: [GitHub Releases - tiann/iDroid](https://github.com/tiann/iDroid/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | iDroid | Wine | DroidDeck | dockur/windows |
|:---:|:---|:---:|:---:|:---:|:---:|
| **実行方式** | CPUエミュレーション不要のネイティブ実行 | ◎<br><small>ARM64上で直接実行</small> | ◎<br><small>x86/ARM上で直接実行</small> | ◯<br><small>ARM64 Proton等を利用</small> | ×<br><small>KVM仮想マシンを利用</small> |
| **導入環境** | Android端末でのroot不要動作 | ◎<br><small>通常APKとして動作</small> | △<br><small>Android版は限定・実験的</small> | ◎<br><small>通常アプリとして動作</small> | ×<br><small>Docker/KVMホストが必要</small> |
| **グラフィックス** | GPUアクセラレーション | ◯<br><small>Metal→Vulkan変換 (端末依存)</small> | ◎<br><small>DXVK/VKD3Dで成熟</small> | ◯<br><small>Adreno等向け変換に対応</small> | △<br><small>仮想GPU中心</small> |
| **アプリ互換** | 商用・ストアアプリの動作 | ×<br><small>暗号化App Storeアプリ不可</small> | ◎<br><small>膨大なWindowsアプリが動作</small> | ◯<br><small>Steamゲーム中心に対応</small> | ◎<br><small>通常のWindowsアプリが動作</small> |
| **成熟度** | 安定性・開発実績 | △<br><small>公開直後のWIP・急速進化中</small> | ◎<br><small>30年以上の実績と安定性</small> | △<br><small>開発中・対応端末限定</small> | ◯<br><small>コンテナ仮想化として安定</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **iDroid** | Android上でXNU互換レイヤーにより未改変のiOSユーザースペースをネイティブ実行 | root不要・CPUエミュレーション不要の高速動作、Metal→Vulkan対応、活発な開発 | 高いRAM/ストレージ要件、App Storeの暗号化アプリ非対応、一部端末での互換性制約 | Android端末やARM64 Docker上でiOS環境や未暗号化IPAをネイティブ検証したい場合 |
| **Wine** | POSIX準拠OS上でWindows APIを翻訳実行する定番互換レイヤー | 30年以上の成熟度、高いパフォーマンス、商用ゲーム含む圧倒的な互換性 | iOSアプリの実行には非対応、高度な調整に知識が必要 | LinuxやmacOS上でWindowsアプリを軽量に動かしたい場合 |
| **DroidDeck** | Android上でARM64 Proton等を使いSteamOS体験・Windowsゲームを提供 | Android上でPCゲーム（Steam Big Picture）を手軽に動かせる | 対応GPUがAdreno中心に限定、iOS環境は対象外 | Android端末でPC向けWindowsゲームをプレイしたい場合 |
| **dockur/windows** | Dockerコンテナ内でKVMを用いてWindows OS一式を起動するツール | Webブラウザからの簡単アクセス、完全なWindows環境の再現 | KVM仮想化のためAndroidスマホ単体では利用不可、リソース消費大 | x86_64/ARM64サーバーやPCのDocker環境でクリーンなWindows環境を立ち上げたい場合 |

## **18. 総評**

* **総合的な評価**:
  * iDroidは、「ARM64同士のAndroidとiPhoneならXNUシステムコールを `seccomp` で翻訳するだけで未改変のiOSユーザースペースが動く」というアプローチを実際に動作するAndroidアプリとVulkan GPUスタックとして具現化した、極めて技術的価値の高いオープンソースプロジェクトです。
  * 現時点ではApp Storeの暗号化アプリが動作せず、約50GBの空き容量や8GB以上のRAMを要求する開発途上（WIP）の段階ですが、公開からわずか数日でv0.8に到達し、日本語UI・Wi-Fi表示・Mali/PowerVR対応・macOS/watchOS実験対応まで実装する開発速度は驚異的です。
* **推奨されるチームやプロジェクト**:
  * OSカーネル・システムコール互換レイヤー・グラフィックス変換（Metal/Vulkan）に関心を持つエンジニア・研究者。
  * 未暗号化の自社開発 `.ipa` / `.tipa` ビルドをAndroid実機やARM64 Docker環境で実験的に確認したいモバイル開発者。
* **選択時のポイント**:
  * 通常のiPhone代替やApp Storeアプリの利用を目的とする場合は不向きですが、Android端末をroot化せずにiOSユーザースペースの挙動や最新iOS環境を手元で実験・検証したい場合には、他に類を見ない唯一の選択肢となります。
