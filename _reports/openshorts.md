---
title: OpenShorts 調査レポート
tool_name: OpenShorts
tool_reading: オープンショーツ
category: AI動画編集
developer: Juan Carlos Cavero Gracia (mutonby) / TONVI TECH SL
official_site: https://www.openshorts.app/
date: '2026-12-29'
last_updated: '2026-12-29'
tags:
  - オープンソース
  - AI
  - 大規模言語モデル
  - 自動化
  - エージェント
  - ローカルAI
description: 長尺動画やポッドキャストからAIがハイライトを抽出し、顔追跡9:16リフレーミング・字幕・吹き替え・SNS自動投稿まで行うMITライセンスのOSS動画クリッピングプラットフォーム。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料（Cloud版は$12/月〜）
  target_users:
    - 動画クリエイター
    - 開発者
    - マーケティング担当
  latest_highlight: 2026年12月にBun 1.5移行、Starlette/npmセキュリティ更新、失敗した更新課金の請求書確認ルート、MCP send_feedbackツール等を追加
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 7
      reason: MITライセンスでセルフホスト無料・透かしなし・上限なし。Ollama等のローカルLLMによるAPIキーなし運用にも対応
    - point: 5
      reason: Built-in MCPサーバー（HTTP/stdio）・OAuth 2.1・REST API・CLI・WebhookによりAIエージェントやn8nから自動化しやすい
    - point: 5
      reason: GitHub Stars 10,900超、2026年12月時点でも連日コミット・PRマージが続く極めて活発な開発状況
    - point: 3
      reason: CLIP生成に加え、2人話者SPLIT配置、AI Shorts（UGC動画生成）、YouTube Studioまで1プラットフォームに統合
  minus_points:
    - point: -3
      reason: 公式ドキュメントやダッシュボードの日本語対応・日本語サポートは明示されておらず、英語中心
    - point: -3
      reason: セルフホスト時はDockerや8GB以上のRAM、GPU環境（CPUでは8分動画に5〜8分）、各種APIキーの準備が必要
    - point: -2
      reason: Cloud版の無料プランは透かしあり・月20分上限・動画ごとのベストクリップ2〜4本に制限される
  summary: Opus Clipの有力なOSS代替としてセルフホスト無料とMCP連携に強みを持つ一方、日本語環境やセルフホスト時のハードウェア準備に留意が必要。
links:
  github: https://github.com/mutonby/openshorts
  documentation: https://github.com/mutonby/openshorts#readme
videos:
  youtube: https://youtu.be/hJLrd3GAdGc
  youtube_shorts: https://youtu.be/v3AG_KIzgik
relationships:
  related_tools:
    - AutoClip
    - video-use
    - AKARI Video
    - FFmpeg
    - Remotion
    - OpenAI Whisper
    - youtube-agent-skill
---

# **OpenShorts 調査レポート**

## **1. 基本情報**

* **ツール名**: OpenShorts
* **ツールの読み方**: オープンショーツ
* **開発元**: Juan Carlos Cavero Gracia (`mutonby`) / TONVI TECH SL（スペイン・マラガ、Cloud版のデータ管理者）
* **公式サイト**: [https://www.openshorts.app/](https://www.openshorts.app/)
* **関連リンク**:
  * GitHub: [https://github.com/mutonby/openshorts](https://github.com/mutonby/openshorts)
  * ドキュメント（README）: [https://github.com/mutonby/openshorts#readme](https://github.com/mutonby/openshorts#readme)
  * PyPI（CLI）: [https://pypi.org/project/openshorts/](https://pypi.org/project/openshorts/)
  * MCPサーバー一覧（Glama）: [https://glama.ai/mcp/servers/@mutonby/openshorts](https://glama.ai/mcp/servers/@mutonby/openshorts)
  * 競合比較ページ: [https://www.openshorts.app/alternatives](https://www.openshorts.app/alternatives)
  * UGCギャラリー: [https://www.openshorts.app/gallery](https://www.openshorts.app/gallery)
* **カテゴリ**: AI動画編集
* **概要**: OpenShortsは、ポッドキャスト、ウェビナー、インタビュー、ライブ配信などの長尺動画を、TikTok・Instagram Reels・YouTube Shorts向けの縦型（9:16）ショート動画へ自動変換するオープンソースのAI動画プラットフォームです。MITライセンスでDockerによる無料セルフホスト（BYOKおよびローカルLLM対応）が可能なほか、NVIDIA GPU上で高速処理できる公式クラウド版（OpenShorts Cloud）も提供されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: 長尺動画からSNS向けの縦型ショート動画を人手で切り抜く作業は時間がかかり、商用SaaS（Opus Clip、Klap、Vizard等）は月額課金・透かし・分数上限・データの外部預託といった制約が伴います。OpenShortsは、ハイライト抽出・話者追跡リフレーミング・字幕焼き込み・吹き替え・SNS投稿までを自動化し、さらにセルフホストとAIエージェント連携による自由度を提供します。
* **想定利用者**: 動画クリエイター、ポッドキャスター、YouTubeチャンネル運営者、マーケティング担当者（UGC動画制作）、AIエージェントやワークフロー自動化（n8n、Claude Code等）を構築する開発者。
* **利用シーン**:
  * ポッドキャストや対談動画から、2人上下分割（SPLIT）や話者追跡（TRACK）を用いた9:16ショート動画を量産する。
  * YouTubeチャンネルに新規動画が投稿された際、Autopilot機能（Cloud版）で自動的に切り抜き・SNS予約投稿を行う。
  * 製品URLや説明文からAIアバター・リップシンク・B-roll付きのUGCマーケティング動画（AI Shorts）を生成する。
  * ClaudeやChatGPT、CursorなどのMCP対応エージェントから自然言語で切り抜き・再編集・SNS投稿を実行する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー / AIエージェント"]
    A["動画URL・ファイルまたは指示を送信"]
    F["クリップ確認・微調整・公開承認"]
  end
  subgraph OpenShorts["OpenShorts (API / MCP / UI)"]
    B["文字起こしとシーン境界検出を実行"]
    D["FFmpeg切断・9:16リフレーミング・字幕焼込"]
    E["完成クリップとタイトル・スコアを生成"]
  end
  subgraph ExternalAI["LLM・外部AIサービス"]
    C["ハイライト抽出・レイアウト判定"]
  end
  subgraph Social["SNS配信層 (Upload-Post)"]
    G["TikTok・Reels・Shortsへ投稿・予約"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> G
```

* **代表的な流れ**: ユーザーまたはMCPクライアントが動画URL・ファイルを投入すると、OpenShortsがローカルで文字起こしとシーン検出を行い、GeminiまたはローカルLLMにハイライト選定とレイアウト判定を委譲します。その後FFmpegとRemotionレンダラーで縦型クリップ・字幕・フックを生成し、ユーザーが確認・編集したうえでUpload-Post経由で各SNSへ投稿または予約配信します。

## **3. 主要機能**

* **Clip Generator（AIハイライト抽出）**: YouTube URL（`yt-dlp`）またはローカルアップロード動画から、文字起こしとシーン境界を解析して15〜60秒のバイラル候補を3〜15本（Cloud有料プランは最大60本）自動抽出し、バイラルスコアと各プラットフォーム向けタイトルを付与します。
* **スマート9:16リフレーミング**: シーンごとに `TRACK`（MediaPipe＋YOLOv8の顔追跡）、`GENERAL`（ぼかし背景）、`SPLIT`（2人話者の上下分割＋境界線への字幕配置）、`SCREENCAST`（画面上・発表者下）を自動または手動で切り替えます。
* **単語レベル字幕・フックオーバーレイ**: `faster-whisper`（GPU時はParakeetも選択可能）で単語単位のタイムスタンプを取得し、複数スタイルの字幕（SRT/ASS）を動画に焼き込みます。冒頭に表示するフック文もAIが自動生成し、テキスト・フォント・位置を編集可能です。
* **ローカルLLM対応**: `LLM_BASE_URL` を設定するだけで、Ollama・LM Studio・vLLM・llama.cpp server・LocalAI・OpenRouter等のOpenAI互換サーバーへハイライト選定を切り替え、Google Gemini APIキーなしでクリップ生成を完結できます。
* **ブラウザ内蔵クリップエディタ**: ソースモニターとプログラムモニターを並列表示し、文字起こしの単語クリックによるカット指定、セグメント追加、フレーミング変更、高速再レンダリングが可能です。
* **AI音声吹き替え（ElevenLabs連携）**: BYOKのElevenLabs APIキーを用いて30言語以上への音声吹き替え・声質保持翻訳に対応し、吹き替え後の音声を再文字起こしして字幕を新言語に同期します。
* **AI動画エフェクト（Proモード等）**: Geminiが生成するFFmpegフィルタチェーンを用いた演出・色調補正・トランジションや、トーキングヘッド向けの再編集（`pro_mode.py`）を利用できます。
* **Autopilot（Cloud版限定）**: YouTubeチャンネルを連携しておくと、新着動画の公開を検知して自動で切り抜き・メール通知を行い、上位クリップをTikTok・Instagram・YouTube・Facebook・LinkedIn・Threads・Blueskyへ自動スケジュール投稿します。
* **AI Shorts（UGC動画クリエイター）**: 製品URLのスクレイピングや説明文から台本を生成し、Flux 2 ProによるAIアバター、ElevenLabs音声、Hailuo 2.3 Fast＋VEED Lipsync（Low Cost: 約$0.65/本）またはKling Avatar v2（Premium: 約$2/本）、B-rollとKen Burns効果を合成してUGC動画を制作します。
* **YouTube Studio & MCPサーバー**: タイトル10案生成・チャット推敲、サムネイル生成、チャプター付き説明文作成に加え、内蔵MCPサーバー（`/mcp` および `mcp_stdio.py`）、REST API、CLI、完了WebhookによりAIエージェントやn8nから全パイプラインを操作できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: Docker Composeで構成されるマイクロサービス型のクライアント・サーバーアーキテクチャです。セルフホスト時は `backend`（FastAPI, ポート8000）、`frontend`（React＋Vite, ポート5175→5173）、`renderer`（Remotionレンダリングサービス, 内部ポート3100）の3コンテナで動作し、デフォルトでは `127.0.0.1` のみにバインドされます。Cloud版ではこれに `cloud/` 配下の認証・課金（Stripe）・APIキー管理・リモートCPUワーカー・NVIDIA GPU推論環境が加わります。

```mermaid
flowchart TB
  subgraph Client["クライアント・エージェント層"]
    UI["Webダッシュボード (React / Vite)"]
    Agent["AIエージェント / CLI (MCP / REST)"]
  end
  subgraph App["OpenShorts バックエンド (FastAPI)"]
    API["API・MCPサーバー (/api, /mcp)"]
    Queue["セマフォ制御ジョブキュー"]
    Worker["処理パイプライン (main.py)"]
    Detect["文字起こし・シーン検出 (Whisper / PySceneDetect)"]
    Reframe["顔追跡・レイアウト判定 (MediaPipe / YOLOv8)"]
  end
  subgraph Render["レンダリング層"]
    FFmpeg["FFmpeg / GPU Render (NVENC / CUDA)"]
    Remotion["Remotion Renderer (内部ポート3100)"]
  end
  subgraph External["外部API・ストレージ"]
    LLM["Gemini 3.1 Flash-Lite / ローカルLLM"]
    GenAI["fal.ai / ElevenLabs"]
    Storage["ローカル出力 / S3 / Cloudflare R2"]
    SNS["Upload-Post (SNS配信)"]
  end
  UI -->|"REST"| API
  Agent -->|"HTTP / stdio / OAuth 2.1"| API
  API --> Queue
  Queue --> Worker
  Worker --> Detect
  Detect --> LLM
  LLM -->|"ハイライト・レイアウト判定"| Reframe
  Reframe --> FFmpeg
  Reframe --> Remotion
  Worker --> GenAI
  FFmpeg --> Storage
  Remotion --> Storage
  API -->|"Webhook / 公開要求"| SNS
```

* **主要コンポーネントとデータフロー**:
  * **入力・解析**: `yt-dlp` またはローカルアップロードで動画を取得し、`faster-whisper`（またはGPU時のParakeet）で単語単位の文字起こし、`PySceneDetect` でカット境界を検出します。
  * **ハイライト選定・レイアウト判定**: `clip_selection.py` がトランスクリプトのウィンドウをLLMへ送ってスコア付けします。`layout_picker.py` は動画全体（1時間あたり約108万トークン）を送る代わりに**1024pxの静止画12枚（約3,000トークン）**のみをGeminiへ送り、`none` / `screencast` / `split` の選択を行うことでコストとレイテンシを抑えています。
  * **レンダリング・字幕焼込**: 抽出した各クリップは `main.py` の子プロセスからFFmpeg（またはGPU時は `gpu_render` / `osrender/` のCUDAカーネルとNVENC）および `renderer` コンテナ（Remotion）を用いてエンコードされます。字幕とフックは `gpu_burn` またはFFmpegで焼き込まれ、2人分割の `SPLIT` 字幕は境界線中央に揃えるためASSの `{\an5}` を使用します。
  * **保存・配信**: セルフホスト時は `./output` ボリューム（デフォルト24時間で自動削除）や任意のAWS S3へ保存されます。Cloud版では公開R2バケット内のプライベートフォルダ（`cloud/storage.job_key`）にクリーン版を保存し、無料プランの配信時のみ透かし付きコピー（`wm_`）を返却する設計です。
* **特筆すべき要素技術**:
  * **In-Process MCPサーバー**: `mcp_server.py` は外部MCP SDKに依存せず、Streamable-HTTPのJSON-RPC（`/mcp`）を実装し、`httpx.ASGITransport` で同一アプリ内へ認証ヘッダーごと転送する設計のため、REST APIとの挙動乖離を防ぎます。
  * **GPU高速化とフォールバック**: NVIDIA GPU構成では `WHISPER_DEVICE=cuda`、`FFMPEG_ENCODER=auto`（`h264_nvenc` 自動検出）、`TRANSCRIBE_BACKEND=parakeet` を利用でき、8分動画の処理時間をCPUの5〜8分から約50秒〜1分へ短縮します。VRAM不足等でCUDAエラーが起きた場合は自動でCPUへリトライします。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Docker および Docker Compose（推奨メモリ8GB以上）
  * セルフホスト自体はアカウント登録・クレジットカード不要
  * AI機能の利用に以下のAPIキー（任意・BYOK）:
    * Google Gemini APIキー（または `LLM_BASE_URL` でOllama等のローカルLLMを指定）
    * fal.ai APIキー（AI Shorts利用時）
    * ElevenLabs APIキー（音声吹き替え・AI Shorts音声利用時）
    * Upload-Post APIキー（SNS自動投稿利用時）
* **インストール/導入**:

  ```bash
  git clone https://github.com/mutonby/openshorts.git
  cd openshorts
  cp .env.example .env
  docker compose up --build
  ```

  * NVIDIA GPUを使う場合は `NVIDIA Container Toolkit` をホストへ導入したうえで、`docker-compose.override.yml` に `args: { GPU: "1" }` とGPUデバイス予約を追記し、`.env` で `WHISPER_DEVICE=cuda` 等を設定します。
* **初期設定**:
  * ブラウザで `http://localhost:5175` を開き、Settings画面から利用するAPIキー（`<YOUR_GEMINI_API_KEY>` 等）を入力します。APIキーはブラウザのlocalStorageに暗号化保存されます。
  * ローカルLLMのみでクリップ生成を行う場合は、`.env` に以下を設定します。

  ```bash
  LLM_BASE_URL=http://host.docker.internal:11434/v1
  LLM_MODEL=qwen2.5:14b
  ```

  * 外部マシンからアクセスさせる場合は `.env` で `BIND_ADDRESS` や `SELF_HOST_ORIGINS` を設定し、セルフホスト版にはログイン機能がないためVPNや認証付きリバースプロキシを前段に配置します。
* **クイックスタート**:
  * **ダッシュボード**: `http://localhost:5175` のClip GeneratorでYouTube URLを貼り付けるか動画ファイルをアップロードします。
  * **MCP連携（セルフホスト）**:

  ```bash
  claude mcp add --transport http openshorts http://localhost:8000/mcp
  ```

  * **CLI（Cloud版またはローカルAPI）**:

  ```bash
  pip install openshorts
  export OPENSHORTS_API_URL=http://localhost:8000
  openshorts process "https://youtube.com/watch?v=..." --wait
  ```

## **6. 特徴・強み (Pros)**

* **完全無料のセルフホストと透過的な商用クラウドの両立**: コア機能はMITライセンスで公開されており、透かしなし・利用上限なしでセルフホストできます。一方、環境構築やGPU運用を避けたいユーザー向けにも同じソフトウェアのCloud版（$12/月〜）が用意されています。
* **2人話者SPLITやSCREENCAST等の実用的な自動レイアウト**: 単なる中央クロップではなく、静止画12枚による低トークン・高精度なレイアウト判定とシーン単位の `split_layout` により、対談ポッドキャストや画面共有動画の視認性を大きく高めています。
* **AIエージェント・自動化ワークフローへの高い適合性**: HTTP/stdio両対応のMCPサーバー、OAuth 2.1（claude.ai・ChatGPT向け）、`osk_` プレフィックスのAPIキー、HMAC署名付き完了Webhook、PyPIのCLI、Agent Skill（`SKILL.md`）、n8nテンプレートが標準で揃っています。
* **ローカルLLM・GPUアクセラレーションへの柔軟な対応**: Ollama等を使えば文字起こし・顔追跡・ハイライト選定・レンダリングをローカル完結でき、プライバシー要件の厳しい動画素材でも扱いやすくなっています。
* **極めて活発な開発ペースとセキュリティ改善**: 2025年12月のリポジトリ公開から約1年でGitHub Stars 10,900超を獲得し、2026年12月にもセキュリティ監査対応（#238, #245, #269, #271）やBun 1.5移行などが連日実施されています。

## **7. 弱み・注意点 (Cons)**

* **日本語対応・日本語サポートの制約**: READMEやUI、公式サポートは英語中心で、日本語UIの正式提供や日本語でのサポート窓口は明示されていません（音声文字起こし自体はWhisperベースで多言語対応可能ですが、翻訳・吹き替えはElevenLabs連携が前提です）。
* **セルフホスト版には認証機構がない**: Docker構成のデフォルトでは `127.0.0.1` のみに公開され、ログイン機能を持ちません。チームや外部ネットワークへ公開する場合は、VPNや認証付きリバースプロキシを自前で用意する必要があります。
* **ローカルLLM利用時の機能制限**: 映像フレームを見る必要がある処理（自動レイアウト判定 `AUTO_LAYOUT`、画面コンテンツ検出、無音動画の解析）には依然としてGemini APIキーが必要で、未設定時は通常の顔追跡クロップへフォールバックします。
* **ハードウェア要件と初期セットアップ負担**: CPUのみでは8分動画の処理に5〜8分かかるため、実用的な速度を得るにはNVENC対応NVIDIA GPU（VRAM 8GB以上推奨）やCloud版の利用が必要になります。
* **Cloud版コードは商用のソースアベイラブル**: コア部分はMITライセンスですが、`cloud/` ディレクトリ（課金・管理キー・ホスティング基盤）はOpenShorts Commercial Licenseであり、第三者へ有料ホスティングサービスとして再提供することは禁止されています。

## **8. 料金プラン**

OpenShortsは「セルフホスト（OSS）」と「OpenShorts Cloud（マネージド）」の2形態で提供されています（2026年12月時点の公式 `seo/data.js` および料金情報に基づく）。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Self-Hosted (OSS)** | 無料（MIT） | Dockerで自社/ローカル実行。透かしなし、利用分数上限なし。Gemini・fal.ai・ElevenLabs・Upload-Post等のAPIキーはBYOK（Ollama併用でLLM代$0） |
| **Cloud Free** | 無料 | 初回動画は最大30分（README表記では一部60分表記あり）までクリップ可能、以降は月20分。透かしあり、動画ごとにベストクリップ2〜4本、クレジットカード不要 |
| **Cloud Starter** | $12/月（年払い$10/月） | 月150分（README比較表では100分表記あり）。透かしなし、1動画あたり最大60クリップ、SNS自動投稿・Autopilot対応 |
| **Cloud Creator** | $29/月（年払い$14/月） | 月300分。透かしなし、全クリップ出力、SNS自動投稿・Autopilot対応 |
| **Cloud Pro** | $59/月（年払い約$49.17/月） | 月750分。透かしなし、大量処理・全自動化向け |
| **追加分数トップアップ** | $9 / 60分、$25 / 200分 | 月末失効なしの買い切り追加分数（Cloud版） |

* **課金体系**: セルフホストは無料＋外部API従量課金（Google Geminiは10分動画あたり$0.01未満の目安、Upload-Postは月10回まで無料枠あり）。Cloud版はソース動画の分数ベースの月額/年額サブスクリプション（Stripe決済）。
* **無料トライアル**: クレジットカード不要のCloud Freeプランが提供されており、セルフホストは期間・回数制限なく無料で利用できます。

> **注記**: リポジトリ内の `README.md` と `dashboard/seo/data.js` の一部で、Cloud Free初回動画上限（60分 vs 30分）やStarterプラン分数（100分 vs 150分）に表記揺れが見られます。最新かつ正確なプラン条件は公式サイトの料金ページで契約前にご確認ください。

## **9. 導入実績・事例**

* **導入企業**: 公式サイトやリポジトリ上で特定のエンタープライズ導入企業名は公開されていない。
* **導入事例**: 個別の企業導入事例は公開されていないが、GitHub Stars 10,900超・Forks 2,300超というコミュニティ規模を持ち、ポッドキャスト制作者、個人クリエイター、セルフホスト愛好家、AIエージェント自動化ユーザー（n8n / Claude Code）での利用が広く報告されている。
* **対象業界**: デジタルメディア・コンテンツ制作、YouTube/ポッドキャスト運営、SNSマーケティング、スタートアップのUGC広告制作、開発者コミュニティ。

## **10. サポート体制**

* **ドキュメント**: GitHubの `README.md`、`CLAUDE.md`、`docs/architecture/` 配下に13本の技術・アーキテクチャドキュメント、さらに `examples/n8n/` や `skills/openshorts/SKILL.md` が整備されています。
* **コミュニティ**: GitHub Issues / Pull Requests が主な議論・報告の場です。OpenShorts公式のX（Twitter）アカウントは存在しないことが `seo/data.js` に明記されています。
* **公式サポート**: Cloud版およびプライバシー・運営に関する問い合わせ窓口として `info@openshorts.app` が案内されています。日本語専用サポートや電話・チャットSLAの公開記載はありません。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: FastAPI製のREST API（`/docs` でOpenAPIドキュメント提供）、内蔵MCPサーバー（Streamable-HTTP `/mcp` および `mcp_stdio.py`）、OAuth 2.1動的クライアント登録、HMAC-SHA256署名付き完了Webhook、PyPIパッケージ（`openshorts` CLI）を提供しています。
* **外部サービス連携**:
  * **AIモデル/推論**: Google Gemini（3.1 Flash-Lite）、xAI（オプションのルーティング）、Ollama / LM Studio / vLLM / llama.cpp / OpenRouter
  * **動画/音声生成**: fal.ai（Flux 2 Pro、Hailuo 2.3 Fast、VEED Lipsync、Kling Avatar v2）、ElevenLabs（TTS・音声吹き替え）
  * **SNS配信**: Upload-Post（TikTok、Instagram、YouTube、Facebook、LinkedIn、Threads、Bluesky）
  * **ストレージ**: AWS S3、Cloudflare R2
  * **エージェント/自動化**: Claude / ChatGPT（Custom Connector）、Claude Code、Cursor、n8n、Hermes Agent、OpenClaw

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Docker / NVIDIA GPU** | ◎ | 公式Compose定義とNVENC/CUDA対応イメージにより最速で運用可能 | VRAM 8GB以上推奨、`NVIDIA Container Toolkit` 導入が必要 |
| **Claude / ChatGPT / Cursor (MCP)** | ◎ | OAuth 2.1またはBearer APIキー、Agent Skillで即座に自動化可能 | セルフホストMCPはPC/サーバー起動中のみ到達可能 |
| **n8n / Zapier (Webhook)** | ◎ | インポート可能なn8nワークフローと完了Webhookが標準付属 | 署名検証（`X-OpenShorts-Signature`）の実装を推奨 |
| **Python / FastAPI** | ◎ | バックエンド自体がPython 3.11＋FastAPIで拡張・改造が容易 | 機械学習依存パッケージが重いためDocker利用が無難 |
| **React / Vite / Bun** | ◯ | ダッシュボードがReact＋Viteで構築され、Bun 1.5でビルド可能 | UIカスタマイズはソース直接改修が前提 |

## **12. セキュリティとコンプライアンス**

* **認証**: セルフホスト版はログイン機能なし（ローカルバインド＋VPN/リバースプロキシ前提）。Cloud版はパスワードレスのマジックリンク認証、OAuth 2.1、スコープ制限付き `osk_` APIキー（APIキーでは課金変更やAutopilot設定変更、キー新規発行を不可とする設計）を採用しています。
* **データ管理**: セルフホスト時は全動画・中間データが自サーバー上で処理され、APIキーはクライアント側のlocalStorageに暗号化保存されます。古いジョブはデフォルト24時間で自動削除されます。Cloud版ではStripe経由で決済しカード情報を保持せず、無料プランのクリップは7日後に自動削除、ユーザーコンテンツはAIモデルの学習に一切使用しない旨をプライバシーポリシーで明記しています。またコンテナは非rootの `appuser` で実行され、アップロード上限（2GB）やSSRF対策（`ssrf_guard.py`）を備えています。
* **準拠規格**: GDPR（第17条のアカウント削除 `DELETE /api/account` 等）およびEUのDSA通知・対応方針（`docs/compliance`）に関するドキュメントが整備されています。一方、SOC 2やISO 27001、ISMAP等の第三者認証取得については公式サイトで公開されていません。個別の問い合わせが必要です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: ダッシュボードは「Clip Generator」「AI Shorts」「YouTube Studio」「UGC Gallery」に分かれており、クリップカードにはバイラルスコア・タイトル案・編集ボタンが集約されています。ブラウザエディタはソース/プログラム2画面と全文トランスクリプトを備え、単語クリックでカットできる直感的な設計です。
* **学習コスト**: Cloud版はサインインしてURLを貼るだけで使えるため学習コストは低めです。セルフホスト版はDocker Compose、環境変数、APIキー取得、必要に応じたGPUパススルーやリバースプロキシ設定の知識が求められるため、非エンジニアにはややハードルがあります。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Ollama併用時はコンテキスト長を拡張する**: デフォルトの4096トークンではトランスクリプトが切り詰められるため、`OLLAMA_CONTEXT_LENGTH=16384` を設定し、JSON出力が安定した7〜8B以上（例: `qwen2.5:14b`）のモデルを使用します。
  * **エージェント連携ではWebhookを活用する**: ポーリングループを避け、`POST /api/process` に `webhook_url` と `webhook_secret` を渡して完了通知を受け取る構成にします。
  * **GPU構成でParakeetを併用する**: 欧州言語の動画を大量処理する場合、GPU環境で `TRANSCRIBE_BACKEND=parakeet` を有効化するとWhisper比で約2倍高速化します（非対応言語はWhisperへ自動フォールバック）。
* **陥りやすい罠 (Antipatterns)**:
  * **セルフホスト版を認証なしでインターネット公開する**: ポート8000/5175はログインなしのため、`BIND_ADDRESS=0.0.0.0` にする場合は必ずVPNや認証付きリバースプロキシを前段に置きます。
  * **3Bクラスの小型モデルでローカルハイライト選定を行う**: JSONスキーマを安定して返せず処理失敗しやすいため、最低7〜8B以上を選定します。
  * **APIキーに強すぎる運用を任せる**: セルフホスト時もAPIキーや認証情報は環境変数・シークレット管理で保護し、公開リポジトリや設定例へ実キーを混入させないよう注意します。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/selfhosted`, `r/coolgithubprojects`, `r/automation`）、GitHubコミュニティ、紹介記事（The Menon Lab、PromptQuorum等）。なお、G2・Capterra・ITreviewにOpenShorts自体のレビュー登録はありません（Capterra等では別製品の動画編集ソフト「OpenShot」が混同されやすいため注意が必要です）。
* **総合評価**: 商用レビューサイトの平均スコアなし（GitHub Stars 10,937 / Forks 2,334、2026年12月29日時点）。
* **ポジティブな評価**:
  * 高額な月額サブスク（Opus Clip等）に縛られず、Dockerで無料かつ透かしなしにセルフホストできる点が高く評価されている（Reddit `r/selfhosted` 等）。
  * `faster-whisper`・`PySceneDetect`・`MediaPipe` による重い処理のローカル実行と、LLMによるハイライト選定を組み合わせたハイブリッド設計が実用的との声がある（PromptQuorum、Reddit）。
  * 内蔵MCPサーバーとREST APIにより、Claudeやn8nワークフローから切り抜き〜SNS投稿まで完全自動化できる点が開発者コミュニティで支持されている（Reddit `r/automation`、The Menon Lab）。
* **ネガティブな評価 / 改善要望**:
  * 快適にセルフホストするにはNVIDIA GPUなど相応のハードウェアが必要であり、CPUのみでは処理に時間がかかる点が課題として挙げられている（コミュニティ・公式README）。
  * Docker構築や外部APIキーの個別準備が必要であり、完全クラウドSaaSと比べると初期導入の手間が大きいとの意見がある。
  * 日本語圏でのレビュー・導入知見がまだ少なく、日本語UIや日本語動画における最適化情報は限定的。
* **特徴的なユースケース**:
  * 2人対談ポッドキャストを `SPLIT` レイアウトで縦型化し、境界線の字幕で視認性を保ったまま毎日TikTok・Reelsへ自動予約投稿する運用。
  * Claude Code等のAIエージェントからMCP経由で「このポッドキャストから良い3本を切り抜いて投稿予約して」と自然言語で依頼するワークフロー。

## **16. 直近半年のアップデート情報**

GitHubのコミット履歴およびマージ済みPull Requestに基づく直近の主なアップデート（日付降順）です。

* **2026-12-28**: 更新課金が失敗した際、未払い請求書を直接開くルートとダッシュボード通知を追加（PR #274, #275）。`/mcp` ページのFAQ更新（#268）、長尺動画アップロード画面のA/Bテスト用ヒント追加（#267）。
* **2026-12-27**: フロントエンド・ビルドツールを **Bun 1.5** へ移行（#272）。Dependabotアラート51件に対応するnpm更新（Vite 6、Remotion 4.0.551等、#271）、`starlette 1.11.2`（CVE-2026-155725 DoS対策、#269）を適用。新規インストール時のWhisperモデルダウンロード修正やSNS二重投稿防止、Windows環境でのLF改行保持（#270）も実施。
* **2026-12-26**: 更新課金失敗時のメール通知機能（#263）とA/Bテスト切替スイッチ（#266）を追加。
* **2026-12-23**: メディア処理のプロセス分離とリクエスト制限・サインイン体験の改善（#254, #255）、編集・吹き替え処理の独立スレッド実行化を反映。
* **2026-12-22**: アフィリエイトプログラムページおよび紹介トラッキング機能（#250, #251）を追加（収益分配30%、Cookie 60日）。
* **2026-12-17 / 2026-12-20**: 12月セキュリティ監査の指摘事項対応（#238）、テナント分離・アップロード/ダウンロード・エディタ・認証のハードニング（#245）、APIキーによる決済・Autopilot設定変更の禁止を実施。
* **2026-12-14**: 年額プランの分数前払い、ロールオーバー、ブランドキット、トップアップによる透かし解除などの課金・ダッシュボードUX改善を追加。
* **2026-12-10**: AIエージェントから欠落機能や不具合を報告できるMCPツール `send_feedback`（#233）を追加。
* **2026-12-09**: `sidx` キャッシュを用いたHD並列ウィンドウ取得、LLMバッチ並列化などのパフォーマンス改善を実施。

（出典: [OpenShorts GitHub Commits](https://github.com/mutonby/openshorts/commits/main)、[OpenShorts GitHub Releases / Tags](https://github.com/mutonby/openshorts/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | OpenShorts | AutoClip | Opus Clip | Vizard | Klap |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **配布・価格** | オープンソース / セルフホスト | ◎<br><small>MIT / Docker無料</small> | ◎<br><small>MIT / ローカル完結</small> | ×<br><small>プロプライエタリSaaS</small> | ×<br><small>プロプライエタリSaaS</small> | ×<br><small>プロプライエタリSaaS</small> |
| **基本機能** | AIハイライト抽出・9:16変換 | ◎<br><small>SPLIT/SCREENCAST対応</small> | ◎<br><small>ローカルWhisper対応</small> | ◎<br><small>商用定番の精度</small> | ◯<br><small>標準対応</small> | ◯<br><small>標準対応</small> |
| **拡張機能** | ローカルLLM（Ollama等） | ◎<br><small>`LLM_BASE_URL`対応</small> | ◎<br><small>Ollama / LM Studio</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **自動化** | MCPサーバー・API連携 | ◎<br><small>HTTP/stdio/OAuth 2.1</small> | ◎<br><small>内蔵MCP/Skill</small> | △<br><small>API提供（MCP非標準）</small> | △<br><small>API提供</small> | △<br><small>API提供</small> |
| **配信・周辺** | SNS自動投稿・Autopilot | ◎<br><small>Upload-Post/7媒体</small> | △<br><small>投稿文生成中心</small> | ◯<br><small>Proプラン中心</small> | ◯<br><small>有料プラン中心</small> | ◯<br><small>有料プラン中心</small> |
| **制作機能** | AI Shorts (UGC生成)・YouTube Studio | ◎<br><small>統合提供</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **非機能要件** | 日本語UI・初心者向け手軽さ | △<br><small>英語中心・Docker必要</small> | ◎<br><small>13言語UI（日本語含）</small> | ◯<br><small>SaaSで即利用可</small> | ◯<br><small>SaaSで即利用可</small> | ◯<br><small>SaaSで即利用可</small> |

※Opus Clip、Vizard、Klapの比較項目はOpenShorts公式比較表（2026年10月確認）および公開情報に基づく。AutoClipの情報は本リポジトリ内レポート（`_reports/autoclip.md`、2026-11-27更新）と整合させている。

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **OpenShorts** | OSSのOpus Clip代替＋AI Shorts＋YouTube Studio | MIT無料セルフホスト、SPLIT/SCREENCAST自動判定、MCP/OAuth 2.1、SNS自動投稿とCloud版あり | 日本語UI未明示、セルフホスト時はGPUと認証プロキシの準備が必要 | セルフホストとクラウドを使い分けたい、SNS自動投稿やAI Shorts・MCP連携まで一気通貫で自動化したい場合 |
| **AutoClip** | デスクトップ/ローカルファーストのOSS切り抜きツール | 13言語UI（日本語対応）、OBS/Twitch等のライブ配信リプレイ対応、完全オフライン構成 | デスクトップ版のコード署名未対応、SNS自動予約投稿やUGC動画生成は非搭載 | 日本語UIでローカル完結させたい、ライブ配信アーカイブから切り抜きたい場合 |
| **Opus Clip** | 商用AIクリッピングSaaSの代表格 | セットアップ不要、安定したクラウド処理、有料プラン$15/月（150分）から | クローズドソース、無料枠は透かしあり・3日以内エクスポート制限 | サーバー運用やAPIキー管理を一切行わず、商用SaaSとして即導入したい場合 |
| **Vizard** | ブラウザ完結の商用動画切り抜き・編集SaaS | 編集UIの使いやすさ、無料60分/月（720p・透かしあり） | 有料は年払い$14.50/月（月払い$29）、セルフホスト不可 | ブラウザ上のSaaSで手軽に切り抜き編集を完結させたい場合 |
| **Klap** | 短尺動画生成に特化した商用SaaS | クリップ単位課金でシンプル、UIが洗練 | 継続的な無料プランなし（初回1本のみ）、年払い$14/月〜 | 少量・不定期ではなく定常的にSaaSでショート動画を作りたい場合 |

## **18. 総評**

* **総合的な評価**:
  * OpenShortsは、「長尺動画からショート動画を自動生成する」という明確なニーズに対し、MITライセンスの無料セルフホストと手軽なGPUクラウド版（$12/月〜）の両方を提供する完成度の高いプラットフォームです。2人話者SPLITやスクリーンキャスト対応、Ollama等のローカルLLM対応、さらにOAuth 2.1対応MCPサーバーやWebhookによるAIエージェント連携まで備えており、2026年12月時点でも非常に活発に改善が続いています。
* **推奨されるチームやプロジェクト**:
  * ポッドキャストや対談動画を継続的にTikTok・Reels・YouTube Shortsへ展開したいクリエイターやメディアチーム、Claude/n8n等と組み合わせて動画切り抜きパイプラインを自動化したい開発者、クラウドへの動画送信を避けたいプライバシー重視のプロジェクトに推奨できます。
* **選択時のポイント**:
  * 日本語UIやライブ配信リプレイ機能を重視する場合は `AutoClip`、運用保守やAPIキー管理を完全に省きたい場合は `Opus Clip` / `Vizard` などの商用SaaSが有力な比較対象となります。一方、**OSSの自由度・SNS自動投稿（Autopilot）・AI Shorts・エージェント連携**のバランスを重視するなら、OpenShortsが最有力候補となります。
