---
title: JUnit 調査レポート
tool_name: JUnit
tool_reading: ジェイユニット
category: テストフレームワーク/ライブラリ
developer: JUnit Team
official_site: https://junit.org/
date: '2025-10-22'
last_updated: '2027-01-02'
tags:
  - Java
  - オープンソース
  - テスト自動化
  - 開発者ツール
description: Javaエコシステムにおけるユニットテストのデファクトスタンダード。最新のJUnit 6.1ではJava 17以降をベースとし、組み込み拡張や並列実行の改善など堅牢で柔軟なテスト自動化基盤を提供。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Java開発者
    - QAエンジニア
  latest_highlight: 2026年11月にJUnit 5.14.5（保守版）および6.2.0-M1（プレビュー版）を公開。安定版最新はGraalVM 25互換性を回復したJUnit 6.1.3（2026年8月）。
  update_frequency: 高
evaluation:
  score: 90
  base_score: 70
  plus_points:
    - point: 10
      reason: Java開発における圧倒的なシェアとデファクトスタンダードとしての信頼性
    - point: 5
      reason: 主要なIDE、ビルドツール、CI/CD環境と完全に統合されている
    - point: 5
      reason: 活発な開発が続いており、最新のJavaバージョンへの対応が早い
  minus_points: []
  summary: Javaプロジェクトにおいてテストを行う場合、まず最初に選択すべき必須のフレームワーク。
links:
  github: https://github.com/junit-team/junit-framework
  deepwiki: https://deepwiki.com/junit-team/junit-framework
  documentation: https://docs.junit.org/
relationships:
  children:
    - Database Rider
  related_tools:
    - Eclipse IDE
    - JaCoCo
    - Spring Boot
    - Allure Report
    - PyTest
    - Selenium
---

# **JUnit 調査レポート**

## **1. 基本情報**

* **ツール名**: JUnit
* **ツールの読み方**: ジェイユニット
* **開発元**: JUnit Team
* **公式サイト**: [https://junit.org/](https://junit.org/)
* **関連リンク**:
  * GitHub: [https://github.com/junit-team/junit-framework](https://github.com/junit-team/junit-framework)
  * DeepWiki: [https://deepwiki.com/junit-team/junit-framework](https://deepwiki.com/junit-team/junit-framework)
  * ドキュメント: [https://docs.junit.org/](https://docs.junit.org/)
* **カテゴリ**: テストフレームワーク/ライブラリ
* **概要**: Javaプログラミング言語で単体テスト（ユニットテスト）を記述・実行するためのオープンソースフレームワーク。Java開発におけるテストのデファクトスタンダードとして広く利用されており、JUnit Platformを中心としたモジュラーなアーキテクチャにより、高い拡張性と柔軟性を提供します。現在の最新安定版は **JUnit 6.1.3**（Java 17以降・Kotlin 2.2以降必須）であり、Platform・Jupiter・Vintageのバージョン番号が統一されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: Javaアプリケーションの品質保証。コードの変更が既存機能に悪影響を与えていないか（リグレッション）を自動的に検知し、バグの早期発見を支援します。
* **想定利用者**: Java / Kotlinを使用するすべてのソフトウェア開発者、品質保証（QA）エンジニア。
* **利用シーン**:
  * **単体テスト**: メソッドやクラス単位での動作検証。
  * **テスト駆動開発 (TDD)**: 実装前にテストコードを記述する開発フローの実践。
  * **CI/CDパイプライン**: ビルドプロセスにテスト実行を組み込み、継続的な品質チェックを行う。
  * **統合テスト・アーキテクチャ検証**: Spring Boot TestやArchUnitなどと組み合わせたコンポーネント間テストや規約チェック。

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Developer["開発者"]
    A["テストコード作成 (@Test 等)"]
    F["テスト結果・レポートを確認"]
  end
  subgraph BuildTool["ビルドツール・IDE"]
    B["テスト実行をトリガー"]
    E["JUnit XML / HTML レポート出力"]
  end
  subgraph JUnitPlatform["JUnit Platform・Engine"]
    C["テスト検出・実行計画を作成"]
    D["TestEngine でテストを並列・順次実行"]
  end
  subgraph CI["CI/CD環境"]
    G["自動ビルドでテスト・品質ゲート判定"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  D --> G
```

* **代表的な流れ**: 開発者がIDEやリポジトリ上に作成したテストコードをMaven・Gradle等のビルドツールやIDEから起動すると、JUnit Platformが対象テストを検出・実行計画化して各 `TestEngine` で実行し、結果レポートを開発者やCI/CD環境の品質ゲートへ返却します。

## **3. 主要機能**

* **JUnit Platform**: テストフレームワークをJVM上で起動するための基盤。IDEやビルドツールとのインターフェースを提供し、異なるテストエンジン（Jupiter、Vintage、Spockなど）を統一的に扱います。
* **JUnit Jupiter**: 新しいプログラミングモデルと拡張モデルを提供するテストエンジン。`@Test`、`@BeforeEach`、`@DisplayName` などのアノテーションや、ラムダ式を活用したアサーション、Kotlin `suspend` 関数のテストに対応しています。
* **JUnit Vintage**: JUnit 3およびJUnit 4ベースのテストを実行するためのエンジン。既存テスト資産を移行する過渡期のブリッジとして利用されます（JUnit 6.0以降、正式に非推奨扱い）。
* **拡張モデル (Extension Model) と組み込み拡張**: テストのライフサイクルに介入し、条件付き実行やパラメータ注入、例外処理などをカスタマイズ可能。JUnit 6.1からは `@DefaultLocale`、`@DefaultTimeZone`、システムプロパティのクリア・設定・復元を行う組み込み拡張も提供されています。
* **パラメーター化テスト**: `@ParameterizedTest` により、単一のテストロジックに対して複数の入力データセットを適用して検証できます。JUnit 6.0以降はFastCSVベースとなり、`@CsvSource` / `@CsvFileSource` の処理が高速化・厳格化されています。
* **並列実行・キャンセル制御・メモリ最適化**: 並列テスト実行に対応し、`CancellationToken` APIによる実行キャンセルや `ConsoleLauncher` の `--fail-fast` モードを備えています。JUnit 6.1では新しい並列テストエグゼキューター実装と、大規模テストスイート向けの実験的メモリクリーンアップモード（エンジン単位の除外設定対応）が追加されました。
* **コンパクトソースファイル対応 (`org.junit.start`)**: JUnit 6.1で追加されたモジュールで、Javaのコンパクトソースファイル等から最小構成でテストを記述・実行できます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: JVM上で動作するローカル／CI実行型のモジュラープラグインアーキテクチャ。テスト起動基盤（Platform）、テスト記述・実行エンジン（Jupiter / Vintage / サードパーティ）、ビルドツール／IDE連携レイヤーが明確に分離されています。
* **主要コンポーネントとデータフロー**:
  * ビルドツール（Maven Surefire/Failsafe 3.0.0以降、Gradle）やIDE、`ConsoleLauncher` が `Launcher` APIを通じて `JUnit Platform` を呼び出します。
  * `JUnit Platform` はJava SPI（`ServiceLoader`）で登録された各 `TestEngine` を検出し、テストディスカバリーを実行して階層的な `TestDescriptor` ツリーを構築します。
  * 実行フェーズでは、`NamespacedHierarchicalStore` でライフサイクルごとの状態を管理しつつテストを実行し、`TestExecutionListener` を介して成功・失敗・スキップやJFR（Java Flight Recorder）イベントをリアルタイムに通知・出力します。

```mermaid
flowchart TB
  subgraph Client_Layer["起動レイヤー (IDE・ビルドツール)"]
    IDE["IntelliJ IDEA / Eclipse / VS Code"]
    Build["Maven / Gradle / ConsoleLauncher"]
  end
  subgraph Platform_Layer["JUnit Platform 基盤"]
    Launcher["Launcher API・ディスカバリー"]
    Store["NamespacedHierarchicalStore (状態管理)"]
    JFR["Java Flight Recorder (JFR) 統合"]
  end
  subgraph Engine_Layer["TestEngine レイヤー"]
    Jupiter["JUnit Jupiter Engine"]
    Vintage["JUnit Vintage Engine (非推奨)"]
    ThirdParty["サードパーティ Engine (Spock 等)"]
  end
  subgraph Report_Layer["出力・連携レイヤー"]
    Listener["TestExecutionListener"]
    Report["XML / HTML / Allure Report"]
  end
  IDE --> Launcher
  Build --> Launcher
  Launcher -->|"テスト検出・実行計画"| Jupiter
  Launcher -->|"互換実行"| Vintage
  Launcher -->|"SPI経由"| ThirdParty
  Jupiter --> Store
  Jupiter --> Listener
  Vintage --> Listener
  ThirdParty --> Listener
  Launcher --> JFR
  Listener --> Report
```

* **特筆すべき要素技術**:
  * **Java SPI (`ServiceLoader`)**: 新しいテストエンジンや拡張機能をクラスパス追加だけで動的検出するプラグイン仕組み。
  * **Null安全性 (JSpecify)**: JUnit 6.0以降、全モジュールでJSpecifyアノテーションを採用し、静的解析やIDE支援の精度を向上。
  * **JFR統合とGraalVM対応**: 旧 `junit-platform-jfr` を `junit-platform-launcher` に統合。さらに6.1.3では `junit-platform-engine` に到達性メタデータを提供し、GraalVM 25との互換性を確保しています。
  * **FastCSV**: CSVデータソース解析の内部ライブラリとして採用。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Java 17以上（JUnit 6系）、Kotlin利用時はKotlin 2.2以上
  * Maven（Surefire / Failsafe 3.0.0以降）または Gradle などのビルドツール
  * アカウント登録は不要
* **インストール/導入**:
  Maven (`pom.xml`):

  ```xml
  <dependency>
      <groupId>org.junit.jupiter</groupId>
      <artifactId>junit-jupiter</artifactId>
      <version>6.1.3</version>
      <scope>test</scope>
  </dependency>
  ```

  Gradle (`build.gradle`):

  ```groovy
  testImplementation 'org.junit.jupiter:junit-jupiter:6.1.3'
  test {
      useJUnitPlatform()
  }
  ```

* **初期設定**: 特になし。依存関係を追加するだけで利用可能（並列実行やメモリクリーンアップモードを利用する場合は `junit-platform.properties` 等で設定）。
* **クイックスタート**:

  ```java
  import org.junit.jupiter.api.Test;
  import static org.junit.jupiter.api.Assertions.assertEquals;

  class CalculatorTest {
      @Test
      void addition() {
          assertEquals(2, 1 + 1);
      }
  }
  ```

## **6. 特徴・強み (Pros)**

* **圧倒的なエコシステム**: Java開発の標準ツールであるため、ドキュメント、ライブラリ、IDEのサポートが非常に充実しています。困った際に解決策が見つからないことはほぼありません。
* **モジュラーなアーキテクチャ**: プラットフォームとテストエンジンが分離されているため、サードパーティ製のテストフレームワーク（Spock、Cucumberなど）もJUnit Platform上で動作し、IDEやビルドツールのサポートを享受できます。
* **強力な拡張性と統一されたバージョニング**: JUnit 6ではPlatform・Jupiter・Vintageのバージョン番号が統一され、依存関係管理が簡潔になりました。組み込み拡張の拡充により、ロケールやシステムプロパティ制御などのボイラープレートも削減できます。

## **7. 弱み・注意点 (Cons)**

* **モッキング機能の不在**: JUnit自体はテストランナーとアサーションに特化しており、モックオブジェクトの作成機能はありません。Mockitoなどの外部ライブラリと組み合わせて使用するのが一般的です。
* **バージョン移行のコスト**: JUnit 4から5/6への移行では、アノテーション名やパッケージ構成が変更されています。`junit-vintage-engine` で互換性は保てますが非推奨扱いであり、さらにJUnit 6ではJava 17未満・旧Maven Surefire環境はサポート外です。
* **学習曲線の存在**: 基本的な利用は簡単ですが、拡張モデルや高度なパラメーター化テスト、並列実行制御を使いこなすには、アノテーションの仕様やライフサイクルの深い理解が必要です。
* **日本語対応の状況**: 公式ドキュメントやリリースノートは英語のみです。ただし、日本国内でも長年普及しているため、日本語の技術記事・書籍・Q&Aは非常に豊富です。

## **8. 料金プラン**

JUnitはEclipse Public License 2.0の下で配布されているオープンソースソフトウェアであり、無償で利用できます。

| プラン名 | 料金 | 主な特徴 |
|---------|------|---------|
| **オープンソース** | 無料 | 全機能を利用可能。商用利用可。 |

* **課金体系**: なし
* **無料トライアル**: なし

## **9. 導入実績・事例**

* **導入企業**: Google、Amazon、Netflixなど、Javaを採用しているほぼすべての大手テック企業。
* **導入事例**: Spring FrameworkやHibernateなどの主要なOSSライブラリのテストもJUnitで記述されており、Javaエコシステムの品質基盤となっています。
* **対象業界**: 金融、通信、Webサービス、エンタープライズシステムなど全業界。

## **10. サポート体制**

* **ドキュメント**: [User Guide](https://docs.junit.org/)が非常に充実しており、詳細な仕様や移行ガイド、リリースノートが網羅されています。
* **コミュニティ**: Stack Overflowには数多くのQ&Aが存在し、GitHub DiscussionsやIssueトラッカーも活発です。
* **公式サポート**: 商用サポートはありませんが、コミュニティベースでのサポートが得られます。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: `TestEngine` API、`Launcher` API、`CancellationToken` APIなどが公開されており、独自のテストフレームワークや実行ツールを開発可能です。また、JUnit 6.2.0-M1からはIDE向けの設定パラメータの機械可読ドキュメント化も進んでいます。
* **外部サービス連携**:
  * **IDE**: IntelliJ IDEA、Eclipse IDE、Visual Studio Code
  * **CI/CD**: Jenkins、GitHub Actions、GitLab CI
  * **ビルドツール**: Maven、Gradle
  * **レポート / カバレッジ**: Allure Report、JaCoCo、Gradle Build Scan

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Java (17+)** | ◎ | 言語標準のツールであり、最新Java（JDK 26〜28条件Enum等）への対応も早い | JUnit 6系ではJava 17未満は非対応 |
| **Spring Boot** | ◎ | `spring-boot-starter-test` に標準で含まれ、強力な統合テスト機能を提供 | Spring Boot側が管理するJUnitバージョンとの整合に注意 |
| **Kotlin (2.2+)** | ◎ | `suspend` 関数の直接テストやJSpecifyによるNull安全性連携に対応 | JUnit 6系ではKotlin 2.2以上が前提 |
| **Gradle / Maven** | ◎ | ネイティブサポートされており設定が容易 | Maven Surefire/Failsafe 3.0.0未満は非対応 |
| **GraalVM Native Image** | ◯ | 6.1.3で `junit-platform-engine` に到達性メタデータが提供され互換性回復 | 拡張ライブラリ側のメタデータ有無に留意 |

## **12. セキュリティとコンプライアンス**

* **認証**: 該当なし（ローカル／CI実行型ライブラリのため）。
* **データ管理**: テストコードおよびテストデータはユーザーのローカル環境またはCI/CD環境で管理され、外部サーバーへの送信は行われません。
* **準拠規格**: OSSライセンス（Eclipse Public License 2.0）に準拠。依存ライブラリは最小限に抑えられており、サプライチェーンリスクが低い構成です。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: コマンドラインツール（Console Launcher）もありますが、通常はIDEのテストランナーGUIを通じて操作します。結果は緑（成功）/赤（失敗）で視覚的にわかりやすく表示され、6.1以降はアサーション失敗時のスタックトレース剪定も改善されています。
* **学習コスト**: `@Test` を書くだけなら数分で習得可能です。拡張モデルや並列実行などの高度な機能を使いこなすには一定の学習が必要ですが、情報が豊富なため学習ハードルは低いです。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **パッケージプライベート**: テストクラスやメソッドに `public` を付けず、パッケージプライベートにして記述量を減らす（JUnit 5/6の推奨スタイル）。
  * **`@DisplayName` と `assertAll` の活用**: 人間が読みやすい説明文を付与し、複数アサーションをまとめて実行して一度に全エラーを確認する。
  * **組み込み拡張の活用**: 6.1以降はサードパーティ製拡張に頼らず、`@DefaultLocale`・`@DefaultTimeZone`・システムプロパティ制御などの組み込み機能を利用する。
  * **大規模スイートでの最適化**: `CancellationToken` / `--fail-fast` や並列テストエグゼキューター、実験的メモリクリーンアップモードを段階的に検証・導入する。
* **陥りやすい罠 (Antipatterns)**:
  * **テスト間の依存**: テストメソッドの実行順序に依存したテストを書く（原則としてテストは独立しているべき）。
  * **ロジックの混入**: テストコード内に複雑な条件分岐やループを含める（テスト自体がバグの温床になる）。
  * **Vintage依存の放置**: 非推奨となったJUnit Vintageを長期的に放置し、移行コストを先送りすること。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: G2、Capterra、ITreview
* **総合評価**: G2、Capterra、ITreviewにレビューの登録なし。Stack OverflowやGitHub、技術ブログ等で広く評価されている。
* **ポジティブな評価**:
  * 「JUnit 5/6のパラメータ化テストや動的テストが便利すぎる」
  * 「IDEとの統合が完璧で、デバッグがしやすい」
  * 「ドキュメントが詳しく、困ったときに解決しやすい」
* **ネガティブな評価 / 改善要望**:
  * 「JUnit 4からの移行作業が意外と大変だった（特にRule周り）」
  * 「Mockitoなどのモックライブラリとの連携設定が最初は少しわかりにくい」
  * 「JUnit 6ではJava 17必須化や旧Surefire非対応があるため、レガシー案件のアップグレードには段階的対応が必要」
* **特徴的なユースケース**:
  * ArchUnitと組み合わせてアーキテクチャの準拠チェックをユニットテストとして自動化する事例。

## **16. 直近半年のアップデート情報**

* **2026-11-27**: **JUnit 5.14.5** - Platform 1.14.5 + Jupiter 5.14.5 + Vintage 5.14.5。`NamespacedHierarchicalStore::getOrComputeIfAbsent` におけるメモリリーク修正や、並列実行時に `execute()` が例外を投げた場合でも提出済みの動的テスト完了を待機する修正を含むメンテナンスリリース。
* **2026-11-15**: **JUnit 6.2.0-M1**（プレビュー版） - Platform 6.2.0-M1 + Jupiter 6.2.0-M1 + Vintage 6.2.0-M1。IDE向け設定パラメータの機械可読ドキュメント対応、新並列テストエグゼキューターのデフォルト化、ディスカバリー時のセッションスコープストア提供、`@CsvSource.value[]` の厳格なパース、`@Suite` クラス向け `@Disabled`、Kotlinの値渡し `assertThrows` バリアントなどを追加。
* **2026-08-07**: **JUnit 6.1.3**（最新安定版） - `junit-platform-engine` に到達性メタデータ（reachability metadata）を提供し、GraalVM 25との互換性を回復。
* **2026-07-12**: **JUnit 6.1.2** - 動的テストのみを含むテストスイートで `NoTestsDiscoveredException` が発生する不具合を修正。
* **2026-06-28**: **JUnit 6.1.1** - Suite Engineのエラーログ不具合を修正し、`junit.platform.execution.memory.cleanup.engines.excluded` パラメータを追加。`@ParameterizedTest` と `@SetSystemProperty` 併用時の値復元修正および `JRE.JAVA_28` の追加を実施。
* **2026-05-19**: **JUnit 6.1.0** - Platform 6.1.0 + Jupiter 6.1.0 + Vintage 6.1.0。`@DefaultLocale` / `@DefaultTimeZone` やシステムプロパティ管理の組み込み拡張、`@TempDir` の削除失敗無視設定、`org.junit.start` モジュール、動的テスト/コンテナの実行モード設定、新しい並列テストエグゼキューター、実験的メモリクリーンアップモードなどを追加。
* **2026-04-26**: **JUnit 5.14.4** - Platform 1.14.4 + Jupiter 5.14.4 + Vintage 5.14.4。
* **2026-02-15**: **JUnit 6.0.3** - メンテナンスリリース。`NamespacedHierarchicalStore` のデッドロック修正や、`@EnabledOnJre` / `@DisabledOnJre` の不具合修正など。
* **2026-01-06**: **JUnit 6.0.2** - バグ修正とJDK 26への互換性向上を含むメンテナンスリリース。
* **2025-10-31**: **JUnit 6.0.1** - `@CsvSource` のコメント文字設定機能の追加や、Kotlinサスペンド関数テストの改善。
* **2025-09-30**: **JUnit 6.0.0** - メジャーバージョンアップ。Java 17・Kotlin 2.2が必須要件となり、JSpecifyアノテーションによるNull安全性強化、プラットフォーム・Jupiter・Vintageのバージョン番号統一、FastCSV採用、`CancellationToken` API追加、JUnit Vintageの非推奨化が行われた。

(出典: [GitHub Releases](https://github.com/junit-team/junit-framework/releases))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | JUnit (本ツール) | TestNG | Spock | PyTest |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | パラメーター化テスト | ◎<br><small>標準搭載 (FastCSV)</small> | ◎<br><small>強力なData Provider</small> | ◎<br><small>Data Tables (非常に見やすい)</small> | ◎<br><small>Fixtureと組み合わせ可</small> |
| **実行制御** | 並列実行 | ◎<br><small>6.1で新エグゼキューター導入</small> | ◎<br><small>詳細な制御が可能</small> | △<br><small>基本は順次実行</small> | ◎<br><small>xdistプラグインで容易</small> |
| **記述スタイル** | BDDサポート | △<br><small>外部拡張が必要</small> | △<br><small>標準ではない</small> | ◎<br><small>標準機能 (given/when/then)</small> | △<br><small>プラグインが必要</small> |
| **拡張性** | 組み込み拡張・フィクスチャ | ◎<br><small>ロケール/TZ/システムプロパティ対応</small> | ◯<br><small>リスナー・アノテーション豊富</small> | ◯<br><small>Groovy拡張に対応</small> | ◎<br><small>極めて強力なfixture機構</small> |
| **依存関係** | テスト間依存 | △<br><small>基本非推奨</small> | ◎<br><small>dependsOnMethods等あり</small> | ×<br><small>思想としてなし</small> | △<br><small>プラグイン等で対応</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---------|------|------|------|------------------|
| **JUnit** | Java標準のテストフレームワーク。モジュラー構成。 | 圧倒的なエコシステムとIDEサポート。6.1系で組み込み拡張や並列実行がさらに充実。 | テスト間依存などの高度なシナリオ制御はTestNGに劣る。 | Javaプロジェクトのデフォルト。特別な理由がない限りこれ。 |
| **TestNG** | JUnitより多機能で、大規模テスト向けの機能を備える。 | テストのグループ化、依存関係、並列実行の細かい制御が可能。 | JUnitほどのシェアはなく、ツール対応が遅れる場合がある。 | 複雑な統合テストシナリオや大規模なE2Eテスト管理が必要な場合。 |
| **Spock** | GroovyベースのBDDフレームワーク。非常に読みやすい。 | 自然言語に近い記述が可能。データ駆動テストが書きやすい。 | Groovyの知識が必要（JavaプロジェクトでもテストだけGroovyになる）。 | テストの可読性を最優先し、仕様書として機能させたい場合。 |
| **PyTest** | Pythonのエコシステムで最も強力なテストフレームワーク。 | シンプルな記述（assert文のみ）と強力なフィクスチャ機能。v9.1で `pytest.register_fixture()` などが追加され拡張性がさらに向上。 | Javaプロジェクトでは使用できない（Python用）。 | 言語がPythonの場合の第一選択肢。 |

## **18. 総評**

* **総合的な評価**:
  * JUnitはJavaエコシステムにおいて、単なるライブラリを超えた「インフラ」としての地位を確立しています。JUnit 6.0でのJava 17必須化・バージョン統一に続き、6.1系では組み込み拡張や新並列テストエグゼキューター、GraalVM 25対応が着実に進められており、6.2に向けた開発も活発です。
* **推奨されるチームやプロジェクト**:
  * 新規・既存を問わず、すべてのJava / Kotlinプロジェクトに推奨されます。特に標準的な構成を好むチームや、新入社員の学習コストを抑えたいチームに最適です。
* **選択時のポイント**:
  * 基本的にはJUnit（最新安定版6.1.3）を選んで間違いありません。ただし、非常に複雑な実行フロー制御が必要な結合テストではTestNG、テストコードの可読性を極限まで高めたい（そしてGroovy導入が許容される）場合はSpockが代替候補となります。
