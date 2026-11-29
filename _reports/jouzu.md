---
title: "Jouzu 調査レポート"
tool_name: "Jouzu"
tool_reading: "ジョウズ"
category: "自律型コーディングエージェント"
developer: "Shisa AI"
official_site: "https://landing.shisa.ai/jouzu-v2/ja/"
date: "2026-11-29"
last_updated: "2026-11-29"
tags:
  - "AI"
  - "オープンソース"
  - "エージェント"
  - "コーディング支援"
  - "自律型"
description: "PiランタイムをベースにShisa AIが開発した、マルチモデル協調・並列ワークツリー・日本語UI・音声入力・TextGuardを備えるオープンソースの自律型ターミナルコーディングハーネス。"

quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料"
  target_users:
    - "ソフトウェアエンジニア"
    - "AIエージェント開発者"
    - "コスト効率を重視する開発チーム"
  latest_highlight: "2026年11月16日にv0.2.6をリリースし、/statusによるセッション・コスト可視化、/help・/plugins追加、Pi 1.5.2ランタイム統合を実施"
  update_frequency: "高"

evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 6
      reason: "Plan/Code/Reviewのマルチモデル分担（COSPAベンチマークで最大17倍のコスト削減）、Git worktree並列実行、目標ループ（/goal）など高度な自律機能が充実"
    - point: 5
      reason: "日本語UIプレビュー、応答・成果物言語の独立設定、日本語リアルタイム音声入力（/voice）など日本語開発者向けの対応が極めて手厚い"
    - point: 4
      reason: "Apache 2.0のOSSであり本体無料、Shisa APIの無料モデル枠や既存プロバイダー（Anthropic/OpenAI/OpenRouter/Bedrock等）・ローカルLLMにも対応"
    - point: 3
      reason: "ローカル完結のTextGuardスキャンや決定論的コンパクション（VCC）など、安全性と長時間セッション運用への配慮が高い"
  minus_points:
    - point: -2
      reason: "ベータ版（v0.2系）のため仕様変更や更新頻度が高く、CLI中心のため非エンジニアには導入・操作の学習コストがある"
    - point: -2
      reason: "2026年8月公開の新興ツールであり、G2/Capterra等の第三者レビューやエンタープライズ導入事例・第三者認証情報が限定的"
  summary: "日本語対応・コスト効率・ローカル安全性を高水準で両立した次世代のオープンソースターミナルコーディングエージェント。ベータ段階ゆえの成熟度課題はあるが、開発者にとって極めて有力な選択肢。"

links:
  github: "https://github.com/shisa-ai/jouzu"
  documentation: "https://github.com/shisa-ai/jouzu/tree/main/docs"

relationships:
  parent: "Pi"
  children: []
  related_tools:
    - "Claude Code"
    - "OpenCode"
    - "OpenAI Codex CLI"
    - "Gemini API CLI"
---

# **Jouzu 調査レポート**

## **1. 基本情報**

* **ツール名**: Jouzu
* **ツールの読み方**: ジョウズ
* **開発元**: Shisa AI（Shisa Inc. / 東京拠点のAI研究開発企業）
* **公式サイト**: [https://landing.shisa.ai/jouzu-v2/ja/](https://landing.shisa.ai/jouzu-v2/ja/)
* **関連リンク**:
  * GitHub: [https://github.com/shisa-ai/jouzu](https://github.com/shisa-ai/jouzu)
  * ドキュメント: [https://github.com/shisa-ai/jouzu/tree/main/docs](https://github.com/shisa-ai/jouzu/tree/main/docs)
  * COSPAベンチマーク: [https://github.com/shisa-ai/cospa](https://github.com/shisa-ai/cospa)
* **カテゴリ**: 自律型コーディングエージェント
* **概要**: Shisa AIが開発する、オープンソース（Apache 2.0）のターミナルベース自律型コーディングハーネス。ミニマルなエージェント基盤「Pi」をベースに、計画・実装・レビューを別々のLLMに割り当てるマルチモデル協調、Git worktreeによる並列サブエージェント実行、目標駆動ループ（`/goal`）、日本語UIとリアルタイム音声入力、プロンプトインジェクション対策の「TextGuard」を標準搭載（"batteries included"）している。

## **2. 目的と主な利用シーン**

* **解決する課題**: 単一の最高性能LLMに全工程を任せることによるAPIコストの肥大化、長時間の自律作業に伴うコンテキスト溢れや制御不能リスク、および外部Web検索・スキル読み込み経由のプロンプトインジェクション脅威を解消しつつ、日本語環境でも快適に使える開発体験を提供する。
* **想定利用者**: ソフトウェアエンジニア、AIエージェント開発者、コストパフォーマンスとデータ主権（日本国内インフラやBYOK/ローカル実行）を重視する個人および開発チーム。
* **利用シーン**:
  * **コスト最適化された機能実装・リファクタリング**: 計画（Orchestrator）・実装（Coder）・コードレビュー（Reviewer）にそれぞれ最適なモデルを割り当て、品質を保ちながらAPIコストを大幅に削減する開発フロー。
  * **並列タスク実行と目標駆動型テスト修正**: 複数のGit worktree上でサブエージェントを並列稼働させつつ、`/goal` で「全テスト合格」などの終了条件を指定して自動修正ループを回す作業。
  * **日本語音声によるバイリンガル開発**: `/voice` による日本語音声入力と確認後送信、英語コードベースに対する日本語での対話・設計レビュー。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー（開発者）"]
    A["目標・指示を入力（テキスト / 音声）"]
    F["生成コード・テスト結果を確認"]
  end
  subgraph Jouzu["Jouzu ハーネス（CLI / Pi基盤）"]
    B["タスク計画・役割分担（Orchestrator）"]
    C["外部情報をTextGuardでローカル検査"]
    E["目標達成ループ（/goal）・結果集約"]
  end
  subgraph Subagent["サブエージェント（Git Worktree）"]
    D["並列コーディング・テスト実行（Coder / Reviewer）"]
  end
  subgraph Provider["LLMプロバイダー / 外部ツール"]
    G["Shisa API / OpenRouter / MCP / Web"]
  end
  A --> B
  B -->|"Web取得・MCP結果"| C
  G -->|"コンテキスト供給"| C
  C -->|"安全な指示を委譲"| D
  D -->|"コード変更・検証結果"| E
  E -->|"未達成時は再試行"| B
  E --> F
```

* **代表的な流れ**: ユーザーがテキストまたは `/voice` 音声入力で指示を与えると、JouzuのOrchestratorがタスクを分解し、外部Web検索やMCPサーバーから得たデータをTextGuardでローカル検査した上で、独立したGit worktree上のサブエージェント（Coder / Reviewer）へ委譲し、`/goal` の終了条件を満たすまで自動ループして最終結果をユーザーに提示する。

## **3. 主要機能**

* **マルチモデル協調ワークフロー (`/workflow`)**: 計画（Orchestrator）、実装（Coder）、レビュー（Reviewer）の各役割に異なるモデルやプロバイダー（例: OpenRouterの推論モデル＋Shisa APIの高速オープンモデル）を割り当てて連携できる。COSPAベンチマークでは単一最高峰モデルと同等の完了スコアで推定コストを最大17分の1に抑えた構成例が示されている。
* **Git worktreeによる並列サブエージェント (`subagent`)**: 最大32並列まで同時実行数を制御でき、各サブエージェントに個別のモデル・ツール・システム指示・作業ディレクトリ（別worktree）を割り当てて並行作業を行える。
* **目標駆動ループとスケジュール実行 (`/goal`, `/multiloop`, `schedule_prompt`)**: テスト合格などの計測可能なゴールを設定し、変更・検証・再試行を自律的に反復する機能や、ワンタイム／定期実行のプロンプトスケジューリングを備える。
* **バックグラウンドジョブ管理 (`bg_task`, `/bg`)**: ビルドやテストなどの長時間シェル処理を非同期で実行し、メインセッションを止めずに完了サマリーをまとめて受け取れる。
* **ローカルセキュリティ検査 (`TextGuard`)**: スキルファイル、Web検索・取得結果、MCPツールの出力をモデルに渡す前にローカルのGo製スキャナ（`textguard-go`）で検査し、指示の上書きや隠し制御文字などの危険な入力を警告または承認待ちでブロックする。
* **決定論的コンテキスト圧縮 (`VCC` / `vcc_recall`)**: コンテキスト上限が近づくとモデル呼び出しを伴わない決定論的コンパクション（`pi-vcc`）で履歴を高速圧縮し、要約にインデックスを残すことで圧縮後の過去履歴もエージェントから検索・参照できる。
* **内蔵Web取得・ステルスブラウザ検索 (`web_fetch`, `tff-*`)**: MCPサーバーや検索APIキー不要でWebページの本文抽出（Defuddle）や、JavaScriptレンダリング・スクリーンショット対応のCamoufoxブラウザによる検索・取得が可能。
* **日本語UI・独立言語設定と音声入力 (`/language`, `/voice`)**: UI表示言語とAIの応答／成果物言語を独立して設定でき（`ja` プロファイルではコードを変更せず日本語で応答）、ShisaリアルタイムASRによる音声入力は送信前にテキスト編集できる。
* **MCPサーバー連携とACPホスト接続 (`/mcp`, `jouzu acp`)**: 標準入出力・Streamable HTTP経由でMCPサーバー（遅延ツール探索対応）に接続できるほか、Agent Client Protocol（ACP）アダプタにより外部IDEやホストから `jouzu --mode rpc` セッションを駆動できる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのCLI／エージェントハーネス型アーキテクチャ。Node.js（22.19以降）上で動作するTypeScript製CLI（`packages/cli`）およびセッションUI（`packages/session-ui`）が中核となり、組み込みの **Piランタイム**（v0.2.6時点でPi 1.5.2）上でセッション状態・ツール実行・マルチプロバイダー通信を制御する。LLM推論や音声認識のみ外部API（Shisa API、OpenRouter、Anthropic、OpenAI、Bedrock、ローカルLLM等）を利用するハイブリッド構成。
* **主要コンポーネントとデータフロー**:
  1. **設定・状態管理層**: OS標準ディレクトリ（LinuxはXDG、macOSはApplication Support、WindowsはAppData、`JOUZU_HOME` で変更可）に `agents.json`・`mcp.json`・`catalogs.json`・セッション履歴・認証情報をプライベート権限で保存。
  2. **オーケストレーション・並列実行層**: メインセッション（Orchestrator）が `subagent` ツール経由で子セッションを起動。子セッションは指定されたGit worktree上で動作し、`workspaceWriters` 設定（並列または直列）に従ってファイル編集競合を制御する。
  3. **セキュリティ・Web取得層**: Web取得（HTTP / Camoufox）およびMCPからの応答はすべて組み込みGoバイナリ（`textguard-go`）を通過し、データ（警告付与・メタデータ除去）と指示（承認まで保留）で異なるポリシーが適用された後にLLMコンテキストへ投入される。
  4. **外部ホスト連携層（ACP）**: `jouzu acp` 起動時は、ホストプロセスと標準入出力（JSON-RPC）で通信し、セッションごとに独立した `jouzu --mode rpc` 子プロセスを生成して応答・ツール実行・権限確認をストリーミング中継する。

```mermaid
flowchart TB
  subgraph LocalEnv["ローカル実行環境（Node.js 22.19+ / Terminal / ACPホスト）"]
    UI["Session UI / CLI（日本語・英語UI / /voice音声入力）"]
    Pi["組み込み Pi ランタイム（セッション・ツール・VCC圧縮）"]
    TG["TextGuard（textguard-go ローカル検査）"]
    Workers["サブエージェント群（Git Worktree隔離 / bg_task）"]
    Browser["Webツール（Defuddle / Camoufoxブラウザ）"]
    Store["ローカル状態保存（agents.json / mcp.json / セッション履歴）"]
  end
  subgraph External["外部サービス / モデルプロバイダー"]
    Shisa["Shisa API（オープンモデル / モデルカタログ / リアルタイムASR）"]
    OtherLLM["その他LLM（Anthropic / OpenAI / OpenRouter / Bedrock / ローカルLLM）"]
    MCP["MCPサーバー（stdio / Streamable HTTP）"]
  end

  UI -->|"プロンプト・/goal・/workflow"| Pi
  Pi <-->|"設定・履歴の永続化"| Store
  Pi -->|"並列タスク委譲"| Workers
  Workers -->|"ファイル編集・テスト実行"| Pi
  Pi -->|"Web取得・検索"| Browser
  Browser -->|"取得結果"| TG
  MCP <-->|"ツール呼び出し・結果"| TG
  TG -->|"検査済みコンテキスト"| Pi
  Pi <-->|"推論・音声認識リクエスト"| Shisa
  Pi <-->|"マルチモデル推論リクエスト"| OtherLLM
```

* **特筆すべき要素技術**:
  * **Pi + VCC**: 極小プロンプト設計のPiランタイムに、LLM呼び出し不要の決定論的コンテキスト圧縮（VCC）を組み合わせ、長時間の自律作業でも応答速度とコスト効率を維持。
  * **textguard-go**: Pythonランタイム不要のコンパイル済みGo製スキャナを同梱し、スキルや外部Web由来のプロンプトインジェクションをオフラインで高速検知。
  * **Camoufox**: 初回利用時にJouzu管理下のステート領域へ自動導入されるFirefoxベースのステルスブラウザにより、JS必須ページやボット対策サイトからの情報取得を補完。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * OS: macOS、Linux、Windows（x64向けに前提ツール同梱の署名済みインストーラーを提供）
  * ランタイム・依存ツール: Node.js 22.19以降、npm、Git、Bash（WindowsはGit Bash）
  * アカウント登録: 本体利用およびローカルLLM・他社API利用のみの場合は**不要**。Shisa APIの無料枠モデル・有料モデル・音声入力（`/voice`）を使う場合のみShisaアカウント登録が必要。
* **インストール/導入**:

  ```bash
  # グローバルインストールと環境診断
  npm install -g jouzu
  jz doctor

  # インストールせずに試す場合
  npx --yes jouzu
  ```

  ※Windows環境ではGitHub Releasesから署名済みインストーラー（`jouzu-win-x64-*-setup.exe`）も利用可能。

* **初期設定**:
  * 初回起動（`jz`）時に「UI表示言語」と「応答言語」を個別に選択できる（日本語プロファイルへ切り替える場合は `jz profile apply --profile ja`）。
  * Shisa APIを利用する場合は `/login shisa` でブラウザ承認するか、環境変数 `SHISA_API_KEY` を設定する（例: `export SHISA_API_KEY="<YOUR_SHISA_API_KEY>"`）。他社プロバイダーは `/login` または各プロバイダーの環境変数で設定。
* **クイックスタート**:

  ```bash
  # プロジェクトディレクトリで起動
  cd your-project
  jz

  # 起動後の主要コマンド例
  # /model        : 使用モデルを選択・お気に入り登録
  # /workflow     : Orchestrator/Coder/Reviewerのモデル分担設定
  # /goal         : 「全テストを通す」などの目標ループを開始
  # /status       : 現在のコンテキスト使用量・トークンコスト・実行中ジョブを確認
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なコスト最適化設計（COSPA実証済み）**: 計画・実装・レビューを別モデルに割り当てる仕組みとベンチマーク「COSPA（336タスク）」を公開しており、単一最上位モデルと同等の正答率で推定APIコストを大幅に削減できる。
* **日本語開発者への徹底した最適化**: 日本語UIプレビュー、応答言語の独立指定、日本語・CJK・絵文字の文字幅を考慮したターミナルレイアウト、日本語対応のリアルタイム音声入力（誤変換を送信前に編集可能）を備える。
* **標準装備の安全性と実用ツール群**: ローカル動作のTextGuard、VCCによる無課金コンパクション、Git worktree並列実行、Camoufoxブラウザ検索、MCP対応が最初から統合されており、追加構築の手間が少ない。
* **高いオープン性とベンダーロックイン回避**: Apache 2.0ライセンスのOSSであり、Shisa APIだけでなくAnthropic、OpenAI、OpenRouter、GitHub Copilot、Amazon Bedrock、Azure、ローカルLLMまで柔軟に切り替えられる。

## **7. 弱み・注意点 (Cons)**

* **ベータ版としての不安定さ・頻繁な変更**: READMEで「beta software」と明記されており、破壊的変更や仕様更新が頻繁に発生する可能性がある。
* **エンタープライズ向け管理機能・サンドボックスの制約**: 公式ドキュメント（`acp.md` / `subagents.md`）で「Review-only設定やACPはOSレベルのセキュリティ境界（サンドボックス）ではない」と明記されており、実行権限は起動ユーザーのOS権限に依存する。信頼できるワークスペースでの利用が前提。
* **GUIデスクトップ版の未提供（開発中）**: 現在はターミナルCLI（およびACP経由の外部ホスト連携）が中心であり、デスクトップアプリは「Coming soon（開発中）」となっているため、非エンジニアには導入・操作のハードルがある。
* **日本語対応に関する補足**: UI表示は「Japanese interface preview（プレビュー版）」の位置づけであり、一部ドキュメントや詳細メッセージは英語中心となる場面がある。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Jouzu 本体（OSS / BYOK・ローカル利用）** | 無料 | Apache 2.0ライセンス。既存APIキー（Anthropic/OpenAI/OpenRouter等）やサブスクリプション、ローカルLLMを接続して利用可能（各プロバイダーの課金体系に準拠） |
| **Shisa API Free** | 無料 | Shisaアカウント連携で利用可能。選定された無料オープンモデルを利用でき、Jouzuの全ハーネス機能が使える（利用回数・レート制限あり） |
| **Shisa API Pay as you go** | 従量課金 | 入力・出力トークン単位の従量課金（月額固定費なし）。支払い方法登録で新規アカウントにUS$10の無料クレジット付与、任意で自動チャージ設定が可能 |

* **課金体系**: Jouzu CLI自体は完全無料。Shisa API利用時はモデルごとの入出力トークン単価による従量課金（リアルタイム音声認識 `/voice` はShisaアカウントの `shisa/asr-realtime` 権限が必要）。
* **無料トライアル**: 無料モデル枠が常設されているほか、Shisa APIへ支払い方法を登録した新規アカウントには **US$10分の無料クレジット** が付与される。

## **9. 導入実績・事例**

* **導入事例・公開状況**: 2026年8月にGitHub公開された新しいオープンソースプロジェクト（2026年11月時点でGitHubスター数11、フォーク数3）であるため、エンタープライズ企業による具体的な導入事例・導入企業名は公式サイト上で公開されていない。
* **利用動向**: 日本語環境でのAIコーディングやオープンモデルのコストパフォーマンス（COSPAベンチマーク）に関心の高い個人開発者・AIエンジニア層を中心に検証・利用が始まっている段階であり、公式SNS（`@shisa_ai`）やGitHub Releasesを通じて継続的にアップデート情報が発信されている。

## **10. サポート体制**

* **ドキュメント**: GitHubリポジトリ内の `docs/` ディレクトリ（20ページ以上の機能別ガイド）および公式サイトのDocsセクションが整備されている（英語中心、一部日本語ランディングページあり）。
* **コミュニティ**: GitHub Issues / Releases（`shisa-ai/jouzu`）および公式Xアカウント（`@shisa_ai`）、Hugging Face（`shisa-ai`）が主な情報交換・告知窓口。アプリ内の `/bug` コマンドからバグ報告ドラフトを作成可能。
* **公式サポート**: 法人・プライバシーやプラットフォーム全般に関する問い合わせ窓口として公式メール（`contact@shisa.ai`）が案内されている。SLA付きの有償エンタープライズサポートプランは公式サイト上で公開されていない。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / プロトコル**:
  * **ACP (Agent Client Protocol)**: `jouzu acp` により、ACP対応の外部エディタやホストアプリケーションから標準入出力経由でJouzuセッションを制御可能。
  * **RPCモード (`jouzu --mode rpc`)** および **Extension API**: TypeScript製のPi拡張パッケージ（`/plugins`）や、`pi.registerUserInputAdapter` による外部入力アダプターの組み込みに対応。
* **外部サービス・モデルプロバイダー連携**:
  * **Shisa API**: Qwen、GLM、Kimi、DeepSeek、Shisa AIモデル等のホスティングおよびリアルタイムASR。
  * **主要LLMプロバイダー / サブスクリプション**: Anthropic、OpenAI、OpenRouter、GitHub Copilot、Amazon Bedrock、Azure、Meta、Ant Ling、Baseten、Radius、Kimi For Coding。
  * **MCPサーバー**: `mcp.json` / `.pi/mcp.json` を介し、ローカル（stdio）およびリモート（Streamable HTTP）のあらゆるMCPサーバーと連携可能。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **JavaScript / TypeScript / Node.js** | ◎ | 本体がTypeScript/Node.js製であり、Pi拡張やnpmスクリプトとの親和性が極めて高い | Node.js 22.19以上の環境が必要 |
| **Python / Go / 汎用バックエンド** | ◯ | Git worktree並列作業や`/goal`によるテスト駆動修正、MCP連携が言語を問わず強力に機能 | 拡張プラグインを書く場合はTypeScriptの知識が必要 |
| **Git / ターミナル中心ワークフロー** | ◎ | Git worktreeを前提とした並列開発、tmuxクリップボード転送、スクロールバック出力に対応 | 一部の修飾キー（`Ctrl+Enter`等）は端末側の設定調整が必要な場合あり |
| **IDE統合（ACP対応エディタ等）** | ◯ | `jouzu acp` アダプタにより外部ホストからセッションやモデル設定を駆動可能 | デスクトップ単体アプリは開発中であり、VS Code固有のGUI拡張ではない |

## **12. セキュリティとコンプライアンス**

* **認証**: Shisa API利用時はブラウザ承認フロー（`/login shisa`）によるデバイスリンクと専用APIキーの発行・ローカル保存（プライベートファイル権限）、または環境変数 `SHISA_API_KEY` を使用。他社プロバイダーも環境変数やOAuth/対話ログインに対応。プロジェクト単位の `.pi/mcp.json` はユーザーがプロジェクトを信頼（Trust）するまで読み込まれない。
* **データ管理**: Shisa AIのプラットフォームおよび音声認識（ASR）インフラは日本国内サーバーで運用されており、API経由で送信されたデータはモデルの学習に使用されない方針が示されている。Jouzuのセッション履歴・設定・TextGuard検査はすべてユーザーのローカル環境に保存・実行される。なお、ツール実行はOSのユーザー権限で動作するため、信頼できる環境での利用が推奨されている。
* **準拠規格**: SOC 2やISO 27001、ISMAPなどの第三者セキュリティ認証取得状況については公式サイトで公開されていない。エンタープライズ導入時の要件確認には個別問い合わせ（`contact@shisa.ai`）が必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ターミナルベースのTUI（Text User Interface）ながら、ダッシュボード、ステータスバー、Shikiによるコード構文ハイライトプレビュー、モデル比較・価格表示ピッカー、日本語/CJK文字幅対応など視認性と操作性が高度に作り込まれている。`/voice` による音声入力では送信前に文字起こしを編集できるため誤送信を防げる。
* **学習コスト**: 基本的な対話コーディングは `jz` を起動するだけで直感的に始められる。一方、`/workflow` でのマルチモデル分担、Git worktreeを活用した並列サブエージェント運用、`/goal`・`/multiloop`、TextGuardモードの使い分けまで使いこなすには、CLIとGitの基本知識および一定の習熟が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **役割別モデルの最適化**: 設計・レビューには推論力の高いモデル（例: Claude Opus / 上位推論モデル）を、定型実装やテスト記述には高速・低コストなオープンモデル（例: GLM / Qwen等）を `/workflow` で割り当て、COSPAベンチマークが示すコスト効率を引き出す。
  * **計測可能な `/goal` の設定**: 「コードを綺麗にして」のような曖昧な指示ではなく、「`npm test` のCSVエクスポート関連テストをすべてパスさせる」など自動検証可能な終了条件を設定してループを回す。
  * **並列ワークツリーと `/btw` の併用**: 重い実装タスクを別worktreeのサブエージェントに任せつつ、メイン側では `/btw`（ツールを使わないサイド会話）で仕様確認や質問を並行して行う。
* **陥りやすい罠 (Antipatterns)**:
  * **TextGuardの安易な無効化**: 警告が出るからといって `--jouzu-textguard-off` を常用すると、外部Webや未検証スキル由来のプロンプトインジェクション無防備状態になるため、通常はデフォルト（`/textguard on`）または `strict` を維持すべき。
  * **未信頼プロジェクトでのMCP設定自動信頼**: ローカルMCPサーバーはユーザー権限で任意コマンドを実行できるため、外部リポジトリの `.pi/mcp.json` は内容を確認してから信頼する。
  * **単一worktreeでの無制限並列書き込み**: `Child writers` が並列のまま複数Coderに同じファイルを編集させると競合が起きるため、並列作業時は別worktreeを指定するか「One at a time」設定を活用する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreview、GitHub（`shisa-ai/jouzu`）、X（`@shisa_ai` 関連言及）
* **総合評価**: 2026年8月公開の開発者向けOSS CLIツールであるため、G2、Capterra、ITreviewにレビュー・評価スコアの登録なし。
* **ポジティブな評価（GitHub・SNS上の反応・評価ポイント）**:
  * マルチモデル分担によるコスト削減（COSPAベンチマークで17倍のコスト効率）という設計思想が実務的である点。
  * 日本語UIや日本語応答プロファイル、音声入力など、日本語開発者がストレスなく使える点。
  * 最初からTextGuardやVCC、Web検索が同梱されており、Piを素の状態からカスタマイズする手間が省ける点。
* **ネガティブな評価 / 改善要望**:
  * ベータ版でリリースサイクルが非常に速く、機能のキャッチアップや環境ごとの細かな不具合修正が続いている点（Windowsランチャーや文字折り返し等の修正が直近まで継続）。
  * リリース直後のため日本語・英語ともにサードパーティの解説記事や実戦レビューがまだ少ない点。
  * デスクトップGUI版が未リリース（Coming soon）であり、ターミナル操作が前提となる点。
* **特徴的なユースケース**:
  * 複雑な機能開発をGit worktree上の複数サブエージェントに並列実装させつつ、別モデルをレビュワーとして配置する自動化パイプライン。
  * 日本語で音声入力しながら英語コードベースのテスト追加・バグ修正を行う開発ワークフロー。

## **16. 直近半年のアップデート情報**

* **2026-11-16**: **v0.2.6** — `/status` コマンドを拡張しセッションID・Git状態・コンテキスト使用量・トークンコスト・実行中タスクを一覧表示可能に。`/help` と `/plugins` を追加し、組み込みPiランタイムを1.5.2へ更新。
* **2026-11-07**: **v0.2.5** — Modelsビューに100万トークンあたりのカタログ単価（入力・出力・キャッシュ入力）を表示、モデル一覧の簡素化、Piランタイムを1.5.0へ更新。
* **2026-10-28**: **v0.2.4** — ACP（Agent Client Protocol）ホスト接続（`jouzu acp`）およびモデル比較レーティングを追加。初回起動時のモデル選択とShisaサインインを改善。
* **2026-10-25**: **v0.2.3** — 認証済み人間入力を受け付ける拡張API（`pi.registerUserInputAdapter`）を追加し、日本語コマンド入力や文章折り返しを修正。
* **2026-10-25**: **v0.2.2** — 日本語インターフェースプレビュー、UIと応答の独立した言語設定、セッションFastモード（`/fast`）を追加。
* **2026-10-19**: **v0.2.1** — Pi 1.3.0へ更新し、遅延ツール探索対応のMCPサーバー接続、トランスクリプトのスクロールバック・tmuxクリップボード転送を有効化。
* **2026-10-15**: **v0.2.0** — Pi 1.0.0へメジャーアップグレードし、署名済みWindows x64ランチャーを追加。

(出典: [GitHub Releases - shisa-ai/jouzu](https://github.com/shisa-ai/jouzu/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Jouzu | Pi | Claude Code | OpenCode | OpenAI Codex CLI |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | ターミナル自律コーディング | ◎<br><small>並列worktree・/goal標準搭載</small> | ◯<br><small>極小基盤・拡張で対応</small> | ◎<br><small>高精度な自律編集・実行</small> | ◎<br><small>TUI/IDE/デスクトップ対応</small> | ◎<br><small>ローカル自律編集・実行</small> |
| **モデル連携** | マルチモデル・役割分担 | ◎<br><small>Plan/Code/Review別モデル可</small> | ◎<br><small>15+プロバイダー透過切替</small> | △<br><small>Anthropicモデル中心</small> | ◎<br><small>75+プロバイダー/ローカル対応</small> | △<br><small>OpenAIモデル中心</small> |
| **セキュリティ** | 外部入力・プロンプト検査 | ◎<br><small>TextGuard標準搭載</small> | △<br><small>拡張実装に依存</small> | ◯<br><small>権限確認・サンドボックス</small> | ◯<br><small>権限管理・ローカル実行</small> | ◎<br><small>OSレベルサンドボックス</small> |
| **拡張性** | MCP / プロトコル連携 | ◎<br><small>MCP(遅延探索) + ACP対応</small> | ◎<br><small>MCP + Codemode</small> | ◎<br><small>MCP・Skills・Hooks充実</small> | ◯<br><small>MCP・LSP統合</small> | ◯<br><small>MCP対応</small> |
| **日本語・UX** | 日本語UI / 音声入力 | ◎<br><small>日本語UI・独立言語・/voice</small> | △<br><small>英語中心</small> | ◯<br><small>日本語対話可・UIは英語</small> | ◯<br><small>日本語対話可</small> | ◯<br><small>日本語対話可</small> |
| **ライセンス** | オープンソース (OSS) | ◎<br><small>Apache 2.0</small> | ◎<br><small>OSS</small> | ×<br><small>プロプライエタリ</small> | ◎<br><small>OSS</small> | ◎<br><small>Apache 2.0</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Jouzu** | Pi基盤の全部入り日本語・マルチモデル対応コーディングハーネス | 役割別モデル分担によるコスト削減、日本語UI・音声入力、TextGuard、Git worktree並列実行 | ベータ版で実績・GUIデスクトップ版が発展途上 | コストを抑えつつマルチモデル・日本語UI・音声入力・安全な自律ループを活用したい場合 |
| **Pi** | 極小システムプロンプトとTypeScript拡張に特化したエージェント基盤 | 圧倒的な軽量さと柔軟なカスタマイズ性（Codemode等） | 標準でサブエージェントや日本語UI等の全部入り機能はない | 最小限の基盤から自分専用のエージェントワークフローをゼロから組みたい場合 |
| **Claude Code** | Anthropic公式の自律型コーディングエージェント | 最新Claudeモデルとの密結合による高いコード生成品質と充実したエコシステム | 商用クローズドソースであり、Anthropic以外のモデルは原則使えない | コストよりも最高精度の単一モデル体験とAnthropicエコシステムを優先する場合 |
| **OpenCode** | マルチモデル・マルチプラットフォーム対応のOSSコーディングエージェント | 75以上のプロバイダー対応、LSP統合、デスクトップ/IDE連携の広さ | Jouzuのような日本語音声入力や役割別COSPA最適化設計は持たない | 既存のLSP/IDE連携や多数のモデル選択肢を重視するオープンソース派の開発者 |
| **OpenAI Codex CLI** | OpenAI公式のローカル実行型CLIエージェント | OpenAIモデルとの親和性と強力なOSサンドボックス実行環境 | OpenAIモデル中心でマルチプロバイダー分担には不向き | ChatGPTプランやOpenAI APIを軸に、強固なサンドボックス環境で作業したい場合 |

## **18. 総評**

* **総合的な評価**:
  * Jouzuは、拡張性に優れた「Pi」ランタイムを土台に、現代のAIコーディングで実務上ネックになりやすい「APIコスト（マルチモデル分担で解決）」「コンテキスト肥大化（VCCで解決）」「外部情報からの攻撃リスク（TextGuardで解決）」「日本語での入力・対話体験（日本語UI・`ja`プロファイル・`/voice`で解決）」を最初から統合した完成度の高いオープンソースハーネスである。
* **推奨されるチームやプロジェクト**:
  * 高価なフロンティアモデルと安価なオープンモデルを組み合わせてAPIコストを最適化したい開発チーム。
  * 日本語での設計指示や音声入力を活用しつつ、Git worktreeベースの並列開発やテスト駆動の自動修正ループを回したいエンジニア。
  * データ学習を行わない日本国内インフラ（Shisa API）やBYOK・ローカルLLMを組み合わせて柔軟に運用したい組織。
* **選択時のポイント**:
  * 単一モデルの最高精度と安定した商用サポートを最優先する場合は「Claude Code」、完全に最小限の基盤から自作したい場合は親にあたる「Pi」が適している。一方、コストパフォーマンス（COSPA）と日本語開発体験、オープンソースの自由度を高いバランスで求める場合、Jouzuは非常に有力な選択肢となる。
