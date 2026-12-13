---
title: e2e 調査レポート
tool_name: e2e
tool_reading: イーツーイー
category: E2Eテストフレームワーク
developer: e2e Inc. (旧 TesterArmy)
official_site: https://e2e.com/
date: '2026-12-09'
last_updated: '2026-12-09'
tags:
  - E2Eテスト
  - テスト自動化
  - AI
  - エージェント
  - オープンソース
  - 開発者ツール
  - CI/CD
description: Web・iOS・Android・デスクトップアプリを対象に、Playwright風の決定論的ロケーターと自然言語によるAIエージェントステップを単一のTypeScriptテストに混在でき、検証済み操作をモデル呼び出しなしでリプレイできるオープンソースE2Eテストフレームワーク。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料 (Apache-2.0 OSS / AIモデル利用料は別途)
  target_users:
    - 開発者
    - QAエンジニア
    - Web・モバイル開発チーム
  latest_highlight: 2026年12月にネイティブmacOS/Windows対応の@e2e-dev/desktopとe2e 0.26.1を公開
  update_frequency: 高
evaluation:
  score: 86
  base_score: 70
  plus_points:
    - point: 8
      reason: 決定論的ロケーターとAIエージェント操作のハイブリッド実行、および検証済みステップのモデル呼び出しゼロのリプレイキャッシュ
    - point: 5
      reason: Playwright・agent-device・OSアクセシビリティツリー統合によるWeb・iOS・Android・デスクトップ・Electron横断サポート
    - point: 5
      reason: 日本語を含む14言語の公式ドキュメント、およびClaude Code・Cursor・Codex向けMCPサーバーとスキル連携の充実
    - point: 4
      reason: Apache-2.0のOSSとして無料利用可能で、既存サブスクリプション・各種APIキー・ローカルLLMに対応する高い自由度
    - point: 3
      reason: 活発な開発ペース（v0.26.1、Electron/Desktop対応、e2e bench公開など）と堅牢なシークレット秘匿・ポリシー制御
  minus_points:
    - point: -4
      reason: 2026年10月OSS公開の新興フレームワークであり、G2/Capterra等の第三者レビュー蓄積や大規模商用事例がまだ少ない
    - point: -3
      reason: Desktop/Electronエンジンは実験的（experimental）段階であり、Node.js 24.8+（または22.22.3+）やWindowsでのWSL必須など実行環境制約がある
    - point: -2
      reason: CLI出力やエラーログは英語ベースであり、日本語での公式サポート窓口が未整備
  summary: 決定論的テストとAIエージェントの自律実行・キャッシュリプレイを統合し、Web/モバイル/デスクトップを単一APIで検証できる極めて完成度の高い次世代OSS E2Eフレームワーク。
links:
  github: https://github.com/e2e-inc/e2e
  documentation: https://e2e.com/docs/ja
videos:
  youtube: https://youtu.be/3SHA1k54LyE
  youtube_shorts: https://youtu.be/GjsNf8PViV8
relationships:
  related_tools:
    - Playwright
    - Cypress
    - Selenium
    - Playwright Test Agents
    - Playwright MCP
    - MagicPod
    - Autify
---

# **e2e 調査レポート**

## **1. 基本情報**

* **ツール名**: e2e
* **ツールの読み方**: イーツーイー
* **開発元**: e2e Inc.（旧 TesterArmy、創業者: Szymon Rybczak・Oskar Kwaśniewski、Y Combinator P26採択）
* **公式サイト**: [https://e2e.com/](https://e2e.com/)
* **関連リンク**:
  * GitHub: [https://github.com/e2e-inc/e2e](https://github.com/e2e-inc/e2e)
  * ドキュメント（日本語）: [https://e2e.com/docs/ja](https://e2e.com/docs/ja)
  * エンタープライズ案内: [https://e2e.com/enterprise](https://e2e.com/enterprise)
  * Discordコミュニティ: [https://tester.army/discord](https://tester.army/discord)
* **カテゴリ**: E2Eテストフレームワーク
* **概要**: e2eは、「エージェントコーディング時代」のソフトウェア検証レイヤーとして設計された、TypeScript製のオープンソース（Apache-2.0）E2Eテストフレームワークである。Playwright風の厳密なロケーター・アサーション（`screen` / `expect`）と、自然言語によるAIエージェントステップ（`agent.act` / `agent.assert` / `agent.extract`）を同一テスト内に混在でき、Web・iOS・Android・デスクトップ・Electronを単一APIで検証できる。成功した`agent.act`の操作手順はキャッシュに記録され、UIが変化しない限り次回以降はAIモデルを呼び出さず高速・ゼロコストで決定論的にリプレイされる点が最大の特徴である。

## **2. 目的と主な利用シーン**

* **解決する課題**: AIコーディングエージェントの普及によりコード生成速度が飛躍的に向上した一方、UI変更のたびに壊れる従来の脆弱なセレクタベースE2Eテストの保守負荷や、毎回の実行にLLMトークンコストと実行遅延・非決定性が伴うAIエージェント専用テストの課題を同時に解決する。
* **想定利用者**: Web・モバイル・デスクトップアプリのフロントエンド/フルスタック開発者、QAエンジニア、およびClaude Code・Cursor・Codexなどのコーディングエージェントを活用する開発チーム。
* **利用シーン**:
  * **ハイブリッド回帰テストの構築・CIゲート運用**: ログインや課金フローなどの複雑で変化しやすい手順を`agent.act()`で記述し、金額表示や遷移先URLなどの厳密な検証を`expect(screen...)`で保証した上で、キャッシュリプレイ（`--strict-cache`）によりCIで高速・低コストに自動実行する。
  * **Web・モバイル横断の単一テストスイート運用**: React Native（Expo）やマルチプラットフォームアプリに対し、同一のテストコード・アサーションAPIを用いてWebブラウザ、iOSシミュレータ、Androidエミュレータを一括検証する。
  * **AIによる探索的テストとバグ再現テストの自動生成**: `e2e explore`や`bug-bash`ワークフローを用い、テストコードを書く前の段階でAIエージェントにアプリを自律探索させ、発見した不具合を再現テストコードとして出力する。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph User["開発者 / コーディングエージェント"]
    A["テスト要件定義・e2e実行指示"]
    F["結果レポート・キャッシュ確認"]
  end
  subgraph Runner["e2e テストランナー"]
    B["キャッシュ確認・ステップ振り分け"]
    D["実行結果のアサーション検証"]
    E["成功ステップをキャッシュに保存"]
  end
  subgraph Model["AIモデル / サブスクリプション"]
    C["画面認識・操作計画の生成"]
  end
  subgraph App["対象アプリ (Web / Mobile / Desktop)"]
    G["UI操作・状態遷移の実行"]
  end
  A --> B
  B -->|"キャッシュ未ヒット時"| C
  B -->|"キャッシュヒット時 (モデル呼出なし)"| G
  C -->|"操作指示"| G
  G -->|"画面・アクセシビリティツリー"| D
  D --> E
  E --> F
```

* **代表的な流れ**: 開発者またはコーディングエージェントがテストを実行すると、e2eテストランナーは`.e2e/cache/`を参照し、キャッシュ済みの`agent.act`ステップはAIモデルを呼ばずに対象アプリへ直接操作をリプレイする。未キャッシュまたはUI変更でハンドオフが発生した場合のみAIモデルへ画面情報（アクセシビリティツリー等）を送信して次の操作を決定し、後続のアサーション成功時に新たな手順をキャッシュへ保存する。

## **3. 主要機能**

* **ハイブリッドテスト記述（ロケーター＋自然言語エージェント）**: Playwright互換のロールベースロケーター（`screen.getByRole()`、`getByLabel()`、`getByTestId()`）や自動リトライ付き`expect()`と、`agent.act()`・`agent.assert()`・`agent.waitFor()`・`agent.extract()`を1つのテストファイル内で自由に混在できる。
* **決定論的リプレイキャッシュ（Deterministic Cache Replay）**: 後続の検証ステップ（`expect`や`agent.assert`等）によって結果が裏付けられた`agent.act()`の操作列を`.e2e/cache/`に保存し、次回以降はモデル呼び出しゼロ・トークン消費ゼロで高速にリプレイする。UIが変更された場合は失敗させず、その画面からAIエージェントに自動引き継ぎ（ハンドオフ）して修復する。
* **マルチプラットフォーム統一エンジン**: Web（`@e2e-dev/web`、Playwright Core経由でChromium/Firefox/WebKit対応）、モバイル（`@e2e-dev/mobile`、Callstack製`agent-device`経由でiOSシミュレータ/Androidエミュレータ/実機対応）、デスクトップ（`@e2e-dev/desktop`、Rust製アクセシビリティドライバでmacOS/Windows対応）、Electron（`@e2e-dev/electron`）を共通APIで駆動する。
* **BYOM（Bring Your Own Model / Subscription）**: Vercel AI SDKを通じたOpenAI・Anthropic・Google・OpenRouter・Ollama等のローカルLLMに加え、`npx e2e login`によるChatGPT Plus/Pro、GitHub Copilot、OpenCode Console、SuperGrok、さらには`@e2e-dev/acp`を介したClaude CodeやCodexの既存サブスクリプション利用にも対応する。
* **MCPサーバー（`e2e mcp`）とコーディングエージェント連携**: Claude Code、Cursor、Codexなどにライブアプリケーションセッションを提供するstdio MCPサーバーを内蔵する。エージェントが実画面を観察・操作しながら適切なロケーターを検証（`locate`）し、動画録画やテストコード生成・デバッグを自律実行できる。
* **自律探索テスト（`e2e explore` / Bug Bash）**: テストファイルを書かずに「初回購入者としてチェックアウトフローを探索し異常を報告せよ」といったゴールを与えるだけで、エージェントが自律的にアプリを操作し、重大度・再現手順・スクリーンショット付きで不具合を報告する。
* **認証セッション再利用とシークレット保護**: `test.setup`で一度サインインした状態（Cookie、localStorage、IndexedDB等）を暗号化して保存・再利用できる。パスワード等の`Secret`型パラメータはランナー側で不透明ハンドルとして扱われ、AIモデルへのプロンプトやスクリーンショット、レポート上では`<secret:name>`や黒塗りでマスキングされる。
* **ビジュアルリグレッションテスト・APIテスト・カスタムツール**: `toHaveScreenshot()`によるWeb/モバイル横断のスクリーンショット比較、`request`フィクスチャによるHTTP APIテスト、さらに`defineTool()`でテストデータ作成やDB操作をAIエージェントへ安全に公開するプロジェクト固有ツールの定義が可能である。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: モジュラー型の「コア・ランナー分離アーキテクチャ」を採用している。テスト実行制御を担う`e2e`テストランナーと、プラットフォーム非依存の抽象エンジンインターフェースを定義する`@e2e-dev/core`を中核とし、各プラットフォームのエンジン（Web、Mobile、Desktop、Electron）がプラグイン的な別パッケージとして実装される。この設計はReact NativeのOut-of-Treeプラットフォーム分離から着想を得ており、JSON-RPCベースのエンジンプロトコル（`@e2e-dev/core` / `engine-protocol`）を介してRustや他言語で記述された外部エンジンサーバーとも通信できる。

```mermaid
flowchart TB
  subgraph Client["開発者 / コーディングエージェント"]
    CLI["CLI (e2e run / explore / mcp)"]
    Skill["エージェントスキル / Claude Code / Cursor"]
  end

  subgraph CoreLayer["e2e コア層"]
    Runner["e2e テストランナー・フィクスチャ"]
    Core["@e2e-dev/core (抽象エンジンI/F)"]
    Cache["リプレイキャッシュ (.e2e/cache)"]
    Security["シークレット秘匿・ポリシー制御層"]
  end

  subgraph AILayer["AI実行層 (BYOM / ACP)"]
    AISDK["AI SDK (APIキー / ローカルLLM / サブスク)"]
    ACP["@e2e-dev/acp (Claude Code / Codex)"]
  end

  subgraph Engines["プラットフォームエンジン群 (JSON-RPC / Native)"]
    Web["@e2e-dev/web (Playwright Core)"]
    Mobile["@e2e-dev/mobile (agent-device)"]
    Desktop["@e2e-dev/desktop (Rust Accessibility Driver)"]
    Electron["@e2e-dev/electron (Chromium Accessibility)"]
  end

  CLI --> Runner
  Skill -->|"stdio MCP"| CLI
  Runner --> Core
  Runner --> Cache
  Runner --> Security
  Security -->|"マスキング済みツリー・画像"| AISDK
  Security -->|"マスキング済みツリー・画像"| ACP
  Core --> Web
  Core --> Mobile
  Core --> Desktop
  Core --> Electron
```

* **主要コンポーネントとデータフロー**:
  * テスト実行時、エンジンは対象UIからDOMそのものではなく構造化された「アクセシビリティツリー（ノードID、ロール、テキスト、テストID、状態）」と必要に応じたスクリーンショットを取得する。
  * `Security`層がパスワード欄（`value=<secure>`）や機密情報をマスキングし、信頼できないアプリコンテンツとシステム指示を分離してAIモデルへ渡す。
  * AIモデルはノードIDを指定した閉じたスキーマのツール呼び出しのみを返し、ランナーはモデル出力を任意のコードやシェルコマンドとして`eval`することはない（MCPの`run_code`を除く）。
* **特筆すべき要素技術**:
  * **キャッシュマッチング機構**: リプレイ時は座標ではなく、ロール・アクセシブルネーム・テストID・周辺コンテキストの一致と実行後の状態変化を検証する。動的値（タイムスタンプ等）は`unique()`でラップすることでリプレイ時の値差し替えに対応する。
  * **クロスプラットフォームドライバ**: WebはPlaywright Core（将来的にWebDriver BiDiへ移行計画）、モバイルは`agent-device`、デスクトップはRust製ネイティブアクセシビリティドライバ（macOS Accessibility / Windows UI Automation）を採用し、OSレベルのバックグラウンド実行とXCUITest/Appium比約4倍の高速動作を実現している。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Node.js 24.8以降（またはNode.js 22.22.3以降）、もしくはBun 1.4.3以降（Webテストの場合）。Windows環境ではWSL内での実行が必要。
  * モバイルテストの場合はXcode（iOSシミュレータ）またはAndroid SDK（エミュレータ）。
  * ローカル実行およびロケーターのみのテストではアカウント登録・クレジットカード登録は不要。AIステップを利用する場合は任意のLLM APIキー、既存サブスクリプション、またはローカルLLMサーバーが必要。
* **インストール/導入**:
  プロジェクトルートで対話型ウィザードを実行する（`pnpm dlx e2e init`または`bunx e2e init`も可）。

  ```bash
  npx e2e init
  ```

  非対話モードでWeb設定・サンプルテスト・エージェントスキル・MCP設定を一括生成する場合は以下を実行する。

  ```bash
  npx e2e init --yes
  ```

* **初期設定**:
  ウィザードにより生成される`e2e.config.ts`で対象アプリURL（またはdevサーバー起動コマンド）と利用するAIモデルを設定する。APIキーは環境変数（例: `AI_GATEWAY_API_KEY`、`OPENAI_API_KEY`）で渡し、既存サブスクリプションを使う場合は`npx e2e login openai`等で認証する。

  ```ts
  // e2e.config.ts 設定例
  import type { E2EConfig } from 'e2e';
  import { gateway } from 'ai';
  import { web } from '@e2e-dev/web';

  export default {
    targets: [{ engine: web(), app: { url: 'http://localhost:3000' } }],
    agents: { default: { model: gateway('openai/gpt-6-luna-fast') } },
  } satisfies E2EConfig;
  ```

  環境要件の事前チェックには`npx e2e doctor`を使用する。

* **クイックスタート**:
  生成されたサンプルテスト（`tests/example.e2e.ts`）を実行して動作確認を行う。

  ```bash
  npx e2e run
  ```

  アプリを探索テストする場合は以下を実行する。

  ```bash
  npx e2e explore "Explore checkout like a first-time buyer and report anything off"
  ```

## **6. 特徴・強み (Pros)**

* **「AIの柔軟性」と「コードの厳密性・低コスト」の両立**: ステップ単位で自然言語指示とPlaywright風の厳密なロケーターを使い分けられ、さらに成功したAI操作はキャッシュリプレイされるため、CIでの実行速度・安定性・トークンコストの課題を劇的に抑えられる。
* **コーディングエージェント・ネイティブ設計**: MCPサーバー（`e2e mcp`）、オフライン同梱ドキュメント（`node_modules/e2e/docs`）、各種AIエディタ向けスキル（`.agents/skills/e2e/`）、構造化JSONレポート（`.e2e/report.json`）を備え、人間だけでなくClaude CodeやCursorが自律的にテストを書き・直し・回す前提で最適化されている。
* **単一コードベースでのマルチプラットフォーム対応**: Web・iOS・Android・Electron・macOS/Windowsネイティブアプリをすべて同じTypeScript DSLとアサーションAPIで記述でき、チーム間の学習コストやテスト資産の分断を防げる。
* **ロックインのないオープンソースとBYOM**: Apache-2.0ライセンスで完全なコード所有権を保て、クラウドSaaSへのテスト資産ロックインがない。AIモデルもAPIキー、既存サブスク（ChatGPT、GitHub Copilot、Claude Code等）、ローカルLLMから自由に選択でき、トークンへの上乗せ課金もない。

## **7. 弱み・注意点 (Cons)**

* **エコシステムの成熟度と実験的機能**: 2026年10月にOSS公開されたばかりの新しいフレームワークであり、コンポーネント単体テスト（Cypress Component Testing相当）には非対応であるほか、`@e2e-dev/desktop`や`@e2e-dev/electron`は実験的（experimental）ステータスとして破壊的変更の可能性が明記されている。
* **実行環境のバージョン要件**: 最新のNode.js（24.8+または22.22.3+）を要求し、Windows環境ではネイティブ動作ではなくWSL環境が必要となるため、レガシーなCI環境や開発端末では事前整備が必要になる。
* **日本語対応の状況**: 公式ドキュメントは日本語を含む14言語に対応し、プロンプトやテスト指示文に日本語を使用することも可能だが、CLIの出力メッセージ、エラーログ、および公式コミュニティ・エンタープライズ問い合わせ窓口は英語中心となっている。
* **HTMLレポートの標準同梱なし**: 標準出力はターミナルレポート・JSON（`.e2e/report.json`）・JUnit XMLであり、リッチなHTMLレポートを閲覧するには別途HTMLレポータープラグインの導入が必要となる。

## **8. 料金プラン**

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **OSSフレームワーク（セルフホスト）** | 無料 (Apache-2.0) | 全コア機能（Web/Mobile/Desktop/Electronテスト、キャッシュリプレイ、`e2e explore`、`e2e mcp`）をローカルや自社CIで無制限に利用可能。AIステップ利用時は各自のモデルAPIキーやサブスクリプション費用のみ発生。 |
| **Enterprise / 導入・移行支援** | 要問い合わせ（個別見積） | 既存テストスイート（Playwright/Cypress/TesterArmy等）からの移行支援、技術スタックに合わせたカスタムビルド、CI組み込みやチーム向けトレーニング・ロールアウト支援を提供（[enterprise](https://e2e.com/enterprise)）。 |

* **課金体系**: フレームワーク自体は完全無料（OSS）であり、e2e Inc.によるトークン上乗せ課金は一切ない。ホスト型クラウドブラウザ/デバイスを利用する場合は、外部連携プロバイダー（BrowserStack、TestMu AI、E2B、KERNEL、Limrun等）の契約に従う。
* **無料トライアル**: OSSのため期間制限なく無料で利用可能。

## **9. 導入実績・事例**

* **公開導入事例と利用状況**: 2026年10月のOSS公開から1ヶ月でnpmダウンロード数150万回超（日次約10万ダウンロード）、GitHubスター14,900超、外部コントリビューター60名以上を獲得しており、急速に採用が拡大している。特定のエンタープライズ導入企業名の公開事例は現時点で限定的だが、公式リポジトリやパートナー連携を通じて以下の実践例・エコシステム事例が公開されている。
* **導入事例・連携エコシステム**:
  * **Expo（React Native）**: Expo SimulatorsおよびExpo Workflowsと連携し、Linux CIランナーからPRごとにiOS/Android/WebのE2Eテストを自動実行する公式サンプル（`expo/examples/tree/master/with-e2e`）を提供。
  * **E2B / KERNEL / TestMu AI / Codemagic**: クラウドサンドボックス（E2B）でのAndroid並列テストや、TestMu AIの50,000台以上の実機デバイス群、CodemagicでのFlutterアプリリリースゲートなど、クラウドCI/デバイス基盤との公式統合事例が多数公開されている。
  * **個人・スタートアップ開発**: Next.js、Vite、Stripe決済、Clerk認証、RevenueCatアプリ内課金などの結合テストをClaude CodeやCursorと組み合わせて自動化する事例が技術ブログ等で報告されている。
* **対象業界**: Web SaaS、モバイルアプリ開発（React Native / Expo / Flutter / SwiftUI / Kotlin Multiplatform）、およびAIコーディング支援を積極導入しているスタートアップ〜モダン開発組織。

## **10. サポート体制**

* **ドキュメント**: 公式ドキュメント（[https://e2e.com/docs/ja](https://e2e.com/docs/ja)）が非常に充実しており、日本語を含む14言語に対応。すべてのページが`.md`サフィックスや`llms.txt`でMarkdown取得可能なほか、npmパッケージ内の`node_modules/e2e/docs/`にもオフライン同梱されている。
* **コミュニティ**: GitHub Issues/Discussions（[e2e-inc/e2e](https://github.com/e2e-inc/e2e)）および公式Discordサーバー（[https://tester.army/discord](https://tester.army/discord)）が活発に運営されている。
* **公式サポート**: エンタープライズ向けの移行支援・トレーニング・カスタム構築は公式サイトのお問い合わせフォーム（[https://e2e.com/enterprise](https://e2e.com/enterprise)）から英語で受け付けている。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API / SDK**: TypeScript/JavaScript向けのテストランナーAPI（`e2e`）に加え、テストランナーなしでブラウザ・モバイル・デスクトップをスクリプト制御できるプログラマティックAPI（`@e2e-dev/core`）、およびカスタムAIエージェント連携用の`defineTool()` API・JSON-RPCエンジンプロトコルを公開している。
* **外部サービス連携**:
  * **AIモデル/エージェント**: Vercel AI Gateway、OpenAI、Anthropic、Google、OpenRouter、Ollama、ChatGPT Plus/Pro、GitHub Copilot、Claude Code、Codex、Cursor、Devin、Antigravity
  * **CI/CD**: GitHub Actions、Vercel Previews（Deployment Checks）、GitLab CI/CD、Expo Workflows、Bitrise、Codemagic、Norrix
  * **クラウドブラウザ・実機デバイス・サンドボックス**: BrowserStack、TestMu AI、E2B（`@e2e-dev/e2b`）、KERNEL、Limrun（`@e2e-dev/limrun`）、Notte、Lightpanda、smol machines
  * **テスト対象連携サンプル**: Stripe、PayPal、Paddle、RevenueCat、Clerk

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Next.js / Vite / Astro / Angular (Web)** | ◎ | `@e2e-dev/web`でPlaywright Coreと同等の安定動作。devサーバー自動起動やVercel Previews連携も公式提供。 | Node.js 24.8+（または22.22.3+）が必要。 |
| **React Native / Expo** | ◎ | 創業者がRNコアコントリビューターでありファーストクラスサポート。Web・iOS・Androidを単一テストで網羅可能。 | モバイルローカル実行にはXcodeまたはAndroid SDKが必要。 |
| **Flutter / SwiftUI / Jetpack Compose** | ◯ | `@e2e-dev/mobile`と公式テンプレート（`with-flutter`等）により実機・シミュレータで高精度に動作。 | Flutter等は`testID`/セマンティクスラベルの適切な付与が推奨される。 |
| **Electron / macOS・Windowsデスクトップ** | △ | `@e2e-dev/electron`や`@e2e-dev/desktop`によりアクセシビリティツリー経由で高速テスト可能。 | 両エンジンとも実験的（experimental）であり、破壊的変更やOS権限設定が必要。 |
| **Python / Go / Ruby等のバックエンド主導アプリ** | ◯ | テスト記述はTypeScriptだが、URL指定で任意のWebアプリやHTTP API（`request`フィクスチャ）を検証可能。 | TypeScript/Node.js実行環境のセットアップが別途必要。 |

## **12. セキュリティとコンプライアンス**

* **認証**: OAuth/ログインフローを`test.setup`で一度実行してセッションを保存・再利用する仕組みを備える。`credentials`設定ではパスワードを`process.env`や関数（Vault等からの動的取得）で渡し、モデルへのプロンプトやログには`<secret:name>`として秘匿される。
* **データ管理**: OSSとしてローカルおよび自社CI上で完結して動作する設計であり、キャッシュ（`.e2e/cache/`）やトレース（`.e2e/`）はユーザー環境内に保存される。セッション保存ファイルはメモリ上の一時鍵で暗号化され、テスト終了時に削除される。また、ナビゲーション先のURLスキーム制限（`http:`/`https:`/`about:blank`以外は`POLICY_DENIED`）、プロジェクトルート外ファイルアップロードの拒否、セキュア入力欄のスクリーンショット黒塗りマスキングがランナーレベルで強制されている。
* **準拠規格**: 公式サイトではSOC2やISO27001等の第三者認証取得に関する記載は公開されていない。商用・エンタープライズ導入時のセキュリティ要件については個別問い合わせが必要。なお、フレームワーク自体はApache-2.0ライセンスのOSSであり、利用するLLMプロバイダーのセキュリティ基準（ZDR等）に依存する。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 専用のGUI管理画面ではなく、開発者になじみ深いCLI（`npx e2e run` / `explore`）とコードベース（TypeScript）を中心としたUXを採用している。ターミナル出力はステップごとのAIトークン消費量・キャッシュヒット数（replayed / handed off / missed）が視認性高く表示され、失敗時はスクリーンショット・トレース・動画を確認できる。また、`e2e mcp`を通じてClaude CodeやCursor上から対話的に操作・テスト作成できるため、コーディングエージェント併用時の体験が極めてスムーズである。
* **学習コスト**: Playwrightの`page`/`locator`/`expect`に慣れた開発者であれば、ほぼそのままの感覚で即座に習得できる。自然言語ステップ（`agent.act`）のみを使う場合はセレクタ知識すら不要であり、公式の日本語ドキュメントや`npx e2e init`ウィザード、エージェントスキル（`SKILL.md`）により初期導入のハードルは非常に低い。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **「ゴールはAI、検証はコード」のハイブリッド構成**: `agent.act()`でユーザー意図に沿った操作を行い、テスト末尾では必ず`expect(screen...)`や`expect(browser).toHaveURL()`等の決定論的アサーションを置いてキャッシュ保存を確定させる。
  * **動的値の`unique()`ラップと`--strict-cache`のCI活用**: タイムスタンプや動的生成IDを`unique()`でラップしてキャッシュミスを防ぎ、CIでは`.e2e/cache/`をコミットした上で`npx e2e run --strict-cache`を実行してトークン消費ゼロ・高速・決定論的なリリースゲートを構築する。
  * **`e2e mcp`を用いたコーディングエージェント駆動開発**: AIエディタにセレクタを推測させるのではなく、`e2e mcp`で実アプリを開かせてライブ確認しながら正確なテストコードを書かせる。
* **陥りやすい罠 (Antipatterns)**:
  * **アサーションなしの`agent.act()`連発**: 検証ステップが後に続かない場合、ランナーが操作の正しさを確定できずリプレイキャッシュが保存されない（`unconfirmed`扱いとなり毎回AIモデルが呼ばれてしまう）。
  * **テスト全体への過度なAI依存**: すべての判定を`agent.assert()`に任せると実行毎のLLMコスト・レイテンシが増加するため、数値や文言の厳密なチェックは必ず`expect()`に委ねる。
  * **生パスワードのハードコードや`run_code`の無制限承認**: 認証情報は必ず`credentials`と`Secret`ハンドル経由で渡し、信頼できないコードベースでMCPの`run_code`を自動承認しないよう注意する。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: Reddit、Y Combinator（Launch / HN）、GitHub（`e2e-inc/e2e`）、Zenn等の開発者コミュニティ（注: 2026年10月公開の新規OSSツールのため、G2・Capterra・ITreviewには現時点でレビューの登録なし）
* **総合評価**: 第三者レビューサイトでのスコア算出はまだないものの、GitHubスター14,900超・月間npmダウンロード150万回超と開発者コミュニティから極めて高い支持と注目を集めている。
* **ポジティブな評価**:
  * 「Playwrightとほぼ同じ書き心地でありながら、壊れやすいセレクタ部分を`agent.act()`に任せられ、しかも初回検証後はキャッシュでLLMコストがかからず高速にリプレイされる点が画期的」（Reddit / 開発者コミュニティより要約）
  * 「WebだけでなくiOS・Androidの個人開発アプリや課金導線（Paywall）まで同じTypeScriptテストで検証でき、日本語指示や日本語ドキュメントが整っているのが実用的」（Zenn技術記事より要約）
  * 「`npx e2e mcp`をClaude CodeやCursorに繋ぐだけで、エージェントが自分で画面を見てテストを書きデバッグまで完結できる」（Y Combinator / Xコミュニティより要約）
* **ネガティブな評価 / 改善要望**:
  * 「2026年10月公開の新しいツールであるため、既存の大規模Playwright資産からの移行や実運用での長期的な安定性はまだ検証途上」（開発者コミュニティより要約）
  * 「デスクトップ版やElectron版はまだ実験的（experimental）であり、破壊的変更への追従やOS権限設定に注意が必要」（公式ドキュメント・コミュニティ議論より要約）
  * 「Node.js 24.8+（または22.22.3+）やWindowsでのWSL必須など、動作環境要件がやや厳しめ」（コミュニティフィードバックより要約）
* **特徴的なユースケース**:
  * コーディングエージェント（Claude Code等）に新機能実装を任せた後、PR作成前に`e2e explore`で並列バグバッシュ（`bug-bash`）を実行させ、見つかった不具合の再現テストを自動生成させて修正させる「ソフトウェア検証工場」としての活用。

## **16. 直近半年のアップデート情報**

* **2026-12-08**: 公式ブログにて「Verification Engineering」の概念と`e2e`によるAIコーディング時代のテスト自動化手法を公開。
* **2026-12-03**: AIモデルがE2Eテストを正確に遂行・判定できるかを33ケース（合成アプリ＋OSS実アプリ）で測定するベンチマークスイート「[e2e bench](https://github.com/e2e-inc/e2e-bench)」を公開。
* **2026-12-02**: `e2e@0.26.1`およびネイティブmacOS/Windowsアプリをアクセシビリティツリー経由で駆動する実験的エンジン`@e2e-dev/desktop@0.1.1`をリリース（XCUITest/Appium比約4倍高速なバックグラウンドテストを実現）。
* **2026-11-30**: `e2e@0.26.0`およびElectronアプリ向け実験的エンジン`@e2e-dev/electron@0.1.1`をリリース。否定マッチャー（`.not`）の高速化やデバイス・デスクトップでの`getByText`精度改善を実施。
* **2026-11-25**: `e2e@0.25.0`をリリースするとともに、JSON-RPCエンジンプロトコルを含むクロスプラットフォームアーキテクチャの詳細解説を公開。
* **2026-11-05**: `e2e@0.23`をリリース。Claude Codeサブスクリプションでのエージェント実行（`@e2e-dev/acp`）、BrowserStack実機連携、`e2e doctor`コマンド、MCP経由のテスト実行を追加。
* **2026-11-03**: TesterArmyから「e2e」へのリブランディングと、Credo Ventures・Point Nine・KAYA等からの800万ドル（シードラウンド）資金調達を発表。
* **2026-10-01**: TypeScript製ハイブリッドE2Eテストフレームワーク`e2e`をApache-2.0ライセンスでオープンソース公開。

(出典: [GitHub Releases (e2e-inc/e2e)](https://github.com/e2e-inc/e2e/releases) / [e2e 公式ブログ](https://e2e.com/blog))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | e2e | Playwright | Cypress | Playwright Test Agents | MagicPod |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **基本機能** | 決定論的コードテスト | ◎<br><small>Playwright互換API</small> | ◎<br><small>業界標準・高速安定</small> | ◎<br><small>直感的なJS/TS API</small> | ◯<br><small>Playwrightコードを生成</small> | △<br><small>ノーコード主体</small> |
| **AI機能** | 自然言語ステップ・AI自律操作 | ◎<br><small>agent.act / explore内蔵</small> | ×<br><small>非対応（別途拡張要）</small> | ×<br><small>非対応（一部AI補助のみ）</small> | ◎<br><small>Planner/Generator/Healer</small> | ◯<br><small>AI自己修復・支援</small> |
| **コスト/速度** | AIキャッシュリプレイ（ゼロトークンCI） | ◎<br><small>成功手順を自動キャッシュ</small> | -<br><small>AI不使用のため該当なし</small> | -<br><small>AI不使用のため該当なし</small> | △<br><small>生成後の実行は無料だが修復時はLLM要</small> | ◯<br><small>SaaS定額プラン内</small> |
| **対応基盤** | Web・モバイル・デスクトップ横断 | ◎<br><small>単一APIで5基盤対応</small> | △<br><small>Web中心（Android実験的）</small> | ×<br><small>Web専用</small> | △<br><small>Web中心</small> | ◎<br><small>Web・iOS・Android対応</small> |
| **エージェント連携** | コーディングエージェント / MCP連携 | ◎<br><small>e2e mcp・スキル標準搭載</small> | ◯<br><small>Playwright MCPで別提供</small> | △<br><small>外部連携が必要</small> | ◎<br><small>VS Code / Claude Code統合</small> | ×<br><small>非対応</small> |
| **導入形態** | OSS・ローカル完結実行 | ◎<br><small>Apache-2.0完全OSS</small> | ◎<br><small>Apache-2.0完全OSS</small> | ◯<br><small>MIT（Cloudは有料）</small> | ◎<br><small>Playwright v1.56+同梱</small> | ×<br><small>商用クラウドSaaS</small> |
| **日本語対応** | 日本語UI・サポート | △<br><small>ドキュメントは日本語対応</small> | △<br><small>一部翻訳・コミュニティ中心</small> | △<br><small>英語中心</small> | △<br><small>英語中心</small> | ◎<br><small>国産SaaS・手厚い日本語支援</small> |

### **17.2 詳細比較**

* **vs Playwright / Playwright Test Agents**:
  * **Playwright**はWeb E2Eのデファクトスタンダードであり、コンポーネントテストやHTMLレポートの成熟度では依然として優位に立つ。一方、**e2e**はWebエンジン内部でPlaywright Coreを活用しつつ、モバイル（iOS/Android）やネイティブデスクトップまで同一APIに統合している点と、`agent.act()`＋キャッシュリプレイを実行時ランナーに組み込んでいる点が大きく異なる。**Playwright Test Agents**は事前にテストコードをAI生成・修復するアプローチであるのに対し、e2eは実行時のハイブリッドステップと`e2e explore`による探索・再現テスト生成の両方をサポートする。
* **vs Cypress**:
  * **Cypress**はブラウザ内で動作する優れたデバッグ体験（Time Travel）とコンポーネントテスト機能を持つが、Webブラウザ専用であり、クロスドメインやネイティブモバイルアプリのテストには対応しない。e2eはコンポーネントテスト機能を持たない代わりに、実アプリのE2EをWeb・モバイル・デスクトップ横断で検証でき、AIエージェント連携を前提とした設計になっている。
* **vs MagicPod / Autify（商用ノーコードAIテストSaaS）**:
  * **MagicPod**や**Autify**は非エンジニアでもGUIからテストを作成・管理でき、日本語サポートやマネージド実行環境が充実している。対して**e2e**はテストコードをリポジトリ内にTypeScriptとして保持する「開発者・コーディングエージェント向け」のOSSフレームワークであり、クラウドSaaSへのベンダーロックインを避けつつ、Claude CodeやCursorと連携してコードベースと一体でテストを運用したいチームに適している。

## **18. まとめ・推奨**

* **総合評価**: e2eは、従来の「コードによる決定論的E2Eテスト」と「AIエージェントによる自然言語自律テスト」のトレードオフを、ハイブリッド実行とリプレイキャッシュによって見事に解消した画期的なフレームワークである。
* **向いているユーザー**:
  * Claude Code、Cursor、CodexなどのAIコーディングエージェントを活用し、実装からE2E検証までを高速なフィードバックループで回したい開発チーム。
  * React Native（Expo）やFlutterなど、WebとiOS/Androidの両方を単一のテストコードベースで効率よく検証したいチーム。
  * 商用SaaSへのテスト資産ロックインや毎回のLLM API課金を避けつつ、CIで高速・安定したE2Eリリースゲートを構築したい組織。
* **向いていないユーザー**:
  * プログラミングを行わずGUIのみでテストを作成・運用したい非エンジニア中心のQAチーム（MagicPodやAutify等のノーコードSaaSが適する）。
  * コンポーネント単体テストや、成熟した標準HTMLレポート・枯れたエコシステムのみを求める保守的なプロジェクト（PlaywrightやCypressが適する）。
* **導入推奨度**: **高**（特にモダンなWeb・モバイル開発チームおよびAI駆動開発を導入している現場において、既存のPlaywright資産と並行して段階導入する価値が非常に高い）。
