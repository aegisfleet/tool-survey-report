---
title: imozuru 調査レポート
tool_name: imozuru
tool_reading: イモヅル
category: エージェントスキル集
developer: MaryCache
official_site: https://github.com/MaryCache/imozuru
date: '2026-12-12'
last_updated: '2026-12-12'
tags:
  - AI
  - エージェント
  - オープンソース
  - 開発者ツール
  - Python
description: 知らない分野の用語・中心人物・媒体を押さえて引用や著者を芋づる式にたどり、要約なしの一次資料保存と機械照合・洞察統合（imogui）を行うAIエージェント向けリサーチスキル群。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - 開発者
    - リサーチャー
    - AIエージェント利用者
  latest_highlight: 2026年12月にv3.0.0をリリースし、3段階ギア構成（Gear 1〜3）・相棒スキルimogui・知識の地図を導入
  update_frequency: 高
evaluation:
  score: 85
  base_score: 70
  plus_points:
    - point: 6
      reason: 原文を要約せず保存し、行番号ベースの引用照合・台帳・監査パック・4問盲検によってAIのハルシネーションや早すぎる結論を機械的に防止
    - point: 5
      reason: 図書館情報学（Bates・Ellis・Kuhlthau）に基づく体系的な探索設計（6つの問いR1〜R6・3段階ギア・飽和プローブ）と日本語ドキュメントの充実度
    - point: 4
      reason: MITライセンスの完全無料OSSであり、Python 3.10以上の標準ライブラリのみで動作するため依存環境の負担が極めて小さい
    - point: 4
      reason: Claude Code・Codex CLI・Antigravityなど複数のエージェント基盤に対応し、ローカルダッシュボードや知識の地図（shelf.json）まで同梱
  minus_points:
    - point: -2
      reason: 深い探索（Gear 2〜3）ではサブエージェントの並列検索や原文照合・監査を複数回回すため、トークン消費量と実行時間が大きくなりやすい
    - point: -2
      reason: 問いの立て方や対象分野の通説把握は利用者側の設計に依存するほか、Paywall・ログイン壁・画像主体の資料では手動取り込み（ingest.py）が必要
  summary: AIエージェントに一次資料の徹底的な裏付けと検証済みの洞察構築を強制する、完成度と独自性に優れたオープンソース・リサーチスキル群。
links:
  github: https://github.com/MaryCache/imozuru
videos:
  youtube: https://youtu.be/wXXeWg5i86E
relationships:
  related_tools:
    - Claude Code
    - OpenAI Codex CLI
    - Antigravity CLI
    - Superpowers
    - Agent Skills
    - Agent Reach
    - Perplexity
---

# **imozuru 調査レポート**

## **1. 基本情報**

* **ツール名**: imozuru
* **ツールの読み方**: イモヅル
* **開発元**: MaryCache（個人開発者・オープンソースプロジェクト）
* **公式サイト**: [https://github.com/MaryCache/imozuru](https://github.com/MaryCache/imozuru)
* **関連リンク**:
  * GitHub: [https://github.com/MaryCache/imozuru](https://github.com/MaryCache/imozuru)
  * ドキュメント（日本語README）: [https://github.com/MaryCache/imozuru/blob/main/README.md](https://github.com/MaryCache/imozuru/blob/main/README.md)
  * ドキュメント（英語README）: [https://github.com/MaryCache/imozuru/blob/main/README.en.md](https://github.com/MaryCache/imozuru/blob/main/README.en.md)
* **カテゴリ**: エージェントスキル集
* **概要**: `imozuru` は、Claude Code・Codex CLI・AntigravityなどのAIコーディングエージェント向けに開発されたオープンソースの深掘りリサーチスキルです。図書館情報学の情報探索理論（Batesのberrypicking、Ellisの探索行動モデル、Kuhlthauの探索過程研究）を応用し、検索上位の数件を安易に要約する代わりに、用語・人物・媒体を地図化しながら引用やリンクをたどって一次資料（原文）をローカルに保存します。v3.0.0では3段階の探索ギア構成に加え、収集した原文を検証済みの洞察と知識の地図へ統合する相棒スキル `imogui` を同梱した2枚看板構成へと刷新されました。

## **2. 目的と主な利用シーン**

* **解決する課題**: 通常のAI検索では「検索上位の数件を読んで即座に要約する」ため、専門外の分野では適切な検索語を選べず、二次資料の孫引きや判断に必要な細部の欠落、ハルシネーションが起きやすいという課題を解決します。
* **想定利用者**: 未知の技術領域や学術分野を一次資料ベースでキャッチアップしたいソフトウェアエンジニア、リサーチャー、技術調査や意思決定の根拠を厳密に管理したいAIエージェント利用者。
* **利用シーン**:
  * **未知分野の一次資料調査**: 「Gaussian Splattingの論文と解説の流れを掘ってほしい」といった依頼に対し、用語・中心人物・媒体を整理した上で原典論文や公式実装まで遡ってローカルに収集・解説する。
  * **最新動向・条件比較の網羅調査**: 現行バージョン比較やベンチマーク調査において、6つの探索ルート（R1〜R6）と独立2経路の飽和プローブを用い、最新資料の取りこぼしや反証の欠落を防ぎながら根拠を揃える。
  * **意思決定向けの洞察統合と定点監視**: 相棒スキル `imogui` による台帳・数値検算・盲検監査を経た洞察レポート（`view.html` / `insight.html`）の生成や、`/imozuru watch` による媒体の新着RSS監視、結論の前提変化を監視する `premises_watch.py` の運用。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["調査テーマ・問いを指示"]
    F["ダッシュボードで原文・洞察を確認"]
  end
  subgraph Agent["AIエージェント (Claude Code等)"]
    B["問いと論点を設定し検索役を起動"]
    D["飽和・根拠充足を判定し解説を執筆"]
  end
  subgraph Imozuru["imozuru / imogui スクリプト群"]
    C["原文保存・引用行照合・台帳監査"]
    E["抜き書き・詳細・洞察HTMLを生成"]
  end
  subgraph External["外部Web・学術API"]
    X["Web検索・OpenAlex・Wayback等"]
  end
  A --> B
  B -->|"R1からR6の探索指示"| X
  X -->|"一次資料・被引用情報"| C
  C -->|"探索状態・照合結果"| D
  D -->|"原稿・合成データ"| E
  E --> F
```

* **代表的な流れ**: ユーザーが調査テーマを与えると、AIエージェントが問いと論点を立てて2本の検索サブエージェントを別ルートで並列稼働させ、外部WebやOpenAlex APIから候補を収集します。`imozuru` のスクリプト群が原文を要約せず `sources/` に保存し、行番号単位の機械照合と `imogui` による台帳・監査を経て生成されたHTMLレポートおよびダッシュボードをユーザーが確認します。

## **3. 主要機能**

* **3段階ギア構成と自動昇格（Gear 1〜3）**: 軽い語彙・媒体把握を行う「Gear 1（原文2〜6本）」から開始し、最新動向・条件比較・網羅要求や反証引用を検知すると深い探索を行う「Gear 2（原文6〜20本）」へ自動昇格します。さらに飽和プローブ収束と独立一次根拠2系統以上などの条件が揃うと、確認待ちせず統合・監査フェーズ「Gear 3（`imogui` 共通手順）」へ進みます。
* **6つの探索ルート（R1〜R6）と2階層掘り**: 検索語を言い換える前に「答えが載っている場所（一次資料の付録・日付順の場・ベンチマーク/PR・界隈の用語・再現/失敗記録・二次資料の名前拾い）」をR1〜R6の問いで特定し、本文のリンク・脚注・issueを2階層まで掘って一次出典（`origin`）まで遡ります。
* **要約禁止の原文保存と行番号ベースの機械照合**: 取得した原文は要約せず不変の `sources/` に保存し、`report.py`・`digest.py`・`article.py` が抜き書きや引用が指定ファイルの該当行に一字一句存在するか機械的に照合します。1件でも照合に失敗するとHTMLページを生成せず停止します。
* **3レベル詳細レポート（`digest.html`）と探索記録**: 前提知識のない読者向け（Lv1）、近接分野の知識がある読者向け（Lv2）、専門家向け（Lv3）の3編の解説を1文ごとの原文引用付きで生成し、空振り検索や行き止まり（`deadends`）を含めた全検索履歴を可視化します。
* **相棒スキル `imogui` による洞察統合と監査**: 収集した原文（点）を一本の論（線）へ統合するスキルです。台帳（`ledger.py`）、数値検算用の分離実験ノード（`experiment.py`）、乱数nonceと植えた誤り・4問盲検を含む監査パック（`audit.py`）を通し、LLM非呼び出しでエディトリアルな `view.html` を構築します。
* **複数トピック横断と知識の地図（`shelf.json`）**: `imogui.py` の `shelf` / `catalog` サブコマンドにより、物理フォルダを移動せず論理的な親子棚でトピックを整理できます。ダッシュボード上ではズーム可能な包含円図譜（Circle Packing）として知識の地図を表示し、原文更新による陳腐化（`stale`）も検知します。
* **調査ダッシュボードとモバイル配信（`dashboard.py`）**: `~/research` 配下の全トピック・終了理由・周回数を1枚の画面に集約します。`--serve` と環境変数 `IMOZURU_SERVE_TOKEN` によりローカル待受（`127.0.0.1`）＋Tailscale経由でスマートフォンからの閲覧やPWAとしてのインストールに対応します。
* **監視モード（`/imozuru watch`）と前提監視**: `map.md` に記録した媒体（Qiita、Zenn、note、YouTube、ブログ、arXiv）の新着をRSSで取得し原文冒頭1行付きで並べる機能に加え、Gear 3では結論の前提に関わる新着を承認制ルールで監視する `premises_watch.py` を備えます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの「Agent Skill（Markdown指示書群）＋Python標準ライブラリCLIスクリプト群」構成です。外部の専用バックエンドサーバーは持たず、AIエージェント（Claude Codeの `Agent`、Codex CLIの `spawn_agent`、Antigravityの `invoke_subagent` 等）が指示書（`SKILL.md` および `references/*.md`）の段階的開示（Progressive Disclosure）に従ってローカルのPythonスクリプト群を呼び出して実行します。

```mermaid
flowchart TD
  subgraph AgentLayer["AIエージェント実行環境"]
    Skill["SKILL.md (8KB未満の入口)"]
    Refs["references/ (gear1〜3 / search-routes)"]
    Sub["並列検索サブエージェント (2系統)"]
    Skill -->|"ギア昇格時に段階ロード"| Refs
    Skill --> Sub
  end

  subgraph Layer1["層1: 不変の原文ストア"]
    Sources["sources/ (原文・PDF・.pages.json)"]
    FetchLog["fetch-log.jsonl / corpus.jsonl"]
  end

  subgraph Layer2["層2: 可変の探索・台帳"]
    MapLog["map.md / log.md / queries.jsonl"]
    Frontier["frontier.json / jobs/"]
    Ledger["ledger/ (事実・派生式・実験・監査)"]
  end

  subgraph Layer34["層3・4: 原稿・生成HTML・監視"]
    Article["article.md (標準Markdown)"]
    Pages["report.html / digest.html / view.html / insight.html"]
    Dash["dashboard.py (知識の地図・PWA配信)"]
  end

  Sub -->|"fetch.py / ingest.py / chain.py"| Layer1
  Layer1 -->|"corpus.py / frontier.py"| Layer2
  Layer2 -->|"article.py / audit.py"| Article
  Article -->|"view.py / report.py / digest.py / imogui.py"| Pages
  Pages --> Dash
```

* **主要コンポーネントとデータフロー**:
  * **4層ワークスペース設計**: `~/research/<話題>/` 配下を変更可否で4層に分離しています。層1（`sources/`・`fetch-log.jsonl`・`corpus.jsonl`）は不変の原文とURL状態索引（`candidate`・`opened_unverified`・`fetch_attempted`・`saved_verified`）、層2（`map.md`・`log.md`・`frontier.json`・`jobs/`・`ledger/`）は探索状態と検証台帳、層3（`article.md`）は標準Markdown原稿、層4は検証を通過した静的HTML群と監視記録（`watch.tsv`・`watch-premises.jsonl`）を格納します。
  * **探索制御と飽和判定**: `frontier.py` が乱数を使わない決定的な式で次の探索枝を選択し、試行ログを `jobs.py` で不変ディレクトリへ原子的に記録します。停止判定には既知一覧を渡さない独立2経路プローブ（`frontier.py probe`）と総覧記事からの未検証対象抽出（`frontier.py entity`）を用います。
* **特筆すべき要素技術**:
  * **ゼロ外部依存のPython実装**: コアスクリプトはPython 3.10以上の標準ライブラリのみで動作します。学術引用の連鎖追跡（`chain.py`）にはAPIキー不要のOpenAlex APIを利用し、404/410ページには `--wayback` でInternet Archiveの保存コピーへフォールバックします。
  * **PDF・多言語・確認画面対策**: `fetch.py` はXpdfの日本語PDF文字化けを検知すると `pdfminer.six` へ自動切替し（`.pages.json` でページ索引を生成）、本文が画像中心のページは `image_locked` としてユーザー引き継ぎ（`handoff`）へ回します。また、7言語圏以上のコードページ自動判定やUnicode NFC正規化、gzip bomb対策、SSRF対策（プライベートIP帯への接続遮断）を備えています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Python 3.10以上（標準ライブラリのみで動作）
  * 対応AIエージェント（Claude Code、OpenAI Codex CLI、Antigravityなど `SKILL.md` 形式に対応したエージェント）
  * （任意）`pdftotext`（poppler/Xpdf）または `pdfminer.six`（PDF抽出用）、`pdftoppm`＋`tesseract`（OCR用、日本語は `jpn`・`jpn_vert` データ）、`yt-dlp`（YouTube字幕取得用）、`ax`（HTML→Markdown変換用）
  * アカウント登録・APIキー取得: **不要**（OpenAlex APIもキー不要で利用可能）
* **インストール/導入**:

  Claude Codeのプラグインマーケットプレイスから導入する場合（`imozuru` と `imogui` の両方が導入されます）：

  ```text
  /plugin marketplace add MaryCache/imozuru
  /plugin install imozuru@imozuru
  ```

  `skills` CLI（`vercel-labs/skills`）を使って導入する場合：

  ```sh
  npx skills add MaryCache/imozuru
  ```

  Codex CLI（macOS / Linux）でシンボリックリンクを作成する場合：

  ```sh
  git clone https://github.com/MaryCache/imozuru ~/src/imozuru
  mkdir -p ~/.agents/skills
  ln -s ~/src/imozuru/skills/imozuru ~/.agents/skills/imozuru
  ln -s ~/src/imozuru/skills/imogui ~/.agents/skills/imogui
  ```

* **初期設定**:
  * 特別な設定ファイルやAPIキーは不要です。ダッシュボードをTailscale等で外部端末から閲覧する場合のみ、16文字以上の合言葉を環境変数 `IMOZURU_SERVE_TOKEN=<合言葉>` に設定します。
* **クイックスタート**:
  * エージェントの対話画面で以下のように依頼するだけで調査が始まります（Codex CLIでは `$imozuru` を先頭に付与）。

  ```text
  芋づる式に調べて: Gaussian Splattingってよく聞くけど全然わからない。論文とか解説の流れを掘ってほしい
  ```

  * スクリプト単体の動作確認は同梱のデモデータで実行できます。

  ```sh
  python3 skills/imozuru/scripts/report.py examples/demo
  python3 skills/imozuru/scripts/dashboard.py ~/research
  ```

## **6. 特徴・強み (Pros)**

* **「要約の排除」と機械的な一次資料照合による圧倒的な検証性**: 探索中にAIが要約することを禁じ、原文をそのまま保存した上で、抜き書き・詳細解説・洞察原稿のすべてで「該当ファイルの指定行に引用が一致するか」をPythonスクリプトで機械照合します。ハルシネーションや勝手な言い換えを構造的に防ぎます。
* **図書館情報学と反証プロセスを実装した探索アルゴリズム**: 思いつきの検索語に頼るAI検索と異なり、6つの問い（R1〜R6）で一次情報の在処を特定し、飽和プローブ・鮮度確認・反証探索（結論に反する資料の探索）・行き止まり記録（`deadends`）を4周の上限内で制御するため、調査の再現性と網羅性が高いです。
* **調査（`imozuru`）から洞察・知識地図（`imogui`）までの一貫パイプライン**: 集めた原文から台帳・数値検算・対立説明・乱数nonce監査パック・4問盲検を経て意思決定用の洞察レポート（`view.html`）やトピック横断の知識の地図（`shelf.json`）までを単一リポジトリで完結できます。
* **日本語ドキュメント・日本語PDFへのきめ細かい配慮**: 開発者が日本語圏の知見や実測データ（6言語圏197本の試行等）を反映して設計しており、日本語PDFの文字化け検知・縦書きOCR対応・ひらがな/ローマ字対応のダッシュボード検索など、日本語環境での実用性が非常に高いです。

## **7. 弱み・注意点 (Cons)**

* **トークン消費量と実行時間の増加**: Gear 2〜3の深い調査では2本の検索サブエージェントを並列で複数周回し、原文取得・行照合・盲検監査を繰り返すため、通常のWeb検索や単発LLM要約に比べてトークン消費量と所要時間が大きくなります。
* **問いの設計と通説の妥当性への依存**: 原文の裏付けを厳密に取る仕組みである一方、「そもそも何を問うべきか」「界隈の通説自体をどう評価するか」といった上位の問い立てはユーザー側の知識やプロンプト設計に依存します。
* **認証壁・JavaScript描画・画像中心ページへの制約**: 学術論文のPaywall回避はポリシー上禁止されており、ログイン必須サイトやJS描画・画像主体の資料は自動取得で `FAIL` または `image_locked` となります。その場合はユーザーがブラウザで保存して `ingest.py` で取り込む手間が発生します。
* **外部検索による情報漏えいリスクとネットワーク設定**: 検索役が外部Web検索を実行するため、機密情報や個人データを含むテーマには使用できません。また、VPNや特殊プロキシ環境ではSSRF防御機構により取得が遮断されるため、ユーザー側で環境変数 `IMOZURU_ALLOW_PRIVATE=1` 等の調整が必要になる場合があります。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース版（MIT License）** | 無料 | GitHubで全ソースコード・スキル・スクリプトを公開。商用・個人利用ともに制限なし |

* **課金体系**: ツール本体は完全無料（MITライセンス）です。ただし、スキルを実行するAIエージェント側（Claude Code、Codex CLI、Antigravity等）のサブスクリプション料金またはAPI従量課金が別途発生します。
* **無料トライアル**: OSSのため不要（`examples/demo` を用いたスクリプト単体の試用も可能）。

## **9. 導入実績・事例**

* **導入企業**: 公開企業事例なし。ただし、日本のソフトウェアエンジニア・AIリサーチャーを中心に個人・チームでの技術キャッチアップや論文調査での活用が広く報告されている。
* **導入事例**:
  * **技術検証・キャッチアップ**: Qiitaや個人ブログにおいて、未知の技術領域（状態管理、3D Gaussian Splatting、音声MIX手法等）を一次資料ベースで掘り起こす用途や、「ロードマップ勉強法」と組み合わせた効率的なインプット事例が共有されている。
  * **日常の疑問から論文探索**: SNSや技術記事では「夕焼けが赤い理由（レイリー散乱）」のような素朴な疑問から関連論文までを芋づる式に掘り当てた実例などが紹介されている。
* **対象業界**: ソフトウェア開発、AI・機械学習研究開発、技術コンサルティング、学術調査・リサーチ業務全般。

## **10. サポート体制**

* **ドキュメント**: 日本語・英語の充実した `README.md` / `README.en.md`、`CHANGELOG.md` に加え、`skills/imozuru/references/` 配下に理論背景（`theory.md`）、探索ルート（`search-routes.md`）、ギア別手順（`gear1.md`〜`gear3.md`）、多言語対応（`multilingual.md`）など体系的な技術文書が整備されている。
* **コミュニティ**: GitHubリポジトリのIssuesおよびPull Requestsを通じた不具合報告・機能改善（日本語圏のコントリビューターによるPR実績も多数）や、X（旧Twitter）・Qiitaでの開発者・ユーザー間の知見共有が活発に行われている。
* **公式サポート**: OSSプロジェクトのため有償の企業向けSLAサポート等は提供されていないが、ダッシュボード右上のフィードバックボタン（Googleフォーム経由）およびGitHub Issuesを通じて開発者への要望・不具合報告が可能（対応言語は日本語・英語）。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `imozuru` 自体はローカルCLI・スキル群のため外部公開APIは持ちませんが、内部で学術メタデータ検索用の **OpenAlex Works API**、**Europe PMC API**、**Internet Archive（Wayback Machine）** と連携します。また、`imogui` の `adapter.py` を通じて許可された外部CLI（異系統AIによるコード/洞察監査）と連携可能です。
* **外部サービス連携**: Claude Code（Plugin Marketplace）、Vercel `skills` CLI、OpenAI Codex CLI、Antigravity、APM（Agent Package Manager）、Tailscale（`tailscale serve` によるモバイル配信）、Qiita / Zenn / note / YouTube / arXiv（RSS・字幕連携）。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Claude Code** | ◎ | 公式プラグインマーケットプレイス対応。サブエージェントや `/imozuru` コマンドでネイティブ動作 | 深い探索（Gear 2〜3）ではコンテキスト・トークン消費が増える |
| **OpenAI Codex CLI** | ◎ | `$imozuru` / `$imogui` および `codex exec` での非対話実行手順を公式サポート | ネットワークアクセス許可オプション（`--search` 等）の指定が必要 |
| **Antigravity / SKILL.md対応エージェント** | ◎ | `SKILL.md` 8KB未満制限と `invoke_subagent` 等の起動手順を明記し高い互換性を確保 | 環境によっては `pdftotext` 等の外部バイナリを別途用意する必要がある |
| **Python 3.10+ 環境** | ◎ | コアスクリプトが標準ライブラリのみで動作し、仮想環境や複雑な依存管理が不要 | PDF高度抽出には `pdfminer.six` や `poppler` の追加導入が推奨される |
| **Windows (PowerShell)** | ◯ | ジャンクションによるスキル配置やCRLF→LF正規化などWindows特有の不具合を修正済み | シンボリックリンク権限や一部PDFツール（`pdf2txt.py`）の挙動に制約あり |

## **12. セキュリティとコンプライアンス**

* **認証**: ツール本体はローカル実行のためアカウント認証不要。ダッシュボードを外部配信（`dashboard.py --serve`）する際は、`IMOZURU_SERVE_TOKEN`（16文字以上の合言葉）によるURLトークン認証と、Hostヘッダ検証（`127.0.0.1`・`localhost`・`*.ts.net` 等に限定したDNS rebinding対策）を実施。
* **データ管理**: 収集した原文・台帳・生成HTMLはすべてユーザーのローカル環境（既定 `~/research/`）に保存され、外部サーバーへ調査内容が送信されることはない（検索クエリのみ外部Web検索・OpenAlex等へ送信）。`fetch.py`・`watch.py` はSSRF対策としてローカル/プライベートIP帯へのアクセスを遮断し、プロンプトインジェクション対策として外部資料内の実行指示に従わない境界ルールを `SKILL.md` に明記している。
* **準拠規格**: OSS（MIT License）のローカルツールであるため、ISO27001やSOC2などのクラウドサービス向け第三者認証は該当しない（公式サイト上で認証取得の記載なし）。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: エージェントへの自然言語指示（例:「芋づる式に調べて: 〜」）だけで探索からレポート生成まで完結する直感的な体験を提供します。生成されるHTML（`report.html`・`digest.html`・`view.html`）とダッシュボードは紙面風・コルクボード調の統一デザインを採用しており、PC・スマートフォン双方での閲覧、PDF印刷最適化、ひらがな/ローマ字あいまい検索、ズーム可能な知識の地図など細部まで作り込まれています。
* **学習コスト**: ユーザーとしての基本利用（Gear 1〜2の調査依頼やダッシュボード閲覧）は数分で習得できます。一方、独自スクリプト（`imogui.py`、`frontier.py`、`audit.py`）を直接CLIで組み合わせたり、Gear 3の台帳・前提監視を細かくカスタマイズしたりする場合は、ドキュメントの理解に一定の学習コストがかかります。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **まずは既定のGear 1から任せ、必要に応じて `imogui` で横断統合する**: 初期の語彙・媒体把握はGear 1に任せ、複数トピックの調査が溜まった段階で `imogui.py` の `shelf.json` と `insights/` を使って共通原理を抽出する運用が効果的です。
  * **取得できない壁サイトは `ingest.py` で補完する**: ボット対策やログイン壁で `fetch.py` が止まった一次資料は、無理にスクレイピングせずユーザー自身がブラウザで保存して `ingest.py --inbox` へ渡すことで、検証済みの `sources/` に安全に組み込めます。
* **陥りやすい罠 (Antipatterns)**:
  * **機密情報や社内固有の非公開情報を調査テーマに含める**: 検索サブエージェントがWeb検索クエリとして外部へ送信するため、社外秘のコードや個人情報を含む依頼は避ける必要があります。
  * **エージェント側で `IMOZURU_ALLOW_PRIVATE=1` を勝手に有効化する**: SSRF防御を外す環境変数は、VPN/プロキシ環境で必要な場合に限りユーザー自身が明示的に設定する決まりとなっており、エージェントに自動設定させる運用は避けるべきです。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Qiita技術記事、はてなブックマーク、X（旧Twitter）、個人技術ブログ（G2・Capterra・ITreview等のBtoB SaaSレビューサイトには未掲載）
* **総合評価**: BtoBレビューサイト上の数値スコアはなし（GitHubや国内技術コミュニティを中心に数千スター規模の反響を獲得し、高評価レビューが多数）
* **ポジティブな評価**:
  * 「従来のAI検索のように上位記事を要約して終わりではなく、図書館情報学のモデルを応用して一次ソースまで掘り下げるアプローチが本質的」（Qiita・Xでの反響要約）
  * 「引用の元ファイルの行番号がそのまま示されるため、AIのハルシネーションや孫引きを人間が検証するコストが劇的に下がる」（技術ブログ・解説記事より要約）
  * 「知識が全くない状態からでも用語・人物・媒体をマッピングしてくれて、調査の初動として非常に強力」（ユーザー体験談より要約）
* **ネガティブな評価 / 改善要望**:
  * 「一次情報を集める力は強いが、リサーチの前提となる『問いの立て方』や『学史・通説の評価』が合っているかは人間側で意識する必要がある」（技術系レビューより要約）
  * 「セキュリティ設定が厳しいクライアント環境や一部環境では、初回導入時のリポジトリ読み込みや権限周りで引っかかることがある」（ユーザー報告より要約）
  * 「Web検索を使う性質上、機密案件の調査にはそのまま使えない点に注意が必要」（公式注意点・コミュニティ指摘より要約）
* **特徴的なユースケース**:
  * エンジニアによる新技術のキャッチアップだけでなく、学習ロードマップ作成と組み合わせた「ロードマップ勉強法」のインプット基盤や、素朴な科学の疑問から原典論文をたどる知的好奇心ベースの調査にも活用されている。

## **16. 直近半年のアップデート情報**

* **2026-12-11**: **v3.0.0 リリース** — 探索の `imozuru` と統合・洞察の相棒スキル `imogui` の2枚看板構成へ刷新。3段階ギア（Gear 1〜3）の段階ロード、6つの探索問い（R1〜R6）、2階層掘り・一次出典（`origin`）追跡、4層ワークスペース、`frontier.py` による飽和プローブ、台帳・実験ノード・乱数nonce監査・4問盲検を備えた `view.html` 生成、複数トピック横断の `shelf.json` 知識の地図を実装。
* **2026-11-26**: **v2.3.0〜v2.3.3 リリース** — 多言語（中国語・韓国語・ドイツ語・フランス語・スペイン語・ロシア語・アラビア語等）の一次資料探索対応を追加。YouTube手動字幕フォールバック、Europe PMC / OpenAlex公式OA補完、`hal.science` PDF直取り、ユーザー保存資料取り込み用 `ingest.py`、Antigravity / Codex CLI向けサブエージェント起動記述の整理を実施。
* **2026-11-19**: **v2.2.1 リリース** — Playwrightで外部ページを開く際のサンドボックス明示ルールを追加し、安全性を強化。
* **2026-10-28**: **v2.2.0 リリース** — Codex CLIでの導入・実行手順を追加。`pdfminer.six` によるPDF本文抽出フォールバック、APMでのインストール互換性修正、行頭負号の引用照合バグ修正を実施。
* **2026-10-25〜26**: **v2.0.0〜v2.1.0 リリース** — 読者レベル別（Lv1〜Lv3）詳細レポート `digest.html`、調査記録ダッシュボード `dashboard.py`（Tailscale経由のスマホ閲覧・PWA対応・PDF印刷対応）、引用元の元ページリンク機能を新規追加。

（出典: [imozuru CHANGELOG.md](https://github.com/MaryCache/imozuru/blob/main/CHANGELOG.md) / [GitHub Releases](https://github.com/MaryCache/imozuru/releases)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | imozuru | Superpowers | Agent Reach | Perplexity |
|:---:|:---|:---:|:---:|:---:|:---:|
| **探索・調査** | 一次資料の深掘り追跡 | ◎<br><small>R1〜R6・引用連鎖・2階層掘り</small> | ×<br><small>開発ワークフロー特化</small> | ◯<br><small>各種プラットフォーム取得</small> | ◯<br><small>Deep Research対応</small> |
| **検証・信頼性** | 引用の機械照合・監査 | ◎<br><small>行単位照合・台帳・盲検監査</small> | ◯<br><small>TDD・2段階コードレビュー</small> | ×<br><small>データ取得に特化</small> | △<br><small>出典リンク提示（照合なし）</small> |
| **開発支援** | コーディング/SDLC強制 | ×<br><small>調査・洞察生成に特化</small> | ◎<br><small>設計・TDD・Worktree隔離</small> | ×<br><small>WebアクセスCLI特化</small> | △<br><small>コード生成補助のみ</small> |
| **運用・環境** | OSS・ローカル完結性 | ◎<br><small>MIT・Python標準ライブラリ</small> | ◎<br><small>MIT・16種ハーネス対応</small> | ◎<br><small>OSS・ローカルCLI</small> | ×<br><small>クラウドSaaS</small> |
| **非機能要件** | 日本語対応 | ◎<br><small>日本語一次設計・多言語対応</small> | △<br><small>英語中心</small> | △<br><small>英語・中国語中心</small> | ◯<br><small>日本語UI・検索対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **imozuru** | 一次資料の芋づる式収集と機械照合・洞察統合を行うスキル群 | 要約を排した原文保存、行単位の引用照合、図書館情報学ベースの探索設計と `imogui` による監査 | トークン消費が大きく、認証壁やPaywallの突破は不可 | 根拠の厳密性が求められる技術調査、未知分野の一次資料キャッチアップ |
| **Superpowers** | AIエージェントにTDDや設計合意などのSDLC規律を強制するスキル集 | ブレインストーミングから2段階レビューまで一貫した開発品質を担保 | リサーチや一次資料の引用検証機能は持たない | 開発プロセス全体の品質・規律を高めたい場合（imozuruと併用可能） |
| **Agent Reach** | YouTube、X、Reddit、Bilibiliなど多様なWeb媒体へのアクセスを統合するCLI | スクレイピング障壁の吸収と動的ルーティングによる幅広い媒体取得 | 探索戦略や引用照合・洞察統合の機能はない | XやSNS等を含む多様なプラットフォームの生データをエージェントに読ませたい場合 |
| **Perplexity** | LLMとリアルタイムWeb検索を統合したクラウドAI検索エンジン | 手軽で高速な回答生成、直感的なUI、豊富な最新LLM選択 | 出力の要約に対して行単位の機械照合がなく、ローカル資産として蓄積しにくい | 日常的な素早い調べものや、GUIベースで手軽に出典付き要約を得たい場合 |

## **18. 総評**

* **総合的な評価**:
  * `imozuru`（および相棒スキル `imogui`）は、「AIに調べものを頼むと検索上位を適当に要約して終わる」という現代のAIエージェント利用における構造的な弱点に対し、図書館情報学の理論とソフトウェア工学的な機械検証（行単位照合・台帳・盲検監査）を真っ向から実装した極めて完成度の高いオープンソースツールです。Python標準ライブラリのみで動作する軽量さと、ローカルダッシュボード・知識の地図まで備えた実用性の高さが光ります。
* **推奨されるチームやプロジェクト**:
  * Claude Code・Codex CLI・Antigravityなどを日常的に活用し、未知の技術領域の調査、アーキテクチャ選定の根拠収集、学術論文・仕様書の深掘りを行うソフトウェアエンジニアやリサーチャーに強く推奨できます。
* **選択時のポイント**:
  * 数十秒でざっくりとした概要を知りたい用途には `Perplexity` などのクラウドAI検索が適していますが、「絶対に間違えられない技術選定」「一次ソースに立ち返って自分の目で根拠を検証したい調査」「調査資産をローカルに蓄積して横断的に洞察を育てたいプロジェクト」においては、`imozuru` が非常に有力な選択肢となります。
