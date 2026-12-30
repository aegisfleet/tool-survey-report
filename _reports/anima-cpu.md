---
title: anima-cpu 調査レポート
tool_name: anima-cpu
tool_reading: アニマ シーピーユー
category: AI画像生成
developer: sepiablue-ai (Hirota Kamimoto)
official_site: https://github.com/sepiablue-ai/anima-cpu
date: '2026-12-30'
last_updated: '2026-12-30'
tags:
  - AI
  - オープンソース
  - 生成AI
  - ローカルAI
  - エージェント
  - 画像生成
description: GPU非搭載・低メモリ（空き約1.1GB）のLinux VM環境で、stable-diffusion.cppを用いてAnimaイラストを生成するOSSツールキット（エージェントスキル＋インストーラー＋WebUI）。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - AIエージェント開発者
    - イラストクリエイター
    - 低リソース環境ユーザー
  latest_highlight: 2026年12月30日にv1.4をリリースし、追加インストール不要でブラウザから生成・検索・比較できる標準WebUIを追加
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 8
      reason: GPU不要・空きメモリ約1.1GBの低リソースLinux VM環境でAnimaの高品質イラスト生成を実現
    - point: 5
      reason: AVX-512 VNNI対応CPUで全画素一致のまま23〜50%高速化する独自エンジンや、SnapRef・自動LoRA変換など実用機能が充実
    - point: 4
      reason: 日本語README・日本語タグ入力対応WebUI（標準ライブラリのみ）・エージェントスキル（SKILL.md）を完備
    - point: 4
      reason: 2026年12月だけでv1.0〜v1.4まで急速に進化しており、MITライセンスの完全無料OSSとして開発が非常に活発
  minus_points:
    - point: -4
      reason: Linux x86_64（glibc 2.38以降）環境が前提であり、macOSやWindowsネイティブ、Ubuntu 22.04等ではそのまま動作しない
    - point: -3
      reason: 利用するAnimaモデルおよびSnapRef v3アダプタが非商用ライセンス（CircleStone Labs Non-Commercial License）であり商用利用に制約がある
    - point: -2
      reason: CPU推論の性質上、共有VMでは1枚あたり約1分半〜3分半かかり、生成中はホストのチャット応答等が重くなる
  summary: 低メモリ・CPUのみの環境でAnimaイラスト生成を実用化した独自性の高いOSSツールキットだが、動作OS要件とモデル側の非商用ライセンスに留意が必要。
links:
  github: https://github.com/sepiablue-ai/anima-cpu
  documentation: https://github.com/sepiablue-ai/anima-cpu/blob/main/skills/anima-cpu/SKILL.md
relationships:
  related_tools:
    - ComfyUI
    - Stable Diffusion
    - Open Generative AI
    - Niji Journey
---

# **anima-cpu 調査レポート**

## **1. 基本情報**

* **ツール名**: anima-cpu
* **ツールの読み方**: アニマ シーピーユー
* **開発元**: sepiablue-ai（Hirota Kamimoto）
* **公式サイト**: [https://github.com/sepiablue-ai/anima-cpu](https://github.com/sepiablue-ai/anima-cpu)
* **関連リンク**:
  * GitHub: [https://github.com/sepiablue-ai/anima-cpu](https://github.com/sepiablue-ai/anima-cpu)
  * ドキュメント（エージェントスキル定義）: [SKILL.md](https://github.com/sepiablue-ai/anima-cpu/blob/main/skills/anima-cpu/SKILL.md)
  * ドキュメント（WebUI）: [docs/webui.md](https://github.com/sepiablue-ai/anima-cpu/blob/main/docs/webui.md)
  * ドキュメント（ベンチマーク）: [docs/benchmarks.md](https://github.com/sepiablue-ai/anima-cpu/blob/main/docs/benchmarks.md)
  * 関連フォーク（`stable-diffusion.cpp`）: [sepiablue-ai/stable-diffusion.cpp (branch: anima-lowmem)](https://github.com/sepiablue-ai/stable-diffusion.cpp/tree/anima-lowmem)
* **カテゴリ**: AI画像生成
* **概要**: `anima-cpu` は、GPUを搭載していない低メモリなLinux VM環境（空きメモリ約1.1GBのMuse VMなど）で、アニメ・イラスト系画像生成モデル **Anima** のイラストを生成するためのオープンソース（MITライセンス）のツールキットである。独自の低メモリ化・AVX-512高速化パッチを適用した `stable-diffusion.cpp`（`sd-cli` / `sd-server`）の配布版バイナリ、SHA256検証付きインストーラー、AIエージェント向けスキル定義（`SKILL.md`）、自動LoRA変換スクリプト、およびPython標準ライブラリのみで動作するWebUIを一式で提供している。なお、Animaの開発元（CircleStone Labs）、`stable-diffusion.cpp`、SnapRefとは無関係の非公式プロジェクトである。

## **2. 目的と主な利用シーン**

* **解決する課題**: 従来の高品質な画像生成AIはVRAMを多く積んだGPU環境を前提としており、クラウド上の安価な共有CPU VMやAIエージェント実行環境（Muse VM等）ではメモリ不足や長大な推論時間により実行が困難であった。`anima-cpu` は、量子化モデル（Q4_K_M）＋低メモリディスクストリーミング＋帯分割VAEデコード＋AVX-512高速化エンジンを組み合わせることで、この制約を解消する。
* **想定利用者**: AIエージェント（ClaudeやMuse等）にイラスト生成スキルを組み込みたい開発者、GPUを持たないPC/WSL2やクラウドCPU VM上でローカルにAnimaイラストを生成したいクリエイター、SnapRefやキャラLoRAを用いた一貫キャラクター生成を手軽に試したいユーザー。
* **利用シーン**:
  * AIエージェント（Muse等）のチャット指示から、`SKILL.md` の手順に従って自動的に環境構築とAnimaイラスト生成を実行する。
  * 参照画像1枚を渡すだけで、LoRAの事前学習なしに同一キャラクターを別の構図・シーンで描く（SnapRef機能）。
  * 手元のPC（WSL2 / Linux）で `webui.sh` を起動し、日本語タグ候補入力・比較表・過去画像の高速検索を使いながらイラスト制作を行う。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["プロンプト・参照画像・LoRAを指定"]
    F["生成されたPNG画像を確認・利用"]
  end
  subgraph AgentOrUI["AIエージェント / WebUI"]
    B["install.sh実行またはsd-serverへ依頼"]
    E["PNG生成情報削除・保存・ギャラリー表示"]
  end
  subgraph Engine["anima-cpu (sd-cli / sd-server)"]
    C["量子化モデル・LoRA自動変換・SnapRef処理"]
    D["低メモリ二段階サンプリング・帯分割デコード"]
  end
  subgraph Remote["配布元 (GitHub / Hugging Face)"]
    R["初回のみバイナリ・モデル取得 (SHA256検証)"]
  end
  A --> B
  B -->|"未導入・更新時"| R
  R --> C
  B -->|"生成パラメータ"| C
  C --> D
  D --> E
  E --> F
```

* **代表的な流れ**: ユーザーがAIエージェントのチャットやWebUIからプロンプト（必要に応じてLoRAや参照画像）を指定すると、ツール側が初回のみ `install.sh` でGitHub/Hugging Faceから検証済みバイナリとモデルを取得する。その後、`sd-cli` / `sd-server` が自動LoRA変換やSnapRefキャッシュを参照しつつ低メモリ二段階生成と帯分割デコードを実行し、メタデータ処理済みのPNG画像をユーザーへ返す。

## **3. 主要機能**

* **低メモリCPU推論（`anima-lowmem`）**: 起動時に `MemAvailable` を参照し、1回限りの重みを先に解放しつつメモリに入りきらない分だけディスクからストリーミングする仕組みにより、空きメモリ約1.1GBのCPU VMでもQ4量子化モデル（`anima-q4.gguf`）を安定動作させる。
* **二段階生成（高解像度高速化）**: 832×1216などの大きな画像を半分の解像度（416×608等）で4ステップ描画した後、フルサイズで1ステップ仕上げる二段階生成により、生成時間を約4割短縮する（Muse VM実測で約7分→v1.3で103.7秒）。
* **全画素一致の高速エンジン（AVX-512）**: v1.3で標準同梱された高速エンジンにより、AVX-512 VNNI対応CPU（AMD Zen 4/Zen 5、Intel Ice Lake/Cascade Lake以降など）では元の計算結果と1画素も変えずに描画・デコードを高速化する（Museで23〜27%、Ryzen AI Max+ 395で約50%短縮）。
* **帯分割VAEデコード（`tae_bands`）**: TAEHV軽量VAE（`taew.safetensors`）と横長の帯分割デコードを組み合わせ、`--vae-tiling` 不要で専有メモリを大幅削減する（512×512で624→205 MiB、832×1216で2316→477 MiB）。
* **キャラクターLoRA自動変換・適用（`tools/convert_lora.py`）**: sd-scripts形式（`lora_unet_*`）およびComfyUI形式（`diffusion_model.*`）の両方をsd.cpp形式へ変換可能。`--auto` オプションやWebUIからは重みの中身で変換済みを自動判別し、約0.1秒・メモリ17MB（132MB LoRA時）で変換できる。
* **SnapRef v3（参照画像によるLoRAなしキャラ再現）**: 参照画像1枚から顔・髪・目・服装の特徴を抽出し、別シーンで同一キャラクターを生成できる。参照画像の解析結果を最大5件キャッシュするため、同じキャラの2枚目以降は大幅に短縮される。
* **標準ライブラリ完結の軽量WebUI（v1.4）**: `pip` や `npm` の追加インストールなしで `webui.sh` から起動可能。日本語打ちによる英語タグ候補表示（660語一覧付き）、途中経過・残り時間予測、待ち列、下絵・部分修正、高精細化、比較表、1万枚を数ミリ秒で検索できるギャラリー、CPU/メモリ/温度モニタを備える。
* **AIエージェントスキル対応（`skills/anima-cpu/SKILL.md`）**: Claudeなどのエージェントが自動更新・生成・LoRA変換・SnapRef運用を行える手順書を標準形式（YAMLフロントマター付き `SKILL.md`）で同梱している。
* **SHA256検証付き・冪等インストーラー（`install.sh`）**: `sudo` 不要で `~/anima/` 配下にのみ書き込み、全ダウンロードファイルのSHA256を照合する。オフライン配置（`assets/` フォルダ）にも対応。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカルファーストの単一マシン実行型CLI / サーバー構成。CLI利用時は `sd-cli` が単発プロセスとして起動・終了し、WebUI利用時はPython標準ライブラリ製のHTTPサーバー（`webui/server.py`）が同梱の `sd-server` をバックエンドとして管理し、モデルをメモリに常駐させて2枚目以降の読み込み時間をゼロにする（アイドル時は自動で終了しメモリを解放）。

```mermaid
flowchart TB
  subgraph Input["入力・操作層"]
    U1["AIエージェント (SKILL.md経由)"]
    U2["CLI直接実行"]
    U3["ブラウザ (WebUI / --lan対応)"]
  end

  subgraph Control["制御・前処理層"]
    W["webui/server.py (Python標準ライブラリ)"]
    CONV["tools/convert_lora.py (sd-scripts / ComfyUI変換)"]
    INST["install.sh (SHA256検証・オフラインassets対応)"]
  end

  subgraph Core["推論エンジン層 (bin-lowmem/)"]
    SD["sd-cli / sd-server (stable-diffusion.cpp fork)"]
    LOW["低メモリ制御 (anima_lowmem / trim_text)"]
    FAST["高速エンジン (fast_engine / AVX-512 VNNI・BF16)"]
    BAND["帯分割TAEHVデコード (tae_bands / tae_skip_frames)"]
    CACHE["SnapRef K/Vキャッシュ (直近5件保存)"]
  end

  subgraph Models["モデル・データ層 (~/anima/)"]
    M1["anima-q4.gguf (約1.4GB)"]
    M2["qwen3-q4.gguf (約366MB)"]
    M3["vae.safetensors / taew.safetensors"]
    M4["snapref_v3.safetensors (任意・764MB)"]
    OUT["outputs/ (PNG画像・メタデータ)"]
  end

  U1 --> INST
  U1 --> CONV
  U1 --> SD
  U2 --> SD
  U3 --> W
  W --> CONV
  W --> SD
  CONV --> SD
  INST --> Models
  SD --> LOW
  SD --> FAST
  SD --> BAND
  SD --> CACHE
  Models --> SD
  BAND --> OUT
```

* **主要コンポーネントとデータフロー**:
  * **インストール層**: `install.sh` がGitHub（`sepiablue-ai/stable-diffusion.cpp` fork、`madebyollin/taehv`）とHugging Face（3〜4リポジトリ）から必要なファイルのみを取得し、SHA256照合後に `~/anima/`（環境変数 `ANIMA_HOME` で変更可能）へ配置する。
  * **推論パイプライン**: テキストプロンプトは `qwen3-q4.gguf`（Qwen3-0.6B-Base Q4_K_S）でエンコードされ、空き枠省略パッチ（`trim_text.patch`）で不要な計算を削減する。拡散ステップは `anima-q4.gguf`（Anima Turbo v1.1 Q4_K_M）を `mmap`＋Flash Attentionで実行し、SnapRef使用時は参照画像を0.25MPへ縮小して得た全28ブロックの自己注意K/Vテンソル（F16）を結合して参照する。
  * **画像デコード**: `taew.safetensors`（TAEHV）と `tae_bands.patch` により横長の帯に分けてデコードするため、ピークメモリを大幅に抑えられる。
* **特筆すべき要素技術**:
  * **独自パッチ群（`patches/`）**: `anima_lowmem.patch`、`tae_skip_frames.patch`、`modulate_simd.patch`、`ggml_attention.patch`、`snapref_cache.patch`、`tae_bands.patch`、`trim_text.patch`、`ggml_cpu_opt.patch`、`fast_engine.patch`、`fast_ggml.patch` の計10パッチを適用し、`GGML_LLAMAFILE=ON` でビルドされている。
  * **再現性担保の環境変数スイッチ**: `SD_ANIMA_LOWMEM=0`、`SD_ANIMA_RAM_MB=N`、`SD_ANIMA_TRIM_TEXT=0`、`SD_TAE_BAND_MB=0`、`SD_FA_BF16=0`、`SD_FAST_BLOCK=0`、`SD_FAST_CONV=0`、`SD_FAST_MATMUL=0` で各最適化を個別に無効化可能。
  * **ローカル限定バインドとトークン認証**: WebUIは既定で `127.0.0.1:7860` のみにバインドし、`--lan` 指定時のみ `~/anima/webui/token` に保存されるトークン付きURLによるアクセスを許可する。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * **OS・CPU**: Linux x86_64、glibc 2.38以降（Ubuntu 24.04、Debian 13等。Ubuntu 22.04やDebian 12では配布版 `sd-cli` は起動しない）。
  * **必須ツール・ライブラリ**: `curl`、`sha256sum`、`unzip` または `python3`、`libgomp.so.1`（無い場合は `sudo apt install libgomp1`）。WebUI利用時はPython 3.9以降とモダンブラウザ。
  * **ディスク容量**: モデルとバイナリで合計約2GB（SnapRef利用時は追加764MB）。
  * **アカウント登録**: 不要（クレジットカード登録も不要）。
* **インストール/導入**:

  ```sh
  git clone --depth 1 https://github.com/sepiablue-ai/anima-cpu ~/anima-cpu
  bash ~/anima-cpu/install.sh

  # SnapRef（参照画像からキャラ再現）も使う場合
  bash ~/anima-cpu/install.sh --snapref
  ```

* **初期設定**:
  * 必須の設定ファイルやAPIキーは存在しない。保存先を変更したい場合のみ環境変数 `ANIMA_HOME` を指定する。
  * 既存環境からの更新は `git -C ~/anima-cpu pull && bash ~/anima-cpu/install.sh` を実行するだけ（変更のあるファイルのみ再取得）。
* **クイックスタート**:
  * **CLIで1枚生成（512×512・4ステップ）**:

    ```sh
    cd ~/anima
    bin-lowmem/sd-cli --diffusion-model anima-q4.gguf --llm qwen3-q4.gguf \
      --vae vae.safetensors --taesd taew.safetensors \
      --lora-model-dir loras --mmap --attn-type flash \
      -p "1girl, solo, smile, cafe, warm lighting" \
      -W 512 -H 512 --steps 4 --cfg-scale 1 --sampling-method euler --scheduler beta -t 2 \
      -o outputs/sample.png
    ```

  * **WebUIの起動**:

    ```sh
    bash ~/anima-cpu/webui.sh
    # ブラウザで http://127.0.0.1:7860/ （WSL2では http://localhost:7860/）を開く
    ```

## **6. 特徴・強み (Pros)**

* **極端な低リソース環境で実用速度を実現**: GPUなし・空きメモリ約1.1GBの共有CPU VM（Muse VM）上で、832×1216のイラストをv1.3実測103.7秒（t2i）で生成できるのは他のローカル画像生成ツールに対する明確な優位点である。
* **画質を一切犠牲にしない全画素一致の高速化**: AVX-512 VNNI対応CPUでは丸め順序まで元の計算を再現した高速エンジンが自動で有効になり、55通りの検証条件で全画素一致を保ったまま23〜50%の短縮を達成している。
* **追加依存ゼロの完成度の高いWebUI**: Python標準ライブラリだけで動作し、日本語からの英語タグ変換候補、SnapRef、LoRA自動変換、比較表、1万枚を数ミリ秒で検索できるギャラリーまで一通り備わっている。
* **AIエージェントとの親和性の高さ**: `skills/anima-cpu/SKILL.md` がそのままエージェントスキル仕様に沿っており、自動更新から画像生成・SnapRef・LoRA変換までの手順が完結している。
* **透明性の高いベンチマークと検証姿勢**: すべてのダウンロード物にSHA256照合を行い、ComfyUIとのPSNR比較や同一ホストでのv1.1/v1.2/v1.3比較、失敗・制約（腕や手の破綻等）まで正直に公開している。

## **7. 弱み・注意点 (Cons)**

* **対応環境の制約**: 配布版 `sd-cli` はLinux x86_64かつglibc 2.38以降（Ubuntu 24.04等）向けであり、Ubuntu 22.04、Debian 12、macOS、Windowsネイティブ環境ではそのままでは動作しない（WindowsではWSL2が必要）。またmacOSビルドではSnapRefキャッシュが保存されない既知Issue（Issue #1）がオープン状態。
* **モデル・アダプタの非商用ライセンス制約**: `anima-cpu` 自体のスクリプト類はMITライセンスだが、ダウンロードするAnimaモデル、SnapRef v3アダプタ、および変換したキャラLoRAはいずれもCircleStone Labs Non-Commercial Licenseに基づく**非商用目的のみ**の制約がある（生成画像Outputs自体は商用利用可とされている）。
* **共有CPU VMでの負荷影響**: Muse VMのような共有CPU環境では1枚あたり約1分半〜3分半かかり、生成中・インストール中は同じVM上で動くAIエージェントのチャット応答が遅延する。また同時起動（2並列）するとメモリ不足で強制終了される。
* **日本語対応の状況**: README、WebUIドキュメント、WebUI画面、タグ候補（日本語→英語660語）は日本語に手厚く対応しているが、プロンプト自体は英語タグ形式が前提であり、`docs/benchmarks.md` や `skills/anima-cpu/SKILL.md` は英語記述となっている。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
| :--- | :--- | :--- |
| **OSS版（唯一の提供形態）** | 無料 | MITライセンス。全機能（CLI、エージェントスキル、高速エンジン、LoRA変換、SnapRef対応、WebUI）を制限なく利用可能 |

* **課金体系**: 完全無料のオープンソースソフトウェア。ユーザー数・生成枚数に応じた課金はなし（実行するクラウドVM等のインフラ費用のみ自己負担）。
* **無料トライアル**: 該当なし（常に無料）。

## **9. 導入実績・事例**

* **導入企業**: 公式サイト（GitHubリポジトリ）に企業単位の導入事例は公開されていない。
* **導入事例**: 個人開発者やローカルAIコミュニティにおいて、Muse VM（AMD EPYC 9D25 / Intel Xeon Platinum 8321HC）、WSL2（Ubuntu 24.04、Intel Core i3-12100F）、AMD Ryzen AI Max+ 395搭載PCなどでの動作検証・実測ベンチマークが公開・共有されている。またコミュニティコントリビュータ（`robustonian` 氏）から高速エンジン（PR #2）およびWebUI（PR #3）の大型PRがマージされるなど、実利用に基づく改善が活発に進められている。
* **対象業界**: AIエージェント活用・自動化、個人クリエイティブ制作、低コストなクラウドVM検証・ホビー用途。

## **10. サポート体制**

* **ドキュメント**: 日本語・英語の両方で整備された `README.md` / `README.en.md`、`docs/webui.md` / `docs/webui.en.md`、詳細な実測記録 `docs/benchmarks.md`、エージェント向け手順書 `skills/anima-cpu/SKILL.md` が揃っており非常に充実している。
* **コミュニティ**: GitHub IssuesおよびPull Requests（[sepiablue-ai/anima-cpu](https://github.com/sepiablue-ai/anima-cpu/issues)）が主な窓口。DiscordやSlackなどの公式チャットコミュニティの記載はない。
* **公式サポート**: 個人運営の非公式OSSプロジェクトのため、メール・電話・SLA付きの商用サポートは提供されていない。対応言語は日本語・英語。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: WebUI起動時には内部バックエンドとして同梱の `sd-server`（`stable-diffusion.cpp` のサーバーモード）が稼働し、Python標準ライブラリのHTTPサーバー（`webui/server.py`）がブラウザと通信する。外部SaaS向けの公開REST API製品ではない。
* **外部サービス連携**:
  * **GitHub / Hugging Face**: `install.sh` によるバイナリ・量子化モデル・軽量VAE・SnapRefアダプタの自動取得。
  * **ComfyUI / AUTOMATIC1111**: それぞれの出力フォルダをWebUIの「ほかに見るフォルダ」に追加することで、生成画像の横断検索・閲覧に対応。ComfyUI形式のLoRAもそのまま変換・適用可能。
  * **sd-scripts**: 学習済みLoRA（`lora_unet_*` / `lora_te_*`）の変換・適用に対応。
  * **AIエージェント（Claude / Muse等）**: `skills/anima-cpu/SKILL.md` によるエージェントスキル統合。
  * **VPN（Tailscale等）**: `--lan` オプションと組み合わせて、外出先のPC・スマートフォンから安全にWebUIへアクセスする運用が公式ドキュメントで案内されている。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
| :--- | :---: | :--- | :--- |
| **Linux x86_64（Ubuntu 24.04 / Debian 13）** | ◎ | 配布版バイナリがそのまま動作し、AVX-512 VNNI環境では自動高速化 | `libgomp1` が必要な場合がある |
| **Windows（WSL2 Ubuntu 24.04）** | ◯ | 動作検証済み。Windows側ブラウザから `http://localhost:7860/` でWebUI利用可 | ネイティブWindows実行は非対応 |
| **AIエージェント基盤（SKILL.md対応）** | ◎ | 自動更新・生成・LoRA変換・SnapRef手順がスキル形式で完備 | 共有VMでは生成中にチャット応答が遅くなる |
| **ComfyUI / sd-scripts エコシステム** | ◯ | LoRAの相互変換・自動判別、出力フォルダ横断検索が可能 | GPU向けノードワークフロー自体は非対応 |
| **macOS / Linux ARM64** | × | 配布版バイナリはLinux x86_64専用 | ソースからの自前ビルドが必要で、macOS向けSnapRefキャッシュに未解決Issueあり |

## **12. セキュリティとコンプライアンス**

* **認証**: 通常のローカル実行では認証不要。WebUIを `--lan` で公開する場合は、`~/anima/webui/token` に保存されるランダムトークン付きのURL（`http://<ホスト>:7860/?token=<TOKEN>`）による簡易トークン認証が必須となる（初回アクセス時に端末側へ記憶）。
* **データ管理**: すべての推論処理・モデル・生成画像・SnapRefキャッシュはローカル（既定で `~/anima/`）に保存され、外部サーバーへプロンプトや画像を送信しない。通信が発生するのは `install.sh` によるファイル取得時のみであり、すべてのダウンロード物はSHA256ハッシュで検証される。またWebUIの `--lan` モードはHTTP（非暗号化）のため、インターネット直接公開を避け、信頼できるLANまたはTailscale等のVPN経由で利用することが推奨されている。生成PNGには既定で生成情報を埋め込む（または「設定情報を外して保存」・`sd-cli` 作例のようなメタデータ削除が可能）。
* **準拠規格**: 個人運営のOSSプロジェクトのため、ISO27001・SOC2・ISMAP等のエンタープライズ認証は取得していない。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: CLI単体では `sd-cli` の長いフラグ指定が必要だが、`SKILL.md` を介したAIエージェント利用では自然言語で完結するため非常に手軽である。またv1.4で追加されたWebUIは、日本語入力からの英語タグ候補、生成時間の自己学習予測、残り時間の毎ステップ補正、比較表、ショートカットキー（`Ctrl+Enter`、`Ctrl+K`、`1`/`2`/`/`等）を備え、ローカル画像生成ツールとして洗練されている。
* **学習コスト**: WebUIやエージェント経由であれば、画像生成のパラメータ知識がなくてもすぐに使い始められる。一方、二段階生成の解像度調整やLoRAのトリガーワード特定、CFG=1時にネガティブプロンプトが無効になる仕様など、最適な速度・品質を引き出すにはドキュメントの理解が役立つ。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 0.8メガピクセル以上（832×1216等）の画像を生成する際は、必ず二段階生成（`-W 416 -H 608 --steps 4 --hires --hires-width 832 --hires-height 1216 --hires-sigmas 0.8,0.0`）を使用し、生成時間を短縮する。
  * PCやワークステーションで繰り返し生成する場合は、モデルをメモリに常駐させる `webui.sh`（内部で `sd-server` を使用）を活用する。
  * LoRAは `tools/convert_lora.py --auto` またはWebUI経由で渡し、重み内容ベースの自動判別・キャッシュに任せる。
  * 同じキャラクターを複数シーンで描く場合はSnapRefのキャッシュ機能を活かし、参照画像を無加工のまま `~/anima/refs/` に保存する。
* **陥りやすい罠 (Antipatterns)**:
  * **`--vae-tiling` を手動で付ける**: v1.2以降の帯分割デコードにより832×1216でも477 MiB程度で動作するため、tilingを付けると逆に処理が遅くなる。
  * **Muse等の低メモリVMで `sd-cli` を複数同時起動する**: メモリに互いの重みが残り、OOM（メモリ不足）で強制終了される。必ず1枚ずつフォアグラウンドで実行する。
  * **`--cfg-scale 1` でネガティブプロンプトに期待する**: 数学的に `cond` のみが使われるため、ネガティブプロンプトは一切効果を持たない。
  * **`--lan` モードをインターネットへ直接公開する**: 通信が非暗号化であり、トークン漏洩時に閲覧・削除・生成がすべて可能になるため、必ずVPNや信頼できるLAN内に留める。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreviewには2026年12月時点で登録がない。GitHubリポジトリ（スター174・フォーク18、PR #2 / PR #3、Issue #1）およびコミュニティ投稿（PTT / 検索結果）から反応を収集した。
* **総合評価**: 公開（2026-12-13）から約2週間でGitHubスター174を獲得しており、レビューサイト上のスコアはないものの技術コミュニティから高い注目と実務的なコントリビューション（高速エンジン・WebUIのPRマージ）を集めている。
* **ポジティブな評価**:
  * GPUなしの低メモリVM（Muse VM等）でも高品質なAnimaイラスト生成を完結できる実用性が高く評価されている。
  * コミュニティ貢献により、全画素一致のまま最大約50%高速化するAVX-512エンジン（PR #2）が短期間で組み込まれた点に技術的な評価が集まっている。
  * 追加パッケージ不要で軽快に動作するWebUI（PR #3）により、コマンド操作が苦手なユーザーや大量画像の管理にも使いやすくなった。
* **ネガティブな評価 / 改善要望**:
  * macOSでビルドした環境においてSnapRefキャッシュが保存されない問題（`__linux__` ガード起因、Issue #1）が報告されている。
  * Ubuntu 22.04やDebian 12などglibc 2.38未満の環境では配布版バイナリがそのまま起動しない制約がある。
  * 共有CPU環境では1枚あたり数分かかるほか、腕や手の破綻などモデル自体に由来する課題は残っている（READMEに明記）。
* **特徴的なユースケース**:
  * クラウド上の低メモリAIエージェントVM（Muse）にエージェントスキルとして組み込み、チャット経由でキャラクターイラストを生成する運用。
  * AMD Ryzen AI Max+ 395などの高性能APU/CPUマシンでGPUを使わずに2〜5秒台でイラストを高速量産する運用。

## **16. 直近半年のアップデート情報**

* **2026-12-30 (v1.4)**: ブラウザで生成・閲覧・検索・比較ができる標準WebUIを追加（`webui.sh`、[docs/webui.md](https://github.com/sepiablue-ai/anima-cpu/blob/main/docs/webui.md)）。Python標準ライブラリのみで動作し、`robustonian` 氏のPR #3による貢献。`sd-cli` とモデルはv1.3と同一。
* **2026-12-29 (v1.3)**: AVX-512 VNNI対応CPUで全画素一致のまま高速化する「高速エンジン」を配布版 `sd-cli`（`anima-lowmem-7`）へ標準同梱（Museで23〜27%、Ryzen AI Max+ 395で約50%短縮）。あわせて `tools/convert_lora.py` がComfyUI形式LoRAと `--auto` 自動判別に対応し、変換メモリを142MB→17MBへ削減（PR #2）。
* **2026-12-27 (v1.2)**: 帯分割VAEデコード（`tae_bands`）を導入し、専有メモリを大幅削減（832×1216で2316→477 MiB）して `--vae-tiling` を不要化。`im2col` 並列化、`trim_text`、AVX-512/AVX2 SIMD化、BF16 Flash AttentionによりMuse実測でt2i 22%・SnapRef 16%・LoRA 8%の短縮を達成。
* **2026-12-23 (v1.1)**: モデルをQ3からQ4（`anima-q4.gguf`）へ変更し、空きメモリに応じてディスクから流し読みする低メモリ版 `sd-cli` を導入。二段階生成手順の追加、およびSnapRefの参照画像解析結果キャッシュ（直近5件保持）を実装。
* **2026-12-17 (v1.0)**: 初回タグリリース。Q3モデルでのCPU生成、キャラLoRA変換・適用、SnapRef（LoRAなし参照画像キャラ再現）を提供開始。

（出典: [GitHub Releases](https://github.com/sepiablue-ai/anima-cpu/releases) / [README.md 変更履歴](https://github.com/sepiablue-ai/anima-cpu/blob/main/README.md)）

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | anima-cpu | ComfyUI | Stable Diffusion | Niji Journey |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **実行環境** | CPUのみ・低メモリ（〜1.1GB）動作 | ◎<br><small>Muse VM等で実測済み</small> | △<br><small>通常はGPU/高メモリ推奨</small> | △<br><small>高性能GPU(VRAM)推奨</small> | ◎<br><small>クラウド実行で端末負荷なし</small> |
| **実行環境** | ローカル・プライバシー完結 | ◎<br><small>完全ローカル推論</small> | ◎<br><small>OSS版は完全ローカル</small> | ◎<br><small>ローカル実行可能</small> | ×<br><small>クラウドSaaSのみ</small> |
| **機能・拡張性** | ワークフローの自由度・拡張性 | △<br><small>Anima特化・固定パイプライン</small> | ◎<br><small>ノードグラフと膨大な拡張</small> | ◯<br><small>LoRA/ControlNet等エコシステム大</small> | △<br><small>プロンプト中心</small> |
| **生成品質** | アニメ・イラスト特化度 | ◎<br><small>Anima + SnapRef/LoRA対応</small> | ◎<br><small>多様なアニメモデルを利用可</small> | ◯<br><small>派生モデル次第で対応</small> | ◎<br><small>アニメ調でトップクラスの品質</small> |
| **エージェント連携** | AIエージェントスキル標準同梱 | ◎<br><small>SKILL.md同梱</small> | △<br><small>API/外部連携が必要</small> | △<br><small>外部ラッパーが必要</small> | ×<br><small>非対応</small> |
| **非機能要件** | 日本語対応 | ◯<br><small>日本語README・WebUI・タグ候補</small> | ◎<br><small>標準UIで日本語正式対応</small> | △<br><small>ツール・UI依存</small> | ◎<br><small>アプリ版で日本語対応</small> |
| **コスト** | 無料で利用可能か | ◎<br><small>完全無料（MIT・モデル非商用）</small> | ◎<br><small>OSS版無料 / Cloud $20/月〜</small> | ◎<br><small>オープンウェイト（ライセンス条件あり）</small> | ×<br><small>$4.99/月〜（アプリのみ）</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
| :--- | :--- | :--- | :--- | :--- |
| **anima-cpu** | 低メモリ・CPU専用のAnima生成ツールキット（スキル＋WebUI） | GPU不要・約1.1GB空きメモリで動作、AVX-512高速化、追加依存ゼロのWebUI | Linux x86_64限定、モデル非商用ライセンス、共有CPUでは1枚数分 | GPUのないVMやPC、AIエージェント環境にAnimaを組み込みたい場合 |
| **ComfyUI** | ノードベースの汎用生成AI実行環境 | 画像・動画・音声・3Dを自在に組み合わせ可能でカスタムノードが膨大 | 学習コストが高く、軽量CPU VMでの運用には不向き | GPU環境で複雑なワークフローや複数モデルを柔軟に扱いたい場合 |
| **Stable Diffusion** | オープンウェイトの汎用画像生成モデル群 | ControlNetやLoRAなど圧倒的なコミュニティ資産 | 高性能GPU前提で環境構築の敷居がやや高い | 汎用的な写真・イラスト生成をGPUローカル環境でカスタマイズしたい場合 |
| **Niji Journey** | アニメ・マンガ特化のクラウド型画像生成SaaS | 環境構築不要でトップクラスのアニメ調品質、日本語プロンプト対応 | 有料プラン必須、完全オフライン・ローカル利用は不可 | 端末スペックを問わず手軽に商用レベルのアニメイラストを生成したい場合 |

## **18. 総評**

* **総合的な評価**:
  * `anima-cpu` は、「GPUなし・空きメモリ約1.1GB」という極めて厳しい制約下でAnimaモデルのイラスト生成を実用化した、技術的完成度の高いOSSツールキットである。2026年12月13日の公開からわずか2週間余りでv1.4まで到達し、低メモリ化・帯分割VAEデコード・全画素一致AVX-512高速エンジン・自動LoRA変換・SnapRefキャッシュ・標準ライブラリ完結のWebUIまで一気に整備されている点は特筆に値する。
* **推奨されるチームやプロジェクト**:
  * Muse VMなどの低リソースCPU VM上でAIエージェントにイラスト生成能力（`SKILL.md`）を付与したい開発者。
  * 専用GPUを持たないLinux/WSL2環境やRyzen AI Max+ 395等のCPU/APUマシンで、ローカルかつ無料でAnimaイラストを生成・管理したいクリエイター。
* **選択時のポイント**:
  * GPU環境があり複雑なワークフローを組みたい場合は **ComfyUI**、端末環境を気にせず最高品質のアニメ画像を即座に得たい場合は **Niji Journey** が適している。一方、「CPUのみ・低メモリ・完全ローカル・AIエージェント統合・無料」という条件が重なるユースケースでは、`anima-cpu` は非常に有力な第一選択肢となる。導入前に、動作環境（Linux x86_64・glibc 2.38以降）およびAnimaモデル側の非商用ライセンス条件を必ず確認すること。
