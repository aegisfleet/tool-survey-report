---
title: Cloudflare Computer 調査レポート
tool_name: Cloudflare Computer
tool_reading: クラウドフレア コンピュータ
category: エージェント実行環境/ランタイム
developer: Cloudflare, Inc.
official_site: https://github.com/cloudflare/computer
date: '2027-01-02'
last_updated: '2027-01-02'
tags:
  - AI
  - オープンソース
  - エージェント
  - 開発者ツール
  - クラウド
description: Cloudflare Durable ObjectsのSQLiteを永続的な仮想ファイルシステムとし、Isolate（Codemode / Worker shell）とLinuxコンテナの複数実行バックエンドを統合提供するAIエージェント向けランタイム
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（OSS）
  target_users:
    - AIエージェント開発者
    - Cloudflare Workers開発者
    - スタートアップ
  latest_highlight: 2026年12月のv0.11.6でcloudflare.config.ts対応、fetch()ストリーミング応答、動的HTTPゲートウェイ選択を追加
  update_frequency: 高
evaluation:
  score: 77
  base_score: 70
  plus_points:
    - point: 6
      reason: Durable ObjectのSQLiteを単一データソースとし、Codemode・Worker shell・Containerの3実行バックエンドを統一APIで切り替え可能
    - point: 4
      reason: MITライセンスのOSSであり、AI SDK・Pi・TanStack AI向けのツール群やGit・Assets・Artifacts連携モジュールを標準同梱
    - point: 4
      reason: 公開から約半年でGitHubスター10,400超、高頻度なリリースと活発な開発が継続している
    - point: 3
      reason: CloudflareのV8 Isolate・Durable Objects・Containersによるマルチテナント隔離と高いコンプライアンス基盤を活用可能
  minus_points:
    - point: -4
      reason: ContainerBackend・WorkerShellBackend・remote-exec・同期プロトコルがExperimentalであり、本番用途では利用制限がある
    - point: -3
      reason: FUSE経由のコンテナI/O（大規模node_modules等）はネイティブディスクより遅く、ワークスペース容量は約10GBが上限
    - point: -3
      reason: ドキュメントは英語中心で、日本語での公式ガイドや運用ノウハウがまだ限定的
  summary: AIエージェントに永続ワークスペースと軽量・重量バックエンドの両立をもたらす先進的なOSS基盤だが、コンテナ系機能の実験的ステータスとI/O制約を見極める必要がある
links:
  github: https://github.com/cloudflare/computer
  documentation: https://github.com/cloudflare/computer/blob/main/docs/README.md
relationships:
  parent: Cloudflare
  related_tools:
    - Cloudflare Workers
    - Docker Sandboxes
    - AWS Nitro Sandboxes
    - Amazon Bedrock AgentCore Runtime
---

# **Cloudflare Computer 調査レポート**

## **1. 基本情報**

* **ツール名**: Cloudflare Computer（パッケージ名: `@cloudflare/computer`）
* **ツールの読み方**: クラウドフレア コンピュータ
* **開発元**: Cloudflare, Inc.
* **公式サイト**: [https://github.com/cloudflare/computer](https://github.com/cloudflare/computer)
* **関連リンク**:
  * GitHub: [https://github.com/cloudflare/computer](https://github.com/cloudflare/computer)
  * ドキュメント: [https://github.com/cloudflare/computer/blob/main/docs/README.md](https://github.com/cloudflare/computer/blob/main/docs/README.md)
  * パッケージREADME: [https://github.com/cloudflare/computer/blob/main/packages/computer/README.md](https://github.com/cloudflare/computer/blob/main/packages/computer/README.md)
  * リリース一覧: [https://github.com/cloudflare/computer/releases](https://github.com/cloudflare/computer/releases)
* **カテゴリ**: エージェント実行環境/ランタイム
* **概要**: Cloudflare Computerは、Cloudflare Durable Objects内部のSQLiteを永続的な仮想ファイルシステム（VFS）として利用し、AIエージェントに「永続する作業ディレクトリと実行環境」を提供するオープンソース（MITライセンス）のライブラリである。単一の `workspace.runtime.exec()` インターフェースから、軽量なDynamic Worker（Codemode / Worker shell）とフルLinuxコンテナ（`computerd` + FUSE）の複数バックエンドを柔軟に使い分けられる点が特徴。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のAIエージェント実行環境では、タスクごとに重いLinuxコンテナを起動するためコールドスタートが遅く、ファイル状態の永続化・共有やマルチテナント隔離の実装コストが高かった。Cloudflare Computerは、状態の保管（Durable Object SQLite）と実行環境（Isolate / Container）を分離することで、高速なファイル操作と必要に応じたフルLinux実行の両立を実現する。
* **想定利用者**: AIエージェント基盤を開発するバックエンドエンジニア、Cloudflare Workers / Durable Objects上でマルチテナントなコード実行やファイル編集ワークフローを構築するスタートアップ・開発チーム。
* **利用シーン**:
  * チャット型コーディングエージェントや自律型アシスタントに対する、セッションをまたいで保持されるユーザー別ワークスペースの提供
  * ファイルの読み書き・検索・Git操作・軽量なJavaScript実行はIsolate（Codemode）で高速処理し、`npm install` や `pandoc` 等のネイティブバイナリが必要な処理だけをLinuxコンテナへ振り分けるハイブリッド実行
  * Model Context Protocol（MCP）サーバーの背後で、AIモデルが安全にコードを実行し成果物（画像・PDF・Workerプロジェクト等）を生成・公開する実行基盤

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["タスク・指示を送信"]
    F["生成された成果物・結果を確認"]
  end
  subgraph Agent["AIエージェント / Worker"]
    B["リクエストを受信しツールを選択"]
    E["結果を統合して応答を作成"]
  end
  subgraph Workspace["Cloudflare Computer (DO)"]
    C["SQLite VFSへファイルを読み書き"]
    D1["CodemodeでJSモジュールを実行"]
  end
  subgraph Container["Linuxコンテナ (computerd)"]
    D2["FUSE経由でシェル・バイナリを実行"]
  end
  A --> B
  B --> C
  C -->|"軽量なコード処理"| D1
  C -->|"ネイティブ処理が必要な場合"| D2
  D1 --> E
  D2 -->|"capnweb RPCで差分同期"| E
  E --> F
```

* **代表的な流れ**: ユーザーの指示を受けたAIエージェント（Worker）は、Durable Object上の `workspace.fs` で永続ファイルを操作する。軽量なコード実行は同一基盤のDynamic Worker（Codemode）で即時処理し、ネイティブバイナリやパッケージ導入が必要な場合のみ `computerd`（または `remote-exec`）経由でLinuxコンテナを実行して差分をSQLite VFSへ同期した上で結果を返す。

## **3. 主要機能**

* **Durable Object SQLiteベースの永続VFS (`workspace.fs`)**: `node:fs/promises` 互換のAPI（`readFile`, `writeFile`, `mkdir`, `readdir`, `rm`, `grep` 等）を備え、Durable Objectの再起動をまたいでファイル状態を保持する。内部のストレージ層は `@cloudflare/dofs` として提供されている。
* **統一された実行インターフェース (`workspace.runtime.exec`)**: 単一のエントリポイントでシェルコマンドまたはECMAScriptモジュールを実行できる。1つのWorkspaceに安定ID付きで複数バックエンドを登録し、呼び出しごとに実行先を選択可能（初回利用時に遅延接続）。
* **Codemodeバックエンド（Stable）**: 新しいDynamic Worker上でECMAScriptモジュールを実行する。構造化された入出力、永続的な相対import、Workspace連携の `node:fs/promises`、`fetch()` ストリーミング応答、および `codemode:git`・`codemode:artifacts`・`codemode:assets`・`codemode:tools` などのホストモジュールをサポートする。
* **Worker shellバックエンド（Experimental）**: コンテナを使わずに [just-bash](https://github.com/vercel-labs/just-bash) をDynamic Worker上で実行する。Workers RPC越しに直接WorkspaceのVFSを参照するため、第2のストアや同期往復が不要。`curl`, `jq`, `yq`, `sqlite`, `python`, `html-to-markdown` などのコマンド群をオプション導入できる。
* **Containerバックエンド（Experimental）**: サンドボックスコンテナ内の常駐デーモン `computerd` がSQLite状態をFUSEマウント（`/workspace`）として公開し、フルLinuxユーザーランド・実バイナリ・ネットワーク環境を提供する。変更はcapnweb RPC（WebSocket）経由でDurable Objectへ同期される。
* **Remote exec（Experimental）**: `computerd` やFUSE、常駐同期を使わずに、Codemodeの `codemode:exec` モジュールからコンテナ内の軽量静的バイナリ（`remote-exec`）を呼び出してコマンドを実行する方式。`.gitignore` ルールに従った `push`/`pull` glob指定で必要ファイルのみを差分同期する。
* **エージェントツール同梱（Stable）**: Vercel AI SDK（`@cloudflare/computer/tools/ai-sdk`）、Pi（`@cloudflare/computer/tools/pi-ai`）、TanStack AI（`@cloudflare/computer/tools/tanstack-ai`）向けに、`read`, `ls`, `find`, `grep`, `write`, `edit`, `delete`, `exec` のレディメイドツールを提供する。
* **Git / Assets / Artifacts連携（Stable）**: ワークスペース内でのGit操作（`@cloudflare/computer/git`）、生成画像の共有リンク発行（`@cloudflare/computer/assets`）、Cloudflare Artifactsへのリポジトリ公開（`@cloudflare/computer/artifacts`）を標準APIとして統合。
* **読み取り専用マウントとViteプラグイン（Stable）**: `R2Bucket` や `WorkerBundle` を読み取り専用マウントでき、`@cloudflare/computer/vite` の `computerBundle()` を使うことでスキル定義等のファイルを各ワークスペースに同梱できる。
* **オブザーバビリティフック（Stable）**: `Workspace` コンストラクタに `observer` を渡すことで、`workspace.connect`、`workspace.sync.push`、`workspace.sync.pull`、`workspace.runtime.exec.spawn`、`workspace.fs.<op>` の各操作に対するスパンを `ctx.tracing` やOpenTelemetryへ出力可能（`@cloudflare/computer/observe/cloudflare`）。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: **Cloudflareエッジ・ステートフル分散構成（Durable Object中心）**。正本となるファイルシステム状態（Single Source of Truth）はDurable Object内のSQLiteに保存され、実行レイヤーはプラガブルなバックエンド（Dynamic Worker / Cloudflare Container）として接続される。

```mermaid
flowchart TB
  Client["クライアント / AIモデル"] --> Worker["Cloudflare Worker<br/>(API / Agentループ)"]
  Worker -->|"Workers RPC"| DO

  subgraph DO_Layer["Durable Object (Workspace正本)"]
    DO["Workspace<br/>(withWorkspace / getWorkspace)"]
    SQLite[("SQLite VFS<br/>(@cloudflare/dofs)")]
    Runtime["workspace.runtime.exec()"]
    DO --> SQLite
    DO --> Runtime
  end

  subgraph Isolate_Layer["Dynamic Worker (軽量実行)"]
    Codemode["CodemodeBackend<br/>(ECMAScriptモジュール)"]
    WShell["WorkerShellBackend<br/>(just-bash)"]
  end

  subgraph Container_Layer["Cloudflare Container (フルLinux実行)"]
    Daemon["computerd<br/>(FUSEマウント /workspace)"]
    RemoteExec["remote-exec<br/>(静的バイナリ)"]
    LocalFS[("ローカルディスク /<br/>MOUNT_IGNORE")]
  end

  Runtime -->|"Workers RPC (同期不要)"| Codemode
  Runtime -->|"Workers RPC (同期不要)"| WShell
  Runtime -->|"capnweb RPC over WebSocket"| Daemon
  Codemode -->|"codemode:exec (必要時push/pull)"| RemoteExec
  Daemon --> LocalFS
```

* **主要コンポーネントとデータフロー**:
  * **正本ストレージ（`@cloudflare/dofs`）**: Durable ObjectのSQLiteテーブル上にinode・チャンク・マニフェスト・同期ウォーターマークを保持する。v0.11.3以降、ファイル上書き・削除時に未参照のチャンクとマニフェストを同一トランザクションで解放し、ストレージ肥大化を抑制している。
  * **モノレポ構成**: リポジトリは `@cloudflare/computer`（公開トップレベルSDK）、`@cloudflare/dofs`（SQLite VFS層）、`@cloudflare/computer-rpc`（capnwebワイヤ型とRPCヘルパー）、`@cloudflare/computerd`（コンテナ内FUSEデーモン）、`@cloudflare/computer-computerd-linux-x64`（ビルド済みコンテナイメージ）で構成される。
  * **同期プロトコル**: `ContainerBackend` ではDurable Objectと `computerd` の双方にストアを持ち、コマンド実行前後に `push()` / `pull()` で差分を転送する。`pull()` が途中で失敗した場合は `sync: { status: "pending" }` を返し、次回 `pull()` が永続フェッチカーソルから自動再開する。コンテナが置き換えられて変更が失われた場合は `ESYNC_LOST` を返して明示的に通知する。
  * **FUSEパススルーと `MOUNT_IGNORE`**: `node_modules` 等の大量の小ファイルをVFS同期から除外するため、`MOUNT_IGNORE` に一致するパスはコンテナのローカルディスクで処理する。Linux 6.9以降ではFUSEパススルーにより読み書きがカーネルからディスクへ直接渡され、実ディスクに近いスループットが得られる。
* **特筆すべき要素技術**:
  * **capnweb RPC**: Durable Objectと `computerd` 間の `/api` WebSocket通信に採用（v0.13およびv0.12互換）。
  * **libfuse 3（vendored `fuse-napi`）**: `computerd` が `@platformatic/vfs` をPOSIXファイルシステムとしてLinuxコンテナにマウントする。
  * **Dynamic Workers (`env.LOADER`)**: CodemodeおよびWorker shellの実行コードを分離されたV8 Isolateへ動的にロードし、`globalOutbound` により外部通信（egress）ポリシーを制御する。
  * **オンディスクストア (`COMPUTERD_DB`)**: デフォルトではコンテナ内ストアはメモリ保持だが、絶対パスを指定してWALモード（`synchronous = normal`）で永続化することも可能。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.jsおよびCloudflare開発ツール（`cf` CLI / `cloudflare.config.ts` が推奨。従来の `wrangler.jsonc` からの移行をv0.11.6で案内）
  * Cloudflareアカウント（Cloudflare Workers上にデプロイする場合。Containerバックエンドや本番のDurable Objects利用時はWorkers Paidプランが必要）
  * Worker設定に `nodejs_compat` 互換フラグが必須（`WorkerShellBackend` 利用時は加えて `experimental` フラグと `LOADER` バインディングが必要）
* **インストール/導入**:

  ```bash
  # 基本パッケージのインストール
  npm install @cloudflare/computer

  # オプションのピア依存（利用する機能に応じて導入）
  npm install zod ai just-bash
  ```

* **初期設定**:
  * `cloudflare.config.ts` でDurable Object（`storage: "sqlite"`）と、必要に応じて `LOADER: bindings.workerLoader()` を定義する。
  * `ContainerBackend` を使う場合は、`scheduling_policy: "durable_object"` および `images` マップで `computerd` を含むコンテナイメージを指定する。
  * `computerd` の認証を有効化する場合は、コンテナ環境に `RPC_CLIENT_SECRET` を設定し、`/health` 以外の全ルートで `Authorization: Bearer <RPC_CLIENT_SECRET>` を要求する。
* **クイックスタート**:
  * 最小構成では `withWorkspace` でDurable Objectをラップし、`getWorkspace()` 経由でSQLite VFSを操作する。

  ```ts
  import { withWorkspace, getWorkspace } from "@cloudflare/computer";
  import { DurableObject } from "cloudflare:workers";

  export class Agent extends withWorkspace(
    class extends DurableObject<Env> {},
    (self) => ({ storage: self.ctx.storage }),
  ) {}

  export default {
    async fetch(request: Request, env: Env): Promise<Response> {
      const id = env.Agent.idFromName("user-123");
      using ws = await getWorkspace(env.Agent.get(id));

      await ws.fs.writeFile("/notes.md", "- [ ] ship it\n");
      const notes = await ws.fs.readFile("/notes.md", "utf8");
      return new Response(notes);
    },
  } satisfies ExportedHandler<Env>;
  ```

  * `using` 構文（Explicit Resource Management）を使ってRPCスタブを確実に解放するのが公式推奨パターンである。

## **6. 特徴・強み (Pros)**

* **軽量実行とフルLinux実行のシームレスな使い分け**: ファイル操作や軽量JS処理はコールドスタートの極めて小さいDynamic Worker（Codemode）で実行し、ネイティブバイナリが必要なときだけLinuxコンテナへ逃がすことで、応答速度と柔軟性を高い次元で両立している。
* **Durable Objectsによる自然なマルチテナント隔離**: エージェントやユーザーごとに独立したDurable ObjectとSQLiteデータベースが割り当てられるため、RDBの `WHERE user_id = ...` のような手動テナント分離を行わずに安全なワークスペース隔離を実現できる。
* **エージェント開発向けの充実した標準モジュール**: Vercel AI SDK / Pi / TanStack AI用のツール群、Gitクライアント、Assets/Artifacts公開ヘルパー、Observabilityフックが最初から統合されており、車輪の再発明を減らせる。
* **高い開発速度とOSSとしての透明性**: 2026年6月の公開から約半年で10,400超のGitHubスターを獲得し、MITライセンスのもとでほぼ毎週〜隔週ペースでリリースと改善が行われている。
* **ベンチマークと制約の率直な公開**: 公式ドキュメント `docs/19_performance.md` にて、FUSEマウントがメタデータ操作では実ディスクを上回る一方、64MiB連続I/Oや大規模 `npm install` では遅くなる実測値をそのまま公開しており、設計判断がしやすい。

## **7. 弱み・注意点 (Cons)**

* **一部主要バックエンドがExperimentalステータス**: `ContainerBackend`、`WorkerShellBackend`、`remote-exec`、`computerd`、同期プロトコルはいずれもExperimental（実験的）と明記されており、本番環境への直接投入は推奨されていない。本番利用に「Stable」として推奨されるのは `Workspace` / `workspace.fs` / `CodemodeBackend` / ツール群等に限られる。
* **ワークスペース容量・メモリ上の制約**: Durable Objectのストレージと共有するため容量上限は約10GB。また、`computerd` のデフォルト構成はコンテナ側ファイルをメモリに保持するため、大規模モノレポではなくエージェント規模の作業領域を前提とする必要がある。
* **FUSE経由の大規模I/O・同期コスト**: 公式ベンチマーク（`standard-2` インスタンス、854パッケージ / 36,675ファイル）では、`cloudflare/sandbox-sdk` のフル `npm install` に **124.7秒**（ext4ディスク63.9秒、tmpfs 34.3秒）を要する。さらにマウント処理後のDurable Objectへの `pull` 転送コストも発生するため、`MOUNT_IGNORE` 等の回避策が不可欠。
* **Cloudflareエコシステムへの高い依存度**: ソースコードはMITライセンスだが、Durable Objects・Dynamic Workers・Cloudflare Containersのグローバルスケジューリング基盤に密結合しており、完全なセルフホスト運用には大きなエンジニアリング負荷が伴う。
* **日本語対応の状況**: リポジトリ・ドキュメント・API解説・コミュニティ議論は英語のみであり、日本語ドキュメントや日本語サポート窓口は提供されていない（2027年1月時点）。

## **8. 料金プラン**

`@cloudflare/computer` 自体は **MITライセンスの無料OSS** だが、クラウド上で稼働させる場合は土台となるCloudflare Workers・Durable Objects・Cloudflare Containersの利用料金が発生する。

| プラン名 / 構成 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSSパッケージ単体** | 無料 | MITライセンス。ソースコード利用・改変・ローカル開発（Miniflare / Vitest）が可能 |
| **Cloudflare Workers Paid（基本枠）** | **$5/月** | Durable ObjectsやCloudflare Containersの本番利用の前提となるアカウント基本料金（一定の利用枠を含む） |
| **Durable Objects（従量超過分）** | 従量課金 | リクエスト $0.15/100万件、Duration $12.50/100万GB秒、SQLite読取 $0.001/100万行、書込 $1.00/100万行、保存 $0.20/GB-月（無料枠: 100万リクエスト、40万GB秒、読取250億行、書込5,000万行、保存5GB） |
| **Cloudflare Containers（従量超過分）** | 従量課金 | vCPU $0.000020/vCPU秒、メモリ $0.0000025/GiB秒、ディスク $0.00000007/GB秒、Egress $0.025/GB〜（無料枠: 375 vCPU分、25 GiB時、200 GB時、NA/EU Egress 1TB） |
| **Workers（従量超過分）** | 従量課金 | リクエスト $0.30/100万件、CPU時間 $0.02/100万ms（Workers Paidに1,000万リクエスト、3,000万CPU msを含む） |

* **課金体系**: Workers Paidの月額基本料（$5/月）＋リクエスト数・実行時間・SQLiteストレージ量・コンテナ割り当てリソース（vCPU/メモリ/ディスク/下り通信量）の従量課金。Containersはアイドル時に自動でゼロスケールし、Durable Objectsはハイバネーション対象であればアイドル中のDuration課金は発生しない。
* **無料トライアル**: `@cloudflare/computer` パッケージは永続無料で利用可能。Cloudflareプラットフォーム側の料金や最新のコンテナインスタンスタイプ（`lite`, `basic`, `standard-1`〜`standard-4`）の詳細は [Durable Objects料金](https://developers.cloudflare.com/durable-objects/platform/pricing/) および [Containers料金](https://developers.cloudflare.com/containers/platform/pricing/) を参照。

## **9. 導入実績・事例**

* **導入企業**: 2026年6月に公開された新鋭OSSプロジェクトのため、大企業での商用導入事例（顧客ロゴ公開）はまだ少ない。一方で開発元のCloudflare自身によるサンプル実装・エコシステム統合（`@cloudflare/think` など）が進んでいる。
* **導入事例**: 公式リポジトリの `examples/` ディレクトリには、`pandoc` によるPDF生成チュートリアル（`examples/tutorial`）、Workers AIで画像生成し共有URLを発行する例（`examples/assets`）、Cloudflare ArtifactsへWorkerプロジェクトを公開する例（`examples/artifacts`）、MCPサーバー連携（`examples/mcp`）、CodemodeとContainerの並列比較UI（`examples/think-compare-runtimes`）など18種類の実行可能な構成が公開されている。コミュニティではSvelteシェルやR2と組み合わせたリモートOS風ワークスペースの実験事例も報告されている。
* **対象業界**: AIエージェントSaaS開発企業、開発者ツール・コーディング支援プラットフォーム、マルチテナントなコード実行基盤を必要とするテック系スタートアップ。

## **10. サポート体制**

* **ドキュメント**: GitHub上の [packages/computer/README.md](https://github.com/cloudflare/computer/blob/main/packages/computer/README.md) と設計仕様書群 [docs/README.md](https://github.com/cloudflare/computer/blob/main/docs/README.md)（全20章）が非常に充実している。ただし `docs/` は将来構想を含む設計仕様であり、現行実装との差分は各パッケージREADMEのStatus表で確認する必要がある。
* **コミュニティ**: [GitHub Issues / Discussions](https://github.com/cloudflare/computer) でバグ報告・修正提案・機能提案・設計議論を受け付けている（なお `CONTRIBUTING.md` にて、事前の議論なしのpull requestは受け付けない方針が明記されている）。
* **公式サポート**: `@cloudflare/computer` 自体はOSSのため専用サポート窓口はない。基盤となるCloudflare Workers / Durable Objects / Containersについては、Cloudflareの有料プラン（Enterprise等）に応じた公式サポートが適用される。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: TypeScript/ESMベースのSDK API（`Workspace`, `workspace.fs`, `workspace.runtime.exec`）を提供。`computerd` 側はHTTP/WebSocket上で `/health`, `/__computerd/info`, `/__computerd/stats`, `/__computerd/checkpoint`, `/api`（capnweb RPC）, `/api/watermarks` を公開する。
* **外部サービス連携**:
  * Cloudflare Durable Objects / SQLite（正本ストレージ）
  * Cloudflare Dynamic Workers / Worker Loader（Codemode・Worker shell実行）
  * Cloudflare Containers（フルLinux実行）
  * Cloudflare R2（読み取り専用マウント）
  * Cloudflare Workers AI / Assets / Artifacts
  * Vercel AI SDK / Pi / TanStack AI（エージェントツールアダプター）
  * Model Context Protocol（`examples/mcp` によるCode Mode連携）
  * Git（`isomorphic-git` ベースの `codemode:git`）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Cloudflare Workers / Durable Objects** | ◎ | ファーストクラス対応。`withWorkspace` / `getWorkspace` と `cloudflare.config.ts` で最小構成から構築可能 | `nodejs_compat` や `LOADER` バインディング等の設定が必要 |
| **TypeScript / AI SDK (Vercel, Pi, TanStack)** | ◎ | `@cloudflare/computer/tools/*` の公式アダプターとZodスキーマが同梱 | `zod` v4系や `ai` v6/v7系のピア依存バージョンに合わせる必要がある |
| **Vite** | ◯ | `@cloudflare/computer/vite` の `computerBundle()` / `remoteExec()` プラグインを提供 | `vite dev` / ビルド設定の理解が必要 |
| **Linuxコンテナ (Docker / OCI)** | ◯ | `computerd` または `remote-exec` イメージをコピーして利用可能 | `ContainerBackend` / `remote-exec` はExperimental。FUSE I/O特性への配慮が必須 |
| **Node.js / Python（独立サーバー）** | △ | `@cloudflare/dofs` の `@platformatic/vfs` プロバイダーは利用可能だが、Cloudflare基盤外でのフル機能運用は非推奨 | Durable Objects / Worker Loaderのセルフホスト再現が困難 |

## **12. セキュリティとコンプライアンス**

* **認証**: `computerd` デーモンは環境変数 `RPC_CLIENT_SECRET` が設定されている場合、`/health` を除く全HTTPルートと `/api` WebSocketアップグレードで `Authorization: Bearer <RPC_CLIENT_SECRET>` 認証を強制し、未認証リクエストに `401` を返す。アプリケーション層ではCloudflare Access（Zero Trust）との統合が可能。
* **データ管理**:
  * ファイルデータはテナント別のDurable Object SQLiteに隔離保存される。
  * Codemode / Worker shellはV8 Isolate上で実行され、外部通信（egress）はDynamic Workerの `globalOutbound` やカスタムHTTPゲートウェイ（v0.11.6で実行ごとの動的Fetcher選択に対応）で制御できる。
  * `remote-exec` ではデフォルトでコンテナイメージの一般ユーザー権限でコマンドを実行し、root権限は明示的なオプトイン時のみ許可する設計が2026年12月に導入された。
  * `computerd` のオンディスクストア（`COMPUTERD_DB`）は `MOUNT_POINT` 内の配置を拒否し、マウント経由の自己書き込みループを防止する。
* **準拠規格**: 基盤となるCloudflareプラットフォームとして、ISO 27001、SOC 2 Type II、GDPR、PCI DSS等の主要規格に準拠している。`@cloudflare/computer` 単体での認証取得は公式サイト上で個別には公開されていない。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 主にコードベース（SDK/CLI）で操作する開発者向けライブラリであり、専用のGUI管理コンソールは持たない。`examples/think-compare-runtimes` のようなデモWeb UIや、`cf` CLI / `cloudflare.config.ts` を通じて開発・デプロイを行う。
* **学習コスト**: TypeScriptと `node:fs/promises` に慣れた開発者であれば、ファイルシステム単体や `CodemodeBackend` の導入は比較的容易。一方、Workers RPCスタブのライフサイクル管理（`using` による破棄）、capnweb RPC、FUSEマウントと `MOUNT_IGNORE` 最適化、`ContainerBackend` の同期エラー処理（`ESYNC_LOST` 等）まで使いこなすには、Cloudflare固有の概念を含め中〜高程度の学習コストがかかる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **まずはStableな表面から採用する**: 本番環境では `Workspace` / `workspace.fs` / `CodemodeBackend` / ツール群を基本とし、Linuxコマンド実行が必要な箇所のみ実験的バックエンドや `remote-exec` を限定導入する。
  * **設定は `cloudflare.config.ts` + `cf` CLIへ移行する**: v0.11.6以降、公式ドキュメントとエラーメッセージは従来の `wrangler.jsonc` から `cloudflare.config.ts` 基準に統一されている。
  * **`MOUNT_IGNORE` とFUSEパススルーの活用**: `node_modules` やビルドキャッシュ等の大量ファイルは `MOUNT_IGNORE` でローカルディスクに逃がし、Durable Objectへの同期転送負荷を回避する。
  * **RPCスタブを `using` で確実に破棄する**: `getWorkspace()` や `runtime.exec()` が返すリソースに `using` 構文を使い、スタブ漏れを防ぐ。
  * **Observabilityフックを有効化する**: `@cloudflare/computer/observe/cloudflare` を渡し、`workspace.sync.push` / `pull` や `exec.spawn` の所要時間を計測してボトルネックを早期発見する。
* **陥りやすい罠 (Antipatterns)**:
  * **大規模 `npm install` を同期対象ディレクトリでそのまま実行する**: 公式Issue #179でも報告されている通り、3.6万ファイル級の依存ツリーをDurable Objectへ `pull` するとタイムアウトやストレージエラーを招く。
  * **`docs/` の仕様を現行実装と混同する**: `docs/` には将来計画（`planned`）が含まれるため、実装可否は必ず `packages/computer/README.md` のStatus表と実コードで確認する。
  * **非同期・長時間コマンド実行中のディスクスナップショット取得**: `POST /__computerd/checkpoint` を使っても、コマンド実行途中のスナップショットは半端なファイル状態を保存してしまうため、必ずコマンド間の静止タイミングで取得する。
  * **`RPC_CLIENT_SECRET` 未設定のままコンテナを公開する**: 認証を無効化する挙動はテストハーネス向けであり、本番に近い環境では必ずシークレットを設定する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/CloudFlare`）、Hacker News（Y Combinator）、GitHub（スター・Issues）※2027年1月時点でG2、Capterra、ITreviewへの個別登録なし。
* **総合評価**: OSSライブラリのためレビューサイトの5点満点スコアは未登録だが、GitHubスター **10,433**・フォーク **625**（2027年1月1日時点）と非常に高い注目を集めている。
* **ポジティブな評価**:
  * 「エージェントごとに重いLinuxコンテナを毎回立ち上げるのではなく、Durable Objectを正本として軽量なIsolateとコンテナを使い分ける設計が理にかなっている」（Hacker News / Redditの要約）
  * 「Durable Objectのおかげで `WHERE user_id` を手動で書かずに安全なマルチテナント隔離ができ、リモートOS的なUIやパーソナルAIアシスタントが組みやすい」（Reddit `r/CloudFlare` の要約）
  * 「ドキュメントでFUSEの弱点や `npm install` の実測値を隠さず公開している姿勢が誠実で信頼できる」（開発者コミュニティの反応）
* **ネガティブな評価 / 改善要望**:
  * 「Durable Objectのメモリ・容量（~10GB）・リージョン制約に当たる大規模オーケストレーション用途では、S3バックエンド等の別アーキテクチャを検討したくなる」（Hacker Newsの議論より要約）
  * 「コード自体はOSSだが、Cloudflareのグローバルスケジューリングやコンテナ管理をセルフホストで再現するのは非常に大変」（Hacker Newsの議論より要約）
  * 「`ContainerBackend` や `WorkerShellBackend` がExperimentalであり、API変更や安定性の面で本番投入には慎重にならざるを得ない」（GitHub / 技術解説の要約）
* **特徴的なユースケース**:
  * 会話エージェントのターンをまたいでMarkdown・コード・生成PDFを保持するワークスペース、R2マウントと組み合わせたリモートOS風環境、およびCodemodeから必要な瞬間だけ `remote-exec` でテストやビルドを実行するハイブリッド構成。

## **16. 直近半年のアップデート情報**

* **2026-12-30**: `capnweb` 0.13を0.12と並行サポートする互換対応を `computer` / `rpc` にマージ（PR #395）。同日、Codemodeで再開不能な待機ランの失敗処理と旧ラン宛て応答の拒否を改善（PR #394）。
* **2026-12-18**: `remote-exec` および `computer` で、コマンドをデフォルトでコンテナイメージの一般ユーザー権限で実行し、root実行には明示的な同意を要求するようセキュリティ強化（PR #376）。
* **2026-12-16**: **`@cloudflare/computer@0.11.6`** リリース。`cloudflare.config.ts` / `cf` CLIへのガイド統一（PR #366）、`CodemodeBackend` のHTTPゲートウェイで実行ごとの動的 `Fetcher` 選択対応（PR #372）、`fetch()` でのストリーミングレスポンス対応による `maxCapabilityBytes` 制約の解消（PR #368）、`codemode:exec` のデフォルトUTF-8出力と `.output()` 対応（PR #369）、PID 1が回収しないコンテナでのゾンビプロセス回避（PR #363）を実施。
* **2026-12-03**: **`@cloudflare/computer@0.11.5`** リリース。長時間実行されるCodemode / `remote-exec` ワークロードのデタッチ・再アタッチ対応、待機中のDurable Objectメモリ解放、`createCodemodeModule()` の機能大幅拡張（オブジェクト直接エクスポート、ネスト、`[fallback]`、`callable()`、`iterable()`、`codemodeError()`）を実施。
* **2026-11-19**: **`@cloudflare/computer@0.11.4`** リリース。Codemodeスクリプトで `fs.open()` とReadStreamによる大容量ファイルのインクリメンタル読取に対応（PR #332）。`exec` ツールの出力上限超過分をWorkspace内ファイルへ保存しパス・サイズ・プレビューを返すよう改善（PR #336）。
* **2026-11-17**: **`@cloudflare/computer@0.11.3`** リリース。ファイルの上書き・削除時に未使用のチャンクとマニフェストを同一書き込み内で即座に解放し、ストレージ肥大化を解消（PR #330）。
* **2026-11-12**: **`@cloudflare/computer@0.11.2`** リリース。`CodemodeBackend` に `scheme` オプションを追加し、ホストモジュールを `codemode:*` 以外の任意プレフィックス（例: `agent:*`）で提供可能に（PR #323）。
* **2026-11-11**: **`@cloudflare/computer@0.11.0` / `0.11.1`** リリース。Codemodeモジュールオブジェクトで `field()`、`promised()`、`readable()`、`writable()` と `AbortSignal` / `ReadableStream` 受け渡しに対応（PR #310）。`createGitClient({ fetch })` のカスタムfetch対応などを実施。
* **2026-11-05**: **`@cloudflare/computer@0.10.0`** リリース。JavaScriptバックエンドを `CodemodeBackend` に改称し、`createCodemodeModule()` と `codemode:browser` を導入。

（出典: [GitHub Releases](https://github.com/cloudflare/computer/releases) / [コミット履歴](https://github.com/cloudflare/computer/commits/main)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Cloudflare Computer | Docker Sandboxes | AWS Nitro Sandboxes | Amazon Bedrock AgentCore Runtime |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 永続ファイルシステム | ◎<br><small>DO SQLite VFSを標準内蔵</small> | △<br><small>使い捨てマイクロVM前提</small> | △<br><small>EC2/外部ストレージ連携</small> | ◯<br><small>AWSサービスと連携可能</small> |
| **基本機能** | 軽量・高速実行 | ◎<br><small>V8 Isolate (Codemode)</small> | △<br><small>マイクロVM起動が必要</small> | ◯<br><small>Firecracker軽量VM</small> | ◯<br><small>サーバーレス実行基盤</small> |
| **基本機能** | フルLinux実行環境 | ◯<br><small>Containerバックエンド（実験的）</small> | ◎<br><small>隔離マイクロVMで標準対応</small> | ◎<br><small>EKS/ECS/EC2でハードウェア隔離</small> | ◯<br><small>コンテナベース実行に対応</small> |
| **エコシステム** | OSS / ライセンス | ◎<br><small>MITライセンス</small> | ×<br><small>プロプライエタリ</small> | ×<br><small>プロプライエタリ（AWS機能）</small> | ×<br><small>プロプライエタリ（マネージド）</small> |
| **エンタープライズ** | ハードウェア隔離・コンプライアンス | ◯<br><small>V8 Isolate + CF SOC2/ISO27001</small> | ◎<br><small>マイクロVMによる強固な隔離</small> | ◎<br><small>Nitro + Firecracker</small> | ◎<br><small>AWSエンタープライズ統制</small> |
| **非機能要件** | 日本語対応 | △<br><small>英語ドキュメントのみ</small> | △<br><small>英語中心</small> | ◯<br><small>AWS公式日本語情報あり</small> | ◯<br><small>AWS公式日本語情報あり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Cloudflare Computer** | DO SQLite VFS＋複数実行バックエンドを備えたエージェント向けOSSランタイム | コールドスタートの小さいIsolate実行と永続VFS、AI SDK連携、MIT OSS | コンテナ系バックエンドがExperimental、容量~10GB、CF基盤依存 | Cloudflare Workers上で高速・マルチテナントなAIエージェントの作業環境を構築したい場合 |
| **Docker Sandboxes** | AIコーディングエージェント向けの使い捨て可能な隔離マイクロVM | ローカル・開発者ワークフローと馴染む強力な隔離環境、無料開始可能 | 永続VFSと軽量Isolateのハイブリッド実行モデルではない | ローカルやCI上で既存のコーディングエージェントを安全に隔離実行したい場合 |
| **AWS Nitro Sandboxes** | Nitro System + FirecrackerでEKS/ECS/EC2をハードウェア隔離するAWS機能 | 追加料金なし（EC2標準料金のみ）で堅牢なハードウェア隔離を実現 | AWSインフラ前提、エージェント専用VFSやツールSDKは別途構築が必要 | 既存のAWSワークロードに対して高いセキュリティ隔離を適用したい場合 |
| **Amazon Bedrock AgentCore Runtime** | フレームワーク・モデル非依存のサーバーレスなエージェントホスティング基盤 | エンタープライズ統制・スケーラビリティ・AWS連携が強力 | プロプライエタリのマネージドサービスでOSSのような内部拡張は不可 | 大規模企業でAWSマネージド環境・日本語サポートを重視してエージェントを運用したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Cloudflare Computer（`@cloudflare/computer`）は、「AIエージェントに必要なのは毎回作り直す重いコンテナではなく、永続的で軽量に操作できるコンピュータである」という思想を実装した非常に注目度の高いOSSである。Durable Object SQLiteを正本とし、Stableな `CodemodeBackend` と必要に応じたコンテナ実行（`ContainerBackend` / `remote-exec`）を組み合わせる設計は、エージェントの応答性とマルチテナント隔離の課題を巧みに解決している。一方で、コンテナ系機能や同期プロトコルはまだExperimentalであり、FUSEのI/O制約や約10GBの容量上限を踏まえた適材適所の設計が求められる。
* **推奨されるチームやプロジェクト**:
  * すでにCloudflare Workers / Durable Objectsを採用している、またはエッジネイティブにAIエージェントSaaSを新規構築したいスタートアップ・開発チーム。
  * ファイル操作・Git・JavaScript処理を高速に行い、AI SDK / Pi / TanStack AIへすぐに組み込みたいプロジェクト。
* **選択時のポイント**:
  * 大規模モノレポでの頻繁なネイティブビルドや数GB超の依存関係インストールが主目的であれば、FUSE同期コストを避けられるDocker Sandboxesや専用マイクロVM基盤の方が適する。一方、ユーザー単位の軽量・永続的なエージェントワークスペースを低コストかつ迅速に立ち上げたい場合、Cloudflare Computerは有力な第一選択肢となる。
