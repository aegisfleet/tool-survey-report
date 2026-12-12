---
title: Anneal 調査レポート
tool_name: Anneal
tool_reading: アニール
category: コード品質/静的解析
developer: Google
official_site: https://anneal.rs
date: '2026-12-13'
last_updated: '2026-12-13'
tags:
  - 形式検証
  - 静的解析
  - オープンソース
  - 開発者ツール
  - Rust
description: Lean 4定理証明支援系を用いてunsafeコードを含むRustプログラムの未定義動作不在と機能的正当性を数学的に検証するGoogle製オープンソース形式検証フレームワーク。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Rust開発者
    - システムエンジニア
    - セキュリティエンジニア
  latest_highlight: 2026年12月にanneal-v0.2.0-alpha.18をリリースし、SeqCst・ORC11並行性対応やProfile v2検証を拡充
  update_frequency: 高
evaluation:
  score: 80
  base_score: 70
  plus_points:
    - point: 10
      reason: Lean 4カーネルと独立した外部カーネル（nanoda/con-ron）による数学的証明検査と極小TCB設計
    - point: 5
      reason: lean-miri・MiniRustとの形式リファインメント証明およびrustc/Miriとの差分テストによる意味論の厳格な裏付け
    - point: 5
      reason: AIコーディングエージェントの報酬ハッキング対策（OSサンドボックス隔離・構文プリフライト・TCB監査ログ）を標準装備
    - point: 3
      reason: BSD-2-Clause / Apache-2.0 / MITのトリプルライセンスによるオープンソース無料公開
  minus_points:
    - point: -5
      reason: アルファ品質（Stage 0）であり、デフォルトのProfile v1はポインタ非依存のスカラーサブセットに限定
    - point: -5
      reason: Lean 4での仕様・証明記述および形式手法に関する高い学習コストが必要
    - point: -3
      reason: 公式ドキュメント・CLI出力・エラーメッセージともに日本語非対応
  summary: AI時代のunsafe Rust検証を見据えた革新的な形式検証フレームワークだが、現在はアルファ段階であり高度な専門知識を要する。
links:
  github: https://github.com/google/anneal
  documentation: https://github.com/google/anneal/blob/main/docs/README.md
relationships:
  related_tools:
    - Rocq
---

# **Anneal 調査レポート**

## **1. 基本情報**

* **ツール名**: Anneal
* **ツールの読み方**: アニール
* **開発元**: Google（Fuchsia Authors / Google LLC）
* **公式サイト**: [https://anneal.rs](https://anneal.rs)
* **関連リンク**:
  * GitHub: [https://github.com/google/anneal](https://github.com/google/anneal)
  * ドキュメント: [https://github.com/google/anneal/blob/main/docs/README.md](https://github.com/google/anneal/blob/main/docs/README.md)
* **カテゴリ**: コード品質/静的解析
* **概要**: Annealは、Googleが開発・公開しているRustプログラム向けのオープンソース形式検証フレームワークである。Rustの型システムだけでは保証できない `unsafe` ブロックのメモリ安全性（未定義動作の不在）や、開発者が定義した機能的正当性の仕様を、定理証明支援系 Lean 4 を用いて機械的に証明・検証する。検証結果として、何が証明され、何が仮定され、何が未検証であるかを明示した人間が監査可能な「レシート（Receipt）」を出力する点が大きな特徴である。

## **2. 目的と主な利用シーン**

* **解決する課題**: Rustは安全なコード（Safe Rust）に対してコンパイル時にメモリ安全性を保証するが、`unsafe` コードやビジネスロジック・不変条件などの機能的正当性は型システムで表現しきれない。また、近年普及するAIコーディングエージェントが仕様や証明を自動生成する際、テストをすり抜ける「報酬ハッキング（Reward Hacking）」によって見かけ上だけ検証をパスさせるリスクも課題となっている。Annealは、信頼境界（TCB）を極小化しつつ機械的な証明検査を行うことで、これらの課題を解決する。
* **想定利用者**: 低レイヤーのシステムプログラミングを行うRust開発者、OS・組み込み・暗号ライブラリ（`zerocopy` 等）のメンテナ、セキュリティクリティカルな基盤を扱うエンジニア、形式検証の研究者。
* **利用シーン**:
  * `unsafe` Rustコードにおける未定義動作（UB）の完全不在の数学的証明
  * 開発者が定めた事前条件・事後条件（コントラクト）に対する関数の機能的正当性検証
  * AIコーディングエージェントが生成したRustコードおよびLean 4証明の、信頼境界を分離したCI自動監査

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者 / AIエージェント"]
    A["Rustコード・Lean仕様・証明を作成"]
    F["レシートとTCB監査ログを確認"]
  end
  subgraph CargoAnneal["cargo-anneal (オーケストレータ)"]
    B["request.jsonと入力ダイジェストを検証"]
    D["OSサンドボックス内で検証を実行"]
    E["Receipt v3を生成して出力"]
  end
  subgraph RustcCapture["rustc-capture (MIR抽出器)"]
    C["rustc MIRを捕捉しLean定義へ変換"]
  end
  subgraph LeanKernel["Lean 4カーネル (信頼境界コア)"]
    G["構文プリフライトと証明項の再生検証"]
  end
  A --> B
  B --> C
  C --> D
  D --> G
  G --> E
  E --> F
```

* **代表的な流れ**: 開発者（またはAIエージェント）がRustコードとLean 4の仕様・証明を用意して `cargo anneal verify` を実行すると、`rustc-capture` がコンパイラのMIR（中間表現）を機械的に抽出する。続いて `cargo-anneal` がLinuxのOSサンドボックス（`bwrap` または `Landlock+seccomp`）内で構文プリフライトとLean 4カーネルによる証明検証を行い、最終的に証明済み範囲と前提条件をまとめた監査用レシート（Receipt Schema v3）を返却する。

## **3. 主要機能**

* **コンパイラMIRの機械的キャプチャ（`rustc-capture`）**: 固定バージョンの `rustc` における型検査・借用検査後の `Runtime(PostCleanup)` MIRを、Rust側での意味論的正規化を行わずに1対1でLean 4データ定義へ転写する。
* **Lean 4カーネルによる証明検証**: 証明の「探索」と「検証」を完全に分離し、小さな型検査カーネルが第一原理から証明項（Proof Term）を検証することで、バグや悪意あるタクティクによる偽陽性を防止する。
* **外部独立カーネルでの証明再生（`nanoda` / `con-ron`）**: Leanカーネル自体のバグへの備えとして、完了した証明項をNDJSON形式でエクスポートし、独立した外部Leanカーネルで再検証する機能を備える（Lean `v4.35.0+` 向けオプトイン機能）。
* **監査可能なレシート出力（Receipt Schema v3）**: 検証対象スコープ、コンパイルフラグ、入力ハッシュ、サンドボックス方式、除外項目、および仮定事項を厳密にバインドしたJSON形式および人間向けの検証カードを出力する。
* **Linux OSサンドボックス隔離（`ExecSeal`）**: 信頼できないLean証明コードがホスト環境や検証アーティファクトを改ざんしないよう、Linux上で `bubblewrap`（Tier 1）または `Landlock+seccomp`（Tier 2）を用いてエラボレーションを隔離実行する。
* **デフォルト拒否の構文プリフライト検査**: 仕様モジュール（`Spec`）や理論モジュールに対し、許可リスト方式の構文検査を実行し、`sorry`、独自 `axiom`、`native_decide`、`@[implemented_by]` などの抜け道を事前に遮断する。
* **参照意味論との形式的裏付け（`lean-miri` / `MiniRust`）**: Anneal独自のMIR意味論が正しいことを保証するため、CI上で `lean-miri` に対するリファインメント・障害等価性定理を証明し、`MiniRust` 仕様とも照合している。
* **AIエージェント向けスキル同梱（`cargo anneal skill`）**: `cargo-anneal`、`spec-authoring`、`proof-scaling`、`boundary-audit` の4つのエージェント向け指示スキルをバイナリに同梱し、AIによる仕様作成と証明支援を標準サポートする。

## **4. 動作原理・システム構成**

Annealは、監査可能性（Auditability）と証明の安定性（Proof Stability）という相反する要件を両立するため、信頼境界（`trusted/`）と非信頼領域（`theory/`、`correspondence/`、`tools/`）を厳格に分離した**3ステージのMIR検証パイプライン**を採用している。

```mermaid
flowchart TB
  subgraph Stage1["Stage 1: 機械的キャプチャ (trusted/rustc-capture)"]
    R["Rustソースコード"] --> RC["rustc_driverフック<br>Runtime(PostCleanup) MIR抽出"]
    RC --> ML["Mir.lean / コンパイラ事実出力"]
  end
  subgraph Stage2["Stage 2: 信頼境界とMIR意味論 (trusted/lean)"]
    ML --> AST["Trusted.MirAst / MirSemantics<br>(M_anneal 検証用意味論)"]
    AST --> THM["トップレベル定理<br>CrateTheorem / UnitTheorem"]
  end
  subgraph Stage3["Stage 3: 非信頼の証明エンジンと対応証明 (theory / correspondence)"]
    THM --> WP["theory/ (最弱事前条件 MirWp 等)<br>ユーザー仕様・証明"]
    CORR["correspondence/ & vendor/lean-miri<br>(CI Pass 2 でリファインメント証明)"] -.->|"意味論の正当性をCIで担保"| AST
  end
  subgraph Audit["監査・隔離ゲート (anneal-audit / ExecSeal)"]
    WP -->|"OSサンドボックス + 構文プリフライト"| KERNEL["Lean 4カーネル検証"]
    KERNEL --> RECEIPT["Receipt Schema v3 出力"]
  end
```

* **アーキテクチャ**: ローカルファーストのCLIツールチェーン（`cargo-anneal`）であり、Rustコンパイラのプラグイン的フック（`rustc_driver`）とLean 4定理証明支援系を組み合わせた多段パイプライン構成をとる。
* **主要コンポーネントとデータフロー**:
  * **Ring-0 / Ring-1 TCB（`trusted/`）**: 最小限の独立クレート群（`core-verified`、`mir-ir`、`anneal-tcb-verify`）は外部 `crates.io` 依存をゼロに抑え、サプライチェーン攻撃のリスクを排除している。また、Cargoワークスペースの依存境界を `anneal-audit` が機械的に強制し、`trusted/` が `tests/` や `tools/` に依存することを禁止している。
  * **3ステージ構成**: Stage 1で `rustc` のMIRを無加工でLeanデータ型へ転写し、Stage 2の `trusted/lean/` が検証用意味論（$M_{\text{anneal}}$）とトップレベル定理を定義する。Stage 3の `theory/`（およびユーザー証明）が最弱事前条件（WP）等を用いて証明を組み立て、最終的にLeanカーネルが `trusted/` 由来の定理文と照合する（Statement-Origin Separation）。
* **特筆すべき要素技術**:
  * **2パスCI監査（Pass 1 / Pass 2）**: ユーザー環境での `cargo anneal verify` 実行時に巨大な参照インタプリタ（`vendor/lean-miri/`）を読み込ませないため、リポジトリCIのPass 2（`anneal-audit --require-correspondence`）で $M_{\text{anneal}}$ と $M_{\text{ref}}$ の対応証明を検証し、その来歴ダイジェスト（Provenance Record）をツールチェーンアーカイブに同梱する設計を採用している。
  * **継続的差分テストとレッドチーミング**: `rustc`（`-O0`/`-O2`）、Miri（Tree Borrows有効）、Anneal MIR意味論の3者間で差分テストを実施し、さらにガード変異テスト（Guard-mutation checks）によってセキュリティ境界の欠陥を自動検出する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: x86-64 Linux（glibc環境、Ubuntu 24.04等）
  * 依存ツール: Cargo（Rust）、Nix（Flakes有効環境でのソースビルド時）
  * アカウント登録: 不要（完全ローカル実行のOSS）
  * 対象クレート制約（Alpha Profile v1）: 必須の通常依存・ビルド依存を持たない単一のライブラリまたはバイナリクレート
* **インストール/導入**:

  リポジトリルートからNixを用いて固定ツールチェーンを含むアーカイブをビルドし、`cargo anneal setup` でキャッシュへインストールする。

  ```bash
  mkdir -p target
  nix build .#omnibus-archive --max-jobs 1 --cores 2 --out-link target/omnibus-link
  export XDG_CACHE_HOME="$(mktemp -d)"
  cargo run --locked -p cargo-anneal -- setup --local-archive target/omnibus-link
  ```

* **初期設定**:
  * 既存のCargoプロジェクト内で `cargo anneal init` を実行すると、Profile v1用の `Specs` スターターファイル群が自動生成される（Profile v2向けには `--profile v2` を指定）。スタンドアロン検証用には `cargo anneal init --standalone --proof-dir <dir>` を使用する。
* **クイックスタート**:
  * 同梱のスカラー検証フィクスチャ（`zero()` 関数が `0` を返すことを証明するサンプル）を実行して動作確認できる。

  ```bash
  cargo run --locked -p cargo-anneal -- verify \
    --request trusted/cargo-anneal/assets/scalar/request.json
  ```

  * 成功時は `[SCOPED]` または `[OK]` カードが表示され、`--receipt-out <path>` を指定するとReceipt Schema v3のJSONファイルがアトミックに出力される。

## **6. 特徴・強み (Pros)**

* **極小の信頼境界（TCB）と高い監査性**: 証明探索ロジックやプログラム論理（`theory/`）をTCBから完全に切り離し、最終的な正しさをLean 4の小さなカーネルのみで担保するため、人間の監査対象が「仕様」と「TCB監査ログ」の2点に限定される。
* **AIエージェントによる不正対策（敵対的脅威モデル）**: AIエージェントがテストや検証をパスするために `sorry` や自明な事後条件を紛れ込ませる「報酬ハッキング」を前提とした脅威モデル（`THREAT_MODEL.md`）に基づき、サンドボックス隔離や構文プリフライトを標準で強制している。
* **外部の権威的意味論との継続的接続**: 独自のMIR意味論を過信せず、`lean-miri` や `MiniRust` との形式的なリファインメント証明、および `rustc`・Miriとの差分テストを組み合わせることで意味論のズレを構造的に防いでいる。
* **充実した検証用レシート（Receipt v3）**: 単に「成功/失敗」を返すだけでなく、どのコンパイルフラグ・ターゲットレイアウト・スコープ・仮定のもとで証明されたかを暗号学的ハッシュ付きで記録し、CIやコードレビューでの証跡として活用できる。

## **7. 弱み・注意点 (Cons)**

* **アルファ品質かつ対応サブセットが限定的**: 現在はStage 0のアルファ版であり、デフォルトのProfile v1で検証できるのは「戻り値のある呼び出しを含まないポインタ非依存のスカラーサブセット（x86-64 Linux）」に限られる。参照・生ポインタ・スライス等を扱うProfile v2は実験的段階であり、本番のセキュリティ保証への単独利用は非推奨と明記されている。
* **極めて高い学習コスト**: RustのMIR構造や未定義動作の理解に加え、Lean 4による仕様記述・定理証明のスキルが求められるため、一般的なRust開発チームが即座に導入するにはハードルが高い。
* **ビルド環境の制約**: Linux向けの `bwrap` や `Landlock+seccomp`、Nixビルドに強く依存しており、非Linux環境（macOSやWindows）ではOSサンドボックスによる保護が効かないなど制約が大きい。また、`rustc` 自体の実行や `build.rs` はサンドボックス外で動くため、信頼できないクレートを検証する場合はコンテナ等で別途隔離する必要がある。
* **日本語対応の状況**: 公式サイト、GitHubドキュメント、CLI出力、エラーメッセージはいずれも英語のみであり、日本語の公式ドキュメントやローカライズは提供されていない。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版** | 無料 | `BSD-2-Clause OR Apache-2.0 OR MIT` のトリプルライセンスで全機能が公開されており、ローカル環境や自社CIで無制限に利用可能。 |

* **課金体系**: 完全無料のオープンソースソフトウェア（商用SaaSプラン等は存在しない）。
* **無料トライアル**: 該当なし（常時無料で利用可能）。

## **9. 導入実績・事例**

* **導入企業**: Google（開発元であり、Fuchsia OS関連チームおよび `zerocopy` クレート開発チームが主導）
* **導入事例**:
  * **`google/zerocopy` クレート**: メモリ安全性を保ちながら高速なバイト列変換を行うために `unsafe` コードを多用するRustライブラリ `zerocopy` の検証ユニット（proof units）に対して、Annealを用いたCI検証が組み込まれている。
  * **Fuchsia関連システム開発**: リポジトリ内のドキュメント著作権表記が `The Fuchsia Authors` となっており、OS・システム基盤領域での `unsafe` Rust検証を主眼に開発・運用されている。
* **対象業界**: OS・カーネル開発、クラウドインフラ、暗号・セキュリティ基盤、組み込みシステムなど、高い安全性と正しさが要求されるシステムソフトウェア領域。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の `docs/` 配下に、[Alphaガイド](https://github.com/google/anneal/blob/main/docs/alpha.md)、[アーキテクチャ解説](https://github.com/google/anneal/blob/main/docs/architecture.md)、[信頼モデル解説（How Anneal Earns Your Trust）](https://github.com/google/anneal/blob/main/docs/how-anneal-earns-trust.md)、[脅威モデル（THREAT_MODEL.md）](https://github.com/google/anneal/blob/main/THREAT_MODEL.md) など、極めて詳細かつ体系的な英語技術文書が整備されている。
* **コミュニティ**: GitHub（Issues / Pull Requests）を中心に開発コミュニティが形成されており、公開から短期間で4,400以上のStarを獲得している。専用のSlackやDiscordサーバーは公式READMEには明記されていない。
* **公式サポート**: OSSプロジェクトとしてGitHub上でのIssue報告やコントリビューション（Google CLAへの同意が必要）を受け付けている。有償のエンタープライズサポート窓口は公開されていない。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **CLI / JSONインターフェース**: `cargo anneal verify --format json` または `--receipt-out <path>` により、機械可読なReceipt Schema v3 JSONを出力でき、外部のCI/CDパイプラインや監査システムと容易に連携できる。また、終了コード（`0`: 検証成功、`1`: 検証失敗、`2`: 操作・引数エラー、`3`: `--fast-check` 通過）による制御にも対応する。
* **外部サービス・ツール連携**:
  * **Cargo / `rustc`**: Rust標準のパッケージマネージャ・コンパイラと直接統合（`--manifest-path` による自動リクエスト構築対応）。
  * **Lean 4 / Lake**: 定理証明支援系Lean 4および外部カーネル（`nanoda`、`con-ron`）と連携。
  * **GitHub Actions**: リポジトリ内で `ci-core-pr.yml` 等を用いた自動検証・キャッシュ共有（`--olean-cache-dir`）のワークフローを提供。
  * **Nix**: 再現性の高いツールチェーンアーカイブ（`omnibus-archive`）のビルドに利用。
  * **AIコーディングエージェント（Codex / Claude Code等）**: `gh skill install` や `cargo anneal skill` を通じてエージェント向けスキルを直接インストール可能。
  * **Miri / MiniRust**: 意味論の参照・差分テスト基盤として連携。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Rust (Safe / Unsafe スカラーコード)** | ◎ | `cargo-anneal` によるネイティブ統合とMIR直接キャプチャが可能 | Alpha段階のため、参照・ポインタ・外部クレート依存がある場合は制約を受ける |
| **Lean 4** | ◎ | 仕様記述と証明検証のコアエンジンとして完全統合 | Lean 4の特定固定バージョンに依存する |
| **Linux (x86-64 / Ubuntu 24.04等)** | ◎ | `bwrap` や `Landlock+seccomp` によるOSサンドボックスが完全動作 | `bwrap` 等が利用できない環境では `--allow-unsandboxed-elaboration` が必要（汚染フラグ付き） |
| **Nix (Flakes)** | ◯ | 固定されたRust/Lean/ドライバ一式を再現性高くビルド可能 | Nix環境の構築・学習コストがかかる |
| **macOS / Windows** | △ | 一部ビルドや非サンドボックス実行の余地はあるが公式対象外 | Alpha版のターゲットはx86-64 Linux (glibc) に限定されている |

## **12. セキュリティとコンプライアンス**

* **認証**: ローカル実行型のOSSツールであるため、ユーザー認証やSSO機能は存在しない。ただし、`request.json` や `--manifest-path` による入力検証において、シンボリックリンクの拒否や `.cargo/config.toml` の危険なテーブル（`[build]`、`[target]`、`[patch]` 等）のフェイルクローズ拒否を厳格に実装している。
* **データ管理**: ソースコードやMIR、証明データはすべてローカル環境（またはユーザーのCIランナー）上で処理され、外部クラウドへ送信されることはない。共有 `.olean` キャッシュ（`--olean-cache-dir`）を用いる場合も、Merkleキーによるコンテンツアドレス指定とダイジェスト検証が行われる。
* **準拠規格**: OSSの検証ツールであるため、SOC 2やISO 27001などのSaaS向け認証取得状況は公式サイトで公開されていない。セキュリティ脆弱性報告ポリシーはリポジトリ内の [`SECURITY.md`](https://github.com/google/anneal/blob/main/SECURITY.md) に定義されている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Web GUIは持たず、`cargo anneal` CLIとして提供される。人間向けのカラー対応サマリーカード（`[OK]`、`[SCOPED]`、`[FAIL]`）と、CI向けの構造化JSON出力を切り替えられるため、開発者体験（DX）への配慮が見られる。また、`tools/anneal-spec/` によるRust構文に近い仕様記述の実験的サポートも進められている。
* **学習コスト**: **非常に高い**。通常の静的解析ツール（Clippy等）とは異なり、Lean 4の文法、最弱事前条件（WP）、RustのMIRおよびAbstract Machineの知識が不可欠となる。ただし、同梱のAIエージェントスキル（`spec-authoring` や `proof-scaling`）を活用することで、人間がAIに証明の下書きを任せつつ仕様と監査ログのみをレビューするワークフローが想定されている。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **「仕様」と「TCB監査ログ」のレビューに集中する**: 証明の中身（`theory/` や証明スクリプト）を人間がすべて読み解くのではなく、仕様モジュールが意図した要件を正確に表現しているか（自明な真 `ensures(true)` になっていないか）、およびReceipt v3に汚染（taint）や不審な除外項目がないかを重点的に監査する。
  * **AIエージェントとの役割分担**: 同梱の `cargo anneal skill` をAIコーディングエージェントに読み込ませ、仕様のドラフト作成や証明の探索を委譲し、最終的な正しさはAnnealのサンドボックスとLeanカーネルに判定させる。
  * **CIでの `.olean` キャッシュ共有**: 信頼できるCI環境では `--olean-cache-dir` を入力ディレクトリの外側に設定し、コンパイル済みLeanモジュールの再計算を省いて検証を高速化する。
* **陥りやすい罠 (Antipatterns)**:
  * **「オウム返し（Anti-echo）」仕様の記述**: 実装コードのロジックをそのまま仕様に書き写してしまうと、実装のバグごと証明が通ってしまう（`spec-authoring` スキルで警告されている典型的な罠）。
  * **非サンドボックス実行や信頼できないキャッシュの共有**: `--allow-unsandboxed-elaboration` を安易に有効化したり、信頼できない実行環境と `.olean` キャッシュを共有したりすると、TCBの安全性保証が損なわれる。
  * **Alpha版を本番の絶対的保証とみなすこと**: Stage 0の時点では「バグ発見のオラクル」として活用しつつ、独立したTCB監査が完了するまでは従来のテストやレビューと併用するべきである。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2およびCapterra（商用SaaS向けレビューディレクトリのため未掲載であることを確認）、GitHub（`google/anneal`）、Reddit・技術メディア・コミュニティの議論
* **総合評価**: スコア未集計（G2/Capterraに製品ページなし。GitHubでは公開から短期間で4,400+ Starsを獲得し、技術コミュニティから高い関心を集めている）
* **ポジティブな評価**:
  * 「Rustの `unsafe` コードをLean 4で形式検証し、さらにAIエージェントによる『報酬ハッキング』を脅威モデルに組み込んでいる設計思想が極めて先進的」（技術コミュニティ・Reddit等での評価要約）
  * 「`lean-miri` や `MiniRust` といった既存の権威ある意味論とリファインメント証明で結びつけ、単なる自己満足のモデルに留まらない保証を追求している点が高く評価できる」（形式検証コミュニティでの反応要約）
  * 「証明の探索とカーネルによるチェックを分離し、監査可能なレシートを出すアプローチは実用上の信頼性が高い」（開発者ブログ等での評価要約）
* **ネガティブな評価 / 改善要望**:
  * 「現時点（Alpha Stage 0）ではポインタを含まないスカラーコード中心の対応にとどまっており、実務の複雑な `unsafe` コードへ適用するには今後のProfile v2拡充を待つ必要がある」（Alphaガイドおよびコミュニティでの指摘要約）
  * 「仕様と証明を別ファイルのLean 4モジュールとして記述する必要があり、Rustコード内に直接書けるようになるロードマップの実現が待たれる」（技術レビューでの要望要約）
  * 「NixビルドやLinux専用サンドボックスなど環境構築の前提条件が厳しく、気軽に試すには敷居が高い」（開発者の感想要約）
* **特徴的なユースケース**:
  * AIコーディングエージェントが生成した低レイヤーのRustコードと証明を、人間のレビュアーが全行読まずに「仕様」と「レシート」の確認だけで安全性を担保する次世代の開発ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-12-12**: 並行性モデルの対応を強化し、`Trusted.Concurrency` への `SeqCst` サポート追加および `ConcRc11Sim` / `ORC11` シミュレーション対応を実施。あわせてCIワークフローの64コアランナー統合とシャード並列化を推進。
* **2026-12-11**: **`anneal-v0.2.0-alpha.18`** をリリース。あわせてLinuxツールチェーンアーカイブ（`anneal-toolchain`）を更新。
* **2026-12-10**: WebAssembly向けLean環境（`wasm-lean-v4.35.0-r1`）をリリース。
* **2026-11-24**: `google/anneal` リポジトリがGitHub上で公開され、開発者向けAlpha（Stage 0）およびドキュメント群が一般公開。

（出典: [GitHub Releases](https://github.com/google/anneal/releases) / [GitHub Commits](https://github.com/google/anneal/commits/main)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Anneal | Kani | Verus | Creusot | Rocq |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **検証エンジン** | 基盤技術 | ◎<br><small>Lean 4定理証明</small> | ◎<br><small>有界モデル検査(CBMC)</small> | ◎<br><small>SMTソルバ(Z3)</small> | ◎<br><small>Why3 / SMT</small> | ◎<br><small>依存型定理証明</small> |
| **Rust特化** | `unsafe` Rust検証 | ◯<br><small>主目的(Profile拡張中)</small> | ◎<br><small>標準対応</small> | ◎<br><small>生ポインタ・並行対応</small> | △<br><small>Safe Rust中心</small> | ×<br><small>汎用言語(要抽出)</small> |
| **自動化** | 証明の自動化度 | △<br><small>Lean証明記述が必要</small> | ◎<br><small>ハーネス記述のみで自動</small> | ◯<br><small>SMTによる半自動</small> | ◯<br><small>Why3/SMTによる半自動</small> | △<br><small>タクティク記述が必要</small> |
| **信頼性** | TCB極小化・監査性 | ◎<br><small>Leanカーネル+外部再生+レシート</small> | ◯<br><small>CBMCに依存</small> | ◯<br><small>Z3等の信頼が必要</small> | ◯<br><small>Why3/SMTに依存</small> | ◎<br><small>極小カーネル</small> |
| **AI耐性** | AIエージェント対策 | ◎<br><small>脅威モデル・隔離標準装備</small> | ×<br><small>特化機能なし</small> | ×<br><small>特化機能なし</small> | ×<br><small>特化機能なし</small> | ×<br><small>特化機能なし</small> |
| **成熟度** | 実用段階 | △<br><small>Alpha (Stage 0)</small> | ◎<br><small>AWSで本番利用</small> | ◯<br><small>OS検証等で実績</small> | ◯<br><small>学術・アルゴリズム検証</small> | ◎<br><small>40年以上の実績</small> |
| **非機能要件** | 日本語対応 | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | ×<br><small>英語のみ</small> | △<br><small>コミュニティ情報あり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Anneal** | Lean 4をベースにしたGoogle製Rust形式検証フレームワーク | 極小TCB、外部カーネル再生、AIの報酬ハッキング対策、監査用レシート出力 | アルファ段階であり、対応するRust構文（特にポインタ周り）が発展途上 | AI生成コードの監査や、極めて高い信頼性・監査性が求められるRust基盤の検証 |
| **Kani** | AWSが主導するRust向け有界モデル検査ツール（CBMCベース） | 通常のRustテストに近い記法（`#[kani::proof]`）で導入障壁が低く、完全に自動化されている | ループ展開などの境界（Bound）に依存するため、非有界な一般証明は困難 | 既存のRustコードからパニック、オーバーフロー、メモリ安全性バグを低コストで網羅検出したい場合 |
| **Verus** | Microsoft Research等が開発する低レイヤーRust向け演繹的検証器 | 生ポインタ、ゴースト状態、並行アルゴリズムの検証に強く、OS検証で実績がある | 複雑な仕様・補題を手動で書く必要があり学習コストが高い。Z3ソルバをTCBに含む | OSカーネルやハイパーバイザなど、複雑な並行性と生メモリ操作を伴うシステムを検証したい場合 |
| **Creusot** | Why3を用いたSafe Rust向けの演繹的機能検証ツール | 予言（Prophecies）モデルにより、可変借用（`&mut`）を含むアルゴリズムの検証に優れる | `unsafe` コードや生ポインタの検証には不向き | Safe Rustで書かれた複雑なデータ構造やアルゴリズムの機能的正当性を証明したい場合 |
| **Rocq** | 旧名Coq。40年以上の歴史を持つ汎用対話的定理証明支援系 | 数学的証明からコンパイラ検証（CompCert）まで圧倒的な実績と表現力を持つ | RustのMIRを直接検証するツールではなく、コード抽出や別モデル化が必要 | Rustに限らず、数学的定理や汎用的な形式検証・言語設計を厳密に行いたい場合 |

## **18. 総評**

* **総合的な評価**:
  * Annealは、従来の形式検証ツールが抱えていた「検証器自体の巨大化・複雑化（TCBの肥大化）」と、現代特有の課題である「AIコーディングエージェントによる検証のすり抜け（報酬ハッキング）」に対して、極めて明快な設計解を提示している野心的なオープンソースプロジェクトである。Lean 4の小さなカーネルに信頼の核を閉じ込め、`lean-miri` や `MiniRust` との形式リファインメント証明で意味論を裏付け、OSサンドボックスと監査用レシートで入出力を縛るアーキテクチャは、形式検証のエンジニアリングとして非常に完成度が高い。一方で、現在はまだAlpha（Stage 0）段階であり、実務の複雑な `unsafe` コードに広く適用するにはProfile v2の成熟とインライン仕様構文の実装を待つ必要がある。
* **推奨されるチームやプロジェクト**:
  * `zerocopy` のような低レイヤーRustライブラリの開発チーム、OS・セキュリティ基盤のエンジニア、およびAIエージェントに形式検証コードを書かせて自動監査する次世代開発パイプラインを研究・先行導入したい先進的なチーム。
* **選択時のポイント**:
  * 「今すぐ既存のRustプロダクトからバグを自動検出したい」場合は **Kani**、「複雑な並行システムや生ポインタを現時点で本格検証したい」場合は **Verus** が現実的な選択肢となる。一方、**Anneal** は「検証器自体の数学的信頼性・監査可能性を極限まで高めたい場合」や「AI時代の自律的なコード検証基盤を見据えた先行検証を行いたい場合」に有力な選択肢となる。
