---
title: Ferret-UI 調査レポート
tool_name: Ferret-UI
tool_reading: フェレット ユーアイ
category: ブラウザ操作エージェント
developer: Apple
official_site: https://machinelearning.apple.com/research/ferret-ui
date: '2026-03-01'
last_updated: '2026-12-01'
tags:
  - AI
  - エージェント
  - 大規模言語モデル
  - 生成AI
  - 自律型
description: Appleが開発した、モバイル・Web・デスクトップのグラフィカルユーザーインターフェース（GUI）を理解し操作できるマルチモーダル大規模言語モデル（MLLM）。
quick_summary:
  has_free_plan: true
  is_oss: false
  starting_price: 無料 (非商用・研究目的限定)
  target_users:
    - AI研究者
    - 自動化エンジニア
  latest_highlight: 2026年9月に公式GitHubリポジトリがapple-aiml-research組織へ移行・更新。2026年2月公開の小型オンデバイスGUIエージェント「Ferret-UI Lite」では3BモデルでScreenSpot-V2 91.6%を達成。
  update_frequency: 不定期
evaluation:
  score: 76
  base_score: 70
  plus_points:
    - point: 5
      reason: GUIの理解と操作において高い性能を示し、オンデバイス（3B）モデルでも競合と同等以上のスコアを達成
    - point: 2
      reason: 初代Ferret-UIのコードおよび学習済みチェックポイント（Gemma-2B/Llama-3-8B）が研究用途向けに公開されている
  minus_points:
    - point: -1
      reason: 商用利用不可の研究ライセンスであり、Ferret-UI 2およびFerret-UI Liteのモデル重み・コードは未公開
  summary: GUIエージェントの分野で先進的な研究成果を示しており、初代モデルは研究用途で検証可能だが、最新世代の商用化や一般提供が待たれる
links:
  github: https://github.com/apple-aiml-research/ml-ferret
relationships:
  related_tools:
    - UI-TARS Desktop
    - Claude for Chrome
    - PageAgent
    - Browser Harness
---

# **Ferret-UI 調査レポート**

## **1. 基本情報**

* **ツール名**: Ferret-UI
* **ツールの読み方**: フェレット ユーアイ
* **開発元**: Apple
* **公式サイト**: [https://machinelearning.apple.com/research/ferret-ui](https://machinelearning.apple.com/research/ferret-ui)
* **関連リンク**:
  * GitHub: [https://github.com/apple-aiml-research/ml-ferret](https://github.com/apple-aiml-research/ml-ferret) （`ferretui/` ディレクトリに初代モデルの実装・チェックポイントを公開）
  * arXiv論文 (Ferret-UI): [https://arxiv.org/abs/2404.05719](https://arxiv.org/abs/2404.05719)
  * arXiv論文 (Ferret-UI 2): [https://arxiv.org/abs/2410.18967](https://arxiv.org/abs/2410.18967)
  * arXiv論文 (Ferret-UI Lite): [https://arxiv.org/abs/2509.26539](https://arxiv.org/abs/2509.26539)
* **カテゴリ**: ブラウザ操作エージェント
* **概要**: Appleが研究・開発している、グラフィカルユーザーインターフェース（GUI）の理解とインタラクションに特化したマルチモーダル大規模言語モデル（MLLM）。モバイル画面から始まり、Webやデスクトップなど様々なプラットフォームのGUIを理解し、自律的に操作するエージェントとして機能する。初代モデル（Ferret-UI）のコードと一部チェックポイントは研究目的限定で公開されており、後継のFerret-UI 2やオンデバイス向けのFerret-UI Liteへと発展している。

## **2. 目的と主な利用シーン**

* **解決する課題**: 汎用的なマルチモーダルモデルが不得意とする、縦長・横長など多様なアスペクト比を持つUI画面特有の微細な要素（アイコン、テキスト、ウィジェット）の正確な認識と、それに基づいた自律的な操作の実現。
* **想定利用者**: AI研究者、アプリ開発者、テスト自動化エンジニア
* **利用シーン**:
  * オンデバイスでの自律的なUI操作・タスク実行エージェントの研究開発
  * モバイルアプリやWebサイトのアクセシビリティ向上
  * GUIの自動テスト・ナビゲーション支援

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["ユーザー"]
    A["スクリーンショットと自然言語指示を入力"]
    E["実行結果や抽出要素を確認"]
  end
  subgraph Agent["Ferret-UI エージェント"]
    B["AnyRes分割と空間サンプラーでUI解析"]
    C["Chain-of-Thought推論で次アクション計画"]
  end
  subgraph Device["対象デバイス・OS"]
    D["アクション実行 (tap・swipe・入力等)"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
```

* **代表的な流れ**: ユーザーが対象画面のスクリーンショットと操作指示を与えると、Ferret-UIが画像分割（AnyRes）と空間認識によってUI要素を特定し、推論を経て具体的な操作アクション（タップ、スワイプ、文字入力など）を生成して対象デバイスへ受け渡す。

## **3. 主要機能**

* **UI要素のグラウンディング (Grounding) とリファリング (Referring)**: 画面内の特定のUI要素（ボタン、テキスト、アイコンなど）をテキスト指示から正確に座標特定（Grounding）し、逆にポイント・ボックス・手書き領域で指定されたUI要素の説明や機能推論（Referring）を行う。
* **UIナビゲーション**: 与えられた自然言語の指示に基づいて、次にどのアクション（`tap`、`swipe`、`textentry` 等）を行うべきかを関数呼び出し形式で予測し、自律的にタスクを進行する。
* **Chain-of-Thought 推論と視覚的ツール利用**: Ferret-UI Liteでは、複雑なGUIタスクにおいて段階的な思考トレース（`plan`、`action think`、`reflect`）と視覚的ツール利用を組み合わせ、推論精度を高めている。
* **クロスプラットフォーム対応 (Ferret-UI 2以降)**: iOS（iPhone/iPad）、Android、Webページ、Apple TV、デスクトップなど、解像度やアスペクト比が異なる多様なプラットフォームのUIを普遍的に理解する。
* **オンデバイス実行 (Ferret-UI Lite)**: パラメータサイズを3B（30億）に抑え、モバイル端末などのリソースが限られた環境でも高速かつ高精度に動作する。ScreenSpot-V2で91.6%、ScreenSpot-Proで53.3%、OSWorld-Gで61.2%を達成している。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: 初代Ferretの空間認識アーキテクチャを基盤としたエンドツーエンドのマルチモーダルLLM構成（ローカル／オンデバイス推論を指向）。
* **主要コンポーネントとデータフロー**:
  1. **画像エンコーダ & AnyRes分割**: 事前学習済みの画像エンコーダ（CLIP等）と射影層が画面全体の視覚特徴を抽出すると同時に、元のアスペクト比に応じて画面をサブ画像へ分割（Any-Resolution）し、極小アイコンや細長いテキストの高精細特徴を補完する。
  2. **空間認識ビジュアルサンプラー (Spatial-aware Visual Sampler)**: 点・矩形・フリーフォーム領域などの座標指定に対応する連続的な領域特徴を抽出する。
  3. **LLMバックボーンと推論**: 全体画像特徴・サブ画像特徴・領域特徴・テキスト埋め込みを統合し、LLMバックボーン（公開版はGemma-2B / Llama-3-8B、Ferret-UI Liteは3Bモデル）で応答やアクションを生成する。
* **特筆すべき要素技術**:
  * **Any-Resolution (AnyRes) スケーリング**: 縦長モバイル画面等の解像度劣化を防ぐサブ画像分割処理（Ferret-UI 2では適応型高解像度スケーリングへ拡張）。
  * **ハイブリッド学習と強化学習 (SFT + RLVR)**: Ferret-UI Liteでは、実データと合成データの混合データセットによる教師ありファインチューニング（SFT）に加え、検証可能な報酬を用いた強化学習（RLVR: Reinforcement Learning with Verifiable Rewards）を適用している。

```mermaid
flowchart TB
  Input["入力: UIスクリーンショット + 自然言語指示・領域指定"]
  subgraph Vision["視覚特徴抽出層"]
    Full["全体画像エンコード"]
    Sub["AnyRes サブ画像分割・エンコード"]
    Sampler["空間認識ビジュアルサンプラー"]
  end
  Proj["射影層 (Projection Layer)"]
  subgraph LLM["マルチモーダルLLM・推論層"]
    Backbone["LLMバックボーン (Gemma-2B / Llama-3-8B / 3Bモデル)"]
    CoT["Chain-of-Thought 推論・視覚的ツール利用"]
  end
  Output["出力: UI要素座標 / 画面説明 / 操作アクション"]

  Input --> Full
  Input --> Sub
  Input --> Sampler
  Full --> Proj
  Sub --> Proj
  Sampler --> Proj
  Input --> Backbone
  Proj --> Backbone
  Backbone --> CoT
  CoT --> Output
```

## **5. 開始手順・セットアップ**

* **前提条件**:
  * 初代Ferret-UI（v1）のコードとチェックポイントはGitHub上で公開されているが、**非商用・研究目的限定**のライセンス条件（AppleソフトウェアライセンスおよびGemma / LLaMAの規約、データセットはCC BY NC 4.0）に従う必要がある。
  * Python 3.10、CUDA対応GPU環境（学習・推論用）。
  * なお、後継の **Ferret-UI 2** および **Ferret-UI Lite** のコード・重みは現時点で一般公開されていない。
* **インストール/導入** (初代Ferret-UI):

  ```bash
  git clone https://github.com/apple-aiml-research/ml-ferret
  cd ml-ferret/ferretui
  conda create -n ferret python=3.10 -y
  conda activate ferretui
  pip install --upgrade pip
  pip install -e .
  pip install flash-attn --no-build-isolation
  ```

* **初期設定**:
  * 公式README記載のリンクからチェックポイント（`Ferret-UI-Gemma2b` または `Ferret-UI-Llama8b`）をダウンロードし、ローカル環境に配置する。
* **クイックスタート**:
  * `ferretui/scripts/eval/` 配下の評価スクリプトおよび `ferretui/playground/sample_data/` のサンプルデータを用いて推論・評価を実行できる。

## **6. 特徴・強み (Pros)**

* **高いグラウンディング精度**: ScreenSpot等のベンチマークにおいて、他の小規模なGUIエージェントを凌駕する高いスコア（Ferret-UI LiteでScreenSpot-V2 91.6%など）を達成。
* **オンデバイスでの実行可能性**: Ferret-UI Liteは3Bという小規模なモデルでありながら、強化学習（RLVR）や視覚的なツール利用技術を組み合わせることで、推論時のパフォーマンスを大幅に強化している。
* **リアルと合成データのハイブリッド学習**: 現実のGUIデータと合成データ（Set-of-Markプロンプト等を活用）を組み合わせた多様なデータセットを用いることで、モデルの汎化性能を高めている。

## **7. 弱み・注意点 (Cons)**

* **商用利用の制限と最新モデルの未公開**: 初代Ferret-UIのコード・チェックポイントは公開されているものの研究用途限定（非商用）であり、最新世代のFerret-UI 2やFerret-UI Liteは論文発表のみで重みやコードが未公開となっている。
* **クローズドなエコシステムへの懸念**: Appleによる開発であるため、将来的にAppleデバイス（iOS、macOS）専用の機能（Apple Intelligence等）として統合される可能性が高く、他プラットフォーム向けの汎用SDKや商用APIとして提供されるかは未知数。
* **日本語対応の状況**: 研究論文および公開データセット・プロンプトは主に英語圏のUIをベースに構築・評価されており、日本語UIや日本語指示に対する公式なサポート・保証は明記されていない。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **研究利用（初代Ferret-UI）** | 無料 | GitHubで公開されているコード・チェックポイントを非商用・研究目的限定で利用可能 |
| **商用プラン / API** | 提供なし | 商用プランおよびクラウドAPIの提供は行われていない |

* **課金体系**: なし（研究用途）
* **無料トライアル**: なし

## **9. 導入実績・事例**

* **導入企業**: 商用提供されていない研究プロジェクトのため、具体的な企業での商用導入事例は公開されていない。
* **導入事例**: 学術的なベンチマーク（ScreenSpot-V2, ScreenSpot-Pro, OSWorld-G, AndroidWorld, OSWorldなど）において、GUIナビゲーションやグラウンディングのタスクで競合モデルと比較評価されている。
* **対象業界**: AI研究、モバイルアプリ開発・テスト自動化（将来的な想定）

## **10. サポート体制**

* **ドキュメント**: Apple Machine Learning Research サイト上の解説記事、arXiv論文、および GitHub リポジトリ（`ferretui/README.md`）。
* **コミュニティ**: GitHub Issues および研究者間の議論（arXiv、X/Twitterなどでの論文評価）。公式のユーザーサポートフォーラムはない。
* **公式サポート**: なし。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: 公開されたクラウドAPIはない（ローカルPython環境でモデルを実行する形態）。
* **外部サービス連携**: 現状、外部ツールやSaaSとの標準連携機能は提供されていない。

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Python / PyTorch** | ◎ | 初代モデルの学習・評価コードがPyTorchベースで公開されている | 研究用コードでありプロダクション向けSDKではない |
| **Appleプラットフォーム (iOS/macOS)** | ◎ | 開発元がAppleであり、将来的なOSへのネイティブ統合が最も期待される | 現時点では製品組み込み版は未提供 |
| **Android / Web** | ◯ | 論文上はクロスプラットフォームでのUI理解・操作を網羅している | 実際の提供形態として他OS向け公式SDKが出るかは不明 |

## **12. セキュリティとコンプライアンス**

* **認証**: 該当なし（クラウドサービスではない）。
* **データ管理**: Ferret-UI Liteのようなオンデバイス（エッジ）で動作するモデルは、ユーザーの画面情報や操作ログをクラウドに送信せずにローカルで完結処理できるため、プライバシー保護の観点で非常に優れている。
* **準拠規格**: 公式サイトで公開されていない。問い合わせが必要。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: モデル自体にエンドユーザー向けGUIはなく、CLI・Pythonスクリプト経由で画面（GUI）を解析・操作する基盤技術。
* **学習コスト**: 環境構築（Conda / FlashAttention等）および論文内容を理解するための機械学習・MLLMに関する専門知識が必要。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * 初代Ferret-UI（Gemma-2B / Llama-3-8B）をローカル環境で検証しつつ、最新のGUIエージェント設計における「AnyRes分割」「空間認識サンプラー」「RLVRによる報酬設計」の知見を論文から取り入れる。
* **陥りやすい罠 (Antipatterns)**:
  * 非商用ライセンス（CC BY NC 4.0等）の制限を確認せずに商用プロダクトへ組み込もうとすること。
  * 汎用のMLLM（一般的なVLM）をそのままGUIタスクに適用してボタンやアイコンの座標ずれを起こすケースが多く、Ferret-UIのようにUI特有のデータセットと高解像度分割・空間認識の強化が必須となる。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra等のレビューサイトには登録なし（研究プロジェクトのため）。GitHubおよびX(Twitter)などのSNSにおける研究者の反応。
* **総合評価**: 該当なし
* **ポジティブな評価**:
  * 「Appleがオンデバイス（3B）で実用的なGUIエージェントを動かす技術を公開したのは非常に興味深い」
  * 「クロスプラットフォームのUI理解という難しい課題に対して、一貫したアプローチを示している」
  * 「初代Ferret-UIのチェックポイント（Gemma-2B / Llama-3-8B）が公開され、研究目的で手元検証できるようになった点は有益」
* **ネガティブな評価 / 改善要望**:
  * 「最新のFerret-UI 2やFerret-UI Liteのモデル重み・コードが未公開で、最新世代を手元で再現・検証できないのが残念」
  * 「非商用ライセンスのため商用アプリへの直接組み込みができない」
* **特徴的なユースケース**:
  * モバイルアプリのテスト自動化や、視覚障害者向けの高度なスクリーンリーダー（操作エージェント）への応用が期待されている。

## **16. 直近半年のアップデート情報**

* **2026-09-11**: 公式GitHubリポジトリが `apple/ml-ferret` から `apple-aiml-research/ml-ferret` 組織へ移行され、ルートファイルのメンテナンス更新を実施。
* **2026-02**: 「Ferret-UI Lite: Lessons from Building Small On-Device GUI Agents」（arXiv:2509.26539、2025年9月30日初版提出）をApple Machine Learning Researchにて公開。モバイル、Web、デスクトップを横断して動作する3BサイズのオンデバイスGUIエージェントを発表。ScreenSpot-V2で91.6%等の高いスコアを達成。
* **2025-04**: 「Ferret-UI 2: Mastering Universal User Interface Understanding Across Platforms」（arXiv:2410.18967、2024年10月24日初版・2025年2月28日改訂）を発表。iPhone、Android、iPad、Web、Apple TVなど多様なプラットフォームのUI理解に対応した汎用モデルを公開。
* **2024-10-08**: GitHubリポジトリにて初代Ferret-UIのソースコード（`ferretui/`）および2種類の学習済みチェックポイント（`Ferret-UI-Gemma2b`、`Ferret-UI-Llama8b`）を公開。
* **2024-09**: 初代「Ferret-UI: Grounded Mobile UI Understanding with Multimodal LLMs」（arXiv:2404.05719）をECCV 2024発表に合わせて公開。

(出典: [Apple Machine Learning Research](https://machinelearning.apple.com/research/ferret-ui) / [GitHub apple-aiml-research/ml-ferret](https://github.com/apple-aiml-research/ml-ferret))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | 本ツール | Claude for Chrome | UI-TARS Desktop | PageAgent | Browser Harness |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | GUIのグラウンディング | ◎<br><small>オンデバイスで高精度</small> | ◯<br><small>座標指定による操作</small> | ◎<br><small>ネイティブなGUI理解</small> | ◯<br><small>テキストDOMベース</small> | ◎<br><small>CDP直接通信</small> |
| **カテゴリ特定** | クロスプラットフォーム | ◎<br><small>モバイル/Web/TV網羅</small> | ◯<br><small>主にPC/Web</small> | ◯<br><small>主にデスクトップ</small> | ◯<br><small>Webページのみ</small> | ◯<br><small>ブラウザのみ</small> |
| **エンタープライズ** | オンデバイス動作 | ◎<br><small>3Bモデルで実現可能</small> | ×<br><small>クラウドAPI必須</small> | △<br><small>ローカル実行は重い</small> | ◎<br><small>クライアント完結</small> | ◯<br><small>ローカル/クラウド両対応</small> |
| **非機能要件** | 利用可能性・ライセンス | △<br><small>v1のみ研究用公開・商用不可</small> | ◯<br><small>有料プラン限定</small> | ◎<br><small>OSS (Apache 2.0)</small> | ◎<br><small>OSSとして公開</small> | ◎<br><small>OSSとして公開</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **本ツール** | AppleによるGUI理解特化MLLM | モバイルやオンデバイスでの実行に向けた高い最適化、プライバシー重視 | 商用利用不可、最新世代（v2/Lite）の重みが未公開 | GUIエージェント技術研究のリファレンス、将来的なAppleプラットフォームでの利用 |
| **Claude for Chrome** | Claudeの公式ブラウザ拡張機能による操作代行 | 既存のウェブサイトをAPI不要で直接操作可能、Auto mode対応 | セキュリティリスクへの注意が必要、有料プラン限定 | 毎日のウェブ上の定型作業やリサーチを自動化したい場合 |
| **UI-TARS Desktop** | GUI操作に特化したオープンソースのVLM（v0.3.0） | ネイティブなGUI理解、Apache 2.0ライセンスでローカル実行可能 | モデルサイズが大きくローカル実行のハードルが高い | 商用利用も含めローカルで自律的なデスクトップ操作エージェントを構築したい場合 |
| **PageAgent** | Webページ内に組み込むGUIエージェント（v1.10.0） | 導入が容易。バックエンド不要。DOMベースで高速。MCP対応。 | OSレベルやブラウザ全体の自動化には不向き。 | 自社のSaaS製品にAIコパイロットや自動入力機能を追加したい場合。 |
| **Browser Harness** | AIが直接CDPを叩く自己修復型ハーネス | 抽象化による文脈喪失がない。未知のタスクに適応可能。 | 非常に優秀なLLMが必要。制御が難しい。 | AIエージェントに自律的にブラウザ上の未知のタスクを解決させたい場合。 |

## **18. 総評**

* **総合的な評価**:
  * Ferret-UIは、Appleが注力する「オンデバイスAI」と「プライバシー保護」の方向性を如実に示す非常に優れた研究成果である。特に「Ferret-UI Lite」において、わずか30億パラメータのモデルで複雑なGUIナビゲーションとグラウンディングを実現した技術力は高く評価される。また、初代モデルのコードとチェックポイントが研究用途向けに公開されており、技術検証の土台としても価値がある。
* **推奨されるチームやプロジェクト**:
  * 商用製品としてそのまま導入することはライセンス・未公開部分の制約から困難であるため、次世代のGUIエージェントのアーキテクチャ設計や、アクセシビリティ向上を目指す研究開発チームの技術リファレンスとして強く推奨される。
* **選択時のポイント**:
  * 実用的なGUI自動化ツールを今すぐ商用・業務に導入したい場合は、有料プランで使えるClaude for Chromeや、Apache 2.0ライセンスのUI-TARS Desktop、Web組み込み型のPageAgentなどが現実的な選択肢となる。Ferret-UIについては、今後のApple製品（iOS/macOS等）への組み込みやフレームワーク化の動向を注視することが重要である。
