---
title: nanoMuse 調査レポート
tool_name: nanoMuse
tool_reading: ナノミューズ
category: 汎用パーソナルアシスタント
developer: Guangyi Liu / nano-muse コミュニティ
official_site: https://nanomuse.cn/
date: '2026-12-20'
last_updated: '2026-12-20'
tags:
  - AI
  - エージェント
  - オープンソース
  - 自律型
  - 自動化
description: Android・iOS・デスクトップ・Webを横断して単一の記憶と会話で連携する、オープンソース（GPL-3.0-or-later）のパーソナルAIエージェント。画面操作によるアプリ代行、バックグラウンド実行、Sentinelによる承認ゲート、セルフホスト可能なリレーを備える。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - パワーユーザー
    - 個人ユーザー
  latest_highlight: 2026年12月にv1.0.11 Lanternをリリースし、Markdown記憶文書やBYOKプロバイダー設定の暗号化マルチデバイス同期、安全レベル（Cautious / Balanced / Unattended）に対応
  update_frequency: 高
evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 5
      reason: スマホ・PC・Webを単一アカウントで横断連携し、画面操作（Hands）まで統合した独自性の高いオープンソース構成
    - point: 4
      reason: Sentinelによる承認ゲート・環境変数サニタイズ・Vault隔離・3段階安全レベルなど実運用を意識した安全設計
    - point: 4
      reason: 完全OSS（GPL-3.0-or-later）・非営利で、コミュニティ無料枠・31プロバイダーBYOK・セルフホストリレーの柔軟な選択肢
    - point: 4
      reason: 2026年9月公開以降、短期間でv1.0.11まで継続リリースし、arXiv論文公開・AAAI 2027関連研究採択など極めて活発
  minus_points:
    - point: -3
      reason: デスクトップ版（macOS/Windows）は未公証・未署名警告への対応が必要で、一般ユーザーには導入ハードルがある
  summary: Meta Museのオープンソース対抗として設計されたクロスデバイス型パーソナルAIエージェントであり、高い透明性・安全性・セルフホスト性を備える一方、署名・OS別サンドボックスなど発展途上の領域もある。
links:
  github: https://github.com/nano-muse/nanoMuse
  documentation: https://nanomuse.cn/docs/
videos:
  youtube: https://youtu.be/m2NIVfZshpo
  youtube_shorts: https://youtu.be/pF1Xua4UVWw
relationships:
  related_tools:
    - Muse
    - OpenClaw
    - OpenHuman
    - UI-TARS Desktop
    - DeepSeek Harness
---

# **nanoMuse 調査レポート**

## **1. 基本情報**

* **ツール名**: nanoMuse
* **ツールの読み方**: ナノミューズ
* **開発元**: Guangyi Liu / nano-muse コミュニティ（非営利・独立系オープンソースプロジェクト）
* **公式サイト**: [https://nanomuse.cn/](https://nanomuse.cn/)
* **関連リンク**:
  * GitHub: [https://github.com/nano-muse/nanoMuse](https://github.com/nano-muse/nanoMuse)
  * ドキュメント: [https://nanomuse.cn/docs/](https://nanomuse.cn/docs/)
  * Webデモ: [https://demo.nanomuse.dev/](https://demo.nanomuse.dev/)
  * 論文（arXiv）: [https://arxiv.org/abs/2610.08699](https://arxiv.org/abs/2610.08699)
* **カテゴリ**: 汎用パーソナルアシスタント
* **概要**: nanoMuseは、MetaのパーソナルAIエージェント「Muse」に触発されて開発された、オープンソース（GPL-3.0-or-later）のクロスデバイス型パーソナルAIエージェントです。Android・iPhone/iPad・Windows・macOS・Linux・Webブラウザ上で動作し、単一アカウントを通じて会話・記憶・承認を同期しながら、端末のシェルやブラウザ、画面操作（Hands）を使って実タスクを代行します。不可逆な操作の直前には必ず停止して確認を求める安全層「Sentinel」と、セルフホスト可能なリレーサーバーを備え、クラウド依存を抑えた透明性の高い個人用エージェント環境を提供します。

## **2. 目的と主な利用シーン**

* **解決する課題**: パーソナルAIエージェントの実行環境や記憶データが特定ベンダーのクラウドVMに閉じ込められる課題に対し、自分の所有デバイス上で動作し、モデルもリレーも自分で選択・ホストできる低コストかつ透明な代替基盤を提供します。
* **想定利用者**: プライバシーやデータ主権を重視する開発者、パワーユーザー、複数デバイス（スマホ＋PC）をまたいで日常タスクや情報収集を自動化したい個人ユーザー。
* **利用シーン**:
  * 外出先のスマートフォンから `@Mac ...` のように指示を出し、自宅PC上でスクリプト実行やファイル操作・調査タスクを実行し、承認カードだけスマホで返す。
  * APIを持たないモバイルアプリやデスクトップアプリに対し、スクリーンショット認識に基づく画面操作（Hands）で定型操作を代行させ、ログインやCAPTCHAのみ人間が引き継ぐ。
  * 定期実行されるゴール監視や朝のニュースフィード生成をバックグラウンドで動かし、アプリを閉じている間も継続的に情報を収集・整理させる。
  * 飛書（Feishu）・釘釘（DingTalk）・企業微信（WeCom）・Telegramなどのチャットアプリから、自分のエージェントへ直接タスクを依頼する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["スマホやPCからタスクを指示"]
    F["承認カードを確認・許可/拒否"]
    H["完了結果を確認"]
  end
  subgraph Client["nanoMuseエージェント"]
    B["記憶・文脈を含め計画立案"]
    D["Sentinelでリスク判定"]
    G["シェル・ブラウザ・画面を実行"]
  end
  subgraph LLM["LLMプロバイダー"]
    C["推論とツール呼び出しを生成"]
  end
  subgraph Relay["リレーサーバー"]
    E["デバイス間で承認と会話を同期"]
  end
  A --> B
  B --> C
  C --> D
  D -->|"要確認操作"| E
  E --> F
  F -->|"承認・拒否"| E
  E --> G
  G --> H
```

* **代表的な流れ**: ユーザーが端末から指示を出すと、エージェントはMarkdown記憶やゴール情報を組み込んでLLMへ推論を依頼します。生成されたツール呼び出しは必ずSentinelがリスク判定を行い、破壊的操作や外部送信など確認が必要な場合はリレー経由で手元の端末に承認カードを表示し、許可を得た後に実行して結果を返します。

## **3. 主要機能**

* **クロスデバイス実行とタスク委譲**: Android、iOS/iPadOS、macOS、Windows、Linux、Webブラウザで単一アカウントを共有し、メッセージ先頭に `@Mac` のように指定することで別端末のエージェントへタスクを転送できます。
* **画面操作（Hands）**: APIが存在しないアプリに対して、スクリーンショット認識と視覚オペレーター（MemGUI / UI-TARS系譜）を用いてAndroid端末およびデスクトップ画面を直接操作します（iOSはOS制約により非対応）。
* **Sentinel安全ゲートと承認制御**: すべてのツール実行を `safe` / `moderate` / `sensitive` に分類し、削除・送信・決済などの前に承認カードを表示します。承認スコープ（1回のみ／この会話中／24時間／常時など）や、3段階の安全レベル（Cautious / Balanced / Unattended）を切り替え可能です。
* **人間引き継ぎ（Hand-over）**: パスワード入力、二要素認証（2FA）、CAPTCHAなどエージェントが触れるべきでない画面に到達すると、自動的にユーザーへ操作権を渡し、「完了」ボタンで作業を再開します。
* **透明なMarkdown記憶・人格文書**: エージェントの人格（`SOUL.md`）、ユーザー情報（`USER.md`）、記憶（`MEMORY.md`）、識別情報（`IDENTITY.md`）、ルール（`AGENTS.md`）を人間が直接読んで編集できるMarkdownファイルで管理し、`/v1/me/docs` を通じてデバイス間同期します。
* **バックグラウンド実行・ゴール監視**: アプリを閉じた状態でもスケジュールされたゴールや定期ルーチンを継続実行し、朝のフィード生成や公開ソースの更新監視を行います。
* **マルチプロバイダー（BYOK）とOAuth対応**: コミュニティリレーの無料枠に加え、Alibaba Cloud Bailian、OpenRouter、OpenAI、Anthropic Claude、Google Gemini、DeepSeek、Ollama/vLLMなど31プロバイダー以上、およびChatGPT/Claude/Kimiの既存サブスクリプション連携に対応します。
* **MCPサーバーとスキル拡張**: stdio / Streamable HTTP / SSE方式のMCPサーバー接続や、再利用可能なスキル・コーディングCLI（Codex、Claude Code、Cursor等）の呼び出しに対応します。
* **チャットアプリ連携**: 飛書（Feishu）、釘釘（DingTalk）、企業微信（WeCom）、Telegramからエージェントへ応答・操作指示が可能です。
* **カスタムアバター（Avatar Studio）**: テキスト指示から画像・動画生成モデルを用いてエージェント独自の外見・短いアニメーションクリップを生成し、全デバイスで同期できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **ローカルファースト＋軽量リレー型の分散クライアント構成**です。各端末が独立したエージェントランタイムを内蔵しており、Android版はAPK内のproot上のAlpine Linuxでシェル・ブラウザ・MCPを実行します。デスクトップ版はDeepSeek Harnessのプラグインとして動作し、Hands用にPythonランタイムを組み込みます。リレーサーバー（`cloud/`）はアカウント認証、デバイス間のHub通信、会話・Markdown文書・暗号化プロバイダー設定の同期のみを担当し、セルフホストも可能です。
* **主要コンポーネントとデータフロー**:

```mermaid
flowchart TB
  subgraph Devices["ユーザー所有デバイス群"]
    Android["Androidアプリ (Kotlin / Alpine Linux under proot)"]
    Desktop["デスクトップアプリ (DeepSeek Harness + Python)"]
    IOS["iOS/iPadOSアプリ (TestFlight / 画面操作非対応)"]
    Web["Webコンソール (React / TypeScript)"]
  end

  subgraph Core["端末内エージェントコア"]
    Loop["MuseAgent 実行ループ"]
    Sentinel["Sentinel (policy / gate / audit)"]
    Vault["Vault (Fernet暗号化シークレット)"]
    Mem["記憶ストア (SQLite + Markdown文書)"]
    Tools["組み込みツール / MCP / Hands"]
  end

  subgraph Infra["外部・セルフホスト基盤"]
    Relay["nanoMuse Cloud リレー (Python + SQLite)"]
    Providers["LLMプロバイダー (BYOK / 無料枠)"]
  end

  Android --> Loop
  Desktop --> Loop
  IOS --> Loop
  Web --> Loop
  Loop --> Mem
  Loop --> Sentinel
  Sentinel --> Vault
  Sentinel --> Tools
  Loop -->|"推論リクエスト"| Providers
  Android -->|"Hub同期・承認中継"| Relay
  Desktop -->|"Hub同期・承認中継"| Relay
  IOS -->|"Hub同期・承認中継"| Relay
  Web -->|"Hub同期・承認中継"| Relay
```

* **特筆すべき要素技術**:
  * **Android内サンドボックス**: OpenMinis 1.13をベースに、`proot` と Alpine Linux をAPK内部に収めることで端末単体でLinuxシェルやツールチェーンを実行します。
  * **Sentinelとテイント追跡**: `nanomuse/sentinel/gate.py` がツール実行を一元仲介します。プライベートデータを読み取った会話をテイント（汚染）状態として追跡し、未承認ホストへのデータ持ち出しを防止します。また、サブプロセス起動時にはAPIキー等の環境変数を自動的に除去（スクラブ）します。
  * **Vaultプレースホルダー解決**: 認証情報はFernet暗号化されたVaultに保持され、モデルには `{% raw %}{{vault:NAME}}{% endraw %}` のようなプレースホルダーのみを見せます。実行直前にコネクタ経由でのみ復号され、`shell` や `python_execute` への持ち込みは拒否されます。
  * **楽観ロックと決定論的マージ**: v1.0.11の `/v1/me/docs` 同期では `base_rev` による競合検出、シークレット混入拒否、`MEMORY.md` の箇条書き和集合マージを採用しています。
  * **オペレーター連携**: デスクトップのHandsはByteDanceのUI-TARS-desktopのオペレーターを移植しており、モバイル側はMemGUI系の `mobile_use` 方言（999グリッド座標）でGUIを操作します。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * クライアント利用のみの場合: Android 8.0+（arm64）、iPhone/iPad（TestFlight）、macOS 12+（Apple Silicon / Intel）、Windows 10+（x64）、Linux（AppImage / .deb x64・arm64 / tar.gz）、またはモダンブラウザ。
  * セルフホスト（任意）: Docker（Composeプラグイン含む）、`curl`、VPS（1 vCPU / 1 GBメモリ程度から稼働）。
  * アカウント登録: コミュニティリレーの無料枠・デバイス間同期を使う場合はメールまたは中国本土電話番号でサインインが必要（BYOKで単体運用する場合はクラウド依存なし）。
* **インストール/導入**:
  * 各プラットフォームの最新バイナリは [GitHub Releases](https://github.com/nano-muse/nanoMuse/releases/latest) またはミラー（[nanomuse.cn/dl](https://nanomuse.cn/dl/)）からダウンロードします。
  * 自分のリレーサーバーを立てる場合は以下のコマンドを実行します。

  ```bash
  git clone https://github.com/nano-muse/nanoMuse.git && cd nanoMuse
  bash scripts/self-host.sh
  ```

  * ローカルLAN内・TLSなしで試す場合は以下を実行します。

  ```bash
  bash scripts/self-host.sh --local
  ```

* **初期設定**:
  * 初回起動時にサインインするとコミュニティリレーの無料利用枠が付与されます。
  * 自分のAPIキー（BYOK）を使う場合は、アプリの **Settings › Models**（Webコンソールは **Connections**）で `Chat`、`Operating the screen`、`Making pictures`、`Making clips` の4役割にプロバイダーと `<YOUR_API_KEY>` を設定します。
  * セルフホスト時は `scripts/self-host.sh` が対話式にドメイン、Let's Encrypt用メール、認証コード送信方法（`log` / `smtp` / `aliyun`）、上流プロバイダーキー、管理者トークンを `cloud/.env` に生成します。
* **クイックスタート**:
  * インストールせずに挙動を試したい場合は、[demo.nanomuse.dev](https://demo.nanomuse.dev/) にサインインしてシミュレートされたスマホ上でnanoMuseを体験できます。

## **6. 特徴・強み (Pros)**

* **真のクロスデバイス統合**: 単一端末完結型のOpenMinisやクラウドVM中心のMeta Museとは異なり、手元のスマホ・PC・Webが同じ人格と記憶を共有し、相互にタスクや承認をやり取りできる点が際立っています。
* **OSS・非営利・セルフホスト完結**: スマホアプリ、デスクトップアプリ、Webコンソール、リレーサーバーのすべてがGPL-3.0-or-laterで公開されており、ベンダーロックインや突然の有料化リスクを避けて運用できます。
* **防御を前提としたアーキテクチャ**: Sentinelの承認ゲート、3段階の安全レベル、環境変数スクラブ、Vault隔離、テイント追跡、人間への引き継ぎなど、自律GUIエージェント固有の危険性に対する設計が非常に具体的です。
* **記憶の透明性と編集容易性**: ブラックボックスなベクトルDBのみに頼らず、`SOUL.md` / `USER.md` / `MEMORY.md` のような可読なMarkdownファイルとして記憶を保持・同期するため、ユーザーが常に中身を検査・修正できます。
* **学術研究との密接な結びつき**: arXiv論文（arXiv:2610.08699）に加え、MemGUI-Bench（ACM MM 2026）やMobileForge（AAAI 2027採択）などGUIエージェント研究の知見が製品設計へ直接還元されています。

## **7. 弱み・注意点 (Cons)**

* **OS署名・公証の未対応**: macOS版デスクトップアプリは未公証のため初回起動時に右クリック→「開く」が必要で、Windows版もSmartScreenの警告許可が必要です。また、一般向けのApp Store正式配信ではなくiOSはTestFlight経由です。
* **iOSでの画面操作非対応**: OSのセキュリティ制限により、iPhone/iPad単体では他アプリの画面操作（Hands）は利用できず、PCやAndroid端末へのタスク委譲先として振る舞う構成になります。
* **サンドボックスのOS間格差**: Linuxでbubblewrapがない環境やmacOS/Windowsでは、`python_execute` 等の隔離が静的チェック主体となりやすく、権限設計や承認運用の注意が必要です。
* **コミュニティリレーのプライバシー構造**: コミュニティリレーの無料枠を使う場合、上流はBaidu Qianfanであり、同期機能のため会話記録がリレー側に保持されます（*Help improve nanoMuse* がオフなら運営者コンソールから本文は見られない設計ですが、機密情報はBYOK＋セルフホスト推奨）。
* **日本語対応の状況**: READMEの日本語版（`docs/readme/README_ja.md`）や多言語ドキュメントの整備が進んでいますが、コミュニティの主軸は英語・中国語圏（WeChat・Feishuグループ中心）であり、日本国内での事例・日本語レビューはまだ限定的です。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS利用（BYOK）** | 無料（各LLMプロバイダーの実費のみ） | 全機能を制限なしで利用可能。APIキーは自分のデバイス内に保持（オプションでAES-256-GCM暗号化同期） |
| **コミュニティリレー無料枠** | 無料（アカウントあたり初期枠 ¥10 相当） | 開発者負担の無料枠。招待コード経由の新規登録ごとに双方へ ¥5 相当追加。コミュニティメンバーは無制限枠あり |
| **セルフホスト（VPS等）** | ソフト無料（インフラ実費: 月額約$4〜6 / ¥30〜60目安） | 1 vCPU / 1 GB程度のVPSに自前のリレーサーバーを構築し、家族や小規模チームで完全独立運用 |

* **課金体系**: プロジェクト自体は非営利・完全無料（GPL-3.0-or-later）で、課金プランは存在しません。無料枠消費後は各自が契約するLLMプロバイダー（従量課金または既存サブスクリプション）の費用のみ発生します。
* **無料トライアル**: アカウント登録によりコミュニティリレー上で初期のモデル利用枠が付与されるほか、ブラウザ上の [demo.nanomuse.dev](https://demo.nanomuse.dev/) で手軽に試用可能です。

## **9. 導入実績・事例**

* **導入企業**: 2026年9月公開の新規オープンソースプロジェクトであり、企業単位での商用導入事例は公式サイト上で公開されていない。
* **導入事例**: 公開事例なし。ただし、2026年11月のSEE Conf 2026（Ant Group主催）にてシステム構成とアルゴリズムが発表され、Hugging Face Daily Papers #2およびGitHub Trending（Swift部門）1位を獲得するなど、個人開発者・AI研究者を中心に急速に採用・検証が広がっている。2026年12月時点でGitHubスターは約4,700件、フォーク約600件に達している。
* **対象業界**: AI研究開発、ソフトウェア開発、個人の生産性向上・スマートデバイス自動化の分野での利用が中心。

## **10. サポート体制**

* **ドキュメント**: 公式サイトの [nanomuse.cn/docs](https://nanomuse.cn/docs/) およびリポジトリの `docs/` 配下に、導入手順・アーキテクチャ・Sentinel・BYOK・セルフホスト・プライバシーに関する充実したドキュメントが整備されている（英語・中国語中心、READMEは日本語を含む10言語対応）。
* **コミュニティ**: [Discord](https://discord.gg/bkTySmm28X)、[GitHub Issues](https://github.com/nano-muse/nanoMuse/issues) / [Discussions](https://github.com/nano-muse/nanoMuse/discussions)、WeChatグループ、Feishuグループ、Xiaohongshu、X（[@nanoMuse_Agent](https://x.com/nanoMuse_Agent)）が活発に運営されている。
* **公式サポート**: 商用の専任サポート窓口（メール・チャット・電話・SLA等）は提供されていない。バグ報告や機能要望はアプリ内の *Settings → Feedback* からGitHub Issuesへ起票するコミュニティベース運用（対応言語は主に英語・中国語）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: エージェントランタイムはRESTおよびWebSocket API（`/api/bridge/*`、`docs/app.md`）を公開し、リレーサーバーもOpenAI互換エンドポイントや `/v1/me/docs`、`/v1/me/providers`、`/v1/me/media`、`/v1/admin/*` を提供する。また、任意のMCPサーバー（stdio / Streamable HTTP / SSE）を接続してツールを拡張可能。
* **外部サービス連携**:
  * **チャットプラットフォーム**: 飛書（Feishu）、釘釘（DingTalk）、企業微信（WeCom）、Telegram
  * **LLMプロバイダー（31種以上）**: Alibaba Cloud Bailian、OpenRouter、OpenAI、Anthropic Claude、Google Gemini、DeepSeek、Kimi（Moonshot AI）、Zhipu GLM、SiliconFlow、Volcengine Ark（Doubao）、MiniMax、xAI Grok、Groq、Mistral AI、Ollama / LM Studio / vLLM（ローカル）
  * **サブスクリプション連携**: ChatGPT、Claude、Kimiの既存プランでのサインインに対応
  * **検索・運用連携**: DuckDuckGo（デフォルト）、AI/ML API、SpecStream（Web検索）、LogBrew（OAuth連携によるエラーログ・トレース閲覧）
  * **リモートバックアップ**: SMB、WebDAV、SFTP、S3、FTP（パスワード暗号化対応）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Android (Kotlin / arm64)** | ◎ | ファーストクラス対応。APK内にAlpine Linux（proot）と画面操作を統合 | Android 8.0+およびarm64環境が必要 |
| **デスクトップ (macOS / Windows / Linux)** | ◯ | DeepSeek Harnessベースで全主要OSにインストーラー配布（Linux ARM64 `.deb`含む） | macOS未公証・Windows警告の手動許可、Linuxのサンドボックス差に注意 |
| **iOS / iPadOS (Swift)** | ◯ | TestFlightでベータ配信、ブラウザhand-overや同期に対応 | OS制約により画面操作（Hands）は非対応 |
| **MCP / ローカルLLM (Ollama, vLLM)** | ◎ | stdio / HTTP / SSEのMCP接続とローカルOpenAI互換エンドポイントに標準対応 | 画面操作には画像認識（Vision）対応モデルが別途必要 |
| **Docker (セルフホストリレー)** | ◎ | `scripts/self-host.sh` 一発でCaddy（Let's Encrypt）込みのRelayが立ち上がる | 外部公開時はドメインとSMTP/SMS送信設定が必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: リレーへのサインインはメールまたは中国本土電話番号のワンタイムコード認証に対応。v1.0.11ではCloud管理コンソールにマルチ管理者RBAC（`super_admin` / `ops_admin` / `viewer`）と自動不正利用防御（IP/デバイスレート制限、使い捨てドメイン検出、監査ログ）が追加された。決済等の高リスク承認の記憶には端末の画面ロック（生体認証・PIN）を要求する。
* **データ管理**: 会話・記憶・ファイルは原則各デバイス内に保存される。APIキーは端末内保管が基本で、マルチデバイス同期を有効にした場合のみAES-256-GCMで暗号化して `/v1/me/providers` に保存される。Vault内の秘密情報はFernet暗号化され、サブプロセス環境変数からの認証情報除去（スクラブ）およびテイント追跡が行われる。リレー側は `Help improve nanoMuse` がオフの場合、運営者コンソールから生の会話本文やメディアを閲覧しない設計となっている。
* **準拠規格**: 非営利のオープンソースプロジェクトであり、SOC2・ISO27001・ISMAP等の商用第三者認証は取得していない（公式サイト上に取得記載なし）。プライバシー方針の詳細は [docs/privacy.md](https://github.com/nano-muse/nanoMuse/blob/main/docs/privacy.md) および [nanomuse.cn/privacy](https://nanomuse.cn/privacy/) に公開されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 名前やアバター（デフォルトは小さなドラゴン）を持つ「ひとりのエージェント」として全デバイスで統一されたUIを提供する。承認カード、人間引き継ぎ画面、10秒以上の初回トークン待機時の状態表示（"Waiting for the model"等）、モバイルのワイドテーブル全画面表示など、日常利用を意識した細やかなUXが作り込まれている。
* **学習コスト**: バイナリのインストールとサインインのみであれば学習コストは低く、すぐにチャットや簡単なタスクを実行できる。一方で、BYOKで役割別（Chat / Hands / Pictures / Clips）に最適モデルを割り当てる設定や、セルフホストリレーの構築・Docker運用・権限スコープの設計を使いこなすには、中級程度の技術知識が求められる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **プライバシー重視時はBYOK＋セルフホスト**: 機密情報や業務データを含むタスクでは、コミュニティリレーの無料枠ではなく `scripts/self-host.sh` で自前リレーを立て、ローカルLLM（Ollama/vLLM）や契約済み法人向けAPIを組み合わせる。
  * **権限スコープの適切な使い分け**: 普段の操作は *Balanced* モードで運用し、決済や外部送信など不可逆な操作には恒久許可を与えず「1回のみ」または必要最小限の宛先・アプリ単位で許可する。
  * **役割別モデルの最適化**: すべてのタスクに高価なモデルを使わず、日常チャットは軽量高速モデル、画面操作（Hands）は視覚認識精度の高いマルチモーダルモデルと役割別に割り当てる。
  * **Markdown記憶の定期メンテナンス**: `MEMORY.md` や `USER.md`、`SOUL.md` を定期的に確認・編集し、古い前提や不要な指示を整理する。
* **陥りやすい罠 (Antipatterns)**:
  * **Unattendedモードの無自覚な常用**: 新規Androidインストールでは利便性のために *Unattended* が初期値となっている場合があるため、リスク許容度に応じて *Balanced* や *Cautious* への変更を検討する。
  * **プロバイダー制限の見落とし**: 画像・動画生成非対応のプロバイダーを設定したままアバター生成を実行しようとすると利用不可となる（Bailian以外のクリップ生成は未対応）。
  * **認証情報のIssue貼り付けやチャット入力**: 支払い用ログイン情報やAPIキーをIssueや通常のチャットログにそのまま貼り付けることは避け、Vault機能や人間引き継ぎ（Hand-over）を活用する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Hacker News（Show HN等の議論）、Reddit、GitHub（Issues / Discussions / Stars推移）。※G2、Capterra、ITreviewにレビューの登録なし。
* **総合評価**: 商用レビューサイトのスコアは未登録。GitHubでは2026年9月の公開から約3ヶ月で4,700スター超・600フォーク超を獲得し、Hugging Face Daily Papers #2およびGitHub Trending（Swift部門）1位に選出されるなど高い関心を集めている。
* **ポジティブな評価**:
  * 「MetaのMuseのようなクローズドなクロスデバイスエージェントに対し、セルフホスト可能で透明なOSSの選択肢を示した点が画期的」（Reddit / Hugging Face論文コメント要約）。
  * 「ブラックボックスなベクトル記憶ではなく、人間が読めて編集できるMarkdownファイルに記憶を保存する設計が信頼しやすい」（arXiv論文・コミュニティ反応要約）。
  * 「Sentinelによる承認ゲートとスコープ付き許可（1回／セッション／期限付き）により、自律操作時の安心感が従来のGUIエージェントより高い」（コミュニティ議論要約）。
* **ネガティブな評価 / 改善要望**:
  * 「OSローカルでの実行権限を与える以上、特にLinuxなどデフォルトのサンドボックスが緩い環境での安全性確保には慎重な評価が必要」（Hacker News議論要約）。
  * 「macOS/Windowsインストーラーが未公証・未署名警告付きのため、非技術者への配布や導入にはハードルが残る」（GitHub運用状況より）。
  * 「iPhone/iPad単体では画面操作（Hands）が使えない点や、アバターの動画クリップ生成が実質Bailianに限られる点に制約がある」（ドキュメント・ユーザー指摘より）。
* **特徴的なユースケース**:
  * スマホから自宅PCへ `@Mac` でタスクを委譲し、外出先から承認カードだけでリモート作業を完了させる使い方。
  * 家族や小規模チーム向けに月額数ドルの安価なVPSへ自前リレーを構築し、全員でプライベートなエージェント基盤を共有する運用。

## **16. 直近半年のアップデート情報**

* **2026-12-10**: **v1.0.11 · Lantern** リリース。Markdown記憶文書（`SOUL.md` / `USER.md` / `MEMORY.md` / `IDENTITY.md` / `AGENTS.md`）の `/v1/me/docs` マルチデバイス同期、BYOK・カスタムAPIプロバイダー設定のAES-256-GCM暗号化同期（`/v1/me/providers`）、会話履歴の上限撤廃、安全レベル（Cautious / Balanced / Unattended）、iOSブラウザ `hand_over`、Linux ARM64 `.deb` パッケージ、Cloud管理コンソールのマルチ管理者RBAC・不正利用防御を追加。
* **2026-11-25**: **v1.0.10 · Bridge** リリース（2026-12-07にAndroidビルド54を差し替え更新し、Unattended承認スコープの引き継ぎを修正）。
* **2026-10-29**: **v1.0.9 · Tiller** および **v1.0.8 · Crew** リリース。デバイス間での承認カード中継（PCの定期タスク承認をスマホで実行）、タスク予算管理とメモリ全件検索、キュー順位と初回トークン待ち状態の表示、サインイン時のデスクトップ起動不具合修正を実施。
* **2026-10-25**: **v1.0.7 · Logbook** リリース。全デバイスで共通の会話履歴（スクリーンショット含む）を参照可能にするリレー記録機能、アバター動画クリップのデバイス間共有、各アプリの *Data controls*（ワンタップ削除）を追加。
* **2026-10-24**: **v1.0.6 · Beacon** リリース。再起動時に中断したタスクの自動継続、サインイン時のセキュリティ強化、Feedのいいね記事閲覧対応などを実施。
* **2026-10-13**: **v1.0.5 · Lookout** リリース。バックグラウンドでのデイリーフィード生成、Android承認カードの画面適合改善、Windowsデスクトップの自動アップデート対応、リレー管理コンソールの検索機能を追加。
* **2026-10-09**: **v1.0.0 · Keel** リリース。スマホ・デスクトップ・Webを横断する初のv1.0メジャーリリースを達成。
* **2026-09-25**: Android版nanoMuseをGPL-3.0-or-laterでオープンソース公開。

(出典: [GitHub Releases](https://github.com/nano-muse/nanoMuse/releases) / [CHANGELOG.md](https://github.com/nano-muse/nanoMuse/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | nanoMuse | Muse | OpenClaw | OpenHuman | UI-TARS Desktop |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本形態** | OSS / セルフホスト | ◎<br><small>GPL-3.0、リレー含め全公開</small> | ×<br><small>プロプライエタリ</small> | ◎<br><small>完全ローカル動作OSS</small> | ◎<br><small>OSSデスクトップアプリ</small> | ◎<br><small>Apache 2.0、ローカル対応</small> |
| **実行範囲** | クロスデバイス連携 | ◎<br><small>Android/iOS/PC/Webを単一IDで連携</small> | ◎<br><small>SNS・専用端末Charm含め連携</small> | ◯<br><small>チャット経由で遠隔操作</small> | △<br><small>デスクトップ中心</small> | ×<br><small>PC単体中心</small> |
| **操作能力** | GUI画面操作（Hands） | ◎<br><small>Android・PC画面に対応</small> | ◯<br><small>クラウドVM内ブラウザ中心</small> | ◯<br><small>ブラウザ・システム操作</small> | △<br><small>API/サービス連携重視</small> | ◎<br><small>VLM＋アクセシビリティ高精度</small> |
| **安全性** | 承認ゲート・隔離 | ◎<br><small>Sentinel・3段階安全レベル・Vault</small> | ◎<br><small>独立VM・Sentinel・Stripe決済</small> | ◯<br><small>ローカル完結</small> | ◯<br><small>ローカル保持</small> | ◯<br><small>ローカル実行</small> |
| **記憶管理** | 記憶の透明性 | ◎<br><small>可読Markdown＋同期</small> | △<br><small>クラウド側で管理</small> | ◯<br><small>ローカル保持</small> | ◎<br><small>SQLite＋Obsidian形式</small> | ×<br><small>長期個人記憶は主用途外</small> |
| **導入容易性** | 一般向け導入のしやすさ | △<br><small>未公証アプリ・TestFlight</small> | ◎<br><small>商用サービス・すぐ利用可</small> | △<br><small>技術的セットアップが必要</small> | ◯<br><small>洗練されたGUIインストーラー</small> | △<br><small>環境構築知識が必要</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>日本語READMEあり、多言語UI</small> | ◯<br><small>自然言語で日本語利用可</small> | △<br><small>英語ドキュメント中心</small> | △<br><small>英語中心</small> | △<br><small>英語・中国語中心</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **nanoMuse** | クロスデバイス型OSSパーソナルエージェント | スマホ〜PC〜Webの一体運用、Sentinel、Markdown記憶同期、セルフホストリレー | OS未公証警告、iOS画面操作非対応、商用サポートなし | 自分の全デバイスとデータを手元で管理しつつ、Muse級の自律体験をOSSで構築したい場合 |
| **Muse** | Meta提供の商用パーソナルAIエージェント | 独立VM・Stripe決済・専用端末「Muse Charm」など完成度と安全性が高い | クローズドソースでデータ・モデル選択の自由度が低い | 導入の手間を避け、商用の堅牢なサポートと決済・電話代行機能を利用したい場合 |
| **OpenClaw** | ローカル動作のチャット連動型エージェント | 豊富なチャット連携（WhatsApp/Telegram/Discord等）と高い柔軟性 | 初期セットアップの技術的ハードルが高め | 既存チャットアプリを起点に、パワーユーザー向けに高度なシステム自動化を組みたい場合 |
| **OpenHuman** | 記憶と外部連携重視のデスクトップエージェント | 118以上のサービス連携、Obsidian互換Memory Tree、トークン節約機能 | モバイル画面操作やクロスデバイス委譲は主対象外 | PC上のSaaSデータやナレッジを横断的に収集・記憶させたい場合 |
| **UI-TARS Desktop** | ByteDance製のGUI操作特化OSSエージェント | VLMとアクセシビリティツリー併用による高精度なPC画面操作 | パーソナル記憶やスマホ連携・リレー基盤は備えない | 特定PC上のGUI操作自動化に集中し、高い操作精度を求めたい場合 |

## **18. 総評**

* **総合的な評価**:
  * nanoMuseは、2026年秋に急浮上した「クロスデバイス型パーソナルAIエージェント」領域における有力なオープンソースプロジェクトです。単なるチャットラッパーや単体CLIエージェントにとどまらず、スマホ・PC・Webの一体同期、API不要のGUI操作（Hands）、Sentinelによる多層安全制御、人間が読めるMarkdown記憶、セルフホスト可能な軽量リレーまでを一つのリポジトリに収めている点が極めて高く評価できます。一方で、デスクトップアプリの未公証警告やiOSの画面操作制限、商用サポート不在など、成熟途上のOSSならではの割り切りも必要です。
* **推奨されるチームやプロジェクト**:
  * クラウドベンダーに依存しない個人用AIエージェント環境を検証したい開発者・AI研究者。
  * 家族や小規模チーム向けに、安価なVPSで完全プライベートなリレーとBYOK運用を構築したい技術志向のユーザー。
  * GUIエージェントの安全性設計（承認ゲート、テイント追跡、人間引き継ぎ）やクロスデバイス連携を自社プロダクト開発の参考にしたいエンジニアリングチーム。
* **選択時のポイント**:
  * **「導入の手軽さ・商用決済・電話代行」**を重視するなら [Muse](https://muse.ai/)、**「PC上の多数のSaaS連携と記憶整理」**なら OpenHuman、**「PC単体の高精度GUI自動化」**なら UI-TARS Desktop が適しています。
  * **「スマホとPCをまたぐ画面操作・承認連携・透明なMarkdown記憶・セルフホストによるデータ主権」**のすべてをオープンソースで手に入れたい場合、nanoMuseは第一候補として検討に値します。
