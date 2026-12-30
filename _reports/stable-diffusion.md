---
title: Stable Diffusion 調査レポート
tool_name: Stable Diffusion
tool_reading: ステーブル・ディフュージョン
category: AI画像生成
developer: Stability AI
official_site: https://stability.ai/
date: '2026-04-07'
last_updated: '2026-08-24'
tags:
  - 生成AI
  - 画像生成
  - オープンソース
  - ローカルAI
  - AI
description: テキストプロンプトから高品質な画像を生成できる、オープンウェイトの画像生成AIモデル。ローカル環境での実行や柔軟なカスタマイズが可能。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - デザイナー
    - 開発者
    - AI研究者
  latest_highlight: Stable Audio 3.0のDAWプラグインと新しい生成体験を提供開始（2026年8月）
  update_frequency: 高
evaluation:
  score: 82
  base_score: 70
  plus_points:
    - point: 8
      reason: オープンウェイトで提供され、ローカル環境でプライバシーを保ちながら実行可能
    - point: 5
      reason: ControlNetやLoRAなど、コミュニティによる拡張機能のエコシステムが圧倒的
    - point: 2
      reason: 最新のv3.5でプロンプト理解力が向上し、テキスト描画能力も改善された
  minus_points:
    - point: -2
      reason: 高性能なGPU（VRAM容量）が必須であり、環境構築の敷居がやや高い
    - point: -1
      reason: ライセンス体系が変更され、商用利用の条件が以前より複雑化（Community License等）
  summary: カスタマイズ性とプライバシー保護に優れた最強のローカル画像生成AIだが、導入にはハードウェアと知識が必要
links:
  github: https://github.com/Stability-AI/generative-models
  deepwiki: https://deepwiki.com/Stability-AI/generative-models
  codewiki: https://codewiki.google/github.com/Stability-AI/generative-models
  documentation: https://platform.stability.ai/docs
relationships:
  related_tools:
    - ComfyUI
    - Niji Journey
    - Hugging Face
    - Qwen-Image-Layered
    - AnimeGen
    - MangaAgentsStudio-A
    - anima-cpu
---
# **Stable Diffusion 調査レポート**

## **1. 基本情報**

* **ツール名**: Stable Diffusion
* **ツールの読み方**: ステーブル・ディフュージョン
* **開発元**: Stability AI
* **公式サイト**: [https://stability.ai/](https://stability.ai/)
* **関連リンク**:
  * GitHub: [https://github.com/Stability-AI/generative-models](https://github.com/Stability-AI/generative-models)
  * CodeWiki: [https://codewiki.google/github.com/Stability-AI/generative-models](https://codewiki.google/github.com/Stability-AI/generative-models)
  * ドキュメント: [https://platform.stability.ai/docs](https://platform.stability.ai/docs)
* **カテゴリ**: 生成AI
* **概要**: テキストプロンプトから高品質な画像を生成する、世界で最も普及しているオープンウェイトの深層学習モデル。自身のハードウェア（ローカル環境）で動作させることができ、プライバシー保護や徹底したカスタマイズが可能。

## **2. 目的と主な利用シーン**

* **解決する課題**: 特定のプラットフォームやクラウドサービスに依存せず、自由かつ低コストで高品質な画像生成環境を提供する。
* **想定利用者**: グラフィックデザイナー、ゲームクリエイター、AIエンジニア、研究者、マーケティング担当者。
* **利用シーン**:
  * ゲームや映像作品のキャラクターデザイン・コンセプトアート作成
  * 広告用バナーやWeb素材の生成と修正（インペインティング）
  * 自社専用の画像生成AIの構築（独自データによるファインチューニング）
  * 機密性の高いプロジェクトでのオフライン画像生成
  * ラフスケッチからの高品質なレンダリング（Image-to-Image）

## **3. 主要機能**

* **Text-to-Image (T2I)**: 自然言語のプロンプトから画像を生成する基本機能。v3.5では複雑なプロンプトの理解力が向上。
* **Image-to-Image (I2I)**: 既存の画像を入力し、それを基に新しいスタイルや構成の画像を生成する機能。
* **インペインティング / アウトペインティング**: 画像の特定部分を修正したり、画像の枠外をAIで描き足して拡張する機能。
* **モデルバリエーション**:
  * **Stable Diffusion 3.5 Large**: 80億パラメータを持つフラッグシップモデル。最高品質と優れたプロンプト追従性。
  * **Stable Diffusion 3.5 Large Turbo**: 画質を維持しつつ生成速度を高速化した蒸留モデル。
  * **Stable Diffusion 3.5 Medium**: 25億パラメータで、コンシューマー向けGPUでも動作しやすい軽量モデル。
* **ControlNet**: 姿勢、輪郭線、深度情報などを指定して、生成画像の構図を精密に制御する拡張機能（コミュニティ製エコシステム）。
* **LoRA (Low-Rank Adaptation)**: 少量の画像で追加学習を行い、特定のキャラクターや画風を再現する軽量な学習モデルの適用。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: ローカル環境（ユーザーのPC/サーバー）またはクラウド環境（API/Hugging Face等）で実行可能なクライアント・サーバー / スタンドアロン構成。
* **主要コンポーネントとデータフロー**:
  * ユーザーはテキストプロンプト（または画像）を入力する。
  * テキストエンコーダー（CLIP等）がプロンプトを特徴ベクトルに変換する。
  * 拡散モデル（UNet/Diffusion Transformer）が、潜在空間（Latent Space）上でランダムなノイズから徐々にノイズを除去し、画像の潜在表現を生成する。
  * VAE（Variational Autoencoder）のデコーダーが、潜在表現をピクセル空間の画像に変換して出力する。
* **特筆すべき要素技術**:
  * **Latent Diffusion**: 高解像度画像を直接生成するのではなく、圧縮された潜在空間で処理を行うことで、計算コストとVRAM使用量を大幅に削減。
  * **Diffusion Transformer (MMDi)**: SD3以降で採用された新しいアーキテクチャ。テキストと画像のトークンを同じ空間で処理し、テキスト理解力と描画品質を向上させている。

```mermaid
flowchart LR
    A[ユーザープロンプト] --> B(テキストエンコーダー)
    B --> C{拡散モデル<br/>UNet / DiT}
    D[ランダムノイズ] --> C
    C -->|潜在表現| E(VAE デコーダー)
    E --> F[生成画像]
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * NVIDIA GPU（推奨VRAM 8GB以上、SD3.5 Large利用時は16GB以上推奨）
  * Python 3.10以上
  * Git
* **インストール/導入**:
  多くのユーザーは「WebUI」を利用して導入します。以下は標準的なライブラリ（Diffusers）での例です。

  ```bash
  pip install diffusers transformers accelerate torch
  ```

* **初期設定**:
  Hugging Faceのアカウントを作成し、Access Tokenを取得してログインが必要な場合があります（モデルのダウンロード承認のため）。
* **クイックスタート** (Pythonスクリプト例):

  ```python
  import torch
  from diffusers import StableDiffusion3Pipeline

  pipe = StableDiffusion3Pipeline.from_pretrained("stabilityai/stable-diffusion-3.5-large", torch_dtype=torch.float16)
  pipe = pipe.to("cuda")

  image = pipe("A futuristic city with flying cars, cyberpunk style", num_inference_steps=28, guidance_scale=4.5).images[0]
  image.save("cyberpunk_city.png")
  ```

## **6. 特徴・強み (Pros)**

* **オープンウェイトと透明性**: モデルの重みが公開されており、ブラックボックス化されていないため、研究やカスタマイズが自由に行える。
* **ローカル実行によるプライバシー**: インターネット接続なしで自身のPC上で完結して動作するため、生成データや入力プロンプトが外部に漏れる心配がない。
* **圧倒的なエコシステム**: 全世界に開発者コミュニティが存在し、ControlNetのような革新的な制御ツールや、数万種類のカスタムモデル（Civitai等）が共有されている。
* **コストパフォーマンス**: ハードウェアさえあれば、生成枚数による課金が発生しないため、大量の画像生成を低コストで行える。

## **7. 弱み・注意点 (Cons)**

* **高いハードウェア要件**: 最新モデル（SD3.5 Largeなど）を快適に動かすには、高価なGPUと大容量のVRAMが必要となる。
* **学習コストの高さ**: 「ComfyUI」や「Automatic1111」などの高度なツールを使いこなすには、ノードベースの編集やパラメータ調整に関する専門知識が求められる。
* **ライセンスの複雑化**: 以前の完全なオープンソース（MIT/OpenRAIL）から、SD3以降は「Stability AI Community License」となり、年間収益100万ドルを超える企業の商用利用には有料ライセンスが必要になった。
* **日本語対応**: プロンプトは基本的に英語で記述する必要がある（翻訳ツールの併用が一般的）。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **Community License** | 無料 | 年間収益$1M未満の個人・企業は商用利用可能。研究・非商用利用も無料。 |
| **Enterprise License** | 要問い合わせ | 年間収益$1M以上の企業向け。専任サポートや知財補償が含まれる場合がある。 |
| **API利用** | 従量課金 | Stability AI Developer Platform経由での利用。1画像あたり数円〜（モデルによる）。 |

* **課金体系**: モデルのダウンロードとローカル利用は（条件付き）無料。APIはクレジット制の従量課金。
* **無料トライアル**: API利用の場合、初回登録時に少額の無料クレジットが付与される場合がある。

## **9. 導入実績・事例**

* **導入企業**: Electronic Arts (EA), Ubisoft, Amazon (AWS Bedrock), Canva など。
* **導入事例**:
  * **ゲーム開発**: 背景アセットやテクスチャの生成、初期コンセプトのブレインストーミングに活用し、制作時間を短縮。
  * **マーケティング**: キャンペーンごとの大量のバリエーション画像作成。
  * **映像制作**: 実写映像へのエフェクト追加や、アニメーション制作の補助ツールとして利用。
* **対象業界**: ゲーム、エンターテインメント、広告代理店、デザインスタジオ、AIスタートアップ。

## **10. サポート体制**

* **ドキュメント**: [Stability AI Documentation](https://platform.stability.ai/docs)にて、API仕様やモデルカードが詳細に公開されている。
* **コミュニティ**: DiscordサーバーやReddit (r/StableDiffusion)、GitHubのIssueでの議論が極めて活発。公式サポートよりもコミュニティによる相互扶助が中心。
* **公式サポート**: Enterprise License契約者向けには、専任のアカウントマネージャーやテクニカルサポートが提供される。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: REST APIおよびgRPC APIを提供。画像生成、編集、アップスケールなどがプログラムから利用可能。
* **外部サービス連携**:
  * **Hugging Face**: モデルのホスティングと共有のハブ。
  * **Civitai**: コミュニティ製のカスタムモデルやLoRAの共有プラットフォーム。
  * **Blender**: 3Dモデリングツール内に統合し、テクスチャ生成などに利用可能。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python** | ◎ | Diffusersライブラリが公式サポートされており、最も柔軟に制御可能 | 環境構築（CUDA等）に知識が必要 |
| **ComfyUI** | ◎ | ノードベースで複雑なワークフローを構築でき、最新機能への対応が早い | UIが独特で初心者には難解 |
| **Web API** | ◯ | 言語を問わずHTTPリクエストだけで利用可能 | 通信レイテンシが発生する、コストがかかる |
| **Node.js** | △ | 公式SDKはないが、API経由での利用は容易 | ローカルでの推論実行はPython推奨 |

## **12. セキュリティとコンプライアンス**

* **認証**: API利用時はAPIキー認証。ローカル利用時は認証不要（Hugging Faceからのダウンロード時のみ認証が必要な場合あり）。
* **データ管理**: ローカル環境であれば、データは自社サーバーまたはPC内から一切出ないため、最高レベルのセキュリティを確保できる。
* **準拠規格**: Stability AI社としての特定の認証取得状況は公式サイトに明記なし。ただし、Safety Filterなどの安全性機能はモデルに組み込まれている。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**:
  * モデル単体にはUIがないため、「Automatic1111」や「ComfyUI」、「Fooocus」などのサードパーティ製WebUIを利用するのが一般的。
  * **Automatic1111**: 機能豊富だが設定項目が多く複雑。
  * **Fooocus**: Midjourneyのようにシンプルさを重視したUI。
* **学習コスト**:
  * 導入から高品質な生成を行うまでには、プロンプト技術、サンプラーの理解、追加学習（LoRA）の知識など、高い学習コストがかかる。
  * その分、習熟すれば他ツールでは不可能な精密な制御が可能になる。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **Refinerの活用**: ベース生成後に高解像度化やディテールアップを行うワークフロー（Hires. fixなど）。
  * **ControlNetの併用**: 構図やポーズを画像で指定し、プロンプトだけでは難しい意図通りのレイアウトを実現する。
  * **カスタムLoRAの利用**: プロジェクト固有の画風やキャラクターを学習させた軽量モデルを適用する。
* **陥りやすい罠 (Antipatterns)**:
  * **VRAM不足**: 高解像度生成時にVRAMが不足してエラーになる（Tiled VAEなどで回避が必要）。
  * **プロンプトの過剰な修飾**: 必要以上に長いプロンプトは、逆にモデルの注目を分散させ品質を下げる場合がある。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2, Reddit, X (Twitter)
* **総合評価**: 4.3/5.0 (自由度の高さとコストパフォーマンスが評価されている)
* **ポジティブな評価**:
  * 「ローカルで動くので、クライアントの未公開製品の画像生成にも安心して使える」
  * 「SD3.5になってから、プロンプトの指示（文字入れなど）がかなり正確になった」
  * 「無料でこれだけのクオリティが出るのは驚異的。コミュニティのアセットを使えば表現の幅は無限大」
* **ネガティブな評価 / 改善要望**:
  * 「環境構築でエラーが出ることが多く、解決に時間がかかる」
  * 「Midjourneyの方が、何も考えずに綺麗な絵が出る。Stable Diffusionは調整が面倒」
  * 「商用ライセンスの規約がわかりにくく、企業で導入する際に法務確認に時間がかかった」
* **特徴的なユースケース**:
  * 「建築パースの作成で、手書きのラフスケッチをControlNetで読み込み、実写風のレンダリング画像に変換して提案資料に使用している」

## **16. 直近半年のアップデート情報**

* **2026-08-18**: Stable Audio 3.0のDAWプラグインと新しい生成体験（StableAudio.com）の提供を開始。
* **2026-05-20**: 完全にライセンスされたデータでトレーニングされたオープンウェイトの音楽・音声生成モデルファミリー「Stable Audio 3.0」をリリース。
* **2026-04-08**: クリエイティブ制作プラットフォーム「Brand Studio」を発表。

* **2026-01-10**: Stable Diffusion 3.5 Mediumモデルの最適化版を公開。推論速度が約20%向上。
* **2025-12-05**: Diffusersライブラリのメジャーアップデートにより、SD3.5のメモリ使用量が削減。
* **2025-10-22**: **Stable Diffusion 3.5 (Large, Large Turbo, Medium)** をリリース。カスタマイズ性と画質を両立し、Community License下で公開。

(出典: [Stability AI News](https://stability.ai/news))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | Stable Diffusion | Niji Journey | Qwen-Image-Layered | AnimeGen |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | 画像生成の柔軟性 | ◎<br><small>完全なプロンプト制御と追加学習</small> | ◯<br><small>アニメ画風に特化</small> | ◯<br><small>レイヤー分解に特化</small> | ◯<br><small>アニメ表現に特化</small> |
| **制御** | 詳細な編集・制御 | ◎<br><small>ControlNet等で完全制御</small> | △<br><small>パラメーターによる一部制御</small> | ◎<br><small>レイヤー別編集が可能</small> | △<br><small>動画生成時の制御</small> |
| **環境** | ローカル実行 | ◎<br><small>可能</small> | ×<br><small>Discord/アプリのみ</small> | ◎<br><small>可能</small> | ◎<br><small>可能</small> |
| **コスト** | ランニングコスト | ◎<br><small>ハードウェア代のみ</small> | △<br><small>サブスク必須</small> | ◎<br><small>OSSで無料</small> | ◎<br><small>OSSで無料</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **Stable Diffusion** | オープンウェイトの標準 | 圧倒的な拡張性とエコシステム、プライバシー | 導入・習得の難易度が高い | ・機密情報を扱う場合<br>・独自の画風を学習させたい場合 |
| **Niji Journey** | アニメ特化のSaaS | アニメ・マンガ風の最高品質の画像生成 | 写実画に不向き、クラウド依存 | ・手軽に高品質なアニメイラストを生成したい場合 |
| **Qwen-Image-Layered** | レイヤーベースの編集特化モデル | 生成画像をレイヤーに分解し、個別に編集可能 | 専門的なセットアップと高いGPUスペックが必要 | ・生成後の画像を細かく修正・調整したい場合 |
| **AnimeGen** | アニメ表現特化の動画・画像生成 | 商用利用可能なアニメ特化のオープンソースモデル | 細かなキャラクターの維持などは発展途上 | ・自社のアニメ制作フローにAIを組み込みたい場合 |

## **18. 総評**

* **総合的な評価**:
  技術的な知識は必要だが、使いこなせば「最強の画像生成ツール」となる。特にプライバシー重視のプロジェクトや、細部までこだわり抜いたクリエイティブ制作においては、代替不可能な存在。最新のv3.5でプロンプト追従性も向上し、実用性がさらに高まった。
* **推奨されるチームやプロジェクト**:
  * 社内データを学習させた専用モデルを作りたいエンタープライズ企業。
  * ゲームやアニメーション制作など、特定の一貫したスタイル維持が必要なプロジェクト。
  * 外部へのデータ送信が禁止されているセキュリティ要件の厳しい現場。
* **選択時のポイント**:
  「手軽に綺麗なアニメ絵を出したい」ならNiji Journeyがおすすめだが、「完全にコントロールしたい」「レイヤー別に編集したい（Qwen-Image-Layeredとの併用）」「システムに組み込みたい」「無料で使い倒したい」ならStable Diffusionが最も強力な選択肢となる。
