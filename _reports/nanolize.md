---
title: nanolize 調査レポート
tool_name: nanolize
tool_reading: ナノライズ
category: AI開発ワークフロー
developer: NVIDIA Research (NVlabs)
official_site: https://nvlabs.github.io/nanolize/
date: '2026-12-26'
last_updated: '2026-12-26'
tags:
  - AI
  - オープンソース
  - エージェント
  - コーディング支援
  - 開発者ツール
description: NVIDIA Researchが開発した、既存リポジトリの肥大化を解消し、凍結された挙動テストとファイアウォールで検証しながらコーディングエージェントにスリムな再実装を行わせるオープンソースのワークフロー／ハーネス。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - AIエージェント開発者
    - 研究開発チーム
  latest_highlight: 2026年12月26日にTerraform・Swiftの差分テスト対応とJS/TS契約検証の強化をマージ
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 6
      reason: 再実装エージェントとテスト群をファイアウォールで隔離し、決定論的な検証器で挙動保持を保証する独自アーキテクチャ
    - point: 4
      reason: Apache License 2.0のオープンソースで無料利用でき、Python・C/C++・Rust・Go・JS/TS・Swift・Terraform等まで幅広く対応
    - point: 4
      reason: 公開ベンチマーク（23リポジトリ）で平均45.3%〜58.8%のトークン削減と1,318/1,318の検証通過を実証
    - point: 3
      reason: Claude Code・Codex・Antigravity CLI・MCPクライアント対応に加え、ほぼ毎日PRがマージされる極めて活発な開発
  minus_points:
    - point: -3
      reason: UIおよび公式ドキュメントは英語中心で、日本語対応が限定的（中国語マニュアルはあり）
    - point: -2
      reason: 大規模リポジトリの再実装やCode2Videoハーネス実行には多量のLLMトークンおよびGPUリソースを消費し得る
  summary: 肥大化したコードベースを検証付きでスリム化する革新的なOSSハーネスだが、実行コストと英語中心の運用には注意が必要。
links:
  github: https://github.com/NVlabs/nanolize
  documentation: https://nvlabs.github.io/nanolize/doc
relationships:
  related_tools:
    - Claude Code
    - OpenAI Codex CLI
    - Antigravity CLI
    - REA
    - RTK
    - TokenEconomizer
    - Repomix
---

# **nanolize 調査レポート**

## **1. 基本情報**

* **ツール名**: nanolize
* **ツールの読み方**: ナノライズ
* **開発元**: NVIDIA Research (NVlabs) — Efficient AI Team / Singapore Lab
* **公式サイト**: [https://nvlabs.github.io/nanolize/](https://nvlabs.github.io/nanolize/)
* **関連リンク**:
  * GitHub: [https://github.com/NVlabs/nanolize](https://github.com/NVlabs/nanolize)
  * ドキュメント: [https://nvlabs.github.io/nanolize/doc](https://nvlabs.github.io/nanolize/doc)
  * 技術論文 (arXiv): [Nanolize Code with Agents (arXiv:2612.10354)](https://arxiv.org/abs/2612.10354)
  * コミュニティ (Discord): [https://discord.com/invite/dfVuTAB4GD](https://discord.com/invite/dfVuTAB4GD)
* **カテゴリ**: AI開発ワークフロー
* **概要**: nanolizeは、NVIDIA Research（NVlabs）が2026年12月に公開したオープンソース（Apache License 2.0）のコードスリム化ワークフロー／ハーネスです。長年の後方互換レイヤーや抽象化、エージェントが生成した不要コードによって肥大化した既存リポジトリを、凍結された挙動検証（テスト・ベースライン出力）で担保しながら、コーディングエージェントにゼロからコンパクトな「nanoリポジトリ」へと再実装させます。また、最初から軽量なコードを書かせる汎用スキル `nano-skill` や、手続き型動画生成向けの `nano-code2video` も同梱されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 現代のOSSライブラリやAIエージェントが継続的に編集するリポジトリは、オプション機能・後方互換層・散在する抽象化によって肥大化しやすい。この構造的ノイズが人間の認知負荷とAIコーディングエージェントのトークン消費量を押し上げる課題を、単なる圧縮や局所リファクタリングではなく「検証付きの再実装」によって根本から解消する。
* **想定利用者**: AIコーディングエージェントを日常的に運用するソフトウェアエンジニア、大規模OSSを自社向けに軽量化・保守したい研究開発チーム、プロシージャル動画生成（Blender / Three.js / GLSL）をエージェントで自動化するクリエイティブ技術者。
* **利用シーン**:
  * 既存ライブラリ（Python、C/C++、Rust、Go、JS/TS等）から必要な機能セット（`scope`）だけを残し、エージェントが低トークンで理解・改修できる軽量版リポジトリを生成する。
  * 新規プロジェクト開発の最初から `nano-skill`（`nano-coding`）をエージェントに組み込み、過剰設計や不要な抽象化の混入を防ぐ。
  * `product=video` モードや `nano-code2video` ハーネスを用いて、レンダリング結果の視覚的・完全一致を検証しながら動画生成コードのスリム化やブリーフからの3D映像生成を行う。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["対象リポジトリと保持機能を指定"]
    F["生成されたnanoリポジトリを確認"]
  end
  subgraph Controller["nanolize制御・CLI"]
    B["分離worktreeを作成し環境を診断"]
    E["結果をレポート・ダッシュボード出力"]
  end
  subgraph TestDesigner["テスト設計・検証器"]
    C["元コードから挙動チェックを強化・凍結"]
    D2["決定論的チェックを実行し合否判定"]
  end
  subgraph AuthorAgent["実装エージェント"]
    D1["テスト非参照の空環境でゼロから再実装"]
  end
  A --> B
  B --> C
  C -->|"仕様のみ伝達"| D1
  D1 -->|"候補コードを提出"| D2
  D2 --> E
  E --> F
```

* **代表的な流れ**: ユーザーが対象リポジトリと保持したい機能を指定すると、nanolizeは元の作業ツリーを変更せずに分離worktreeを構築します。テスト設計側が元リポジトリから挙動チェックを強化・凍結した後、実装エージェントはテスト本体を見られない隔離環境で再実装を行い、決定論的な検証器が合否を判定して結果を返します。

## **3. 主要機能**

* **検証ファイアウォール付き再実装ワークフロー**: テスト設計（Test Designer）、再実装（Author Agent）、検証（Verifier）、全体制御（Controller）の役割を分離し、実装エージェントがテストコードを参照してチート・過学習することを防ぐ。
* **凍結された挙動チェック（Frozen Behavior Checks）**: 再実装前に元リポジトリのテストとベースライン出力を強化・凍結し、LLMの主観ではなく決定論的なコード実行・JUnitレポート比較・終了ステータス／出力比較によって挙動保持を検証する。
* **機能スコープ選択とトークン削減**: 全機能の保持だけでなく、利用したい機能サブセットのみを選択して再実装できる。公開実験では、Pythonの9リポジトリ（Detectron2等）で平均45.3%、多言語14リポジトリで平均58.8%のソースコードトークン削減を達成している。
* **多言語・マルチエコシステム対応**: PythonおよびNode.js（JavaScript/TypeScript）に加え、C、C++、Rust、Go、Swift（SwiftPM）、Terraformなどの差分テスト・ビルド連携に対応している。
* **プロダクトモード（`product=video`）**: 動画生成リポジトリ向けに、レンダリングされた映像の視覚的一致（`accept=visual` + 音声ビット一致）やフレーム単位の完全一致（`accept=exact`）、非決定論レンダリング向けの許容誤差判定（Toleranceモード）を備える。
* **マルチエージェント・ハーネス連携**: Claude Code、OpenAI Codex CLI、Antigravity CLI（Gemini）向けプラグインに加え、汎用MCPサーバー（`nanolize serve`）を提供し、その他のMCP対応エージェントや `pi` からも利用できる。
* **安全な分離実行とライブ実行ダッシュボード**: 元リポジトリのチェックアウトやブランチを変更せず、隣接する `nanolize-runs/<repository>/` 配下の分離Git worktree上で実行される。Linuxではbubblewrap（`bwrap`）によるサンドボックス隔離を標準サポートし、ブラウザ向けの実行状況ダッシュボードや軌跡（Trajectory）回放ビューアを備える。
* **同梱スキル `nano-skill` / `nano-code2video`**: 既存コードの削減だけでなく、最初から簡潔なコードを書くための `nano-coding` スキルと、3Dシーン構築・カメラアニメーション・音声同期を支援する `nano-code2video` スキルおよびSlurmクラスタ向けマルチエージェントハーネスを同梱する。
* **パフォーマンス回帰検証（`performance=on`）**: 任意オプションで既存ベンチマークコマンド（`go test -bench`、`cargo bench` 等）を実行し、スリム化後の実行速度劣化を検知・管理できる。

## **4. 動作原理・システム構成**

```mermaid
flowchart TB
  subgraph Host["ホスト環境・元リポジトリ"]
    Repo["元Gitリポジトリ (読取専用ベースライン)"]
    CLI["nanolize CLI / MCPサーバー"]
  end
  subgraph Workspace["分離実行空間 (nanolize-runs)"]
    WT["隔離Git worktree"]
    Index["構造インデックス (codegraph)"]
    Frozen["凍結テスト群・ベースライン出力"]
  end
  subgraph Firewall["検証ファイアウォール (権限隔離)"]
    TD["テスト設計エージェント"]
    Author["実装エージェント (bwrap隔離)"]
    Verifier["決定論的検証器 (非LLM判定)"]
  end
  subgraph Output["出力・可視化"]
    Nano["nanoリポジトリ候補"]
    Dash["実行ダッシュボード・軌跡回放"]
  end
  Repo --> CLI
  CLI --> WT
  WT --> Index
  WT --> TD
  TD --> Frozen
  Index -->|"構造・仕様のみ提供"| Author
  Author --> Nano
  Nano --> Verifier
  Frozen --> Verifier
  Verifier -->|"失敗ケース名のみ通知"| Author
  Verifier --> Dash
```

* **アーキテクチャ**: ローカルファーストのPython製CLI／MCPサーバーおよびマルチエージェント・オーケストレーションハーネスです。クラウドサービスにコードを送信する独自SaaSではなく、ユーザーが認証済みの外部コーディングエージェント（Claude Code、Codex、Antigravity CLI等）をランナーとして呼び出し、ローカルまたはSlurmクラスタ上で完結します。
* **主要コンポーネントとデータフロー**:
  * **CLI・MCPサーバー**: `nanolize/cli.py`、`nanolize/mcp_server.py` がエントリポイントとなり、診断（`doctor`）、実行、停止（`stop`）、トークン計測、ダッシュボード配信を制御する。
  * **構造インデックス**: `codegraph` を利用してリポジトリ構造を解析し、依存関係やスコープ境界を把握する。
  * **検証・差分テスト基盤**: `nanolize/differential_testing.py`、`nanolize/check_sandbox.py`、`nanolize/confinement.py` 等が、ビルド生成物・JUnitレポート・終了コード・出力ハッシュを元リポジトリと比較する。
  * **プロダクト検証基盤**: `nanolize/product_video.py`、`nanolize/product_visual.py`、`nanolize/product_trace.py` 等が、`strace` やFFmpegを用いてレンダリング時に参照されたファイル集合（need set）と映像出力を検証する。
* **特筆すべき要素技術**:
  * **OSレベル隔離（bubblewrap）**: Linux環境ではClaude Code・Antigravityランナーや `product=video` レンダリングで `bwrap` を使用し、未許可パスへのアクセスを遮断する。
  * **厳格な情報非対称性**: 実装エージェントにはテスト実装を見せず、失敗時は失敗したケース名など最小限のフィードバックのみを渡すことで、仕様の一般化を強制する。
  * **トークン計測**: `tiktoken`（`cl100k_base`、`0.12.0`）を内蔵し、元リポジトリと再実装版のコードトークン数を再現性高く比較する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.11以上（公式クイックスタートではPython 3.12を推奨）および Git
  * Linux環境でClaude Code / Antigravityランナーまたは `product=video` を使う場合は bubblewrap（`bwrap`）
  * テストや動画検証を行う場合は対象言語のツールチェーン、CI相当では Node.js・FFmpeg・`strace`
  * 利用するコーディングエージェント（Claude Code、Codex CLI、Antigravity CLI等）のログイン・認証済みアカウント（nanolize自体のアカウント登録は不要）
* **インストール/導入**:

  ```bash
  # nanolize CLI のインストール (uv推奨)
  uv tool install --python 3.12 git+https://github.com/NVlabs/nanolize.git

  # Claude Code プラグインとして追加する場合
  claude plugin marketplace add https://github.com/NVlabs/nanolize.git
  claude plugin install nanolize@nanolize

  # Codex CLI プラグインとして追加する場合
  codex plugin marketplace add https://github.com/NVlabs/nanolize.git
  codex plugin add nanolize@nanolize

  # Antigravity CLI プラグインとして追加する場合
  agy plugin install https://github.com/NVlabs/nanolize.git
  ```

  `uv` を使わない場合は `pipx install git+https://github.com/NVlabs/nanolize.git` や標準 `venv` による導入手順もREADMEで案内されています。

* **初期設定**:
  * 対象リポジトリのクリーンなGitチェックアウトを用意し、`nanolize doctor` で実行環境の要件を確認する。
  * 汎用MCPクライアントで利用する場合は `nanolize serve` でMCPサーバーを起動して接続する。
* **クイックスタート**:

  ```bash
  # 事前診断
  nanolize doctor path/to/repo

  # Claude Code上での実行例
  /nanolize:nanolize path/to/repo

  # 動画生成リポジトリ向けのプロダクトモード実行例
  /nanolize:nanolize path/to/repo product=video
  ```

  単一ジョブを停止したい場合は実行ページの「Cancel run」を使用する。`nanolize stop` は同一マシン上の他のアクティブジョブも停止し得るため、先に `nanolize stop --dry-run` で対象プロセスを確認することが推奨されている。

## **6. 特徴・強み (Pros)**

* **テスト非参照ファイアウォールによる高い信頼性**: 実装エージェントにテストを見せまいとする仕組みと、LLM判定に頼らない決定論的検証器の組み合わせにより、テスト改ざんや見せかけの最適化を防げる。
* **実証済みの大幅なトークン削減効果**: 技術論文（arXiv:2612.10354）では、Python 9リポジトリで平均45.3%、多言語14リポジトリで平均58.8%のコードトークン削減と、全1,318件の凍結チェック通過が報告されている。さらにDetectron2の下流タスクでエージェントの消費トークンが36.5%削減されたと示されている。
* **既存作業ツリーを汚さない安全設計**: 実行は隣接する `nanolize-runs/` 配下の分離Git worktree内で行われ、元ブランチは変更されない。
* **幅広いエージェント・言語への対応**: 特定のIDEやモデルにロックインされず、Claude Code、Codex、Antigravity CLI、MCP対応クライアントを横断的に活用できる。
* **コード以外の成果物検証（Code2Video）まで拡張**: テキストのユニットテストだけでなく、レンダリング動画の視覚・音響品質まで検証対象とするユニークな設計を持つ。

## **7. 弱み・注意点 (Cons)**

* **日本語対応が限定的**: 公式サイト・README・エラーメッセージは英語中心（マニュアルには中国語版 `manual.zh-CN.md` があるが、日本語版は未整備）である。
* **初期再実装の計算コスト・トークン消費**: 再実装には複数エージェントの反復実行が必要になる。特に `nano-code2video` の高品質ショーケース映像（例: Apollo 11）では大規模なトークン・GPU時間を要した実績が公開されており、予算管理が不可欠である。
* **コメント・ドキュメント削減に伴う可読性の trade-off**: コミュニティの分析でも指摘されている通り、トークン削減量の一部にはコメントやdocstringの削ぎ落としが含まれる場合があるため、人間が直接保守する部分では保持方針の見直しが必要になる。
* **テスト環境・ビルドシェルの整備前提**: Python・Node以外の言語では環境構築を自動準備しないため、ホスト側で準備レシピ（preparation recipe）やビルドツールチェーンを用意する必要がある。
* **公開直後の非常に新しいプロジェクト**: 2026年12月公開の研究プロジェクトであり、仕様変更やデフォルト挙動の変更（例: `product=video` のデフォルト変更）が速いペースで行われている。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版 (Apache 2.0)** | 無料 | nanolize本体・CLI・MCPサーバー・`nano-skill`・`nano-code2video` ハーネスを無償で利用可能 |

* **課金体系**: ソフトウェア本体は無料（Apache License 2.0）。ただし、実行時に呼び出す外部LLM／コーディングエージェント（Claude Code、Codex等）のAPI・サブスクリプション料金、および `nano-code2video` 等でGPUクラスタを使う場合のコンピュート費用は利用者負担となる。
* **無料トライアル**: オープンソースのため制限なく無料利用可能。`nano-code2video` ハーネスにはモデル課金を発生させずにパイプライン動作を確認できるCPUスモークテスト（`examples/smoke/start.sh`）が用意されている。

## **9. 導入実績・事例**

* **導入企業**: NVIDIA Research（開発元）による公開ベンチマーク・ショーケースが中心。商用企業の導入事例は公式サイト・リポジトリ上では公開されていない。
* **導入事例**:
  * **Detectron2等の大規模OSS再実装**: 23のオープンソースリポジトリ（Python、C++、C、Rust、Go、JavaScript、TypeScript）を再実装し、全1,318件の凍結挙動チェックに合格した事例がプロジェクトページおよび `github.com/nanolize` に公開されている。
  * **Nano Code2Videoショーケース映像**: ブリーフからBlender等の3D映像を生成する事例として、*Apollo 11*（232秒）、*Rally in the Rain*（40秒）、*Space Elevator*（28秒）、*Nano Interstellar*（30秒）などがソースコード・消費トークン・GPU時間とともに公開されている。
* **対象業界**: AI・機械学習研究開発、OSSライブラリ保守、ソフトウェア開発ツール、手続き型3D／映像制作の分野での検証・活用が報告されている。

## **10. サポート体制**

* **ドキュメント**: [公式サイトのドキュメント](https://nvlabs.github.io/nanolize/doc)（概念説明、検証モデル、CLIオプション、プロダクトモード、他言語ガイド、FAQ）およびGitHub内の `docs/` が非常に充実している。英語版に加えて中国語マニュアル（`docs/manual.zh-CN.md`）も収録。
* **コミュニティ**: 公式 [Discordサーバー](https://discord.com/invite/dfVuTAB4GD) と GitHub Issues / Pull Requests が公開されており、外部コントリビューターからのPRも活発にマージされている。
* **公式サポート**: オープンソースの研究プロジェクトであるため、商用SLA付きの電話・メールサポート窓口は公式サイトでは公開されていない。セキュリティ脆弱性の報告のみ NVIDIA PSIRT（Webフォーム / `psirt@nvidia.com`、PGP暗号化推奨）で受け付けている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Python製CLIコマンド（`nanolize`）および標準MCP（Model Context Protocol）サーバー（`nanolize serve`、`mcp>=2.3,<3`）を提供する。REST API等のクラウドSaaS APIは提供していない。
* **外部サービス連携**:
  * Claude Code（公式プラグインマーケットプレイス経由）
  * OpenAI Codex CLI（公式プラグインマーケットプレイス経由）
  * Antigravity CLI / Gemini（`agy plugin install` 経由）
  * `pi` などの汎用エージェント／MCPクライアント
  * Git / 分離Git worktree
  * bubblewrap（`bwrap`、Linuxサンドボックス）
  * Slurm（GPUクラスタ・`nano-code2video` 実行向け）
  * FFmpeg / Blender 4.5 LTS / `strace`（`product=video`・動画生成向け）
  * codegraph（リポジトリ構造インデックス構築）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python** | ◎ | テスト設計・環境準備・knockout検証まで最も手厚い標準サポート | 特になし（Pytest等のクリーンなテスト構成推奨） |
| **Node.js (JS/TS)** | ◎ | 契約検証やTS診断、ESモジュール解析に専用サポートあり | 設定ファイルやtsconfigの構成確認が必要 |
| **C / C++ / Rust / Go** | ◯ | ビルドシェル指定時にテスト設計とknockout検証に対応 | 環境準備レシピとツールチェーンは利用者側で用意 |
| **Swift / Terraform** | ◯ | 差分テストやSwiftPM/JUnit連携を2026年12月に追加済み | 導入直後のためエッジケースに注意 |
| **Blender / Three.js / GLSL** | ◎ | `product=video` と `nano-code2video` により視覚・完全一致検証に対応 | Linux + `bwrap` + FFmpeg、大規模時はGPUクラスタが必要 |

## **12. セキュリティとコンプライアンス**

* **認証**: nanolize自体はローカル実行ツールのため、独自のユーザー認証・SSO・2段階認証機能は持たない。連携する外部コーディングエージェント（Claude Code、Codex、Antigravity CLI等）側の認証情報・OAuthログインを使用する。
* **データ管理**: 実行データ・分離worktree・検証記録はローカル（または指定されたSlurm共有ストレージ）の `nanolize-runs/<repository>/` 配下に保存される。ただし、ランナーとして呼び出すLLMプロバイダー側へのコード送信・保持ポリシーは各エージェント／モデル提供元の規約に従う。Linux環境では `bwrap` サンドボックスによるファイルアクセス隔離を行う。
* **準拠規格**: オープンソースの研究ツールであり、ISO27001・SOC2・ISMAP等の商用クラウド認証取得状況は公式サイトでは公開されていない。ライセンスはApache License 2.0、脆弱性報告プロセスは [NVIDIA PSIRT](https://www.nvidia.com/en-us/support/submit-security-vulnerability/) に準拠している。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: エージェント上からのスラッシュコマンド（`/nanolize:nanolize path/to/repo` 等）を起点とするため操作自体はシンプル。実行中はブラウザで確認できるライブ実行ダッシュボードや軌跡回放ビューアが用意されており、大規模な長時間ジョブでも状況を追いやすい。
* **学習コスト**: 既存リポジトリにそのまま適用する基本操作は比較的容易だが、`scope`・`parallel`・`pair`・`carry`・`performance`・`product=video` などの豊富なオプションや、他言語向けの準備レシピ（preparation recipe）設計、`bwrap`／Slurm環境の構築まで使いこなすには一定のエンジニアリング知識を要する。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **まず `nanolize doctor` で事前診断する**: 対象リポジトリのクリーンなGitチェックアウトに対し、`bwrap` やビルドツールの不足を先に解消する。
  * **用途に応じてスコープを絞る**: 全機能を一括で再実装するのではなく、必要な機能セットだけを選択する方がトークン削減効果と成功率が安定する。
  * **新規開発は `nano-skill` から始める**: 肥大化後に `nanolize` で作り直すのではなく、プロジェクト初期から `nano-coding` スキルをエージェントに組み込んで軽量設計を維持する。
  * **長時間ジョブの停止は安全に行う**: 単一ジョブの停止は実行ページの「Cancel run」を使い、`nanolize stop` を実行する場合は必ず `--dry-run` で影響範囲を確認する。
* **陥りやすい罠 (Antipatterns)**:
  * **未コミット変更のあるツリーで実行する**: ベースライン比較や分離worktreeの再現性を損ねるため、クリーンなチェックアウトを使用する。
  * **テストが貧弱なまま再実装を走らせる**: 挙動保持の根拠は凍結チェックに依存するため、テストカバレッジが低い領域では意図しない振る舞いの欠落が起き得る。
  * **GPU上限を確認せず `supply` を実行する**: `nano-code2video` の本番設定例は最大80 GPUなどの上限設定を持つため、課金発生前に必ず上限と見積もりを確認する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/AI_Agents`、`r/coolgithubprojects` 等）、Hacker News、技術メディア（The Decoder等）およびGitHubコミュニティの反応。2026年12月公開の新規OSS研究ツールの為、G2、Capterra、ITreviewにレビューの登録なし。
* **総合評価**: 定量スコア登録なし（GitHubスター数: 3,181 / フォーク数: 233、2026年12月26日時点）。
* **ポジティブな評価**:
  * **ファイアウォール設計への高評価**: 実装エージェントとテスト設計・検証器を明確に分離し、LLMに自己採点させない設計が「仕様駆動ソフトウェアファクトリー」の好例として高く評価されている（Hacker News / Reddit）。
  * **トークン経済性への実用的な着眼点**: 自律コーディングループの普及に伴い、コードベースのトークン肥大化がコストのボトルネックになっている課題に正面から向き合うアプローチが支持されている（Reddit `r/AI_Agents`）。
  * **検証結果の透明性**: 23リポジトリの変換結果や、`nano-code2video` の消費トークン・モデルコスト・GPU時間まで含めて公開する姿勢が信頼感につながっている。
* **ネガティブな評価 / 改善要望**:
  * **コメントやdocstring削減への懸念**: 削減されたトークンの中にはコメントや内部ドキュメントが多く含まれるケースがあり、人間が保守する際の文脈喪失に注意が必要だという指摘がある（独立系レビュー・動画解説）。
  * **実行コストの高さ**: 大規模リポジトリのゼロベース再実装やマルチエージェント動画生成では、初期のトークン消費やGPUコストが非常に大きくなりやすい点が議論されている。
  * **非Python言語・非Linux環境での手間**: Python/Node以外のビルド設定やLinux `bwrap` 前提の要件など、環境構築ハードルに関する改善課題がGitHub Issues/PRで活発に扱われている。
* **特徴的なユースケース**:
  * 既存の大規模OSS（Detectron2等）をエージェントが読みやすい「nano版」へ変換し、その後の機能改修・調査タスクのトークンコストを削減する利用法。
  * 既存コードの削減だけでなく、`nano-skill` をエージェントの常駐ルールとして導入し、日次のコード生成をスリムに保つ利用法。

## **16. 直近半年のアップデート情報**

* **2026-12-26**: TerraformおよびSwiftの差分テスト対応を追加し、JS/TSのエクスポート検証・封じ込めとCIのシャード内並列実行を強化（PR #92、PR #91）。
* **2026-12-25**: Antigravity CLIランナー（`agy`）でのLinuxキーリング連携OAuthログインに対応（PR #80）。あわせてケース数0のチェックを合格扱いしない修正（PR #88）や、`nano-code2video` ハーネスソースへのSPDXヘッダー付与（PR #89）を反映。
* **2026-12-24**: Blender Pythonの終了コード検証修正（PR #83）やコミュニティPR群の統合を実施。
* **2026-12-18**: **v1.1 リリース**（PR #70、`pyproject.toml` 上は現在 `1.2` へ進行中）。安定性向上と機能拡張を実施。
* **2026-12-13〜2026-12-14**: 「Start nano. Stay nano.」のスローガン刷新、およびYouTubeチュートリアル動画のREADMEへの追加。
* **2026-12-07**: **nanolize 1.0**（初期公開版、PR #1）をGitHubでオープンソース公開し、Gemini / Antigravity対応や解説動画リンクを整備。

(出典: [NVlabs/nanolize GitHub リポジトリ](https://github.com/NVlabs/nanolize/commits/main))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | nanolize | RTK | TokenEconomizer | Repomix |
|:---:|:---|:---:|:---:|:---:|:---:|
| **目的・アプローチ** | コードベース自体のスリム化・再実装 | ◎<br><small>検証付きでゼロから再実装</small> | ×<br><small>CLI出力の圧縮に特化</small> | ×<br><small>ツール出力・コンテキスト最適化</small> | ×<br><small>単一ファイルへパッキング</small> |
| **トークン最適化** | 実行時出力・コンテキスト圧縮 | △<br><small>下流タスクのトークン削減が主目的</small> | ◎<br><small>CLIコマンド出力を圧縮</small> | ◎<br><small>エージェントのトークン消費を最適化</small> | ◯<br><small>コメント除去等でパックサイズ調整</small> |
| **検証・安全性** | 凍結テスト・ファイアウォール検証 | ◎<br><small>決定論的検証器＋隔離実行</small> | -<br><small>該当なし</small> | -<br><small>該当なし</small> | -<br><small>該当なし</small> |
| **対応範囲** | マルチエージェント／MCP連携 | ◎<br><small>Claude Code / Codex / agy / MCP</small> | ◯<br><small>主要CLIエージェント対応</small> | ◯<br><small>主要エージェント対応</small> | ◯<br><small>MCP・LLMワークフロー連携</small> |
| **非機能要件** | OSSライセンス・無料利用 | ◎<br><small>Apache 2.0・無料</small> | ◎<br><small>オープンソース・無料</small> | ◎<br><small>オープンソース・無料</small> | ◎<br><small>オープンソース・無料</small> |
| **非機能要件** | 日本語ドキュメント対応 | ×<br><small>英語・中国語中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | ◯<br><small>日本語対応あり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **nanolize** | 既存リポジトリを検証付きでスリムな実装に作り直すOSSハーネス | 構造的なコード肥大化そのものを解消でき、凍結テストで挙動保持を保証 | 初期再実装にトークン・時間コストがかかり、英語中心 | 長年肥大化したライブラリやOSSをエージェント向けに根本から軽量化したい場合 |
| **RTK** | コーディングエージェントが実行するCLIコマンド出力を圧縮するプロキシ | 導入が軽く、既存リポジトリを変更せず即座にトークンを節約できる | コードベース自体の構造的肥大化は解消しない | 既存コードをそのまま維持し、日々のCLI実行ログのトークン消費を減らしたい場合 |
| **TokenEconomizer** | エージェント向けのトークン消費最適化プラグイン | 既存ワークフローに組み込みやすく、オーバーヘッドが少ない | 挙動検証付きのコード再実装機能は持たない | 既存のAIコーディング環境のランニングコストを手軽に抑えたい場合 |
| **Repomix** | リポジトリ全体をLLMが読みやすい単一ファイルへ変換するツール | 手軽で日本語ドキュメントも充実し、コードレビューや質問投入に便利 | 再実装や自動テスト検証は行わない | リポジトリ全体を一度にLLMへ渡して分析・設計相談をしたい場合 |

## **18. 総評**

* **総合的な評価**:
  * nanolizeは、「AIエージェントのトークン消費を減らす」という課題に対し、出力圧縮やプロンプト工夫ではなく**ソフトウェアの構造そのものを検証付きで作り直す**という根本的かつ野心的なアプローチを提示した注目プロジェクトです。テスト非参照のファイアウォールと決定論的検証器の設計は非常に完成度が高く、Apache 2.0のOSSとして活発に改善が進められています。
* **推奨されるチームやプロジェクト**:
  * 肥大化したオープンソースや社内基盤をAIエージェントで継続保守・研究開発したいチーム、複数エージェント（Claude Code、Codex、Antigravity CLI等）を横断的に活用してハーネスエンジニアリングを推進したい開発組織、またプロシージャル動画生成の検証・自動化に取り組むチームに強く推奨できます。
* **選択時のポイント**:
  * 既存コードを変更せず即座にトークン消費を抑えたいだけであればRTKやTokenEconomizerのような軽量最適化ツールが適しています。一方、コードベースの構造的な冗長性を根本から解消し、以降の長期的なエージェント運用コストを下げたい（かつ初期再実装のコストと環境整備を受け入れられる）場合に、nanolizeは他に代えがたい選択肢となります。
