---
title: youtube-agent-skill 調査レポート
tool_name: youtube-agent-skill
tool_reading: ユーチューブ エージェント スキル
category: エージェントスキル集
developer: Jake Schincariol
official_site: https://github.com/Jakeschincariol/youtube-agent-skill
date: '2026-12-30'
last_updated: '2026-12-30'
tags:
  - AI
  - オープンソース
  - エージェント
  - 自動化
  - Python
description: 11のClaude Codeスキルと外部依存ゼロの6つのPythonツールで、YouTubeの企画・台本・編集リスト・リテンション分析を支援するOSSスキル集
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - YouTubeクリエイター
    - コンテンツマーケター
    - Claude Code利用者
  latest_highlight: 2026年9月に11スキル・6つのPythonツールを備えたv1.0.0をMITライセンスで公開し、GitHubスター1.2万件超を獲得
  update_frequency: 低
evaluation:
  score: 81
  base_score: 70
  plus_points:
    - point: 5
      reason: 企画・台本・編集・リテンション分析・Shorts抽出・SEOまでYouTube運営工程を11スキルで一貫カバー
    - point: 4
      reason: 外部依存ゼロの純Python 3製ツール6種により、LLMの感覚だけでなく定量的なヒューリスティック検証を実現
    - point: 4
      reason: MITライセンスの完全無料OSSでAPIキー・サインアップ不要、自動投稿を行わない安全なヒューマン・イン・ザ・ループ設計
    - point: 3
      reason: GitHubスター12,500件超・フォーク3,200件超を獲得する高いコミュニティ注目度
  minus_points:
    - point: -3
      reason: スキル定義およびPythonツールの解析ルール（フィラー語・曖昧語・ストップワード等）が英語前提で日本語環境では調整が必要
    - point: -2
      reason: 2026年9月の初回リリース以降、リポジトリ上の追加コミットがなく継続保守・アップデート状況が不透明
  summary: 自動投稿を排し人間の判断を残しつつ、YouTube運営の実務ワークフローを11スキルと6つの軽量Pythonツールで体系化する実用的なオープンソーススキル集。
links:
  github: https://github.com/Jakeschincariol/youtube-agent-skill
videos:
  youtube: https://youtu.be/tL5dh4YZkbM
  youtube_shorts: https://youtu.be/_S_FvOzQlzc
relationships:
  parent: Agent Skills
  related_tools:
    - Claude Code
    - Anthropic Agent Skills
    - OpenShorts
    - video-use
    - yt-dlp
---

# **youtube-agent-skill 調査レポート**

## **1. 基本情報**

* **ツール名**: youtube-agent-skill（プラグイン名: `youtube-agent`）
* **ツールの読み方**: ユーチューブ エージェント スキル
* **開発元**: Jake Schincariol（[opusjake.ai](https://opusjake.ai)）
* **公式サイト**: [https://github.com/Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill)
* **関連リンク**:
  * GitHub: [https://github.com/Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill)
* **カテゴリ**: エージェントスキル集
* **概要**: `youtube-agent-skill` は、Claude Code などの AI エージェント環境上で YouTube チャンネル運営の実務を支援する、MIT ライセンスのオープンソース・スキルパックです。台本作成（`/yt-script`）、タイトルとサムネイルのペア検証（`/yt-package`）、字幕からの編集指示リスト生成（`/yt-edit`）、視聴維持率データの離脱分析（`/yt-retention`）など11種類のスキル（`SKILL.md`）と、外部依存ゼロの純 Python 3 ツール6本で構成されています。サインアップや API キー、YouTube OAuth 連携は一切不要で、自動投稿は行わず最終的なアップロード判断をクリエイターに残す設計が特徴です。

## **2. 目的と主な利用シーン**

* **解決する課題**:
  * 企画立案・台本執筆・サムネイル/タイトル設計・カット編集指示・コメント対応・データ分析といった、撮影以外の YouTube 運用業務の負荷が高い問題。
  * 汎用 LLM にそのまま台本やタイトルを依頼すると、曖昧な表現や「AI らしい」不自然な語り口（いわゆる AI slop）になりやすい問題。
  * タイトルとサムネイルを別々に考えて同じ文言を重複させてしまうミスや、YouTube のチャプター要件違反、視聴維持率 CSV の読み解きにくさ。
* **想定利用者**:
  * 撮影・投稿の質と頻度を上げたい個人 YouTube クリエイター
  * 自社 YouTube チャンネルを少人数で運用するコンテンツマーケター・広報担当
  * Claude Code のプラグイン・スキル生態系を活用する開発者・技術系発信者
* **利用シーン**:
  * **撮影前の台本・フック検証**: 1つのアイデアから21のフック公式に沿った冒頭案を5つ生成し、`hookscore.py` で定量評価してから撮影に臨む。
  * **公開前のパッケージング検査**: タイトルとサムネイル文言をセットで渡し、デスクトップ（60文字）・モバイル（40文字）の切り詰めや重複・曖昧表現を自動リントする。
  * **撮影後の編集・切り抜き効率化**: `.srt` / `.vtt` / Whisper JSON の文字起こしから無音・フィラー・撮り直しを検出して EDL（編集決定リスト）を作成し、Shorts 候補やチャプターも同時に抽出する。
  * **公開後の改善サイクル**: YouTube Studio からエクスポートした視聴維持率 CSV を文字起こしと突き合わせ、離脱が急増した「崖（CLIFFS）」の瞬間に何を話していたかを特定する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["クリエイター"]
    A["企画・文字起こし・CSVを用意"]
    E["出力を確認・修正して公開"]
  end
  subgraph Agent["Claude Code"]
    B["voice.mdとSKILL.mdを参照"]
    D["台本・EDL・改善案を整形出力"]
  end
  subgraph PyTools["Pythonツール群"]
    C["スコア計算・リント・解析を実行"]
  end
  subgraph Studio["YouTube Studio"]
    F["手動アップロード・分析データ出力"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> A
```

* **代表的な流れ**: クリエイターが企画アイデアや字幕ファイル、視聴維持率 CSV を Claude Code 上のスラッシュコマンドに渡すと、エージェントは `~/.claude/youtube/voice.md` と該当 `SKILL.md` を読み込みつつ同梱の Python ツールで定量解析を実行します。生成された台本・EDL・改善案はクリエイター自身が確認して YouTube Studio へ手動アップロードし、得られた分析 CSV を次の改善サイクルへ戻します。

## **3. 主要機能**

`youtube-agent-skill` は11個のスラッシュコマンド型スキルと6個の Python 3 ユーティリティを組み合わせて提供します。

* **`/yt-script`（台本作成・フック評価）**: 1つの企画アイデアから、[21種類のフック公式](https://github.com/Jakeschincariol/youtube-agent-skill/blob/main/skills/yt-script/hooks.json)（The Statistic、Contrarian Flip、The Mistake 等）を用いて冒頭フック案を5つ作成・採点し、視聴維持ビート付きの話し言葉の台本を生成します。同梱の `hookscore.py` が5つの特性（0〜100点）を算出し、「平均60%＋最弱項目40%」の重み付けで弱点のあるフックを早期に検知します。
* **`/yt-package`（タイトル＋サムネイル検証）**: タイトルとサムネイル内テキストを単一の「ペア」として設計・検査します。`title.py` がデスクトップ検索（約60文字）・モバイルホーム（約40文字）の切り詰め位置、100文字の上限、全大文字の多用、曖昧語（amazing、ultimate 等）、具体数値の有無、サムネイルとの重複語を自動チェックします。
* **`/yt-edit`（編集決定リスト生成）**: `.srt`、`.vtt`、または Whisper 出力の `.json` 文字起こしを読み込み、`deadair.py` で無音区間（`DEAD`）・フィラーのみの発話（`FILLER`）・文頭の言い直し（`REPEAT`）をタイムコード付きで列挙します。メディアファイル自体を直接切断せず、編集ソフトに適用する EDL と削減後の推定尺を提示します。
* **`/yt-chapters`（チャプター自動生成・検証）**: タイムスタンプ付き文字起こしからセクション間の間（ポーズ）と語彙の変化量をスコア化し、YouTube 貼り付け用のチャプター案を生成します。`chapters.py` が YouTube の公式要件（00:00開始・3件以上・各10秒以上）をプログラムで強制検証するため、要件違反でチャプターが表示されない事故を防げます。
* **`/yt-retention`（視聴維持率の離脱分析）**: YouTube Studio からエクスポートした視聴維持率 CSV を `retention.py` で解析し、冒頭30秒の離脱（`HOOK LEAK`）、特定の瞬間で急落する崖（`CLIFFS`）、中盤のじわじわとした離脱率（`SLIDE`）の3種類に分解して診断します。`--transcript` オプションを併用すると、各急落ポイントで実際に話していたセリフまで特定できます。
* **`/yt-viral`（ニッチ内バイラル動画分析）**: 公開リストから収集した動画 JSON を `swipe.py` に渡し、絶対再生数ではなく「各チャンネル自身の中央値に対する倍率（Outlier Multiple）」でランキングします。登録者規模に引っ張られずに企画力を評価でき（チャンネルあたり最低4本以上を推奨）、タイトルがどのフック公式に一致するかも分類します。
* **`/yt-shorts`（Shorts 切り抜き候補抽出）**: 長尺動画の文字起こしから Shorts に転用可能な独立性の高い区間を抽出し、縦型短尺視聴向けに新しい冒頭1行（フック）を書き起こします。
* **`/yt-comment`（コメントトリアージ・返信案作成）**: 視聴者コメントを4つのカテゴリに分類し、`voice.md` の口調に合わせた返信案の作成と「どのコメントをピン留めすべきか」の提案を行います。
* **`/yt-plan`（週間制作計画）**: クリエイターが実際に確保できる作業時間に合わせ、「アンカー（主力）1本・低工数1本・Shorts 3本」のような現実的な週間スケジュールを編成します。
* **`/yt-seo`（説明欄・タグ・検索クエリ設計）**: 動画の説明欄と狙うべき検索クエリ3件を設計します。なおリポジトリ内では「タグ自体はほとんど効果がない」という現実的なスタンスを明記し、過度なタグ生成を排しています。
* **`/yt-audit`（チャンネル監査）**: チャンネル全体の指標・最近のパッケージング・投稿リズムを見直し、20個の改善案を並べるのではなく「最優先で直すべき1つの改善点（ONE fix）」に絞って提示します。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストのテキスト・スクリプト実行型エージェントスキル集です。バックエンドサーバーや外部データベース、YouTube Data API 連携は持たず、すべての処理はローカルの Claude Code 環境（および Python 3 インタプリタ）上で完結します。
* **主要コンポーネントとデータフロー**:

```mermaid
flowchart TB
  subgraph Input_Layer["入力データ・設定"]
    Voice["voice.md (語り口・禁止語)"]
    Assets["企画案・字幕 (.srt/.vtt/.json)"]
    Metrics["Studio CSV・収集JSON"]
  end
  subgraph Skill_Layer["Claude Code スキル層"]
    Skills["11種の SKILL.md 定義"]
    Hooks["hooks.json (21のフック公式)"]
  end
  subgraph Tool_Layer["Python 3 解析層 (外部依存ゼロ)"]
    T1["hookscore.py / title.py"]
    T2["deadair.py / chapters.py"]
    T3["retention.py / swipe.py"]
  end
  subgraph Output_Layer["出力 (人間が確認・判断)"]
    Out1["台本・パッケージング改善案"]
    Out2["EDL・チャプター・分析レポート"]
  end
  Voice --> Skills
  Assets --> Skills
  Metrics --> Skills
  Hooks --> T1
  Hooks --> T3
  Skills --> T1
  Skills --> T2
  Skills --> T3
  T1 --> Out1
  T2 --> Out2
  T3 --> Out2
```

* **特筆すべき要素技術**:
  * **外部パッケージ依存ゼロの Python 3 ツール群**: 6本すべてのスクリプトが標準ライブラリ（`json`, `csv`, `re`, `statistics`, `os`, `sys`）のみで動作し、`pip install` や仮想環境構築が不要です。`chapters.py` は `skills/yt-edit/deadair.py` の `load` / `parse_ts` パーサーを再利用する構成になっています。
  * **Claude Code プラグイン対応**: `.claude-plugin/plugin.json` と `.claude-plugin/marketplace.json` を同梱しており、マーケットプレイス登録コマンドからワンステップで導入できます。
  * **パーソナリティ分離（`voice.md`）**: `~/.claude/youtube/voice.md` にターゲット視聴者・話し方の実例・禁止語・主張しないこと（誇張防止）・動画フォーマットを定義することで、全11スキルが共通のペルソナで出力します。
  * **明示的な限界の開示（Heuristic の透明性）**: `hookscore.py` は5チャンネル計74本の実在ショート動画フック（各チャンネル上位8本・下位8本）に対して較正されたヒューリスティックであり、「意図的に悪いフック」と「実用的なフック」の区別には有効だが、「同一クリエイターの当たり動画とハズレ動画」の判別力はほぼないと README 上で誠実に開示されています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3（外部ライブラリ不要）
  * Claude Code（または `SKILL.md` を読み込める互換 AI エージェント。チャット単体でも `SKILL.md` の貼り付けでプロンプト部分は利用可能）
  * アカウント登録・クレジットカード登録・YouTube API キーはいずれも不要
* **インストール/導入**:

  方法1: Claude Code のプラグインとして導入（推奨）

  ```bash
  /plugin marketplace add Jakeschincariol/youtube-agent-skill
  /plugin install youtube-agent
  ```

  方法2: Git クローンしてグローバル配置

  ```bash
  git clone https://github.com/Jakeschincariol/youtube-agent-skill.git
  cp -r youtube-agent-skill/skills/yt-* ~/.claude/skills/
  ```

  特定プロジェクトのみに適用する場合は、対象リポジトリの `.claude/skills/` にコピーします。

* **初期設定**:
  * `templates/voice.md` を `~/.claude/youtube/voice.md` にコピーし、視聴者像・口調・使わない言葉・誇張しない範囲・動画フォーマットを記入します。
  * 手動で書く代わりに、自分の過去動画3本を Claude に渡して「write my voice.md from these」と依頼して生成する手順も公式 README で案内されています。
* **クイックスタート**:
  * Claude Code 上で `/yt-script` を実行して動作確認します。
  * Python ツールは以下のように単体でも直接実行可能です（`--json` オプションで機械可読出力に対応）。

  ```bash
  python3 skills/yt-script/hookscore.py --hook "one line"
  python3 skills/yt-package/title.py --title "Your title" --thumb "AI RAN IT"
  python3 skills/yt-edit/deadair.py transcript.srt
  python3 skills/yt-chapters/chapters.py transcript.srt
  python3 skills/yt-retention/retention.py retention.csv
  python3 skills/yt-viral/swipe.py collected.json --min 2.0
  ```

## **6. 特徴・強み (Pros)**

* **非撮影ワークフローの網羅性**: 企画・台本・タイトル/サムネ・編集指示・チャプター・Shorts・SEO・コメント・離脱分析・週間計画・チャンネル監査まで、YouTube 運営の主要工程が11の専門スキルに整理されています。
* **「プロンプトだけ」ではない定量ツール**: 外部依存ゼロの Python 3 スクリプト6本により、文字数制限・重複語・YouTube チャプター規約・中央値倍率・離脱ポイントの突き合わせといった決定論的・定量的な検証を行えます。
* **完全無料・認証不要・安全な非自動投稿設計**: MIT ライセンスで公開されており、サインアップや YouTube OAuth 連携が不要です。自動投稿機能をあえて持たないことで、誤爆投稿や規約違反リスクを回避しています。
* **`voice.md` による口調の一貫性と誇張防止**: 「使わない言葉」「主張しない数字・実績」を全スキルに共有するため、声に出して読み上げやすい自然な台本と、誠実な表現を維持しやすい設計です。
* **ツール自身の限界に対する誠実さ**: `hookscore.py` の予測限界や「タグはほぼ効果がない」点、「数値を捏造しない」方針が README とコードのドキュメントに明確に書かれています。

## **7. 弱み・注意点 (Cons)**

* **日本語環境での解析精度に制約**: Python ツール内のフィラー検出（`um`, `uh`, `basically` 等）、曖昧語辞書（`amazing`, `ultimate` 等）、ストップワード、文字数ルール（英語の60文字/40文字基準）はいずれも英語前提で実装されています。日本語動画で使う場合は、該当する正規表現・辞書・文字数しきい値のローカライズが事実上必要です。
* **メディア編集や公開の自動化は非対応**: `deadair.py` は EDL を出力するのみで動画ファイルはカットしません。また YouTube への自動アップロード・コメント自動返信も行わないため、完全自動化ツールを求める用途には向きません。
* **保守・更新頻度の不透明さ**: 2026年9月16日の初回コミット以降、2026年12月末時点で追加コミットやタグリリースが確認できず、GitHub の Issue も193件オープン状態のため、継続的なアップデートやバグ修正はコミュニティのフォークや利用者自身による調整に依存する面があります。
* **Claude Code 以外の利用時の制約**: 通常の Web チャットに `SKILL.md` を貼り付けて使うことも可能ですが、その場合は最大の強みである6つの Python ツール（`/yt-script`, `/yt-retention`, `/yt-edit` の定量処理）が実行できません。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSS (MITライセンス)** | 無料 | 全11スキル・6つのPythonツール・`templates/voice.md` を商用・非商用問わず利用・改変・再配布可能 |

* **課金体系**: ツール自体は完全無料（オープンソース）です。ただし、スキルを実行する AI エージェント（Claude Code や Anthropic API 等）の利用料金は別途発生します。
* **無料トライアル**: 対象外（最初から全機能が無料公開されており、サインアップも不要です）。

## **9. 導入実績・事例**

* **導入企業**: 企業単位の公式導入事例は公開されていません。一方、GitHub リポジトリは2026年9月の公開から2026年12月末時点でスター12,573件・フォーク3,234件を獲得しており、個人クリエイターや AI スキル活用層を中心に広く利用されています。
* **導入事例**: 公式のケーススタディはありませんが、YouTube 上の解説動画や Reddit（`r/claudeskills`、`r/ClaudeAI`）、スキルディレクトリサイト（Agent Skills CC、Skill Leaderboard 等）で、Claude Code 向け実践的スキルパックの代表例として紹介されています。
* **対象業界**: 動画コンテンツ制作、個人クリエイター経済（テック系・解説系 YouTube 等）、SNS マーケティング分野での活用が目立ちます。

## **10. サポート体制**

* **ドキュメント**: リポジトリ直下の [README.md](https://github.com/Jakeschincariol/youtube-agent-skill/blob/main/README.md)、各スキルの `SKILL.md`（全11ファイル、計499行）、`templates/voice.md`、および各 Python スクリプト冒頭の docstring に簡潔かつ明確に整理されています。
* **コミュニティ**: [GitHub Issues](https://github.com/Jakeschincariol/youtube-agent-skill/issues) が主な窓口となっています（2026年12月末時点でオープン Issue 193件）。公式の Discord や Slack コミュニティの存在はリポジトリ内では案内されていません。
* **公式サポート**: 有償サポート窓口や SLA は提供されていません（個人開発の MIT ライセンス OSS）。対応言語は英語のみです。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `youtube-agent-skill` 自体は REST API や MCP サーバーを提供していません。代わりに、6本の Python ツールが `--json` フラグを備えており、他のローカルスクリプトやエージェントのパイプラインへ機械可読な JSON 出力を渡すことができます。
* **外部サービス連携**: 直接の外部 API 連携（YouTube Data API OAuth 等）は意図的に実装されていません。以下のデータ形式・周辺ツールを介したファイルベースの疎結合連携を前提としています。
  * **YouTube Studio**: エクスポートした視聴維持率 CSV を `/yt-retention` に投入。
  * **Whisper / 字幕ツール**: `.srt`・`.vtt`・Whisper `.json` 出力を `/yt-edit` や `/yt-chapters` に投入。
  * **yt-dlp 等（ユーザー側調達）**: 公開動画の字幕・メタデータ収集結果を JSON 化して `/yt-viral` の `swipe.py` に投入（本ツール自体はスクレイピングを行いません）。
  * **Claude Code マーケットプレイス**: `/plugin marketplace add` 経由で直接インストール可能。
  * **動画編集ソフト（Premiere Pro / DaVinci Resolve / Final Cut Pro 等）**: `deadair.py` の EDL 出力を参照しながら手動または別ツールでカット編集を実施。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code** | ◎ | `.claude-plugin` 完備、スラッシュコマンドと Python ツールをそのまま実行可能 | API/サブスクリプション利用料が別途必要 |
| **Python 3 (標準環境)** | ◎ | 外部依存ゼロで6本のスクリプトがそのまま CLI・JSON モードで動作 | 日本語テキスト解析には辞書・正規表現の改修が必要 |
| **SKILL.md 互換エージェント (Codex 等)** | ◯ | 標準的な `SKILL.md` 形式のため、スキル定義とスクリプトを流用しやすい | Claude Code 固有のプラグイン導入コマンドは使えない |
| **Whisper (文字起こし連携)** | ◯ | `deadair.py` と `chapters.py` が Whisper JSON をネイティブに読み込み可能 | 文字起こし自体の実行環境は別途用意が必要 |
| **Web 版 LLM チャット (Claude.ai 等)** | △ | `SKILL.md` を貼り付けてプロンプトモードとして動作可能 | Python ツール6本が実行できず定量検証機能が失われる |

## **12. セキュリティとコンプライアンス**

* **認証**: ツール自体にはユーザーアカウントやログイン機能、SSO、2段階認証は存在しません。YouTube Data API の OAuth 認証やシークレットキーの保管も不要です。
* **データ管理**: すべての Python ツールはローカルファイル（文字起こし・CSV・JSON）を読み込んで標準出力に結果を表示するのみで、外部サーバーへデータを送信しません。ただし、Claude Code 上でスキルを実行する際に LLM へ渡されるテキスト（台本や文字起こし、コメント等）は、利用中の LLM プロバイダー（Anthropic 等）のプライバシーポリシーおよびデータ保持条件に従って処理されます。また `/yt-viral` は公開情報のみを対象とし、ユーザーアカウントへのログインや認証情報の参照は行わない方針が明記されています。
* **準拠規格**: 個人開発のオープンソースツールキットであるため、SOC2、ISO27001、GDPR 認証、ISMAP などの第三者認証は取得していません。ライセンスは MIT ライセンスです。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: GUI は持たず、Claude Code 上のテキストベースのスラッシュコマンド（`/yt-script` 等）と CLI 出力で操作します。各スキルはコピーしやすい出力ブロックと「このまま公開するか、修正するか？」の確認で終了する統一された UX 設計になっており、動画編集や台本確認のフローに組み込みやすいのが特徴です。
* **学習コスト**: 開発者や Claude Code ユーザーであれば10分〜15分程度（`voice.md` の作成を含む）で実用開始できます。非エンジニアにとっては、ターミナル操作や Git/プラグイン導入、`~/.claude/youtube/` へのファイル配置、Studio からの CSV エクスポート手順が最初のハードルになり得ます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **最初に `voice.md` を作り込む**: 理想の文章を書くのではなく、実際に伸びた過去動画の文字起こしを貼り付け、「使わない言葉」と「絶対に主張しない数値・実績」を具体的に列挙することで全11スキルの精度が飛躍的に上がります。
  * **タイトルとサムネイルを必ず同時評価する**: `/yt-package` を使い、タイトルとサムネイルが同じ語を繰り返さず「補完関係」になっているか公開前に毎回チェックします。
  * **`retention.py` に `--transcript` を付けて実行する**: 維持率の折れ線グラフだけでなく、離脱が発生した瞬間の発言テキストと紐付けて次の台本構成を改善します。
* **陥りやすい罠 (Antipatterns)**:
  * **`hookscore.py` の高スコアを「再生数の保証」と誤認する**: あくまで弱いフックを弾くためのヒューリスティックであり、企画の魅力やサムネイルとの噛み合わせを代替しません。
  * **日本語文字起こしに英語用 `deadair.py` / `title.py` を無改修で当てはめる**: フィラー検出や曖昧語判定、文字数しきい値（英語60文字/40文字）が意図通りに機能せず、見落としや誤検知が発生します。
  * **YouTube タグの最適化に時間をかけすぎる**: 本ツール自身が明記している通りタグの寄与度は小さいため、冒頭フックとタイトル/サムネの組み合わせに労力を集中させるべきです。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit（`r/claudeskills`、`r/ClaudeAI`）、GitHub リポジトリ、および AI スキル評価・紹介サイト（Agent Skills CC、Skill Leaderboard 等）。なお、BtoB SaaS ではない OSS スキル集のため、G2・Capterra・ITreview にはレビューの登録はありません。
* **総合評価**: 第三者レビューサイトでの数値スコアは集計されていません。GitHub ではスター12,573件・フォーク3,234件（2026年12月末時点）と非常に高い支持を得ています。
* **ポジティブな評価**:
  * 「単なるプロンプト集ではなく、ローカルの `.md` 指示書と6本の Python ツールを組み合わせることで、通常のチャット指示よりもはるかに実用的な成果が得られる好例」（Reddit 上の評価要旨）。
  * 「`voice.md` を設定しておくことで、YouTube の台本が『AI っぽい定型文』になるのをしっかり防げる」（Reddit `r/claudeskills` より要約）。
  * 「自動で YouTube Studio に投稿しない安全設計でありながら、編集リストやチャプター検証など撮影以外の面倒な作業をチームのように分担してくれる」（Skill Leaderboard / Agent Skills CC より要約）。
* **ネガティブな評価 / 改善要望**:
  * 「実際の動画カットやアップロードまで自動化するツールではなく、最終的に人間が編集ソフトや Studio で操作する手間は残る」（紹介記事・コミュニティ上の留意点）。
  * 「英語のルールベース解析が中心のため、他言語クリエイターは辞書や文字数しきい値を自分でカスタマイズする必要がある」。
  * 「オープン Issue が多く積み上がっている一方で、初回リリース後の更新が止まっている点への懸念」。
* **特徴的なユースケース**:
  * 個人チャンネル運営だけでなく、AI エージェントスキル（Agent Skills）の設計リファレンスとして「`SKILL.md`＋外部依存ゼロの Python 検証スクリプト」の構成を学ぶ目的でも参照されています。

## **16. 直近半年のアップデート情報**

* **2026-09-16**: 初回リリース（v1.0.0 / コミット `a2feb21`）。YouTube 運営向けの11種の Claude Code スキル（`/yt-script`, `/yt-package`, `/yt-edit`, `/yt-comment`, `/yt-plan`, `/yt-viral`, `/yt-retention`, `/yt-shorts`, `/yt-seo`, `/yt-chapters`, `/yt-audit`）、6種の外部依存ゼロ Python 3 ツール、21種類のフック公式（`hooks.json`）、`templates/voice.md`、および Claude Code プラグイン定義（`.claude-plugin/`）を MIT ライセンスで一括公開。
* **2026-12-30時点の状況**: 初回リリース以降の追加コミットやタグリリースは確認されていません。リポジトリのスター数は12,573件、フォーク数は3,234件、オープン Issue は193件となっています。

(出典: [GitHub コミット履歴（Jakeschincariol/youtube-agent-skill）](https://github.com/Jakeschincariol/youtube-agent-skill/commits/main))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | youtube-agent-skill | OpenShorts | video-use | yt-dlp |
|:---:|:---|:---:|:---:|:---:|:---:|
| **企画・台本** | 台本・フック生成/評価 | ◎<br><small>21公式＋hookscore.py</small> | ×<br><small>動画切り抜き特化</small> | ×<br><small>動画編集特化</small> | ×<br><small>ダウンロード特化</small> |
| **パッケージング** | タイトル/サムネ検証 | ◎<br><small>title.pyでペア検査</small> | △<br><small>クリップ出力補助程度</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> |
| **編集・動画処理** | 動画本体の自動カット | ×<br><small>EDL出力のみ</small> | ◎<br><small>長尺から自動切り抜き</small> | ◎<br><small>AI自動編集・書き出し</small> | ×<br><small>取得・結合のみ</small> |
| **データ分析** | 視聴維持率・離脱診断 | ◎<br><small>CSV＋字幕突き合わせ</small> | ×<br><small>非対応</small> | ×<br><small>非対応</small> | ×<br><small>メタデータ取得のみ</small> |
| **ショート化** | Shorts 候補抽出 | ◯<br><small>テキスト/新冒頭案生成</small> | ◎<br><small>縦型動画ファイルを生成</small> | ◯<br><small>編集工程で対応</small> | ×<br><small>非対応</small> |
| **非機能要件** | 外部依存ゼロ/導入容易性 | ◎<br><small>Python標準のみ・MIT</small> | △<br><small>FFmpeg/Whisper等が必要</small> | △<br><small>動画処理環境が必要</small> | ◯<br><small>単一バイナリ/pip</small> |
| **非機能要件** | 日本語対応 | △<br><small>解析ルールは英語前提</small> | ◯<br><small>Whisper等で多言語対応</small> | ◯<br><small>ツール構成依存</small> | ◎<br><small>多言語タイトル等対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **youtube-agent-skill** | Claude Code向けYouTube運営11スキル＋6つのPythonツール | 企画・台本・検証・離脱分析まで一貫カバーし完全無料・軽量 | 動画ファイル本体の編集や自動投稿は不可、解析ルールは英語前提 | 撮影前後の思考・検証・台本・分析をAIエージェントで効率化したい場合 |
| **OpenShorts** | 長尺動画から縦型Shortsを自動生成するOSS | 実際に視聴・投稿可能な縦型クリップ動画を生成できる | 台本設計やタイトル/サムネ検証、視聴維持率分析は対象外 | 文字起こしからの候補出しではなく動画の切り抜きレンダリングを自動化したい場合 |
| **video-use** | AIエージェント連携型の動画編集ツール | エージェント経由で動画編集・合成などの実作業を実行可能 | チャンネル全体の企画・SEO・コメント運用まではカバーしない | EDL作成にとどまらずAIによる動画編集処理そのものを進めたい場合 |
| **yt-dlp** | YouTube等の動画・字幕・メタデータ取得CLI | 圧倒的な対応サイト数と安定性、`/yt-viral`の前処理に最適 | クリエイター向けの台本・分析・編集機能は持たない | 競合動画のメタデータや字幕データを収集して`swipe.py`等へ渡したい場合 |

## **18. 総評**

* **総合的な評価**:
  * `youtube-agent-skill` は、AI エージェントスキル（`SKILL.md`）に外部依存ゼロの Python 3 検証スクリプトを組み合わせた、完成度の高い YouTube 運営支援ツールキットです。自動投稿や過度な誇張をあえて排し、`voice.md` と定量チェックによってクリエイター自身の判断を支える設計思想が高く評価できます。一方で、英語前提のルールベース辞書や初回リリース以降の更新停滞には注意が必要です。
* **推奨されるチームやプロジェクト**:
  * Claude Code を日常的に使っており、英語圏向けまたは自分で辞書をローカライズして運用できる個人 YouTube クリエイターや小規模コンテンツチーム。
  * 動画編集やアップロード自体は人間が管理しつつ、企画・フック評価・タイトル/サムネ検査・視聴維持率分析の質と速度を底上げしたいプロジェクト。
  * 実用的な Agent Skills のリファレンス実装（プロンプト＋軽量ローカルツールの組み合わせ）を調査・応用したい開発者。
* **選択時のポイント**:
  * 「動画ファイルの自動切り抜き・編集そのもの」を求める場合は `OpenShorts` や `video-use` と組み合わせるのが効果的です。
  * 「競合リサーチ用のメタデータ・字幕収集」には `yt-dlp` を前段に置き、収集結果を本ツールの `/yt-viral`（`swipe.py`）に流す補完構成が実用的です。
  * 日本語チャンネルへ本格導入する場合は、`deadair.py`・`hookscore.py`・`title.py`・`chapters.py` の辞書および文字数基準を日本語向けにカスタマイズする工数をあらかじめ見込んでおくと失敗が少なくなります。
