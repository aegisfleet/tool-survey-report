---
title: t3os 調査レポート
tool_name: t3os
tool_reading: ティースリーオーエス
category: エージェント実行環境/ランタイム
developer: Ping.gg (Theo Browne)
official_site: https://t3os.dev/
date: '2026-12-29'
last_updated: '2026-12-29'
tags:
  - AI
  - エージェント
  - オープンソース
  - 開発者ツール
  - 自動化
description: 遊休のIntel/AMD製PCを、Ubuntu 26.04 ServerベースのAIコーディングエージェント専用ヘッドレス実行環境へ変換するオープンソースの自動インストーラーおよび構成スクリプト群。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - 個人開発者
    - AIエージェント活用チーム
  latest_highlight: 2026年12月27日リリースのv0.0.8でスクリーンショット・画面破棄のCPU/メモリ負荷を削減し、ジョブ制限確認ガイドを追加
  update_frequency: 高
evaluation:
  score: 76
  base_score: 70
  plus_points:
    - point: 5
      reason: パスワードなしsudo・スリープ無効化・セッション別仮想X11画面など、AIエージェントの実行を阻害するOS摩擦を徹底排除している
    - point: 4
      reason: MITライセンスの完全オープンソースで無料利用でき、エージェント自身によるUSB作成からアップデートまで自動化されている
    - point: 4
      reason: 2026年12月23日のv0.0.1公開から4日間でv0.0.8まで到達する極めて活発な開発・コミュニティ貢献がある
  minus_points:
    - point: -3
      reason: ディスク暗号化なし・フル権限sudoのため「マシン全体をサンドボックス化する」設計となり、個人データと同居できないセキュリティ制約がある
    - point: -2
      reason: 初期アルファ版であり、対応ハードウェアやネットワーク環境によって不具合が発生し得るほか、UI・ドキュメントが英語のみ
    - point: -2
      reason: 導入には64-bit Intel/AMDの専用PC（ディスク完全消去）と8GB以上のUSBメモリが必要で、手軽に試すハードルが高い
  summary: 遊休x86 PCをAIコーディングエージェント専用のヘッドレスワーカー機に変える独自コンセプトと活発なOSS開発が魅力だが、初期アルファ版の不安定さとディスク暗号化なし・フル権限というセキュリティ前提を十分理解した専用機運用が必須。
links:
  github: https://github.com/pingdotgg/t3os
relationships:
  related_tools:
    - T3 Code
    - Ubuntu
    - Claude Code
    - OpenAI Codex CLI
    - Docker Sandboxes
    - Tailscale
    - AWS Nitro Sandboxes
---

# **t3os 調査レポート**

## **1. 基本情報**

* **ツール名**: t3os
* **ツールの読み方**: ティースリーオーエス
* **開発元**: Ping.gg（Theo Browne）
* **公式サイト**: [https://t3os.dev/](https://t3os.dev/)
* **関連リンク**:
  * GitHub: [https://github.com/pingdotgg/t3os](https://github.com/pingdotgg/t3os)
* **カテゴリ**: エージェント実行環境/ランタイム
* **概要**: **t3os** は、「t3os is not for you. It was built for your agents.（あなたのためではなく、あなたのエージェントのために作られた）」というキャッチコピーを掲げる、AIコーディングエージェント専用のヘッドレス実行環境構築ツール（MITライセンス、初期アルファ版）です。独自のLinuxディストリビューションではなく、**Ubuntu 26.04 Server** の上に自動インストーラー（`autoinstall.yaml`）、設定スクリプト、パッケージレイヤー、セッション別仮想画面（X11/VNC）管理デーモン、およびデスクトップ操作用MCPサーバーを組み合わせた構成となっています。遊休の64-bit Intel/AMD製PCにUSBからフラッシュすることで、Claude Code・Codex・T3 Codeが24時間自律的に動作する専用ワーカーノードへと変換します。

## **2. 目的と主な利用シーン**

* **解決する課題**: 通常のデスクトップOS（特にmacOSやWindows）は人間が画面の前で操作することを前提としているため、自律型AIコーディングエージェントを長時間・並列で動かすと、sudoパスワード待ち、権限確認ダイアログ、スリープ停止、ファイル監視上限不足、BSD/GNUコマンド差異によるトークン浪費、単一画面・単一カーソルの取り合いといった「マシン起因のエラー」が頻発します。t3osはセキュリティ境界を「コマンド単位」ではなく「物理マシン単位（The machine is the sandbox）」に移動させることで、これらの摩擦を取り除きます。
* **想定利用者**: 遊休のミニPCやノートPCを所有し、Claude Code、Codex、T3 CodeなどのAIコーディングエージェントを夜間やバックグラウンドで複数並列実行したいソフトウェアエンジニア・個人開発者・小規模開発チーム。
* **利用シーン**:
  * **夜間・無人での自律コーディング**: スリープ無効化・クラッシュ後自動再起動・パスワードなし `sudo` を備えた専用機で、人間の介入なしに長時間の実装・テスト・ビルドを完遂させる。
  * **複数エージェントの並列GUI/ブラウザ検証**: セッションごとに独立した仮想X11画面（`t3os-space`）と仮想マウス・キーボードを割り当て、互いに干渉させずにアプリ起動・操作・スクリーンショット確認を行う。
  * **自宅・オフィスの遊休PCフリート化**: 複数の古いx86 PCをTailscaleとSSH鍵認証で統合し、手元のメインPC（T3 Code等）からリモートワーカーノードとして仕事を振り分ける。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー (メインPC)"]
    A["セットアッププロンプトを入力"]
    E["VNCで画面確認・ログイン代行"]
    G["T3 Code / SSHで結果を確認"]
  end
  subgraph LocalAgent["セットアップエージェント"]
    B["t3os取得・カスタムUSB作成"]
  end
  subgraph T3OS["t3os専用PC (Ubuntu 26.04)"]
    C["ディスク消去・自動インストール"]
    D["仮想X11画面を動的生成"]
    F["コード変更・テスト・ビルド実行"]
  end
  subgraph External["外部サービス"]
    H["Tailscale / GitHub / LLM API"]
  end
  A --> B
  B -->|"USB起動・初回構築"| C
  C -->|"Tailscale参加・認証"| H
  C --> D
  D -->|"ログイン要求"| E
  E -->|"操作返却"| F
  F -->|"API・リポジトリ連携"| H
  F --> G
```

* **代表的な流れ**: ユーザーがメインPC上のコーディングエージェントにt3osのセットアッププロンプトを渡すと、エージェントがカスタムUSBインストーラーを作成し、遊休PCを自動でUbuntu 26.04ベースのヘッドレス実行環境へ初期化します。運用時はエージェントごとに独立した仮想画面（X11/VNC）がオンデマンド生成され、必要なときだけユーザーがVNC経由でログイン操作を代行しながら、普段はTailscaleやSSH経由でタスクを委譲します。

## **3. 主要機能**

* **エージェント主導のカスタムUSBインストーラー生成**: メインPC上のT3 Code・Claude Code・Codexに `setup/PLAYBOOK.md` を読ませるだけで、SSH公開鍵・Wi-Fi設定・Tailscale認証キーを組み込んだUbuntu 26.04 Server自動インストールUSB（`stick/build.sh`・`stick/flash.sh`）を作成できる。
* **Ubuntu 26.04 Server ＆ 事前パッケージレイヤー (`t3os-packages.squashfs`)**: Git、GitHub CLI、ripgrep、fd、tmux、btop、Go、Rust、Python、ffmpeg、ImageMagick、Playwright/Chrome依存ライブラリなどをあらかじめまとめたsquashfsレイヤーを同梱し、初回起動時のセットアップを高速化する。
* **摩擦ゼロのシステム設定**: パスワードなし `sudo`、スリープ・サスペンド完全無効化、CPUパフォーマンスガバナー固定、カーネルクラッシュ時の自動再起動、`/tmp` のディスク配置、ファイル監視上限引き上げ、非特権ユーザー名前空間の許可（Chrome/Electronサンドボックスの正常動作）を標準適用する。
* **セッション別プライベート仮想画面 (`t3os-spaced` / `t3os-space`)**: エージェントがGUI操作を必要とした際に、TigerVNC・Openbox・tint2を用いた独立したX11画面と仮想マウス・キーボードを動的に生成し、並列セッション同士のカーソル競合を防ぐ。セッション終了後も30分間（最大3画面まで）状態を保持し、ログイン状態やアプリを維持する。
* **デスクトップ操作MCPサーバー (`desktop_mcp.py`)**: Python標準ライブラリのみで実装された軽量MCPサーバーが、スクリーンショット取得、クリック、ドラッグ、キー入力、アプリ起動ツールをClaude CodeやCodexへ自動登録する。
* **標準化されたエージェントシェル (`agent-shell.sh`)**: すべてのシェルをBashに統一し、SSH経由でも同じPATH・ツールが利用可能。初期状態ではヘッドレス（`DISPLAY` 未設定）で起動し、入れ子で起動されたエージェントにも独自の仮想画面を割り当てる。
* **XFS共通ボリュームとCoWコピー**: プロジェクト（`~/Code`）、キャッシュ、ワークツリーを単一のXFSボリュームに配置し、`cp --reflink=auto` による高速なブロック共有コピーとハードリンク互換性を確保する。T3 Codeのデータ領域は別ボリュームに分離し、ディスク満杯時の停止を防ぐ。
* **`nftables` ベースの内蔵ファイアウォール (`/etc/t3os/firewall.nft`)**: `ufw` では制御しにくいDocker公開ポートも含め、インターネット側からの新規接続をSSH（TCP 22）とTailscale（UDP 41641）のみに制限し、LAN・Tailnetからは自由にアクセスさせる。
* **自己診断・運用支援CLI (`t3os` / `t3os-doctor`)**: `t3os info`、`t3os guide`、`t3os update`、`t3os feedback`、`t3os doctor` を備え、システム状態の確認、既知の注意点（`known catches`）の参照、匿名化された不具合レポート下書き作成を行える。
* **エージェント駆動の差分アップデート**: スクリプトによる一括上書きではなく、エージェントがリリースノートと差分を読み、ユーザーの既存設定を保持したまま必要な変更のみを適用する更新モデルを採用している。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **物理専用機型のヘッドレス・エージェント実行環境（OSプロビジョニング＆ランタイム層）**。ベースOSはCanonicalのUbuntu 26.04 Serverであり、その上にクラウド・オンプレ問わず再現可能な自動インストール定義（`autoinstall.yaml`）、systemdユニット群、ユーザー空間デーモン（`t3os-spaced`）、MCPサーバー（`desktop_mcp.py`）、およびエージェント向け行動指針（`/etc/t3os/AGENTS.md`）を配置した構成です。

```mermaid
flowchart TD
  subgraph Control["メインPC (操作側)"]
    User["開発者"]
    Client["T3 Code / SSH / VNC Viewer"]
  end

  subgraph Net["接続経路"]
    LAN["LAN (t3os.local / mDNS)"]
    TS["Tailscale (メッシュVPN)"]
  end

  subgraph Host["t3os専用PC (Ubuntu 26.04 Server + Linux 7.3)"]
    FW["nftables ファイアウォール"]
    SSHD["OpenSSH (公開鍵認証のみ)"]
    T3["T3 Code サービス (Port 3773)"]

    subgraph Agents["エージェント実行層"]
      CC["Claude Code"]
      CX["OpenAI Codex"]
      Notes["/etc/t3os/AGENTS.md & フック"]
      MCP["desktop_mcp.py (標準ライブラリのみ)"]
    end

    subgraph Display["仮想画面層 (t3os-spaced)"]
      MainVNC["メイン画面 (:99 / VNC 5999)"]
      Space1["仮想画面1 (VNC 5911)"]
      Space2["仮想画面2 (VNC 5912)"]
    end

    subgraph Storage["ストレージ層 (XFS)"]
      Work["~/Code & キャッシュ (同一ボリューム)"]
      T3Data["~/.t3/userdata (分離ボリューム)"]
    end
  end

  User --> Client
  Client --> LAN
  Client --> TS
  LAN --> FW
  TS --> FW
  FW --> SSHD
  FW --> T3
  FW --> MainVNC
  T3 --> CC
  T3 --> CX
  SSHD --> CC
  SSHD --> CX
  Notes -.->|"ルール・環境注入"| CC
  Notes -.->|"ルール・環境注入"| CX
  CC --> MCP
  CX --> MCP
  MCP -->|"UNIXソケット (/tmp/t3os-spaces/ctl.sock)"| Space1
  MCP -->|"UNIXソケット (/tmp/t3os-spaces/ctl.sock)"| Space2
  Agents --> Work
  T3 --> T3Data
```

* **主要コンポーネントとデータフロー**:
  * **インストーラー構築パイプライン (`stick/`)**: `stick/build.sh` がUbuntu 26.04 Serverイメージと `t3os-packages.squashfs`（`stick/layer.sha256` でハッシュ検証）、`autoinstall.yaml`、SSH公開鍵、Wi-Fi・Tailscaleシークレットを統合し、`xorriso` で起動可能なISOを生成して `stick/flash.sh` でUSBドライブへ書き込む。
  * **初回起動と自動セットアップ (`t3os-firstboot.service`)**: OSインストール後の初回起動時に `t3os-firstboot` がパッケージ設定・カーネル確認・Chrome/Claude Code/Codex/T3 Codeの導入・Tailscale参加（`t3os-tailscale-join`）を自動実行する。
  * **仮想画面管理 (`t3os-spaced` & `desktop_mcp.py`)**: エージェントセッションが最初のGUIツールを呼ぶと、`desktop_mcp.py` がUNIXドメインソケット（`/tmp/t3os-spaces/ctl.sock`）経由で `t3os-spaced` に接続し、TigerVNC（`Xvnc`）・Openbox・tint2を用いた専用ディスプレイを動的に起動する。切断後も30分間（最大3画面）スペースを保持し、セッション再開時に再利用できる。
  * **エージェント間・OS間の状態同期**: `CLAUDE_CODE_SESSION_ID` またはCodexのスレッドIDをキーにスペースが紐付けられ、`/usr/local/lib/t3os/agent-shell.sh` とフック設定（`/etc/claude-code/managed-settings.json`、`/etc/codex/hooks.json`）を通じて適切な `DISPLAY` 変数がシェルに注入される。
* **特筆すべき要素技術**:
  * **Linux 7.3（Ubuntu 26.10由来カーネル）のピン留め**: 最新ハードウェア（MT7902 Wi-Fi等）への対応のため、Canonical署名のLinux 7.3カーネルのみを取得し、Secure Bootを有効にしたまま利用できるよう構成されている（フォールバック用にUbuntu標準のLinux 7.0も保持）。
  * **サイレントVNCビューワー維持**: 誰もVNCで見ていない状態でも `Xvnc` が1 FPSへ低下してOpenGL/WebGLアプリがフリーズしないよう、`t3os-spaced` がサイレントビューワーを維持して約60 FPSで動作させる（v0.0.2で導入）。
  * **VDOの廃止とXFS単一ボリューム化**: 初期設計では圧縮・重複排除（VDO）を採用していたが、書き込み・Gitスナップショット性能が約3分の1に低下したため廃止し、XFSと同一ボリューム構成（ハードリンク・reflink対応）へ移行した。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対象マシン（完全消去される専用PC）**: 64-bit IntelまたはAMDプロセッサ、RAM 8GB以上、ストレージ 128GB以上（256GB以上推奨）。
  * **インストール用USBメモリ**: 8GB以上（全データ消去）。
  * **作業用メインPC**: macOSまたはLinux（空き容量10GB程度、`xorriso`・`curl`・`python3` が必要）。WindowsはWSL2経由で動作する可能性があるが実機未検証。
  * **ネットワーク・アカウント**: 初回起動用の有線LAN推奨（Wi-Fiも可）、ClaudeまたはChatGPTのアカウント/APIキー、リモート接続用にTailscale（任意）。
* **インストール/導入**:

  最も推奨される方法は、手元のメインPCでT3 Code・Claude Code・Codexを開き、以下のプロンプトを貼り付けてエージェントに実行させる手順です。

  ```text
  Set up t3os for me. Run this command, then follow ~/t3os/setup/PLAYBOOK.md:
  curl -fsSL -o ~/t3os.tar.gz https://github.com/pingdotgg/t3os/releases/latest/download/t3os.tar.gz && mkdir ~/t3os && tar xzf ~/t3os.tar.gz -C ~ && rm ~/t3os.tar.gz
  If ~/t3os already exists, use that folder.
  ```

  手動でUSBインストーラーを作成する場合は、依存ツール導入後に設定ファイルを用意してビルド・書き込みを行います。

  ```bash
  # macOSの例（Linuxの場合はapt/dnf/pacmanでxorrisoを導入）
  brew install xorriso

  # t3osの展開
  curl -fsSL -o ~/t3os.tar.gz https://github.com/pingdotgg/t3os/releases/latest/download/t3os.tar.gz \
    && mkdir ~/t3os && tar xzf ~/t3os.tar.gz -C ~ && rm ~/t3os.tar.gz
  cd ~/t3os

  # 設定ファイルの準備（<YOUR_USERNAME> 等は環境に合わせて変更）
  mkdir -p ~/.config/t3os/secrets && chmod -R go= ~/.config/t3os
  cat > ~/.config/t3os/build.env <<'EOF'
  SSH_KEYS_FILE=~/.ssh/id_ed25519.pub
  T3OS_HOSTNAME=t3os
  EOF

  # 必要に応じてWi-Fiパスワード・Tailscaleキーを対話入力で保存（画面非表示）
  stick/secret.sh wifi
  stick/secret.sh tailscale

  # ISOビルドとUSBドライブへの書き込み（対象ドライブは全消去される）
  T3OS_CONFIG=~/.config/t3os/build.env stick/build.sh
  stick/flash.sh disk4
  ```

* **初期設定**:
  * 対象PCをUSBメモリから起動して自動インストールを完了させる（所要時間の目安は待機込みで30〜60分）。
  * 初回起動後、`t3os-firstboot` がツール導入とTailscale参加を自動処理する。
  * VNCパスワードはセットアップを実行したメインPCの `~/.config/t3os/vnc-password` に保存される。
* **クイックスタート**:
  * T3 Codeで **New thread** をクリックし、環境として作成したt3os PCを選択してタスクを投げる。
  * SSHで直接操作する場合は `ssh t3os` でログインし、`claude` または `codex` を起動する。動作確認やヘルスチェックは `bin/t3os-doctor t3os`（手元PC）または `t3os info`（t3os PC上）で実行できる。

## **6. 特徴・強み (Pros)**

* **AIエージェントの「マシン起因エラー」を大幅削減**: 作者（Theo Browne）が実際に約6台のマシンで運用した結果、macOS上での運用と比較してマシン起因のエージェントエラーを約70%削減できたと報告されている。BSD/GNUコマンド差異、権限ダイアログ、sudo待ち、ブラウザサンドボックス停止といった典型的な詰まりポイントをまとめて解消できる。
* **並列GUI操作の完全分離**: セッションごとに独立した仮想X11画面・VNCポート・Chromeプロファイル・仮想入力デバイスを動的に割り当てるため、複数エージェントが同時に画面操作やスクリーンショットを行っても互いに干渉しない。さらにv0.0.7からはセッション再起動後も30分間画面とログイン状態が保持される。
* **エージェントフレンドリーな導入・運用体験**: セットアップ（`PLAYBOOK.md`）から日常の差分アップデート（`t3os update`）、トラブルシュート（`t3os guide catches`）、不具合報告作成（`t3os feedback`）まで、すべて「AIエージェントが読んで実行すること」を前提に設計されており、ユーザーの負担が小さい。
* **完全オープンソース・無料（MITライセンス）**: t3os自体は無料であり、Docker Sandboxesのような特定ベンダーのプラットフォーム制約やクラウドVMの継続課金なしに、自宅の遊休PCをそのままエージェント基盤として活用できる。
* **実用的な細かいチューニングの蓄積**: 誰も見ていない時に `Xvnc` が1 FPSへ落ちる問題の回避、入れ子起動エージェントの画面分離、`/tmp` ディスク化、XFS単一ボリューム化、`nftables` によるDockerポート対応など、実運用から得られた知見が最初から組み込まれている。

## **7. 弱み・注意点 (Cons)**

* **セキュリティ前提が極めて割り切られている**: ディスクは暗号化されておらず（無人再起動を優先するため）、すべてのエージェントがパスワードなし `sudo` で全ファイル・全ログイン情報へアクセスできる。メール、銀行、パスワードマネージャーなど個人データ・重要アカウントを絶対に置けない専用機運用が必須となる。
* **初期アルファ版の粗さとハードウェア依存**: 2026年12月23日にv0.0.1が公開されたばかりの初期アルファ版であり、公式自身が「壊れることがある」と明記している。64-bit Intel/AMD PC専用（Apple Silicon Mac不可）で、機種ごとのBIOS設定（停電復旧時の自動電源ON等）やWi-Fiドライバ、Ubuntu 26.10由来カーネルの保守期限（2027年7月15日以降の `apt-get update` 対応）などに注意が必要。
* **導入時のディスク完全消去リスク**: インストーラーUSBを起動すると対象PCのディスクが丸ごと消去され、元に戻すことはできない。また、アンインストール機能も存在せず、別のOSを上書きインストールする必要がある。
* **日本語対応の状況**: 公式サイト・README・ドキュメント・CLI出力・エージェント向け指示書（`AGENTS.md`）はすべて英語のみ。OS自体のパッケージ一覧には日本語フォント（`fonts-ipafont-gothic` など）が含まれているため日本語の表示・ブラウザレンダリングは可能だが、ツールとしての日本語UIや日本語サポートは提供されていない。
* **未解決の課題**: 公式ドキュメント（`docs/why.md`）でも、変更を巻き戻すスナップショット機能（Undo）の欠如、`nohup`/`&` で起動したサーバーのライフサイクル管理の難しさ、ブラウザのログイン状態の永続化（現在は各画面ごとに新規プロファイル）が未解決として挙げられている。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（MITライセンス）** | 無料 | 全スクリプト・設定・ドキュメントを無料で利用可能。機能制限なし |

* **課金体系**: t3os自体は完全無料（MITライセンス）。ただし、実行するPCのハードウェア代・電気代に加え、利用するAIコーディングエージェント（Claude Code、OpenAI Codex等）や外部サービス（GitHub、Tailscale等の有料プラン利用時）の料金が別途発生する。
* **無料トライアル**: 該当なし（常時無料）。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月下旬に公開された初期アルファ版のため、企業としての公式導入事例は公開されていない。
* **導入事例**: 作者のTheo Browne氏が自身の運用で6台前後のマシンにt3osを導入し、macOS環境比でマシン起因のエージェントエラーを約70%削減した事例が公式サイトおよびREADMEで紹介されている。またGitHub上では公開後数日でスター1,700超・フォーク120超を集め、v0.0.8時点では17件の変更中14件がコミュニティ貢献によるものとなっている。
* **対象業界**: 個人開発者、スタートアップ、AIコーディングエージェントを日常的に複数並列活用するソフトウェア開発現場（ホームラボ・ミニPC活用層）。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内に非常に充実したMarkdownドキュメントが整備されている（[README](https://github.com/pingdotgg/t3os)、[docs/why.md](https://github.com/pingdotgg/t3os/blob/main/docs/why.md)、[docs/daily-use.md](https://github.com/pingdotgg/t3os/blob/main/docs/daily-use.md)、[docs/security.md](https://github.com/pingdotgg/t3os/blob/main/docs/security.md)、[docs/setup-by-hand.md](https://github.com/pingdotgg/t3os/blob/main/docs/setup-by-hand.md)、[setup/PLAYBOOK.md](https://github.com/pingdotgg/t3os/blob/main/setup/PLAYBOOK.md)）。また、実機上でも `t3os guide catches` で既知の注意点をオフライン参照できる。
* **コミュニティ**: [GitHub Issues](https://github.com/pingdotgg/t3os/issues) および [GitHub Discussions](https://github.com/pingdotgg/t3os/discussions) が開設されており、コントリビューションも活発。また、`t3os feedback` コマンドから匿名化された不具合レポートを下書きし、ユーザーの同意後に `ingest.t3.codes` へ送信する仕組みを備えている。
* **公式サポート**: 商用サポート窓口（メール・チャット・電話・SLA）は提供されていない。すべてオープンソースコミュニティおよびGitHubベースのベストエフォート対応（英語のみ）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: ツール独自の外部向けREST APIは提供されていない。一方、内部ではエージェント向けに **MCP（Model Context Protocol）** サーバー（`desktop_mcp.py`）が提供され、UNIXドメインソケット（`/tmp/t3os-spaces/ctl.sock`）経由で仮想画面デーモン（`t3os-spaced`）と通信する。
* **外部サービス連携**:
  * **T3 Code**: 同一開発元（Ping.gg）のコントロールプレーン。セットアップ開始リンク（`Open in T3 Code`）やリモート環境登録（ポート3773・ペアリングコード）、スレッドからの `Servers` 転送、環境間リンクに対応する。
  * **Claude Code / OpenAI Codex**: 初回起動時に自動インストールされ、MCPサーバー・フック・`AGENTS.md` が事前構成される。毎時自動アップデートも行われる。
  * **Tailscale**: 自宅外からの安全なSSH・T3 Code・VNC接続を実現するメッシュVPN。認証キーを組み込んで初回起動時に自動参加できる。
  * **GitHub / GitHub CLI (`gh`)**: GitHubリポジトリから独自サインインで連携し、毎日のAPT更新で `gh` も最新化される。
  * **Google Chrome / Playwright**: ChromeとPlaywright用ライブラリ・サンドボックス設定が最初から有効化されており、ヘッドレス・GUI双方でのブラウザテストに連携できる。
  * **VNCビューワー**: macOS標準の画面共有やTigerVNC等から `vnc://t3os:5999`（メイン）や `vnc://t3os:5911`（画面1）でアクセス可能。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code / Codex / T3 Code** | ◎ | 初期導入・MCP登録・フック設定・自動更新までファーストクラスで最適化済み | 認証トークン管理はセキュリティポリシーに従い最小権限にする必要がある |
| **Web開発 (Node.js / Next.js / Playwright)** | ◎ | Linux環境・ファイル監視上限拡大・Chrome/Playwright依存ライブラリ完備でエラーが少ない | 開発サーバーをバックグラウンド維持する場合は `systemd-run --user` の利用が必要 |
| **Python / Go / Rust / Electron** | ◯ | `python3`、`golang-go`、`cargo`/`rustc`、`libsecret-1-dev`、`pkg-config` が初期導入済み | 大規模ビルド時は他エージェントとCPU/メモリを共有するため並列度調整が必須 |
| **Docker / コンテナワークロード** | ◯ | `nftables` が `forward` チェーンでコンテナ公開ポートも含めて制御できる | `ufw` を有効化すると競合するため禁止されている |
| **Windows / Apple Silicon Mac対象機** | × | 対象マシンは64-bit Intel/AMD PC専用 | macOSやARM機にはインストール不可（USB作成元としてはmacOS/Linuxが対応） |

## **12. セキュリティとコンプライアンス**

* **認証**: SSHは公開鍵認証のみ許可（パスワード認証は無効）。T3 CodeはLAN/Tailnet上の接続にペアリングコードを要求する。ローカルコンソール（PC本体のキーボード）からのログインは、`T3OS_PASSWORD_HASH` を設定しない限りロックされている。VNCは8文字の単一パスワードで全画面を開けるため、Tailscale利用時はACLでの制限が推奨される。
* **データ管理**:
  * **ディスク暗号化なし**: 無人再起動を優先しているため、フルディスク暗号化は行われていない。盗難や物理アクセス時にホームディレクトリ内の平文ログイン情報（Claude Code、Codex、GitHub、T3 Code）を読み取られるリスクがある。
  * **USBメモリとシークレット**: 生成したISOやUSBメモリ、`~/.config/t3os/secrets`、`~/t3os/stick/.cache` にはt3os専用のSSHホスト秘密鍵、Wi-Fiパスワード、Tailscale認証キーが含まれる。Tailscaleキーはワンタイム（reusableではない）キーの使用が強く推奨される。
  * **ネットワーク境界**: `nftables` により外部からの新規接続はTCP 22（SSH）とUDP 41641（Tailscale）のみ許可。ただしLAN内やTailnetからはエージェントが起動したWebサーバーへアクセスできる。
  * **テレメトリ**: 初回起動完了時に1回だけ、`ingest.t3.codes` へ個人・マシン識別情報を含まない匿名のインストール完了イベント（`t3os.install_completed`）を送信する。USB作成時に `T3OS_INSTALL_PING=0` または `DO_NOT_TRACK=1` を指定することで完全に無効化できる。
* **準拠規格**: オープンソースの個人・開発者向けスクリプト群であるため、ISO27001、SOC2、GDPR、ISMAP等のエンタープライズ認証は取得していない。公式ドキュメントでも機密情報や個人アカウントを置かないことが大前提として明記されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 基本はヘッドレス運用であり、ユーザーは手元のPCのT3 Code、SSH、または必要時のみVNCビューワー（`t3os` メニューや `Super+A` で各エージェント画面を切り替え）から操作する。インストーラー画面やコンソール表示は静かで洗練されたデザインに整えられており（v0.0.4で起動メッセージも静音化）、メインPCのランディングページ（`t3os.dev`）もシンプルにプロンプトをコピーできる設計になっている。
* **学習コスト**: 導入時は「エージェントにプロンプトを貼るだけ」で進むため初期ハードルは低いが、運用を安定させるにはSSH鍵管理、Tailscale、Linuxの基本運用、`nftables`、ディスク容量・メモリ監視、セキュリティ境界の理解など、ホームラボ・Linuxサーバー管理の基礎知識があると心強い。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **「専用PC・最小権限」を徹底する**: 銀行・メール・メインGitHub権限などを含まない専用機器として運用し、Tailscale認証キーは必ずワンタイムキーを使用する。
  * **バックグラウンドジョブは `systemd-run --user` で起動する**: セッション終了後も動かす開発サーバー等は `nohup` や `&` ではなく `systemd-run --user -d -E PATH --expand-environment=no` を用い、環境変数の欠落や孤児プロセス化を防ぐ。
  * **Webページ検証はヘッドレスChromeを優先する**: 単純なUI確認やスクリーンショットにはPlaywright（`channel: "chrome"`）を使い、仮想画面（`screen_info`）はユーザーによるログイン操作や画面共有が必要な場面に限定する。
  * **大規模ビルド前にリソース制限を確認する**: 複数エージェントがホストを共有するため、`nproc`、`free -h`、`/proc/pressure/{cpu,memory}` およびsystemdスコープの `EffectiveMemoryMax` を確認してから並列度（`-j2` など）を決める。
  * **停電復旧後の自動起動をBIOSで有効にする**: ファームウェア設定で「Restore on AC Power Loss」等を有効にしておくと、停電後も完全無人で復帰できる。
* **陥りやすい罠 (Antipatterns)**:
  * **メインPCや重要データ入りのPCへ誤ってフラッシュする**: インストーラーは対象ディスクを無条件で消去するため、必ず `build` / `flash` のプラン表示で対象ドライブのモデルと容量を確認する。
  * **アップデート目的でUSBインストーラーを再利用する**: USBで起動すると再インストール（全消去）になる。更新は必ず `t3os update` でエージェントに行わせる。
  * **`ufw` を有効化する**: Docker公開ポートを正しく制御できず、`nftables` ルールと二重管理になって通信障害の原因となる。
  * **リモートPython実行時にインラインでSSHに流し込む**: クォートが崩れて `import ...` がImageMagickのスクリーンショットコマンドとして誤爆する恐れがあるため、`ssh host 'python3 -' < script.py` のように標準入力で渡す。
  * **同一PCから作った複数台でSSHホスト鍵を共有したまま運用する**: `T3OS_HOME` を分けないと全PCで同一のホスト鍵が共有されるため、セキュリティ分離が必要な場合は別ディレクトリを使う。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、Hacker News、GitHub Issues / リリース議論、技術メディア解説記事（2026年12月下旬公開の新規OSSのため、G2・Capterra・ITreviewにはレビュー未登録）。
* **総合評価**: レビューサイトの数値スコアはなし（GitHubスター 1,728 / フォーク 128、2026-12-28時点）。
* **ポジティブな評価**:
  * 遊休のミニPCや古いノートPCを、マルチエージェントの仮想画面分離やリモート監視まで整った専用ワーカー機に短時間で変えられる点が高く評価されている（The Unwind AI、Reddit議論）。
  * macOSとLinuxのコマンド差異や `sudo`・権限ダイアログによるトークン浪費・中断を防げる「マシン単位のサンドボックス」思想に共感する声が多い。
  * v0.0.1〜v0.0.8の極めて速い改善ペースと、コミュニティPRが次々にマージされる開発の活発さが注目されている。
* **ネガティブな評価 / 改善要望**:
  * 「Dockerや軽量Linux VM、手動でsudoなしユーザーを作れば同じことができるのでは」という懐疑的・冷静な意見が複数見られる（YouTubeコメント、技術ブログ議論）。
  * ディスク暗号化なし・フル権限 `sudo` という仕様から、暴走したエージェントやプロンプトインジェクションによる被害リスクを強く警告する声が多い。
  * 初期アルファ版ゆえに、ネットワーク探索（`find.sh` / Tailscale IPv4参照）や `t3os-doctor` の誤検知、特定ハードウェアでのドライバ・カーネル差異などの細かな不具合報告がGitHub Issues（オープン94件）に上がっている。
* **特徴的なユースケース**:
  * 自宅に放置していたミニPC（Minisforum等）をt3os専用機としてTailscaleに参加させ、手元のMacBook上のT3 Codeから夜間タスクを並列に投げ続けるホームラボ型AI開発基盤としての活用。

## **16. 直近半年のアップデート情報**

* **2026-12-27**: **v0.0.8（Alpha Release 0.0.8）** — 変更17件中14件がコミュニティ貢献。PNG圧縮レベル最適化（`png:compression-level=1`）と不要ライブラリ削減でスクリーンショットのCPU時間と待機メモリを削減。`t3os-space` のクリーンアップ負荷低減、`AGENTS.md` への `EffectiveMemoryMax` および `--expand-environment=no` の案内追記、`t3os-doctor` の誤検知4件修正、`nvidia` 環境でLinux 7.3に留まる手順の案内、`build.sh` のUbuntuイメージ検証約4倍高速化を実施。
* **2026-12-26**: **v0.0.7（Alpha Release 0.0.7）** — 49件の変更。T3 Codeがエージェントを停止・再起動した際にもChromeやログイン状態ごと仮想画面を30分間保持（最大3画面）する機能を追加。`t3os-desktop-setup` が無効化済みサービスを勝手に再有効化しないよう修正し、ハードウェアウォッチドッグ暴走防止やWi-Fi対応拡大、デスクトップ操作ツールの8件の不具合修正を実施。
* **2026-12-25**: **v0.0.4（Alpha Release 0.0.4）** — 入れ子で起動されたエージェント（例：Claude Code内のCodex）にも専用の仮想画面を割り当てるよう改善。Tailscaleを無効化した場合にネットワークウォッチドッグが勝手に再起動しないよう修正。設定ミスの事前検証強化や起動メッセージの静音化を導入。
* **2026-12-24**: **v0.0.3（Alpha Release 0.0.3）** — 独自systemdサービス内の開発サーバーを孤児プロセスと誤検知する `t3os-doctor` の問題を修正。USB書き込み・Ubuntuインストール中のリアルタイム進捗表示や、`wait.sh` による初回起動追跡を追加。
* **2026-12-23**: **v0.0.2（Alpha Release 0.0.2）** — VNCビューワー未接続時に `Xvnc` が1 FPSへ低下してOpenGL/WebGLアプリが固まる問題を解消するため、`t3os-spaced` がサイレントビューワーを維持して約60 FPSで動作するよう改善。
* **2026-12-23**: **v0.0.1（Alpha Release 0.0.1）** — 初回パブリックアルファ版リリース。Ubuntu 26.04 Server自動インストール、仮想画面分離、MCPサーバー、Tailscale連携、`nftables` ファイアウォール等を提供開始。

(出典: [t3os GitHub Releases](https://github.com/pingdotgg/t3os/releases) / [CHANGELOG.md](https://github.com/pingdotgg/t3os/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | t3os | Docker Sandboxes | AWS Nitro Sandboxes | 手動Ubuntu Server構築 |
|:---:|:---|:---:|:---:|:---:|:---:|
| **実行環境** | 隔離単位 | ◯<br><small>物理PC全体（マシンが境界）</small> | ◎<br><small>使い捨てマイクロVM</small> | ◎<br><small>Firecrackerハードウェア隔離VM</small> | ◯<br><small>OS/ユーザー/VM任意</small> |
| **実行環境** | 並列GUI・仮想画面分離 | ◎<br><small>セッション別X11/VNCを動的生成</small> | △<br><small>主にCLI・コンテナ用途</small> | ×<br><small>ヘッドレス基盤向け</small> | △<br><small>手動でXvfb/VNC構築が必要</small> |
| **エージェント対応** | 導入・設定の自動化 | ◎<br><small>エージェント主導でUSB作成〜更新</small> | ◯<br><small>CLIから即座に起動可能</small> | ◯<br><small>AWSインフラ設定で統合</small> | ×<br><small>スクリプト等を自作</small> |
| **エージェント対応** | 権限摩擦の解消（sudo等） | ◎<br><small>パスワードなしsudo・スリープOFF標準</small> | ◎<br><small>VM内は自由実行可能</small> | ◯<br><small>ポリシー設計次第</small> | ◯<br><small>手動設定すれば可能</small> |
| **セキュリティ** | 暗号化・エンタープライズ適合 | △<br><small>ディスク暗号化なし・専用機前提</small> | ◎<br><small>ホストとの強力な隔離</small> | ◎<br><small>AWSハードウェア隔離・準拠</small> | ◯<br><small>LUKS等を含め自由に設計可</small> |
| **運用・コスト** | 利用コスト | ◎<br><small>完全無料（MIT・手持ちPC活用）</small> | ◎<br><small>無料（Docker利用枠内）</small> | △<br><small>EC2標準料金（クラウド課金）</small> | ◎<br><small>無料（OS・手持ちPC）</small> |
| **非機能要件** | 日本語対応 | △<br><small>日本語表示可・UI/文書は英語のみ</small> | △<br><small>英語中心</small> | ◯<br><small>AWSドキュメントは日本語あり</small> | ◎<br><small>Ubuntuコミュニティ情報が豊富</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **t3os** | 遊休Intel/AMD PCをAIエージェント専用ヘッドレス機化するUbuntu 26.04ベースのOSSスクリプト群 | マシン摩擦ゼロ、セッション別X11/VNCとMCPサーバー標準装備、完全無料、T3 Codeとの緊密な連携 | 初期アルファ版、ディスク暗号化なし、物理PC完全消去が必須、英語のみ | 余っているx86 PCがあり、複数エージェントをGUI/ブラウザ込みで常時並列実行したい場合 |
| **Docker Sandboxes** | AIコーディングエージェント向けに使い捨て可能な軽量マイクロVMを提供する機能 | 同一PC上でホストと強力に隔離しつつ高速起動でき、ディスク消去が不要 | 並列仮想ディスプレイや長期常駐の専用機運用は主目的ではない | 普段使いのメインPC上で、安全かつ手軽にエージェントを隔離実行したい場合 |
| **AWS Nitro Sandboxes** | AWS Nitro SystemとFirecrackerを用いたクラウド上のハードウェア隔離実行環境 | エンタープライズ水準のセキュリティ・コンプライアンス、柔軟なスケール | クラウド課金が必要で、個人開発者のGUI確認用途にはオーバースペック | 法人・本番環境で厳格なマルチテナント隔離とコンプライアンス要件を満たす必要がある場合 |
| **手動Ubuntu Server構築** | 素のUbuntu Serverに自身でSSH・Tailscale・Docker・エージェントを導入するアプローチ | 要件に応じた暗号化・バックアップ・セキュリティ設計が完全に自由 | 仮想画面分離、MCP、カーネル・ドライバ調整、電源管理などをすべて自前保守する必要がある | 既存のLinuxサーバー運用ノウハウがあり、暗号化や独自構成に強くこだわりたい場合 |

## **18. 総評**

* **総合的な評価**:
  * **t3os** は、独自のLinuxカーネルやOSを一から作るのではなく、「**Ubuntu 26.04 Server × エージェント主導プロビジョニング × セッション別仮想画面（X11/VNC）＆軽量MCPサーバー**」という現実的な組み合わせで、自律型AIコーディングエージェントが抱える「マシン側の摩擦」を正面から解決しようとした非常にユニークなOSSプロジェクトです。2026年12月23日の公開からわずか数日でv0.0.8まで到達する開発スピードとコミュニティの熱量も際立っています。一方で、ディスク暗号化なし・フル権限 `sudo`・初期アルファ版という性質上、あくまで「捨ててよい専用PC」で使う割り切りが不可欠です。
* **推奨されるチームやプロジェクト**:
  * 遊休のミニPCや古いIntel/AMDノートPCを所有しており、Claude Code・Codex・T3 Codeを24時間並列で稼働させたい個人開発者や小規模チーム。
  * ブラウザ検証やGUIアプリの操作を伴うタスクを複数エージェントに同時並行で任せたい開発者。
* **選択時のポイント**:
  * **普段使いのPCで安全に隔離したい**なら `Docker Sandboxes`、**クラウド上でエンタープライズ水準の隔離が必要**なら `AWS Nitro Sandboxes`、**暗号化や厳密なサーバー設計を自前管理したい**なら手動のUbuntu Server構築が適しています。**「余っているx86 PCを丸ごとエージェントに明け渡し、最小限の手間で最高の並列実行環境を手に入れたい」**という明確な割り切りができる場合に、t3osは非常に有力な選択肢となります。
