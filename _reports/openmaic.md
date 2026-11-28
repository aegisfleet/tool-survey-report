---
title: "OpenMAIC 調査レポート"
tool_name: "OpenMAIC"
tool_reading: "オープンマイク"
category: "AI学習・教育支援"
developer: "THU-MAIC (Tsinghua University)"
official_site: "https://open.maic.chat/"
date: "2026-11-29"
last_updated: "2026-11-29"
tags:
  - "AI"
  - "オープンソース"
  - "生成AI"
  - "エージェント"
  - "大規模言語モデル"
  - "ローカルAI"
description: "清華大学MAICチームが開発した、マルチエージェントオーケストレーションにより任意のトピックや資料からAI教師・AIクラスメートが対話するインタラクティブな仮想教室をワンクリックで生成するオープンソースAI教育プラットフォーム。"

quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: "無料 (API利用料は別途 / ホステッド版は無料枠+従量クレジット)"
  target_users:
    - "学生・学習者"
    - "教育機関・講師"
    - "開発者・EdTech研究者"
  latest_highlight: "2026年11月にv1.5.0をリリースし、ホーム画面を刷新したAgent Workbench UI、モバイル対応、会話圧縮機能などを導入"
  update_frequency: "高"

evaluation:
  score: 84
  base_score: 70
  plus_points:
    - point: 8
      reason: "AI教師・TA・クラスメート等のマルチエージェントが協調し、スライド・クイズ・HTMLシミュレーション・PBL・ホワイトボードを統合した独自の対話型教室を提供"
    - point: 5
      reason: "MITライセンスの完全OSSで、Docker/PostgreSQLによるセルフホストや @openmaic/* SDK、OpenClaw Skillなど拡張性・連携性が非常に高い"
    - point: 4
      reason: "日本語（ja-JP）を含む12ロケールのUI対応、およびOllama・Lemonade・FunASR・VoxCPM2等のローカルAIモデルへの幅広い対応"
    - point: 4
      reason: "GitHubスター44,000超の活発な開発コミュニティと、清華大学での700名以上の学生を対象とした実証研究（満足度84.1%）の裏付け"
  minus_points:
    - point: -4
      reason: "マルチエージェントによる対話や音声・画像・動画生成を併用するため、商用LLM API利用時のトークン消費コストが高くなりやすい"
    - point: -3
      reason: "v1.2.0以降のサーバーファースト構成によりPostgreSQLが必須となり、MP4出力用のRender Service等を含めた構築・運用に一定の技術知識を要する"
  summary: "単なる1対1のチャットや資料要約を超え、マルチエージェントによる「ソーシャルな仮想教室」をOSSで実現した革新的なAI教育プラットフォームだが、APIコスト管理とセルフホスト環境の構築要件に留意が必要。"

links:
  github: "https://github.com/THU-MAIC/OpenMAIC"
  documentation: "https://github.com/THU-MAIC/OpenMAIC/tree/main/packages/docs/content/docs"

relationships:
  related_tools:
    - "DeepTutor"
    - "NotebookLM"
    - "Google Illuminate"
    - "LilysAI"
    - "OpenClaw"
---

# **OpenMAIC 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenMAIC (Open Multi-Agent Interactive Classroom)
* **ツールの読み方**: オープンマイク
* **開発元**: THU-MAIC (清華大学 MAICチーム / Tsinghua University)
* **公式サイト**: [https://open.maic.chat/](https://open.maic.chat/)（公式ライブデモ）
* **関連リンク**:
  * GitHub: [https://github.com/THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC)
  * ドキュメント: [公式ドキュメント (GitHub)](https://github.com/THU-MAIC/OpenMAIC/tree/main/packages/docs/content/docs)
  * 論文: [From MOOC to MAIC (JCST'26)](https://jcst.ict.ac.cn/en/article/doi/10.1007/s11390-025-6000-0)
* **カテゴリ**: AI学習・教育支援
* **概要**: 清華大学（Tsinghua University）のMAIC研究チームが開発・公開したオープンソースのマルチエージェントAI教育プラットフォーム。任意のテキストプロンプトやPDF・Office文書・音声・動画などの教材を読み込ませるだけで、AI教師や個性豊かなAIクラスメートが音声講義、ホワイトボード描画、クイズ、対話型シミュレーション、プロジェクト型学習（PBL）を展開する「仮想教室」を自動生成する。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来のMOOC（大規模公開オンライン講座）や一方向的な動画講義における「高い離脱率」「学習者の孤独感」「個別最適化の欠如」を解消し、同時に単なる1対1のAIチャットボットでは得られない構造化されたカリキュラムと教室内の協調的・双方向的な学び（N-agents-for-one-student モデル）を実現する。
* **想定利用者**:
  * **学生・独学者**: 専門論文、資格試験教材、新しいプログラミング言語などを対話型授業として体系的に学びたい個人学習者
  * **教育機関・講師・企業研修担当者**: 既存のスライドやPDF教材から、インタラクティブな演習・PBL付きのオンライン教材を迅速に構築したい教育者
  * **開発者・EdTech研究者**: `@openmaic/*` SDKやAgent Workbenchを活用し、独自の教育アプリや自律型カリキュラム生成基盤を構築したいエンジニア
* **利用シーン**:
  * **論文・技術文書の対話型解説**: 最新のAI論文（例：DeepSeek論文）や技術資料をアップロードし、AI教授とクラスメートの議論を通じて要点を深く理解する
  * **ハンズオン形式のシミュレーション学習**: 物理シミュレーション、3D可視化、マインドマップ、ブラウザ内オンラインプログラミングを通じて体験的に学ぶ
  * **チャットアプリ経由のオンデマンド教材生成**: OpenClaw等のエージェントワークベンチと連携し、Slack・Feishu・Telegram等から直接授業生成を指示し、生成された教室リンクをチームで共有する

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["学習者・講師"]
    A["トピックや教材資料を入力"]
    D["授業を受講・質問や議論に参加"]
    F["学習完了・PPTXやHTMLで出力"]
  end
  subgraph Platform["OpenMAIC (Next.js / Runtime)"]
    B["2段階パイプラインでアウトラインとシーンを生成"]
    C["仮想教室を起動 (スライド・ホワイトボード・PBL)"]
    E["Directorループで対話・クイズ採点を制御"]
  end
  subgraph External["外部LLM・メディアプロバイダ"]
    G["LLM APIで講義・エージェント発話を生成"]
    H["TTS・画像・動画生成・Web検索を実行"]
  end
  A --> B
  B --> G
  G --> C
  C --> D
  D --> E
  E --> H
  H --> D
  D --> F
```

* **代表的な流れ**: 学習者や講師がトピックや資料（PDF・PPTX・動画等）を入力すると、OpenMAICの生成パイプラインが外部LLMを呼び出してカリキュラムと各シーン（スライド・クイズ・シミュレーション等）を構築します。授業中はサーバー側のDirectorループがAI教師やクラスメートの会話、TTS音声合成、ホワイトボード描画を制御し、学習者はリアルタイムで質問や議論に参加したり、完成した教室をPPTXやオフラインHTMLとしてエクスポートしたりできます。

## **3. 主要機能**

* **ワンクリック授業生成（2段階パイプライン）**: トピックの入力やPDF・Word・PowerPoint・スプレッドシート・画像・音声・動画のアップロードから、まず構造化された「アウトライン」を生成し、続いて各項目を具体的な「シーン」へと展開する。
* **マルチエージェント仮想教室とリアルタイム対話**: AI教師、ティーチングアシスタント（TA）、多様なペルソナを持つAIクラスメートが配置され、講義・ラウンドテーブル討論・Q&Aモードを通じて学習者とリアルタイムに対話する。
* **インタラクティブ・ホワイトボードと21種以上のアクション**: SVGベースの共有ホワイトボード上にAIエージェントが数式・フローチャート・図形をステップバイステップで描画し、音声ナレーション（TTS）、スポットライト、レーザーポインター等を同期実行する。
* **Deep Interactive Mode（5種類の体験型UI）**: 3D可視化、プロセスシミュレーション、学習ミニゲーム、マインドマップ、ブラウザ内オンラインプログラミングの5種類のインタラクティブUIを生成し、AI教師がUI操作をガイドする。
* **プロジェクト型学習（PBL v3）**: 学習者が役割を選択し、マイルストーンや成果物（コードやレポート等）を伴う実践的なプロジェクトをAIチューターと協働で進める。
* **Agent Workbench（会話型コース構築エージェント）**: `NEXT_PUBLIC_WORKBENCH_ENABLED` により有効化される対話型構築画面。PostgreSQLベースの永続セッションと24種類の組み込みスキルを備え、コース単位のUndo/Redoや `@` メンション可能なナレッジベース機能を提供する。
* **多様なエクスポート機能（PPTX / オフラインHTML / MP4 / ZIP）**: 編集可能なPowerPoint（`.pptx`）、ネット接続不要で再生可能な単一オフラインHTML、リソースパック、別環境への移行用 `.maic.zip`、および専用コンテナ（`render-service`）を用いたMP4動画出力に対応する。
* **音声入出力（TTS / ASR）とローカルAI連携**: 複数のTTS/ASRプロバイダに対応し、マイクを使った音声での質問が可能。さらにOllama、Lemonade、FunASR、VoxCPM2（音声クローニング対応）など完全ローカル環境での推論・音声処理をサポートする。
* **Agent Workbench統合（OpenClaw / Codex / DeepSeek等）**: 標準 `SKILL.md` 形式のOpenMAIC Skill（`skills/openmaic/`）を同梱しており、OpenClaw等を通じてFeishu・Slack・Telegramなどのチャットアプリから直接教室を生成・管理できる。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Next.js（App Router / React 19 / TypeScript 5）とPostgreSQL 16を基盤とした**サーバーファースト型クライアント・サーバーアーキテクチャ**。v1.2.0以降は非同期のコース生成やエージェントセッションをサーバー側の長時間実行プロセスで維持するため、ブラウザのタブを閉じても生成処理が継続する（Vercel等のサーバーレス環境はv1.1.xまででサポート終了）。

```mermaid
flowchart TB
  subgraph Client["ブラウザ (React 19 / @openmaic/renderer & editor)"]
    UI["Workbench / 教室再生UI"]
    Playback["Playback Engine (状態マシン)"]
    Action["Action Engine (音声・ホワイトボード・効果)"]
  end

  subgraph Server["OpenMAIC サーバー (Next.js App Router)"]
    API["API Routes (/api/agent, /api/stages, /api/chat)"]
    Gen["生成パイプライン (@openmaic/generation)"]
    Orch["Pi Director Loop (マルチエージェント制御)"]
    AgentRT["Agent Runtime (永続セッション・スキル・ツール)"]
  end

  subgraph Data["ストレージ & 外部基盤"]
    DB[("PostgreSQL 16 (@openmaic/storage)")]
    S3[("S3 / ローカルアセットプール")]
    LLM["外部・ローカルLLM / TTS / ASR / OCR"]
    Render["Render Service (Chromium + FFmpegコンテナ)"]
  end

  UI -->|"SSE / HTTP"| API
  Playback --> Action
  API --> Gen
  API --> Orch
  API --> AgentRT
  Gen --> DB
  AgentRT --> DB
  AgentRT --> S3
  Gen --> LLM
  Orch --> LLM
  API -->|"MP4出力 / プレビュー"| Render
```

* **主要コンポーネントとデータフロー**:
  * **生成・編集パッケージ群（`packages/@openmaic/*`）**: コース・スライドのDSL検証を行う `@openmaic/dsl`、描画を担当する `@openmaic/renderer`、編集機能を提供する `@openmaic/editor`、PPTXインポートの `@openmaic/importer`、生成ロジックの `@openmaic/generation`、永続化抽象層の `@openmaic/storage` にモジュール分割されている。
  * **マルチエージェントオーケストレーション（`lib/chat/pi/`）**: サーバー側のPiディレクターループが各ターンの発話権を `call_agent` 経由でAI教師やクラスメートに割り振り、SSE（Server-Sent Events）ストリーミングでフロントエンドへ配信する。
  * **永続化とリビジョン管理**: 教材データ、チャット履歴、学習進捗、アップロード資材（ナレッジベース）、エージェントセッションのリース・ハートビート状態はすべてPostgreSQLに保存され、シーン単位のリビジョンカウンターにより変更差分のみが効率的に再取得される。
* **特筆すべき要素技術**:
  * **設定ファイル駆動のルーティング（`openmaic.yml`）**: 用途ごとの「スロット（`llm`, `course.outline`, `image`, `video`, `tts`, `asr`, `document`, `webSearch`, `agent`）」に対して異なるプロバイダ・モデルを柔軟に割り当てられる。
  * **隔離された動画レンダリングコンテナ（`render-service`）**: 信頼できないHTMLを含むインタラクティブシーンのMP4変換やプレビュー描画をアプリ本体から隔離するため、Egressロックダウン（`RENDER_EGRESS_LOCKDOWN=true`）と内部ネットワーク分離を施した専用のChromium + FFmpegコンテナで実行する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **Node.js** `>= 22.19`、**pnpm** `>= 10`
  * **PostgreSQL 16**（開発時は同梱のDocker Composeスクリプト `pnpm db:up` で起動可能）
  * 少なくとも1つのLLMプロバイダAPIキー（OpenAI, Anthropic, Gemini, DeepSeek等）またはローカルAI（Ollama / Lemonade）
  * 公式ライブデモ（[open.maic.chat](https://open.maic.chat/)）を試す場合はアカウント登録・ローカル環境構築不要（無料枠あり）
* **インストール/導入**:

  ```bash
  git clone https://github.com/THU-MAIC/OpenMAIC.git
  cd OpenMAIC
  pnpm install
  ```

  Docker Composeで一括起動する場合：

  ```bash
  cp .env.example .env.local
  # .env.local に API キーを設定後、起動
  docker compose up --build
  ```

* **初期設定**:
  1. `.env.example` を `.env.local` にコピーし、利用するLLMの環境変数（例：`OPENAI_API_KEY=<YOUR_API_KEY>` や `DEEPSEEK_API_KEY=<YOUR_API_KEY>`）および `DATABASE_URL` を設定する。
  2. `openmaic.example.yml` を `openmaic.yml` にコピーし、`providers` と各 `slots`（`llm`, `course.outline`, `tts` 等）のモデルを指定する。
  3. 共有デプロイ時は `ACCESS_CODE=<YOUR_ACCESS_CODE>`（16文字以上のランダム値推奨）を設定してアクセス制限を有効化する。
* **クイックスタート**:

  ```bash
  # 開発用 PostgreSQL コンテナを起動
  pnpm db:up

  # 開発サーバーを起動
  pnpm dev
  ```

  起動後、ブラウザで `http://localhost:3000` にアクセスし、学びたいトピックやPDFを入力して「生成」をクリックすると数分でインタラクティブな教室が構築される。

## **6. 特徴・強み (Pros)**

* **「多対一」のソーシャル仮想教室体験**: 単なるテキスト要約や1対1のチャットではなく、教授・TA・クラスメートが役割分担して議論し、ホワイトボードやシミュレーションを交えて進行するため、学習の没入感と継続率が極めて高い。
* **マルチモーダルかつ高度な表現力**: スライド、SVGホワイトボード、TTS音声、インタラクティブな3D/物理シミュレーション/オンラインコーディング、PBLまで1つの教室UIにシームレスに統合されている。
* **プロバイダ非依存とローカルAIへの徹底対応**: OpenAI、Anthropic、Gemini、DeepSeek、Bedrock等の主要クラウドAPIに加え、Ollama、Lemonade（LLM/画像/TTS/ASR）、FunASR、VoxCPM2、MinerU/MiniCPM-OCRなどローカル・セルフホスト構成の選択肢が豊富。
* **高い拡張性とエコシステム**: MITライセンスの下、`@openmaic/*` パッケージ群がnpmモジュールとして整理されており、さらにOpenClaw等のエージェント基盤と連携できる `SKILL.md` を標準搭載している。
* **学術的な検証に基づく信頼性**: 清華大学による700名以上の学生・10万件以上の学習記録を用いた実証研究および査読付き論文（JCST'26）に裏打ちされた教育設計がなされている。

## **7. 弱み・注意点 (Cons)**

* **APIトークン消費量の増大（Token Multiplier）**: 複数のエージェントが裏側で計画・講義・議論・ツール呼び出しを行う構造上、通常のチャットボットと比較してLLMのトークン消費量が多くなりやすい（高速・低コストなモデルをデフォルトスロットに割り当てる等の工夫が推奨されている）。
* **サーバーファースト化によるインフラ要件**: v1.2.0以降、PostgreSQLが必須となり、Vercel等のサーバーレス環境でのホスティングが非対応となった。また、MP4動画出力には別途Chromium+FFmpegを含む `render-service` コンテナの起動が必要。
* **デフォルトのセキュリティ境界への配慮**: `.env.example` の初期状態では `ACCESS_CODE` が未設定（Fail-open）であり、共有サーバーに公開する場合はアクセスコードや独自の認証ゲートウェイ（JWT等）を適切に設定しないとライブラリ全体が閲覧・編集可能になる。
* **日本語対応の状況**: UI自体は `ja-JP` を含む12ロケール（11言語）に対応しており、日本語での授業生成や表示が可能。ただし、公式ドキュメント（User Guide）は英語と中国語のみであり、TTS音声の自然さやOCR精度は接続するプロバイダ（DeepSeek, OpenAI, VoxCPM2等）に依存する。

## **8. 料金プラン**

OpenMAICソフトウェア自体は **MITライセンスの完全オープンソース** であり、セルフホスト利用は無料である。別途、清華大学MAICチームが運営する公式ホステッドプラットフォーム（`open.maic.chat`）も提供されている。

| プラン / 利用形態 | 料金 | 主な特徴 |
|---------|------|---------|
| **セルフホスト版 (OSS / MIT)** | 無料（API利用料・インフラ費は別途） | GitHubからクローンして無制限に利用・改変・商用利用が可能。OllamaやLemonade等のローカルモデルを使えば完全無料で運用可能。 |
| **公式ホステッド版 (無料枠)** | 無料 | `open.maic.chat` 上でアカウント登録後に利用可能。1日あたりの無料生成回数制限（例：約10回/日程度）あり。 |
| **公式ホステッド版 (有料クレジット)** | 約$9.90〜$149.90（都度チャージ） | 有効期限なしのクレジットパックを購入し、AIスライド・音声ナレーション・マルチエージェントコース生成のトークン消費に充当可能。 |

* **課金体系**: セルフホスト時は接続先LLM/メディアAPIの従量課金。公式ホステッド版は無料日次クォータ＋プリペイドクレジット制。
* **無料トライアル**: 公式デモサイト（`open.maic.chat`）にて無料枠での即時試用が可能。

## **9. 導入実績・事例**

* **導入機関・研究実績**:
  * **清華大学（Tsinghua University）**: 学内の複数講義（『Towards Artificial General Intelligence (TAGI)』や学習法講座など）で大規模な実証運用を実施。2年間で700名以上の学生が参加し、10万件超の学習ログを分析した結果、全体の学生満足度 **84.1%** を記録。特定トラック（319名）では授業時間の約80%が学生からの質問や議論などの能動的学習に費やされたと報告されている。
* **開発者・教育コミュニティでの活用**:
  * GitHub上で44,000以上のスター（2026年11月時点）を獲得しており、EdTech開発者、大学・研究機関、個人学習者によるローカル学習環境の構築や、OpenClaw経由でのチーム内ナレッジ共有教材の自動生成に広く利用されている。
* **対象業界**: 高等教育機関（大学・大学院）、EdTech・オンライン教育サービス、企業の技術研修・オンボーディング。

## **10. サポート体制**

* **ドキュメント**: GitHub上のREADME（英語・中国語）、リポジトリ内ドキュメント（`packages/docs/content/docs/`：設定・モデル一覧・ホスティング・デプロイガイド）、およびFeishu WikiのUser Guide（英語・中国語）が充実している。
* **コミュニティ**:
  * GitHub Issues / Discussions（活発にバグ報告や機能提案が行われている）
  * 公式 Discord サーバー（[Discord招待リンク](https://discord.gg/p8Pf2r3SaG)）
  * Feishu（飛書）コミュニティグループ
* **公式サポート**: 商用SaaSのような専任SLAサポートは提供されていないが、GitHub上でのメンテナーによる対応は非常に活発で、セキュリティ脆弱性報告用のPrivate Vulnerability Reporting窓口およびメールアドレス（`thu_maic@mail.tsinghua.edu.cn`）が公開されている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: Next.js App Routerベースの豊富なREST/SSEエンドポイント（`/api/agent`, `/api/stages`, `/api/generate-classroom`, `/api/chat`, `/api/pbl`, `/api/persistence`, `/api/export-video` 等）を備え、外部ストレージや認証ゲートウェイとの統合が可能。また、`@openmaic/dsl`, `@openmaic/renderer`, `@openmaic/editor`, `@openmaic/generation`, `@openmaic/storage`, `@openmaic/importer` の各npmパッケージを通じて二次開発に対応。
* **外部サービス・モデル連携**:
  * **LLMプロバイダ**: OpenAI, Azure OpenAI, Anthropic, Amazon Bedrock, Google Gemini, DeepSeek, Qwen, Kimi, MiniMax, Grok (xAI), OpenRouter, TokenDance, Doubao, Tencent Hunyuan, Xiaomi MiMo, GLM (Zhipu), Ollama, Lemonade
  * **ドキュメント解析・OCR**: MinerU (Cloud / Self-hosted), MiniCPM-OCR, AliDocMind, DeepSeek OCR
  * **音声合成・認識 (TTS / ASR)**: VoxCPM2, FunASR, DeepSeek Speech, OpenAI Audio, Lemonade TTS/ASR, MiniMax
  * **エージェントワークベンチ・チャット連携**: OpenClaw（ClawHub経由で導入可能）, Codex, DeepSeek, WorkBuddy, Feishu, Slack, Discord, Telegram, WhatsApp
  * **Web検索・ストレージ・サンドボックス**: Kimi / DeepSeek / Firecrawl Web検索, PostgreSQL, Amazon S3, E2B Desktop（サンドボックス実行）

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Next.js / React / TypeScript** | ◎ | 本体および `@openmaic/*` SDK群がNext.js 16 / React 19 / TypeScript 5で構築されており、そのまま組み込み・拡張が可能 | Node.js 22.19以上およびpnpm 10以上が必須 |
| **Docker / PostgreSQL** | ◎ | 公式の `Dockerfile` と `docker-compose.yml`（`render-service` 含む）が完備されており、本番デプロイが容易 | `render-service` のネットワーク隔離等、Compose設定の理解が必要 |
| **ローカルAI (Ollama / Lemonade / FunASR)** | ◎ | APIキー不要のプリセットが `openmaic.yml` に用意されており、完全オフライン・無料構成が組める | 複数エージェントやTTS/OCRをローカルで動かす場合、相応のGPUメモリが必要 |
| **Python (FastAPI / ML基盤)** | ◯ | VoxCPM2・FunASR・MinerUなどの外部推論サーバーをHTTP API経由で接続でき、Python製AI基盤との親和性が高い | OpenMAIC本体の拡張SDKはTypeScript向けのみ提供 |

## **12. セキュリティとコンプライアンス**

* **認証**:
  * 共有デプロイ向けにサイト全体のアクセスを保護する `ACCESS_CODE`（7日間有効の署名付きHTTP-only Cookieで保持）を提供。
  * 本番のマルチユーザー環境向けには、`instrumentation.ts` を通じて独自のオーナー認証メソッド（例：Identity Gatewayの署名付きJWT検証）を登録可能。未設定時は30日間有効の匿名Cookieまたは単一ユーザーモード（`OWNER_SINGLE_USER=true`）で動作する。
* **データ管理**:
  * 全てのコースデータ・チャット履歴・学習ログ・ナレッジベースはセルフホストしたPostgreSQL（メディアバイナリはPostgreSQLまたはS3）に保存され、APIキー等のクレデンシャルはサーバー側で解決されてブラウザには送信されない。
  * サンドボックスや外部URL取得に対してはSSRF・DNSリバインディング対策（アウトバウンドURL検証）が実装されており、`render-service` は `RENDER_EGRESS_LOCKDOWN=true` により外部通信を遮断したコンテナで実行される。
  * 脆弱性報告プロセス（`SECURITY.md`）およびGitHub Security Advisories（CVE採番含む）が明確に整備されている。
* **準拠規格**: セルフホスト型OSSのため、SOC2やISO27001等のSaaS向け認証は対象外（ホステッドデモ環境 `open.maic.chat` における認証取得状況は公式サイトで公開されていない）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: Tailwind CSS 4とshadcn/ui（Radix / Base UI）を用いたモダンで洗練されたインターフェース。v1.5.0で導入されたAgent Workbench UIでは、左側のコース・ナレッジベース管理レール、中央のAIとのチャットペイン、右側のライブ教室プレビューが一体化しており、スマートフォン等のモバイル画面にもレスポンシブ対応している。ダークモードおよび日本語UIにも対応。
* **学習コスト**:
  * **エンドユーザー（学習者）**: ライブデモ（`open.maic.chat`）や構築済み環境を利用する場合、トピックを入力するかファイルをドラッグ＆ドロップするだけで授業が始まるため、学習コストは極めて低い。
  * **管理者・開発者**: `openmaic.yml` によるスロットごとのモデル割り当て、PostgreSQLの運用、`ACCESS_CODE` やローカル推論サーバー（VoxCPM2等）の連携を行う場合は、DockerやNext.js、LLM APIに関する一定の技術知識が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **用途別のモデルルーティング（Tiered Routing）**: `openmaic.yml` のスロット機能を活用し、デフォルトの会話やアウトライン生成には高速・低コストなモデル（例：`deepseek-v4.1-flash` 等）やToken Planを割り当て、高度な推論が必要な箇所のみ上位モデルを指定することでコストと速度を最適化する。
  * **ナレッジベースの `@` メンション活用**: v1.3.0以降で導入されたフォルダ管理可能なナレッジベースに参考資料を蓄積し、Workbenchのチャット上で `@` メンションしてコースを段階的にブラッシュアップする。
  * **オフライン・イントラネット配布**: 社内研修やネットワーク制限環境では、外部CDN（KaTeX, Three.js, Tailwind等）をData URIとしてインライン化する「Resource Pack / Offline HTML」エクスポートを活用する。
* **陥りやすい罠 (Antipatterns)**:
  * **サーバーレス環境（Vercel等）への最新版のデプロイ**: v1.2.0以降は長時間実行プロセスとPostgreSQLが必須であるため、Vercel等にはデプロイできない（サーバーレス運用が必要な場合は `release/1.1.x` ブランチを利用する必要がある）。
  * **`ACCESS_CODE` 未設定でのインターネット公開**: デフォルト設定のままパブリックIPに公開すると、誰でもライブラリの閲覧・削除やAPIクレジットの消費が可能になってしまう。
  * **レガシー環境変数設定の放置**: v1.6.0に向けて `DEFAULT_MODEL` や `server-providers.yml` 等の旧設定は廃止予定のため、新規構築・更新時は必ず `openmaic.yml` 形式へ移行する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit (`r/deeplearning`, `r/OpenSourceeAI` 等)、Hacker News、GitHub（Issue / Star推移）、海外AIレビューメディア
* **総合評価**: G2、Capterra、ITreviewにレビューの登録なし（OSSプロジェクトのため開発者コミュニティ中心に評価されている）。GitHub上では44,900超のスターを獲得。
* **ポジティブな評価**:
  * 「単なるテキスト要約や1対1のチャットボットラッパーではなく、教授やクラスメートといったマルチエージェントを教育ドメインに深く適応させた意欲作」（Reddit）
  * 「お調子者のクラスメートや鋭い質問をするクラスメートがいることで、オンライン学習特有の孤独感が消え、能動的に考えながら学べる」（海外開発者レビュー）
  * 「SVGホワイトボードでのステップ解説やインタラクティブなシミュレーション、さらにはOpenClaw経由でチャットから授業を作れる拡張性が素晴らしい」（GitHub / 技術ブログ）
* **ネガティブな評価 / 改善要望**:
  * 「複数のエージェントが裏で頻繁にやり取りするため、1回の授業生成や議論でのAPIトークン消費量が多くなりがち」（コミュニティ議論）
  * 「マルチエージェントの制御やローカルTTS/ASR・Render Serviceまで含めてフル構成を自前構築するには一定のエンジニアリング知識が必要」（開発者コメント）
  * 「学生が課題をそのままAIに解かせてしまう『思考のアウトソーシング』をどう防ぐかという教育上の課題もある」（Hacker News）
* **特徴的なユースケース**:
  * 最新の学術論文（DeepSeek論文など）やボードゲームのルール、株式銘柄の比較分析などを「30分の対話型講義」に変換し、移動中やスキマ時間にオフラインHTMLで復習する活用法が人気を集めている。

## **16. 直近半年のアップデート情報**

* **2026-11-24**: **v1.5.0** — 全面刷新された新しいホーム画面「Agent Workbench」を正式リリース（チャットとライブ教室の並列表示、フルスクリーン学習/編集切替、モバイル対応）。`@openmaic/renderer`・`@openmaic/editor` のパッケージキャンバスをデフォルト化し、長いエージェント会話の自動圧縮機能や動画出力キュー表示を追加。
* **2026-11-17**: **v1.5.0-rc.3** — DeepSeekの音声認識・音声合成・ドキュメントOCRへの統合対応、MiniCPM-OCRの追加、セルフホストMinerUでの50ページ超PDFのチャンク分割解析と章単位読み込みに対応。
* **2026-11-09**: **v1.4.2** — 手動編集・ページ操作・エージェント実行を一貫して取り消せる「コース単位のUndo/Redo（Cmd/Ctrl+Z）」を追加。
* **2026-11-04**: **v1.4.0** — マイルストーン単位でAIチューターと実践プロジェクトを構築する「PBL v3」をリリース。
* **2026-10-29**: **v1.3.0** — アップロード資料をフォルダ分けしてチャットから `@` メンションできる「ナレッジベース」機能を追加。
* **2026-10-16**: **v1.2.0** — サーバーファースト構成を安定版として導入（タブを閉じても生成継続、`openmaic.yml` によるモデル設定、PPTX・HTMLエクスポート対応）。
* **2026-09-24**: **v1.1.0** — スライド上の要素やホワイトボード描画を指定して質問できる「Agentic Classroom Chat」を導入。
* **2026-08-27**: **v1.0.0** — Agent Workbench、PostgreSQLベースの永続セッション、再利用可能なスキル基盤を導入しメジャーリリース。

(出典: [GitHub Releases](https://github.com/THU-MAIC/OpenMAIC/releases) / [CHANGELOG.md](https://github.com/THU-MAIC/OpenMAIC/blob/main/CHANGELOG.md))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenMAIC | DeepTutor | NotebookLM | Google Illuminate | LilysAI |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 講義・資料の構造化生成 | ◎<br><small>スライド・シミュレーション・PBL</small> | ◎<br><small>多段階指導・演習・調査</small> | ◯<br><small>ノート・ガイド・音声概説</small> | ◯<br><small>ポッドキャスト風音声会話</small> | ◎<br><small>構造化ノート・マインドマップ</small> |
| **対話体験** | マルチエージェント教室 | ◎<br><small>教師・TA・クラスメート</small> | ◯<br><small>複数エージェント協調指導</small> | △<br><small>1対1チャット（音声は2話者）</small> | △<br><small>2話者会話＋再生中Q&A</small> | ×<br><small>シングルAI対話</small> |
| **視覚・体験** | ホワイトボード・動的UI | ◎<br><small>SVG描画・3D/実験・IDE</small> | ◯<br><small>UI上での問題演習・可視化</small> | △<br><small>テキスト・マインドマップ</small> | △<br><small>同期トランスクリプト中心</small> | ◯<br><small>マインドマップ・図解</small> |
| **知識管理** | RAG・長期記憶 | ◯<br><small>フォルダ管理・@メンション</small> | ◎<br><small>マルチエンジンRAG・3層メモリ</small> | ◎<br><small>厳格なソースグラウンディング</small> | △<br><small>指定論文・URL単位</small> | ◯<br><small>動画・PDF横断ノート管理</small> |
| **配布・連携** | エクスポート・外部連携 | ◎<br><small>PPTX/HTML/MP4・OpenClaw</small> | ◎<br><small>CLI(NDJSON)・ACP連携</small> | △<br><small>コピー・共有リンク中心</small> | ×<br><small>Web再生のみ</small> | ◎<br><small>MCP連携・多様な出力</small> |
| **導入形態** | OSS / セルフホスト | ◎<br><small>MITライセンス完全OSS</small> | ◎<br><small>Apache 2.0完全OSS</small> | ×<br><small>Google SaaSのみ</small> | ×<br><small>Google Labs SaaSのみ</small> | ×<br><small>商用SaaSのみ</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>UI 12ロケール対応・日本語生成可</small> | ◯<br><small>UI・ドキュメント・音声対応</small> | ◯<br><small>UI・音声概説の日本語対応</small> | △<br><small>英語中心（日本語に制約）</small> | ◎<br><small>高精度な日本語要約対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenMAIC** | マルチエージェントによる「仮想教室」の生成と体験 | 教師・クラスメートの対話、ホワイトボード、3D/シミュレーション、PPTX/オフラインHTML出力など授業体験が圧倒的にリッチ | APIトークン消費が多く、セルフホストにPostgreSQL等の構築が必要 | 学校の講義や研修、独学で「授業を受けるような没入体験」や体験型シミュレーションを求めたい場合 |
| **DeepTutor** | マルチエンジンRAGと3層メモリを備えたOSS個別指導ワークスペース | LlamaIndex/LightRAG/GraphRAGの選択とL1-L3メモリによる高度な個別指導・研究支援 | 仮想教室のようなクラスメート対話やPPTX/MP4出力機能はない | 自分の学習履歴や知識グラフを長期的に蓄積し、マンツーマンで深く調査・演習したい場合 |
| **NotebookLM** | Googleのソースグラウンディング特化型リサーチアシスタント | 指定資料のみに基づく低ハルシネーション回答と高品質な「音声概説」、完全無料のクラウド利用 | セルフホスト不可、ソース数・容量制限、インタラクティブな授業UIはない | 環境構築なしで手持ちの資料を正確に整理・横断検索・音声要約したい場合 |
| **Google Illuminate** | 学術論文・技術文書向けの音声会話変換ツール（実験版） | arXiv論文等を自然なポッドキャスト風会話に即座に変換でき、無料で手軽 | ローカルファイル非対応、実験段階ゆえの機能制限や日本語の制約 | 英語の学術論文を通勤・通学中に音声で聴いて概要を掴みたい場合 |
| **LilysAI** | 動画・音声・PDFからの構造化ノート・マインドマップ生成SaaS | YouTube等の動画要約精度が極めて高く、MCPサーバー連携で外部AIからノート参照可能 | 商用SaaSでありセルフホスト不可、マルチエージェント対話はない | YouTube講義やポッドキャストを効率よく構造化ノートや図解にまとめたい場合 |

## **18. 総評**

* **総合的な評価**:
  * **OpenMAIC** は、生成AIとマルチエージェント技術を「教育・学習」というドメインに極めて高い完成度で適応させたオープンソースプラットフォームである。従来の「資料を要約してチャットで質問する」ツールとは一線を画し、AI教師やクラスメートとの議論、ホワイトボード描画、シミュレーション、PBLを通じて、能動的で飽きにくい仮想教室をワンクリックで構築できる点が高く評価できる。
* **推奨されるチームやプロジェクト**:
  * インタラクティブな教材や研修コンテンツ（PPTXやオフラインHTML含む）を低コスト・短時間で量産したい教育機関や企業の研修部門。
  * プライバシーを保ちつつローカルLLM（Ollama / Lemonade等）で高度なAI学習環境を自前構築したい開発者・研究者。
  * OpenClaw等のエージェント基盤と連携し、チャットアプリ上からオンデマンドで学習セッションを立ち上げたいチーム。
* **選択時のポイント**:
  * 環境構築不要で正確かつ手軽に資料を整理したい場合は **NotebookLM** や **LilysAI**、長期記憶とマルチエンジンRAGによる1対1の研究・個別指導を重視する場合は **DeepTutor** が適している。一方、「仮想教室での臨場感ある講義・議論・実験シミュレーション」や「教材としての多様なエクスポート（PPTX/HTML/MP4）」を求める場合、**OpenMAIC** は現時点で最も有力な選択肢となる。
