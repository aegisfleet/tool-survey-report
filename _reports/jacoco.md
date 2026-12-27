---
title: JaCoCo 調査レポート
tool_name: JaCoCo
tool_reading: ジャココ
category: テストフレームワーク/ライブラリ
developer: Mountainminds GmbH & Co. KG and Contributors
official_site: https://www.jacoco.org/jacoco/
date: '2025-10-22'
last_updated: '2026-12-27'
tags:
  - CI/CD
  - Java
  - オープンソース
  - テスト自動化
  - 開発者ツール
description: Java VMベースの環境でコードカバレッジ分析を行うためのオープンソースライブラリ。ビルドツールやCI/CDパイプラインとの連携が容易。
quick_summary:
  has_free_plan: true
  is_oss: true
  starting_price: 無料
  target_users:
    - Java開発者
    - QAエンジニア
  latest_highlight: 2026年10月にJava 27の公式サポート・Java 28の実験的サポート・ASM 9.11.1更新を含むv0.8.16をリリース
  update_frequency: 中
evaluation:
  score: 87
  base_score: 70
  plus_points:
    - point: 10
      reason: Javaにおけるコードカバレッジツールのデファクトスタンダードであり、エコシステムが成熟している
    - point: 5
      reason: 軽量でパフォーマンスへの影響が少なく、主要なビルドツールとの統合が容易
    - point: 5
      reason: 活発な開発が継続されており、最新のJavaバージョンへの追従が速い
  minus_points:
    - point: -3
      reason: 公式ドキュメントが英語中心で、日本語の情報が限定的
  summary: Javaにおけるコードカバレッジ測定の標準ツールであり、CI/CD連携に不可欠だが、日本語情報の少なさが課題。
links:
  github: https://github.com/jacoco/jacoco
  deepwiki: https://deepwiki.com/jacoco/jacoco
  documentation: https://www.jacoco.org/jacoco/trunk/doc/index.html
relationships:
  related_tools:
    - SonarQube
    - JUnit
    - SonarQube Cloud
---

# **JaCoCo 調査レポート**

## **1. 基本情報**

* **ツール名**: JaCoCo (Java Code Coverage)
* **ツールの読み方**: ジャココ
* **開発元**: Mountainminds GmbH & Co. KG and Contributors
* **公式サイト**: [https://www.jacoco.org/jacoco/](https://www.jacoco.org/jacoco/)
* **関連リンク**:
  * GitHub: [https://github.com/jacoco/jacoco](https://github.com/jacoco/jacoco)
  * ドキュメント: [https://www.jacoco.org/jacoco/trunk/doc/index.html](https://www.jacoco.org/jacoco/trunk/doc/index.html)
  * 変更履歴: [https://www.jacoco.org/jacoco/trunk/doc/changes.html](https://www.jacoco.org/jacoco/trunk/doc/changes.html)
* **カテゴリ**: テストフレームワーク/ライブラリ
* **概要**: JaCoCoは、Java VMベースの環境におけるコードカバレッジ分析の標準技術を提供することを目的とした、無料のオープンソースライブラリです。様々なビルドツールやCI/CDパイプラインと統合しやすいように、軽量かつ柔軟に設計されています。

## **2. 目的と主な利用シーン**

* **解決する課題**: Javaアプリケーションのテストカバレッジを測定・可視化し、テストが不十分なコードを特定することで、ソフトウェアの品質向上を支援します。
* **想定利用者**: Javaデベロッパー、QAエンジニア、DevOpsエンジニア
* **利用シーン**:
  * ユニットテストや結合テストにおけるテスト網羅率の計測
  * CI/CDパイプラインに組み込み、コード品質基準の自動チェック
  * レガシーコードのリファクタリングにおけるテストの網羅性確認
  * カバレッジレポート（HTML, XML, CSV）の生成と分析

### **2.1 代表的な利用フロー**

```mermaid
swimlane-beta TB
  subgraph Developer["開発者・QA"]
    A["テスト・ビルドを実行"]
    F["レポート・品質ゲートを確認"]
  end
  subgraph BuildTool["Maven・Gradle"]
    B["Javaエージェントを設定"]
    E["レポート生成タスクを実行"]
  end
  subgraph JVM["JVM・JaCoCoエージェント"]
    C["クラスロード時にプローブ挿入"]
    D["実行データを .exec に記録"]
  end
  subgraph QualityGate["CI/CD・SonarQube"]
    G["XMLレポートを取込・可視化"]
  end
  A --> B
  B --> C
  C --> D
  D --> E
  E --> G
  G --> F
```

* **代表的な流れ**: 開発者やCIがビルドツール経由でテストを実行すると、JaCoCoエージェントがJVM上のバイトコードにプローブを動的挿入して実行データ（`*.exec`）を記録します。テスト終了後に生成されたレポートをSonarQube等の品質管理基盤へ連携し、カバレッジ結果と品質ゲートを確認します。

## **3. 主要機能**

* **カバレッジ分析**: 命令（C0）、分岐（C1）、行、メソッド、型、サイクロマティック複雑度の各指標でカバレッジを分析します。
* **Javaバイトコード計測**: ソースファイルがなくても、コンパイルされたJavaバイトコードを直接計測できます（ASMベース、v0.8.16時点でASM 9.11.1に対応）。
* **オンザフライ計測**: Javaエージェントを利用し、アプリケーション実行時に動的にバイトコードを計測（オンザフライ・インストルメンテーション）します。v0.8.16からは、JDK 9（JEP 261）で導入されたプラットフォームクラスローダーが読み込むクラスの計測に `inclbootstrapclasses=true` オプションが必須となっています。
* **多様なJVM言語サポート**: Javaだけでなく、Kotlin、Groovy、Scalaなど他のJVM言語にも対応しています。
* **コンパイラ生成コードのフィルタリング**: Kotlinの `when` 式・`JvmStatic`・`@JvmExposeBoxed`・インターフェース互換メソッドや、`javac` が生成する `switch` 関連バイトコードなどをレポート生成時に自動除外し、ノイズの少ない計測を実現します。
* **多様なレポート形式と高速I/O**: 人間が読みやすいHTML形式のほか、他のツールと連携しやすいXMLやCSV形式のレポートを生成できます。v0.8.15以降、`BufferedOutputStream` / `BufferedInputStream` によるソケット・ファイルI/Oの最適化が導入されています。
* **ビルドツール連携**: Maven、Gradle、Ant用のプラグインが公式に提供されており、ビルドプロセスに容易に組み込めます。

## **4. 動作原理・システム構成**

* **アーキテクチャ**: JVMローカル実行型のバイトコード計測ライブラリおよびJavaエージェント（クライアント・サーバーやクラウドSaaSではなく、テスト実行プロセス内で完結する軽量構成）。
* **主要コンポーネントとデータフロー**:
  * **エージェント層（`org.jacoco.agent`）**: JVM起動時に `-javaagent` としてロードされ、`java.lang.instrument` APIとASMを通じてクラスロード時にバイトコードへプローブ（実行記録フラグ）を動的挿入します。
  * **実行データ層（`*.exec` / TCP）**: テスト実行中のプローブ通過状態をメモリに保持し、終了時または任意タイミングでバイナリ形式（`*.exec`）へ書き出します。`tcpclient` / `tcpserver` モードでソケット経由の送受信も可能です。
  * **解析・フィルタ層（`org.jacoco.core`）**: 実行データと元の `.class` ファイル（および任意のソースファイル）を突合し、Kotlinや `javac` の合成コードフィルタを適用してカバレッジ指標を集計します。
  * **レポート出力層（`org.jacoco.report`）**: 集計結果をHTML・XML・CSV形式へ整形して出力し、CI/CDやSonarQube、SonarQube Cloudなどの外部ツールへ引き渡します。

```mermaid
flowchart TD
  subgraph TestRuntime["テスト実行環境 (JVM)"]
    Agent["JaCoCo Javaエージェント (org.jacoco.agent)"]
    ASM["ASMバイトコード変換・プローブ挿入"]
    Tests["JUnit等のテスト実行"]
    ExecStore["実行データ出力 (jacoco.exec / TCP)"]
    Agent --> ASM
    ASM --> Tests
    Tests --> ExecStore
  end
  subgraph Inputs["解析入力"]
    Classes["コンパイル済み .class ファイル"]
    Sources["ソースコード (任意)"]
  end
  subgraph Analyzer["解析・レポート生成 (Maven・Gradle・CLI)"]
    Core["コア解析エンジン (org.jacoco.core)"]
    Filter["バイトコードフィルタ (Kotlin・javac対応)"]
    Report["レポートフォーマッタ (org.jacoco.report)"]
    Core --> Filter
    Filter --> Report
  end
  subgraph Outputs["出力・外部連携"]
    HTML["HTMLレポート (ブラウザ閲覧)"]
    XMLCSV["XML・CSVレポート"]
    External["CI/CD・SonarQube・SonarQube Cloud"]
    XMLCSV --> External
  end
  ExecStore --> Core
  Classes --> Core
  Sources --> Core
  Report --> HTML
  Report --> XMLCSV
```

* **特筆すべき要素技術**:
  * **ASMバイトコード操作ライブラリ**: クラスファイルの解析とプローブ挿入を担う中核技術。v0.8.16でASM 9.11.1へ更新され、Java 27（公式）およびJava 28（実験的）に対応しています。
  * **オンザフライ／オフライン・インストルメンテーション**: 通常のJavaエージェント方式に加え、エージェントを使用できない環境向けに事前変換（オフライン方式）もサポートします。
  * **SMAP解析とバッファードI/O**: Kotlinソースマッピング（SMAP）をクラスあたり1回のみ解析する最適化や、実行データ書き出し・読み込み時のバッファリングにより、大規模プロジェクトでのオーバーヘッドを低減しています。

## **5. 開始手順・セットアップ**

* **前提条件**:
  * Java Runtime Environment (JRE) 5以上（最新Javaバージョンはv0.8.16時点でJava 27公式対応・Java 28実験的対応）
  * Maven, Gradle, Ant などのビルドツール（推奨）
  * アカウント登録は不要
* **インストール/導入 (Mavenの場合)**:
  `pom.xml` にプラグイン定義を追加します。

  ```xml
  <plugin>
      <groupId>org.jacoco</groupId>
      <artifactId>jacoco-maven-plugin</artifactId>
      <version>0.8.16</version>
      <executions>
          <execution>
              <goals>
                  <goal>prepare-agent</goal>
              </goals>
          </execution>
          <execution>
              <id>report</id>
              <phase>test</phase>
              <goals>
                  <goal>report</goal>
              </goals>
          </execution>
      </executions>
  </plugin>
  ```

* **初期設定**:
  * 基本的な利用であれば、上記のようなプラグイン設定のみで動作します。
  * Gradleの場合は `plugins` ブロックに `id("jacoco")` を追加することで標準統合されます。
  * プラットフォームクラスローダーが読み込むクラス（JDK 9 / JEP 261以降）を計測対象に含める場合は、エージェントオプションに `inclbootstrapclasses=true` を指定してください。
* **クイックスタート**:
  * Mavenコマンドを実行してテストとカバレッジ計測を行います。

  ```bash
  mvn clean test
  # target/site/jacoco/index.html にレポートが生成されます
  ```

## **6. 特徴・強み (Pros)**

* **デファクトスタンダード**: Javaコミュニティで最も広く利用されているカバレッジ測定ツールであり、豊富な知見や連携ツールが存在します。
* **軽量・高性能**: 実行時のオーバーヘッドが最小限に抑えられており、大規模プロジェクトでもパフォーマンスへの影響が少ないです。
* **簡単な統合**: 主要なビルドツールやCI/CDサーバーとの統合が非常に容易です。
* **活発な開発**: コミュニティによる開発が活発で、最新のJavaバージョン（Java 27公式、Java 28実験的、SnapshotでJava 29実験的）にも迅速に対応しています。
* **豊富なドキュメント**: 公式サイトに詳細なドキュメントやAPIリファレンスが整備されています。

## **7. 弱み・注意点 (Cons)**

* **日本語情報の不足**: 公式ドキュメントは英語が中心であり、日本語の情報は限定的です。
* **高度な設定の複雑さ**: 特定のフレームワークや複雑なクラスローダー環境下で利用する場合、Javaバイトコードやエージェントオプション（`inclbootstrapclasses` 等）に関する知識が必要になることがあります。
* **レポートのカスタマイズ性**: 生成されるHTMLレポートのデザインやレイアウトのカスタマイズ性は高くありません。
* **Kotlin固有の挙動差**: コンパイラ生成コードのフィルタリングは継続的に改善されていますが、Kotlin専用に設計されたKoverと比較すると手動除外設定が必要になるケースがあります。

## **8. 料金プラン**

JaCoCoはEclipse Public Licenseの下で配布されている無料のオープンソースソフトウェアです。

| プラン名 | 料金 | 主な特徴 |
|---|---|---|
| **オープンソース** | 無料 | 全ての機能を無償で利用可能。商用利用も可。 |

* **課金体系**: なし
* **無料トライアル**: なし (常に無料)

## **9. 導入実績・事例**

* **導入企業**: オープンソースであるため特定の導入企業リストは公開されていませんが、世界中の個人開発者から大企業まで、規模を問わず多くのJavaプロジェクトで広く利用されています。
* **導入事例**: Spring、Hibernateなどの著名なオープンソースフレームワークや、多くの企業で事実上の標準コードカバレッジツールとして採用されています。
* **対象業界**: ソフトウェア、ITサービス、金融、製造など、Javaが利用されるあらゆる業界。

## **10. サポート体制**

* **ドキュメント**: 公式サイトに包括的なドキュメント、FAQ、変更履歴（`changes.html`）、APIドキュメントが整備されています。
* **コミュニティ**: GitHubのIssueトラッカーや、Google Group、Stack Overflowなどのコミュニティで活発な議論や情報交換が行われています。
* **公式サポート**: 商用の公式サポートは提供されていません。サポートはコミュニティベースとなります。

## **11. エコシステムと連携**

### **11.1 API・外部サービス連携**

* **API**: JaCoCoは、他のツールにカバレッジ分析機能を組み込むための詳細なJava API（`ExecDumpClient` など）を提供しています。
* **外部サービス連携**:
  * **ビルドツール**: Maven, Gradle, Ant
  * **CI/CDツール**: Jenkins, GitLab CI, GitHub Actions, CircleCI など
  * **静的解析・品質管理ツール**: SonarQube, SonarQube Cloud, Codecov など

### **11.2 技術スタックとの相性**

| 技術スタック | 相性 | メリット・推奨理由 | 懸念点・注意点 |
|:---|:---:|:---|:---|
| **Java (Maven/Gradle)** | ◎ | 公式プラグインにより設定が極めて容易 | 特になし |
| **Kotlin** | ◯ | バイトコードレベルで対応しており、`when` 式や `JvmStatic` 等のフィルタ改善が継続中 | インライン関数や一部合成コードではKoverに比べ設定に工夫が必要な場合がある |
| **Scala** | ◯ | バイトコード経由で計測可能 | コンパイラが生成する合成コードがカバレッジに含まれる場合がある |
| **Android** | ◯ | Gradleプラグイン経由で利用可能 | ビルドフレーバーごとの設定が必要になる場合がある |

## **12. セキュリティとコンプライアンス**

* **認証**: ツール自体の性質上、認証機能はありません。
* **データ管理**: JaCoCoはローカル環境で実行され、カバレッジデータ（`*.exec`ファイル）もローカルに保存されます。外部にデータを送信することはありません。
* **準拠規格**: JaCoCoはコードを計測する開発者ツールであり、セキュリティやコンプライアンスに関する認証は直接の対象外です。ライセンスはEclipse Public Licenseです。

## **13. 操作性 (UI/UX) と学習コスト**

* **UI/UX**: 生成されるHTMLレポートは、パッケージ、クラス、メソッド、行単位でのカバレッジ状況が赤・黄・緑で色分け表示され、直感的に理解しやすいです。
* **学習コスト**: MavenやGradleとの基本的な連携は、公式ドキュメントに従えば数行の設定で完了するため、学習コストは低いです。ただし、内部構造の理解や高度な設定には専門知識が求められます。

## **14. ベストプラクティス**

* **効果的な活用法 (Modern Practices)**:
  * **CIパイプラインへの統合**: すべてのプルリクエストでテストとカバレッジ計測を自動実行し、品質低下を防ぐ。
  * **差分カバレッジの重視**: 全体のカバレッジ率だけでなく、変更されたコードに対するカバレッジ（Pull Request Coverage）を重視し、新規コードの品質を担保する。
  * **最新バージョンへの追従**: JavaやKotlinのコンパイラ更新に合わせてJaCoCoも更新し、合成コードフィルタやASM互換性の恩恵を受ける。
* **陥りやすい罠 (Antipatterns)**:
  * **カバレッジ100%の自己目的化**: 数値目標のみを追い求め、意味のないテストを作成することは避けるべきです。
  * **生成コードの計測**: 自動生成されたコード（LombokやMapStructなど）をカバレッジ計測対象に含めると、本来注力すべきビジネスロジックのカバレッジが見えにくくなります。適切な除外設定が必要です。
  * **ソケット通信での未バッファ読み込み**: `tcpclient`/`tcpserver` 連携を独自実装する場合、v0.8.15以降は `BufferedInputStream` を使用しないと性能改善の恩恵を十分に得られない点に注意が必要です。

## **15. ユーザーの声（レビュー分析）**

* **調査対象**: GitHub, Stack Overflow, Maven Repository
* **総合評価**: Javaコミュニティで広く受け入れられており、コードカバレッジツールのデファクトスタンダードとして高い評価を得ています。
* **ポジティブな評価**:
  * 「設定が非常に簡単で、CI/CDパイプラインにすぐに組み込めた」
  * 「軽量で、ビルドやテスト実行時のパフォーマンスへの影響がほとんどない」
  * 「HTMLレポートが視覚的に分かりやすく、テストが不足している箇所をすぐに見つけられる」
* **ネガティブな評価 / 改善要望**:
  * 「Lombokなど、特定のライブラリやバイトコード生成ツールと併用した際に、カバレッジが不正確に計測されることがある」
  * 「設定が複雑になった場合のエラーメッセージが分かりにくいことがある」
  * 「分岐カバレッジ（C1）の計測ロジックが、特にKotlinで直感と異なる場合がある」
* **特徴的なユースケース**:
  * CIサーバーで`*.exec`ファイルをアーティファクトとして保存し、開発者がローカル環境でその結果をインポートしてカバレッジを再現・分析する。

## **16. 直近半年のアップデート情報**

* **2026-12-22**: Snapshot Build `0.8.17.202612220754` を公開（開発中）。Java 29クラスファイルの実験的サポート、レポートフォーマッタの性能改善、Kotlin 2.5.0の網羅的 `when` 式・文のバイトコードフィルタリング追加、`jacoco-maven-plugin` の `maven-reporting-api 4.0.0` への更新によるレガシー `org.codehaus.doxia.sink.Sink` 依存の除去。
* **2026-10-24**: v0.8.16をリリース。Java 27の公式サポート、Java 28クラスファイルの実験的サポート、JDK 9（JEP 261）で導入されたプラットフォームクラスローダーのクラス計測時に `inclbootstrapclasses=true` エージェントオプションを必須化する仕様変更、ASM 9.11.1への依存関係更新。
* **2026-06-04**: v0.8.15をリリース。Java 26の公式サポート、Java 27の実験的サポート、Kotlinコンパイラ生成バイトコード（インターフェース互換メソッド、`JvmExposeBoxed`、`JvmStatic`、`when` 式）および `javac` 24〜26の `switch` 式・文のフィルタリング改善、SMAP解析の高速化、`tcpclient`/`tcpserver` やファイル出力の `BufferedOutputStream`/`BufferedInputStream` 対応、ASM 9.10.1への依存関係更新。
* **2025-10-11**: v0.8.14をリリース。Java 25の公式サポートや、Kotlinコンパイラが生成する様々なバイトコードのフィルタリングを改善（デフォルト引数、エルビス演算子、suspend関数など）。

(出典: [JaCoCo GitHub Releases](https://github.com/jacoco/jacoco/releases) / [JaCoCo Change History](https://www.jacoco.org/jacoco/trunk/doc/changes.html))

## **17. 類似ツールとの比較**

### **17.1 機能比較表 (星取表)**

| 機能カテゴリ | 機能項目 | JaCoCo | Kotlin Kover | Cobertura | Clover |
|:---:|:---|:---:|:---:|:---:|:---:|
| **基本機能** | カバレッジ計測 | ◎<br><small>Java/JVM標準</small> | ◎<br><small>Kotlin/JVM特化</small> | ◯<br><small>旧世代標準</small> | ◎<br><small>詳細分析</small> |
| **言語対応** | 最新Java追従 | ◎<br><small>Java 27公式対応</small> | ◯<br><small>JVMターゲット対応</small> | ×<br><small>開発停滞</small> | △<br><small>更新限定的</small> |
| **言語対応** | Kotlin親和性 | ◯<br><small>フィルタ継続改善</small> | ◎<br><small>ネイティブ最適化</small> | ×<br><small>非対応</small> | △<br><small>Java中心</small> |
| **運用性** | マルチモジュール集計 | ◯<br><small>追加設定で対応</small> | ◎<br><small>標準DSLで簡潔</small> | △<br><small>設定煩雑</small> | ◯<br><small>対応</small> |
| **非機能要件** | 日本語対応 | △<br><small>英語のみ</small> | △<br><small>英語のみ</small> | △<br><small>英語のみ</small> | ◯<br><small>代理店あり</small> |

### **17.2 詳細比較**

| ツール名 | 特徴 | 強み | 弱み | 選択肢となるケース |
|---|---|---|---|---|
| **JaCoCo** | **Javaカバレッジ測定のデファクトスタンダード。** 軽量でビルドツールとの連携が容易。 | 活発な開発、最新Javaへの迅速な追従、豊富なCI/CD連携先、コミュニティの大きさ。 | レポートのカスタマイズ性が低い。 | **Javaプロジェクト全般**やJava/Kotlin混在環境で、無料で高機能なカバレッジツールを求める場合。 |
| **Kotlin Kover** | JetBrains公式のKotlin向けコードカバレッジツール。 | Kotlin DSL対応のGradle/Mavenプラグイン、マルチモジュール集計の容易さ、Kotlinイディオムの高精度な除外。 | Java単体プロジェクトや既存JaCoCo連携基盤からの移行メリットは限定的。 | 新規のKotlin（JVM、Android、KMP）プロジェクトで少ない設定コストを重視する場合。 |
| **Cobertura** | かつて広く利用されていたOSSツール。 | XMLベースのレポートは人間が読みやすい。 | 開発が長期間停滞しており、最新のJavaバージョンに未対応。 | レガシープロジェクトのメンテナンスで、置き換えが困難な場合。 |
| **Clover** | Atlassian社が開発する商用ツール（後にOpenCloverとして公開）。 | 高機能で詳細なレポート（テストごとのカバレッジなど）を生成可能。IDE連携も強力。 | 最新Javaへの追従やサポート体制に制約がある。 | 既存のClover資産やテスト単位カバレッジ機能を継続利用したい場合。 |

## **18. 総評**

* **総合的な評価**:
  * JaCoCoは、Javaプロジェクトにおけるコードカバレッジ測定のための非常に優れたツールです。軽量、高機能、そして活発なコミュニティに支えられており、v0.8.16でのJava 27公式対応・Java 28実験的対応やバッファードI/O最適化など継続的な進化も続いています。
* **推奨されるチームやプロジェクト**:
  * Javaを使用するすべての開発チームやプロジェクトに推奨できます。特に、品質保証の自動化を目指すCI/CD環境（SonarQubeやSonarQube Cloud連携を含む）では標準的な選択肢となります。
* **選択時のポイント**:
  * Java中心またはJava/Kotlin混在のプロジェクトで、無料で信頼性の高いコードカバレッジツールを求めている場合に最適です。一方、Kotlin専用の新規プロジェクト（AndroidやKMP含む）ではKotlin Koverも有力な比較対象となります。
