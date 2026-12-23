---
title: NOCA 調査レポート
tool_name: NOCA
tool_reading: ノカ / エヌオーシーエー
category: デスクトップ/GUIエージェント
developer: NVIDIA
official_site: https://docs.nvidia.com/noca/docs/overview
date: '2026-12-23'
last_updated: '2026-12-23'
tags:
  - AI
  - エージェント
  - オープンソース
  - 自動化
  - 開発者ツール
description: 隔離されたターゲットマシンのデスクトップ・ブラウザ・ターミナルを、OpenShellサンドボックスと決定論的なセキュリティ制御下で安全に操作するNVIDIA製OSSのComputer-Useエージェントフレームワーク。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AI研究者
    - AIエージェント開発者
    - セキュリティエンジニア
  latest_highlight: 2026年12月にv0.0.1正式公開・v0.0.2-dev-v1プレリリースを公開し、OpenShell v0.1.4統合・5つの安全制御・OSWorld 1.0 (88.1%) ベンチマーク結果を公表
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: モデルと実行権限を分離する5つのセキュリティ制御（観察バインド・承認ゲート・証拠ベース完了判定・OpenShellサンドボックス）を備え、Computer-Useエージェントの安全設計で先駆的
    - point: 5
      reason: OSWorld 1.0で88.1%（部分点含む90.8%）、WebArena-Verifiedで76.4%など高いベンチマーク実績を公表し、BYOM対応で特定モデルに非依存
    - point: 4
      reason: Apache 2.0のOSSであり、Go製CLI・Python製ネイティブエージェント・HTTPSコントローラー・MCP/OAuth中継・NeMo Guardrails連携まで包括的に提供
    - point: 3
      reason: 2026年12月にv0.0.1およびv0.0.2-dev-v1を連続リリースし、開発・改善が極めて活発
  minus_points:
    - point: -3
      reason: 実験的研究ツールキット（v0.0.1系）であり、Docker・Cosign・Multipass・OS資格情報ストア等の環境構築と学習コストが高い
    - point: -2
      reason: UI・公式ドキュメント・サポートが英語中心であり、日本語での解説やコミュニティ情報が少ない
    - point: -1
      reason: モデル重みを同梱しておらず、利用者が自前のモデルエンドポイントやAPIキーを別途準備・課金管理する必要がある
  summary: 分離されたサンドボックスと決定論的安全制御によりComputer-Useエージェントの実行リスクを抑えつつ、高いタスク遂行能力と監査性を両立する先進的OSS研究基盤。
links:
  github: https://github.com/NVIDIA/NOCA
  documentation: https://docs.nvidia.com/noca/docs/overview
videos:
  youtube: https://youtu.be/PhBpNNE0aYk
  youtube_shorts: https://youtu.be/sBOi7gRD35Q
relationships:
  related_tools:
    - NemoClaw
    - Cua Driver
    - UI-TARS Desktop
    - Computer use（Gemini）
    - agent-desktop
---

# **NOCA 調査レポート**

## **1. 基本情報**

* **ツール名**: NOCA（正式名称: NVIDIA-Labs Open Computer Agent）
* **ツールの読み方**: ノカ / エヌオーシーエー
* **開発元**: NVIDIA（NVIDIA-Labs / NVIDIA Research）
* **公式サイト**: [https://docs.nvidia.com/noca/docs/overview](https://docs.nvidia.com/noca/docs/overview)
* **関連リンク**:
  * GitHub: [https://github.com/NVIDIA/NOCA](https://github.com/NVIDIA/NOCA)
  * ドキュメント: [https://docs.nvidia.com/noca/docs/overview](https://docs.nvidia.com/noca/docs/overview)
  * 論文（arXiv）: [https://arxiv.org/abs/2612.29645](https://arxiv.org/abs/2612.29645)
  * 公式ブログ: [Five Controls Help Keep Computer-Use Agents Within Scope](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)
  * レビューサイト: G2、Capterra、ITreviewへの単体登録なし（2026年12月公開のOSS研究ツールキットのため、Redditや開発者コミュニティ上で評価されている）
* **カテゴリ**: デスクトップ/GUIエージェント
* **概要**: NOCA（NVIDIA-Labs Open Computer Agent）は、隔離されたターゲットマシン上のデスクトップアプリ、ブラウザ、ターミナルをAIエージェントに操作させるためのオープンソース（Apache 2.0）実験ツールキットである。「モデルは提案のみを行い、実行権限は決定論的コードが握る」という設計思想のもと、NVIDIA OpenShellサンドボックスと5つの安全制御によってComputer-Useエージェントの挙動・承認・監査を厳格に管理できる。2026年12月時点でGitHubスター約8,541、フォーク766を集めている。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 画面やWebページ、メールを読む自律型Computer-Useエージェントが、ハルシネーションや間接的プロンプトインジェクション等によって意図しない破壊的操作や情報漏洩を起こすセキュリティリスク。
  * エージェント本体と操作対象マシンが同一環境で動くことによる権限分離・認証情報保護の難しさ。
  * ベンチマーク評価や失敗分析の際に、計画・実行・承認・画面状態の再現可能な監査証跡（トレース）が不足する問題。
* **想定利用者**:
  * AI安全性・エージェントセキュリティを研究する研究者。
  * デスクトップ・ブラウザ・CLIをまたぐ自律型エージェントを構築・評価するAIエンジニア。
  * サンドボックスポリシー、資格情報分離、MCP連携を検証するセキュリティエンジニア・自動化基盤担当者。
* **利用シーン**:
  * **安全なComputer-Use研究・ベンチマーク**: 複数のVMとサンドボックスを1つのターミナルから並列制御し、OSWorld・WebArena-Verified・MyPCBench等でモデル構成（Planner / Executor / Assessor）を比較評価する。
  * **複数デスクトップの並列自動化実験**: 8台のVMと8つのサンドボックスを並列稼働させ、画像編集・CAD再構築・LaTeX共同編集・回路基板修正などの複合ワークフローを検証する。
  * **権限承認・ガードレール検証**: 破壊的操作に対する都度承認（Exact-call approvals）、古い画面状態での誤クリック防止（Stale screen protection）、NeMo Guardrailsによる入力チェックの効果を実環境で検証する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー（オペレーター）"]
    A["CLIでタスク開始・プロンプト入力"]
    F["承認応答・結果および監査ログ確認"]
  end
  subgraph HostCLI["NOCA CLI・ルーター"]
    B["OpenShell管理・推論ルーティング"]
  end
  subgraph AgentSandbox["エージェント（OpenShell内）"]
    C["計画立案とツール操作の提案"]
    E["証拠に基づく完了判定（Assessor）"]
  end
  subgraph TargetVM["ターゲットVM（隔離環境）"]
    D["画面・ブラウザ・端末サービス実行"]
  end
  A --> B
  B --> C
  C -->|"承認検証・状態照合後"| D
  D -->|"観察結果・証跡を返却"| E
  E --> F
```

* **代表的な流れ**: ユーザーがGo製NOCA CLIからタスクを開始すると、OpenShell上の隔離サンドボックス内で動作するPython製エージェント（`noca-agent`）が推論ルーター経由でモデルに問い合わせて計画と操作を提案する。操作は決定論的な承認・画面状態検証を経たうえでターゲットVMのHTTPSコントローラー（ポート8000〜8002）で実行され、観察証跡に基づくAssessorの検証を通過したタスクのみが完了状態として記録される。

## **3. 主要機能**

* **分離された3層アーキテクチャと並列実行**: オペレーターホスト上のGo製CLI、OpenShellサンドボックス内のPython製エージェント（Pydantic AI基盤）、ターゲットマシン上のHTTPSコントローラーを物理的・論理的に分離し、複数VM・複数サンドボックスの並列タスク実行に対応する。
* **5つの決定論的セキュリティ制御**: モデルを信頼境界に置かず、(1) 権限の分離（Separation of Authority）、(2) 観察バインド操作（Observation-bound Actions）、(3) リプレイではなく状態照合（Reconciliation instead of Replay）、(4) 正確な呼び出し単位の承認（Exact-call Approvals）、(5) 証拠ベースの完了判定（Evidence-gated Completion）の5制御をコードレベルで強制する。
* **3種類の操作プロファイル（`computer_use` / `browser_use` / `terminal_use`）**: ステップごとに利用可能なツールセットを分離。`computer_use` はスクリーンショット・ズーム・マウス/キーボード・アクセシビリティ情報、`browser_use` はブラウザセッション・フォーム・タブ操作、`terminal_use` は永続シェルやファイル転送を担当する。
* **Planner / Executors / Assessor による役割分離オーケストレーション**: 単一のSQLiteバックエンドを持つOrchestratorがタスク状態を独占管理し、Plannerが型付き計画を提案、Executorが各ステップを実行、ツールを持たないAssessorが証跡のみから完了可否を判定する。
* **BYOM（Bring Your Own Model）とNOCA Model Router**: モデル重みを同梱せず、OpenAI互換エンドポイントやNVIDIA APIカタログ（`https://integrate.api.nvidia.com`）など複数プロバイダーを接続可能。`noca/planning`・`noca/general`・`noca/parser` といった用途別エイリアスでモデルを切り替えられる。
* **古い画面状態での誤操作防止（Stale Screen Protection）**: `computer_use` の全操作は直前にモデルが観察した画面状態ID（`state_id`）に紐付けられており、画面が予期せず変化していた場合はクリックや入力を拒否する。
* **人間介在・一時停止・再開・再計画（Human-in-the-Loop）**: 承認待ちや追加質問発生時にタスクを安全な状態で永続一時停止（`awaiting_input`）し、プロセス終了後でも `respond`・`resume`・`replan` で復元・継続できる。
* **MCPサーバー連携とホスト側OAuth認証中継**: Streamable HTTP・SSE・stdio形式のMCPサーバーを登録でき、OAuth（PKCE）や認証ヘッダーの資格情報はCLIホスト側で保持・暗号化中継されるため、サンドボックス内に秘密情報を持ち込まない。
* **NeMo Guardrailsによる入力プリフライト検査**: オプションでホストループバック上にNeMo Guardrailsコンテナを立ち上げ、推論プロバイダー転送前に `/v1/checks` でユーザーテキストの安全性チェック（ブロック時はHTTP 403、検査失敗時はHTTP 503のフェイルクローズ動作）を実施できる。
* **Liteモード（モデルなし直接操作）**: `noca task session` / `noca task view` / `noca task send` を用い、LLMを介さずにターゲットサービスのスクリーンショット取得やAPI呼び出しを直接検証できる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **オペレーターホスト + OpenShell隔離サンドボックス + 分離ターゲットVM**の3層構成。エージェントが動くコンテナ（サンドボックス）と実際に操作されるデスクトップ（ターゲットVM）を分離し、両者の間をHTTPSコントローラーAPIとNOCA Model Routerで仲介する。

```mermaid
flowchart LR
    subgraph Host["オペレーターホスト"]
        CLI["noca CLI (Go / Cobra)"]
        Router["NOCA Model Router"]
        Guard["NeMo Guardrails (任意 / 127.0.0.1:8000)"]
        Vault["OS資格情報ストア (Secret Service / systemd-creds)"]
        MCPRelay["MCP中継・OAuth管理"]
    end

    subgraph Sandbox["OpenShell v0.1.4 サンドボックス"]
        Agent["noca-agent (Python / Pydantic AI)"]
        Orch["Orchestrator (状態管理)"]
        Store[("SQLite + 証跡アーティファクト")]
        Roles["Planner / Executors / Assessor"]
    end

    subgraph Target["ターゲットマシン (Multipass / BYOVM)"]
        Comp["Computer Service (:8000)"]
        Brow["Browser Service (:8001)"]
        Term["Terminal Service (:8002)"]
    end

    Models[["外部・ローカル推論API"]]
    MCP[["外部MCPサーバー"]]

    CLI -->|"openshell sandbox exec"| Agent
    CLI <--> Vault
    Agent --> Orch
    Orch <--> Store
    Orch --> Roles
    Roles -->|"推論要求"| Router
    Router -->|"入力検査 (任意)"| Guard
    Router --> Models
    Roles -->|"HTTPS API"| Comp
    Roles -->|"HTTPS API"| Brow
    Roles -->|"HTTPS API"| Term
    Roles -->|"中継経由"| MCPRelay
    MCPRelay --> MCP
```

* **主要コンポーネントとデータフロー**:
  * **NOCA CLI（Go / Cobra）**: `noca gateway`、`noca router`、`noca vm`、`noca sandbox`、`noca task`、`noca mcp`、`noca guardrail`、`noca credentials` のサブコマンド群を提供。OpenShell v0.1.4ゲートウェイのライフサイクルをマニフェスト（schema 1）で厳格に管理し、TLS/mTLSおよびファイルベースのJWT署名鍵で所有境界を検証する。
  * **NOCA Agent（Python / Pydantic AI）**: 実行イベント・計画・ステップ結果・トークン使用量・承認リクエストをローカルSQLiteデータベースに永続化する。大容量スクリーンショット等のアーティファクトは個別ファイルに保存され、プロセス出力は `agent.log` に分離される。
  * **ターゲットコントローラー（HTTPS :8000〜8002）**: ターゲットマシン（Ubuntu 24.04等のMultipass VMまたは既存X11デスクトップのBYOVM）上で稼働する3つの独立したHTTPSサービス。`computer`（ポート8000）は観察状態にバインドされたGUI操作、`browser`（ポート8001）はセッションID単位のブラウザ操作、`terminal`（ポート8002）は永続シェル操作を提供する。
* **特筆すべき要素技術**:
  * **OpenShell v0.1.4**: ファイルシステムおよびネットワークアクセスをポリシー制御するサンドボックス基盤。`sandbox create --output json` でReady遷移を待機し、ダイジェスト固定されたスーパーバイザイメージを使用する。
  * **状態機械によるタスク制御**: `planning` → `running` → `pausing` → `paused` / `awaiting_input` → `succeeded` / `failed` / `stopped` の厳密な遷移ルールをSQLiteストアが強制し、クラッシュ時は `interrupted` へ移行して再承認を要求する。
  * **Cosign署名検証**: ターゲットコントローラーやエージェントイメージの配布・検証にCosignを利用し、改ざん防止を図っている。
  * **資格情報リファレンス（`ncu1:`形式）**: LinuxではSecret Serviceまたは `systemd-creds` をバックエンドとし、設定ファイルには秘密情報そのものではなく非機密の参照ID（`ncu1:<namespace>:<family>:<hash>:<generation>`）のみを保存する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **対応OS**: macOS（Apple Silicon）、Linux（amd64 / arm64）、Windows（WSL2上のUbuntu + 既存のSSHアクセス可能なX11デスクトップ）。
  * **必須ツール**: Docker Engine（macOSではColima）、Cosign、Multipass（macOS/LinuxでVM自動作成する場合）、`lsof`・`curl`・`tar`・`sha256sum`。
  * **モデル・アカウント**: モデル重みは非同梱。NVIDIA APIカタログ（`build.nvidia.com`）やOpenAI互換APIのキー、およびChat Completions・強制ツール呼び出し対応の計画用モデル・画像入力対応の汎用モデルが必要。
* **インストール/導入**:

  ```bash
  # リリースバージョンを指定してCLIをインストール（例: v0.0.1）
  NOCA_TAG=v0.0.1
  curl -fsSL "https://github.com/NVIDIA/NOCA/releases/download/$NOCA_TAG/install.sh" | NOCA_INSTALL_VERSION="$NOCA_TAG" sh
  export PATH="$HOME/.local/bin:$PATH"
  noca version
  ```

* **初期設定**:
  * **資格情報バックエンド設定（Linux / WSL2のみ）**:

    ```bash
    noca credentials configure --backend secret-service
    noca credentials doctor
    # ヘッドレスLinux環境で systemd-creds --user が使える場合:
    # noca credentials configure --backend systemd
    ```

  * **OpenShellゲートウェイ起動**:

    ```bash
    noca gateway start
    noca gateway status
    ```

  * **モデルプロバイダーとルートの設定（APIキーは環境変数参照で指定）**:

    ```bash
    read -r -s -p 'NVIDIA API key: ' NVIDIA_API_KEY
    export NVIDIA_API_KEY
    noca router provider create --name docs-nvidia --type nvidia \
      --base-url https://integrate.api.nvidia.com --from-existing
    noca router route add --alias noca/planning --provider docs-nvidia \
      --model "$PLANNING_MODEL" --timeout 600
    noca router route add --alias noca/general --provider docs-nvidia \
      --model "$GENERAL_MODEL" --timeout 600
    noca router start
    ```

* **クイックスタート**:

  ```bash
  # Ubuntu 24.04デスクトップVMを作成（macOS/Linux）
  noca vm create --service-tag "$NOCA_TAG"
  noca vm list

  # ターゲットVMとサンドボックスに対して最初のタスクを実行
  noca task start <TARGET_VM> --task-id hello-noca --query "Describe what you see on the desktop."
  noca task status <TARGET_VM> --task-id hello-noca
  noca task result <TARGET_VM> --task-id hello-noca
  ```

## **6. 特徴・強み (Pros)**

* **モデルを信用しない5層の決定論的安全制御**: プロンプトによる自己抑制に頼らず、観察バインド・承認ゲート・証拠ベース完了判定・OpenShellサンドボックスをコードレベルで強制する点は、Computer-Useエージェント分野でも際立った強みである。
* **高いベンチマーク実績（公開値）**: 公式サイト・READMEでOSWorld 1.0 **88.1%（部分点含む90.8%）**、OSWorld 2.1 **44.4%（部分点含む83.0%）**、WebArena-Verified **76.4%**、MyPCBench **63.6%**（いずれもClaude Opus 5.5 / 4.8等を使用）という高いスコアを報告している。
* **資格情報分離とホスト側MCP中継**: OSネイティブの資格情報ストア（Secret Service / `systemd-creds`）やホスト側MCP OAuth中継により、サンドボックス内のエージェントに生のAPIキーやOAuthトークンを露出させにくい。
* **ベンダーロックインのないBYOM設計**: OpenAI互換エンドポイントやNVIDIA APIカタログ、オープンウェイトモデル互換対応など、Planner・Executor・Parserを柔軟に差し替えて比較研究できる。
* **監査性と復元力の高さ**: SQLiteストアによる状態遷移管理、タスク単位の `events` / `logs` / 証跡保存、クラッシュ時の `interrupted` 遷移と再承認要求により、長時間タスクの調査・再現が容易である。

## **7. 弱み・注意点 (Cons)**

* **実験的研究ツールキット段階（v0.0.1系）**: 一般向けの完成品デスクトップアプリではなく、NVIDIA自身も「experimental toolkit for researchers」と位置づけている。仕様変更や前提環境（OpenShell v0.1.4固定など）の制約が大きい。
* **セットアップ・学習コストの高さ**: Docker/Colima、Cosign、Multipass、systemdユーザーマネージャー、OS資格情報ストアなど複数の依存コンポーネントを組み合わせる必要があり、非技術者や手軽な導入を求めるユーザーにはハードルが高い。
* **ターゲットアカウント権限の継承リスク**: サンドボックスでエージェント本体を隔離しても、ターゲットVM側ではコントローラーがターゲットユーザーのセッション権限で操作するため、VMのネットワーク・アカウント分離と承認設定が不可欠となる。
* **日本語対応の不足**: 公式ドキュメント・CLIメッセージ・エラー表示・サポートはいずれも英語のみであり、日本語UIや日本語ドキュメントは提供されていない。
* **モデルコストと準備負担**: モデル重みは同梱されないため、外部APIの利用料やローカル推論サーバーの計算資源を別途用意する必要がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS版（Apache 2.0）** | 無料 | NOCA本体（Go CLI・Pythonエージェント・VMコントローラー・ドキュメント）の全機能を無償で利用・改変可能。商用・研究利用可 |
| **外部モデルAPI / 推論環境** | 従量課金（各社規定） | モデル重み非同梱のため、NVIDIA APIカタログやOpenAI互換API等の利用料は利用者負担 |
| **NeMo Guardrails安全性モデル** | 従量課金（任意） | 入力プリフライト検査を有効化する場合、別途指定した安全性モデルのAPI費用が発生 |

* **課金体系**: NOCA本体はApache 2.0ライセンスの完全無料OSS。課金は利用者が接続する外部LLM/VLMプロバイダーおよびVMホスティング環境にのみ発生する。
* **無料トライアル**: 該当なし（OSSとして常時無償で入手・利用可能）。

## **9. 導入実績・事例**

* **導入企業**: 2026年12月にリリースされた実験的OSS研究ツールキットであるため、商用企業での大規模導入事例は公式サイト上で公開されていない。ただし、NVIDIA Research内部およびOSWorld・WebArena-Verified・MyPCBench・WeaveBench等のベンチマーク評価基盤での利用実績が公開されている。
* **導入事例（公式デモ・検証例）**:
  * **写真撮影地の特定**: 街並み写真1枚から看板を読み取り、Google Street Viewで照合して座標を特定。
  * **複数区間の鉄道予約**: 日程・乗り換え・予算制約に従い予約サイト上で2名分の旅程を計画。
  * **動画からの3D CAD再構築**: CAD操作の参照動画を観察し、SolveSpaceで3Dパーツを再現・保存。
  * **Overleaf共同編集コメント解消**: 他著者が編集中である共有LaTeXプロジェクト内のレビューコメントを順次処理。
  * **KiCad回路基板の修正**: 心拍モニター基板に不足しているアナログフロントエンドチップを追加し、回路図配線と基板パターン配線を実施。
* **対象業界**: AI研究機関、大学・企業のセキュリティ研究チーム、Autonomous Agent / RPA開発チーム。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメントサイト（[docs.nvidia.com/noca](https://docs.nvidia.com/noca/docs/overview)）、Quick Start、CLIリファレンス、アーキテクチャ解説、Agent設計ドキュメント、MCP・資格情報・Guardrails個別ガイドが非常に充実している（すべて英語）。
* **コミュニティ**: バグ報告・機能要望は [GitHub Issues](https://github.com/NVIDIA/NOCA/issues) で受け付けており、`SUPPORT.md`・`CONTRIBUTING.md`・`GOVERNANCE.md`・`MAINTAINERS.md` が整備されている。2026年12月時点では専用Discord/Slackの案内はREADMEに記載されていない。
* **公式サポート**: 一般向けの有償SLAサポートは公開されていない。セキュリティ脆弱性の報告はGitHub IssuesではなくNVIDIA PSIRT（`psirt@nvidia.com` および公式脆弱性報告フォーム）経由のプライベート開示が必須とされている（バグバウンティは非実施）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**:
  * CLI自体に一般的なストリーミングstdoutイベントAPIはなく、タスク参照系コマンドが構造化JSONを返す設計。
  * ターゲットVM上では `computer`（:8000）・`browser`（:8001）・`terminal`（:8002）のHTTPSサービスAPIが稼働する。
  * 推論ルーターは `/v1/chat/completions`、`/v1/responses`、パーサー向け `/v1/completions`（`X-Model-Id: noca/parser`）に対応。
* **外部サービス連携**:
  * **NVIDIA OpenShell（v0.1.4）**: エージェント実行サンドボックスおよびライフサイクル管理。
  * **NVIDIA API Catalog（`build.nvidia.com`）**: デフォルトの推論エンドポイント構成例として統合。
  * **OpenAI互換モデルエンドポイント**: 任意の外部・ローカルLLM/VLMプロバイダー（BYOM）。
  * **NVIDIA NeMo Guardrails**: 入力プリフライト検査用Dockerサービスとして統合。
  * **MCP（Model Context Protocol）サーバー**: Streamable HTTP、SSE、stdio接続およびOAuth/PKCE認証に対応。
  * **Hugging Face**: OSWorld NOCA Tracesデータセット（アクセス制限付き）の公開先。
  * **Multipass / Docker / Colima / Cosign**: ターゲットVM生成、コンテナ実行、署名検証基盤。
  * **Codexハーネス**: `run_with_harness.py` を用いた管理下実行パスに対応。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python（Pydantic AI）** | ◎ | エージェント本体（`noca-agent`）がPython/Pydantic AI製で、直接拡張・カスタムツール開発が容易 | Python環境とOpenShellイメージの再ビルド管理が必要 |
| **Go / Cobra** | ◎ | CLI・ルーター・MCP中継・ゲートウェイ管理がGo製で単一バイナリ配布が可能 | ソースビルド時はGo開発環境が必要 |
| **Ubuntu Linux（X11 / amd64 / arm64）** | ◎ | オペレーターホスト・ターゲットVMともに一次対応環境。MultipassとBYOVMの両方に対応 | ヘッドレス環境では `systemd-creds --user` 対応の確認が必須 |
| **macOS（Apple Silicon）** | ◯ | Colima + Multipass + Cosignで公式Quick Startが完結 | Intel Macは非推奨、ColimaのDockerソケット指定が必要 |
| **Windows（WSL2）** | △ | Ubuntu WSL2上でCLIを実行し、既存Ubuntu X11デスクトップへBYOVM接続可能 | WSL2内でのMultipass VM作成やWindows資格情報マネージャーには非対応 |

## **12. セキュリティとコンプライアンス**

* **認証**:
  * 管理下OpenShellゲートウェイとの通信はTLS/mTLSユーザーRPC認証およびOpenShell管理下のサンドボックスベアラートークンで保護。
  * MCP連携ではOAuth 2.0 Authorization Code Flow + PKCEに対応し、ブラウザログインはCLIホスト側で実行。
  * Linux資格情報ストア（Secret Service / `systemd-creds`）と `ncu1:` 参照ID方式により、平文フォールバックを禁止。
* **データ管理**:
  * タスク状態・計画・イベント・トークン使用量はサンドボックス内のローカルSQLiteデータベースへ保存。
  * 認証情報・OAuthキャッシュ・リレー承認DBはFernet暗号化またはOS保護バックエンドに保存され、通常のメタデータ・ログ・エラー出力から秘密値が除外される。
  * 外部モデルAPIへ送信するテキスト・スクリーンショットは利用者が選択した推論プロバイダー側へ送信されるため、機密データの取り扱いは接続先APIのポリシーに依存する。
* **準拠規格**:
  * SOC 2やISO 27001などの商用SaaS認証は該当しない（ローカル・自社環境で実行するOSSツールキットのため）。
  * NVIDIA PSIRTの協調的脆弱性開示ポリシー（`SECURITY.md`）に準拠し、サードパーティライセンス監査（`THIRD_PARTY_NOTICES.md`、`compliance/`）およびCosign署名検証を備える。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 主操作はCLI（`noca`）ベースのエンジニア向けインターフェース。macOS/LinuxのMultipass VMではブラウザで確認できる **View desktop** URL（noVNC経由）が発行され、エージェントの操作画面をリアルタイム観察できる。Web管理ダッシュボードのようなGUi統合画面は提供されない。
* **学習コスト**: **中〜高**。OpenShell、Dockerソケット、資格情報バックエンド、モデルルート（`noca/planning`・`noca/general`）、承認フロー、BYOVMのネットワーク設計まで理解する必要がある。一方、Quick Startの手順自体は体系的で明確であり、スクリプトによる自動化には適している。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **計画・実行・解析モデルの役割分離**: 推論能力の高いモデルを `noca/planning` に、ビジョン性能とツール呼び出し精度に優れたモデルを `noca/general` に割り当て、コストと精度を最適化する。
  * **資格情報リファレンス（`ncu1:`）とホスト中継の徹底**: APIキーやOAuthトークンをサンドボックス環境変数へコピーせず、`--header-env` や `api_key_ref` を介してホスト側で管理する。
  * **事前承認（`--approve-tools`）の限定運用**: 信頼できる検証VM上のベンチマークに限り利用し、ファイル上書き（`overwrite`）など不可逆操作には常に明示承認を残す。
  * **NeMo Guardrailsの併用**: 外部Webやメール等の信頼できないテキストを扱う検証では、`noca guardrail` を有効化してフェイルクローズで運用する。
* **陥りやすい罠 (Antipatterns)**:
  * **実マシン・本番アカウントへの直接接続**: エージェント本体は隔離されても、ターゲットVM上の操作権限は対象ユーザーと同一になるため、使い捨てVMや専用アカウント以外に接続しない。
  * **Guardrails安全性モデルのループ設定**: Guardrailsの安全性モデル呼び出しをNOCA Model Router経由にすると循環ループが発生するため、必ず直接APIエンドポイントを指定する。
  * **個別バージョンタグの混在**: CLI・コントローラー・エージェントイメージのリリースバージョンが一致しないとプロトコル不整合や検証エラーの原因となる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（AI・エージェント系コミュニティ）、Hacker News・YouTube技術解説、GitHubリポジトリ（Issues・スター推移）。G2・Capterra・ITreviewには2026年12月時点で登録なし。
* **総合評価**: 定量スコア未掲載（OSS公開直後のため、レビューサイトの星評価なし）。技術コミュニティでは「Computer-Useの安全設計・監査アーキテクチャのお手本」として高い関心を集めている。
* **ポジティブな評価**:
  * **実行権限分離の設計思想が高評価**: 「モデルが自らを制限すると仮定せず、コード側で画面状態検証や承認ゲートを強制するアプローチが現実的」との評価が見られる（Reddit / 技術解説より要約）。
  * **Planner / Executor / Assessorの明確な役割分担**: SQLiteベースの状態機械と証跡ベースの完了判定が、単なるループ型エージェントより堅牢・デバッグしやすいと評されている（開発者コミュニティより要約）。
  * **ベンチマークとデモの完成度**: 8台VM並列実行やKiCad・SolveSpace操作デモ、OSWorld 1.0での88.1%という公表結果が注目を集めている（GitHub / YouTube解説より要約）。
* **ネガティブな評価 / 改善要望**:
  * **消費者向け・すぐ使えるツールではない**: v0.0.1系は実験的研究フレームワークであり、モデル重みも非同梱なため、手軽にデスクトップ自動化を試したいユーザーには導入負担が大きい（Hacker News / YouTube解説より要約）。
  * **ターゲット権限リスクへの注意喚起**: エージェント実行コンテナをサンドボックス化しても、操作先デスクトップのアカウント権限は引き続き保護が必要との指摘がある（Reddit / 技術解説より要約）。
  * **環境依存のトラブルシューティング**: ヘッドレスLinuxでの `systemd-creds` 設定やWSL2環境でのBYOVM要件など、環境ごとの初期設定が煩雑になりやすい。
* **特徴的なユースケース**:
  * 単一のチャットUI自動化にとどまらず、CAD・回路設計・共同LaTeX編集など専門デスクトップソフトを横断する研究ベンチマーク基盤としての活用。

## **16. 直近半年のアップデート情報**

* **2026-12-22**: `v0.0.2-dev-v1` プレリリース公開および最新PRマージ（サンドボックス単位のモデルオーバーライド永続化・確認 `#117`、アクションスクリーンショット重複排除 `#108`、Linux X11再描画監視の安定化 `#109`、オープンウェイトモデル互換強化 `#82`、ヘッドレスLinux資格情報セットアップ手順明確化など）。
* **2026-12-22**: `arXiv:2612.29645` 論文リンク・BibTeX引用・ホワイトペーパープレビュー・NVIDIA Researchブログ（Five Controls）をREADMEおよびドキュメントに追加。
* **2026-12-22**: ローカルCodexハーネスビルドおよびライセンス通知追加（`#56`）、Liteセットアップ手順改善（`#57`）、名称の「NVIDIA-Labs Open Computer Agent」への統一（`#55`）。
* **2026-12-16**: `v0.0.1` 初回公開リリース（Go製CLI・Python製 `noca-agent`・ターゲットHTTPSコントローラー・OpenShell v0.1.4統合・OSWorld等のベンチマーク結果を公開）。

(出典: [NVIDIA/NOCA Releases](https://github.com/NVIDIA/NOCA/releases), [NVIDIA/NOCA Commits](https://github.com/NVIDIA/NOCA/commits/main))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | NOCA | Cua Driver | UI-TARS Desktop | Computer use（Gemini） | NemoClaw |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | デスクトップ/GUI操作 | ◎<br><small>状態バインド付きHTTPS制御</small> | ◎<br><small>非破壊バックグラウンド操作</small> | ◎<br><small>VLM+アクセシビリティ併用</small> | ◎<br><small>正規化座標+推論意図出力</small> | ×<br><small>ランタイム/安全制御に特化</small> |
| **基本機能** | ブラウザ・端末操作 | ◎<br><small>3プロファイルで厳密分離</small> | ◯<br><small>GUI・ブラウザ対応</small> | ◯<br><small>GUI・ブラウザ操作中心</small> | ◯<br><small>ブラウザ・モバイル・デスクトップ</small> | ◯<br><small>OpenClaw経由の汎用実行</small> |
| **セキュリティ** | サンドボックス隔離 | ◎<br><small>OpenShell v0.1.4で実行隔離</small> | △<br><small>外部環境（Cua Spaces等）併用</small> | △<br><small>ローカル動作主体</small> | △<br><small>実装側で隔離環境を用意</small> | ◎<br><small>OpenShellでポリシー制御</small> |
| **セキュリティ** | 決定論的承認・証跡 | ◎<br><small>5つの制御・証拠ベース判定</small> | ◯<br><small>MCP・API層で制御可能</small> | △<br><small>イベントビューア中心</small> | ◯<br><small>安全ポリシー制御に対応</small> | ◯<br><small>ポリシーベース制御</small> |
| **柔軟性** | BYOM / ローカルモデル | ◎<br><small>任意OpenAI互換API対応</small> | ◎<br><small>マルチモデル・MCP対応</small> | ◎<br><small>Ollama/vLLM完全ローカル可</small> | ×<br><small>Geminiモデル専用</small> | ◎<br><small>Nemotron等ローカル統合</small> |
| **導入性** | 環境構築の手軽さ | △<br><small>Docker/Cosign/VM等が必要</small> | ◯<br><small>SDK/CLI/MCPで導入容易</small> | ◯<br><small>デスクトップアプリ提供</small> | ◎<br><small>API/AI Studioですぐ利用可</small> | ◯<br><small>1コマンド展開を志向</small> |
| **非機能要件** | OSSライセンス | ◎<br><small>Apache 2.0</small> | ◎<br><small>MIT</small> | ◎<br><small>Apache 2.0</small> | ×<br><small>プロプライエタリ（API提供）</small> | ◎<br><small>OSS（OpenClaw基盤）</small> |
| **非機能要件** | 日本語対応 | △<br><small>英語のみ</small> | △<br><small>英語中心</small> | △<br><small>英語・中国語中心</small> | ◯<br><small>Google公式多言語対応</small> | △<br><small>公式HP日本語あり・開発英語</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **NOCA** | NVIDIA製の安全なComputer-Use研究フレームワーク | 5つの決定論的制御、OpenShell隔離、高いOSWorld実績、並列VM制御 | 環境構築の重さ、v0.0.1実験段階、英語のみ | セキュリティ・承認・監査を重視したGUIエージェント研究や並列ベンチマーク基盤が必要な場合 |
| **Cua Driver** | フォーカスを奪わないバックグラウンドGUI操作基盤 | macOS/Windows/Linux対応、SDK/MCP充実、軽量な組み込み性 | 承認ゲートや証拠ベース完了判定などの安全ハーネスは利用者設計が必要 | 既存アプリやエージェントに非破壊的GUI操作ドライバーを素早く組み込みたい場合 |
| **UI-TARS Desktop** | ByteDance製のVLM活用デスクトップGUIエージェント | デスクトップアプリとして扱いやすく、Ollama/vLLMでの完全ローカル実行に対応 | エンタープライズ向けの厳格な隔離・資格情報分離機構はNOCAほど厚くない | ローカル環境で手軽にGUI操作エージェントを試したい場合 |
| **Computer use（Gemini）** | Google公式の組み込みGUI操作ツール（GA） | API/AI Studioからの導入容易さ、1000x1000正規化座標、モバイル・ブラウザ横断対応 | Gemini依存のクローズドAPIで、実行環境隔離は利用者側の責務 | マネージドAPIベースで迅速にComputer-Use機能をプロダクトへ組み込みたい場合 |
| **NemoClaw** | OpenClawにOpenShell安全制御を追加するNVIDIA製スタック | 1コマンドでの常時稼働エージェント展開とローカルNemotron統合 | GUI操作専用ベンチマークや3プロファイル承認ハーネスとは用途が異なる | OpenClawベースの常時稼働パーソナルエージェントを安全に運用したい場合 |

## **18. 総評**

* **総合的な評価**:
  * NOCAは、「Computer-Useエージェントの安全性をモデル自身ではなく外部の決定論的コードと隔離環境で担保する」という明確な設計哲学を、Go製CLI・OpenShell v0.1.4・Pydantic AIエージェント・HTTPSコントローラー・資格情報ストア・MCP中継・NeMo Guardrailsまで一気通貫で実装した極めて水準の高いOSS研究基盤である。v0.0.1系という実験段階であり導入ハードルや英語オンリーの制約はあるものの、AIエージェントの実行制御・監査可能性におけるリファレンス実装として非常に価値が高い。
* **推奨されるチームやプロジェクト**:
  * Computer-Useエージェントの安全性・権限境界・プロンプトインジェクション耐性を検証するAIセキュリティ研究チーム。
  * OSWorldやWebArena-Verified等のベンチマークを複数VMで並列・再現可能に回したいモデル評価チーム。
  * 自社環境に閉じたBYOM構成・MCP/OAuthホスト中継・厳格な承認ワークフローを備えたエージェント基盤の設計を参考にしたい開発チーム。
* **選択時のポイント**:
  * 「すぐ動く軽量なGUI操作ドライバ」が目的ならCua DriverやUI-TARS Desktop、「Geminiベースで最小工数で組み込みたい」ならComputer use（Gemini）が適している。一方、**隔離・承認・状態照合・証跡ベースの完了判定**を中核に据えたComputer-Use基盤を構築・検証したい場合、NOCAは最有力候補となる。
