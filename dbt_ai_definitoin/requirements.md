# AIデータ基盤 開発運用自動化（CI/CD）要件定義書

**バージョン**: 1.0
**作成日**: 2026-03-26
**対象システム**: Snowflake × dbt × GitHub Actions × Cortex Analyst

---

## 1. プロジェクト概要

Snowflake上のデータ変換（dbt）と、AIエージェントの脳となるセマンティックレイヤーを、GitHub Actionsを用いて自動管理・評価する仕組みを構築する。データ品質の担保とAI回答精度の継続的な向上を実現する。

### 1.1 システム構成要素

| レイヤー | 技術スタック | 役割 |
|---------|------------|------|
| データウェアハウス | Snowflake（AWS上） | データ保管・変換・セキュリティ |
| 変換エンジン | dbt (dbt-snowflake) | データモデリング・テスト |
| CI/CDツール | GitHub Actions | 自動化・品質ゲート |
| AI機能 | Snowflake Cortex Analyst | 自然言語→SQL生成 |
| セマンティック定義 | Snowflake Semantic Model | Cortexの意味解釈レイヤー |
| データソース | 営業系・経費系 基幹システム（2系統） | トランザクションデータ |

### 1.2 システム全体アーキテクチャ

![システム全体アーキテクチャ](diagrams/png/requirements_01.png)

---

## 2. 要件1：dbt 実行管理・CI/CD要件

**目的**: 「本番環境を壊さない」「変更点のみを高速にテストする」ための仕組みを構築する。

### 2.1 基本方針

| 方針 | 内容 |
|------|------|
| 環境分離 | PR単位でSnowflake内に一時スキーマを生成し、本番データへの影響をゼロにする |
| 変更点のみテスト | `dbt state:modified+` により差分モデルのみをビルド・テストし高速化を実現 |
| 自動品質ゲート | テスト失敗時はPRのマージをブロックする |
| 本番デプロイ制御 | mainブランチへのマージ時のみ、本番スキーマへdbt実行 |

### 2.2 GitHub Actions CI/CDワークフロー

![dbt CI/CDワークフロー](diagrams/png/requirements_02.png)

### 2.3 自動テスト仕様

| テスト種別 | dbtコマンド | チェック内容 |
|-----------|------------|------------|
| スキーマテスト | `dbt test --select <model>` | not_null / unique / accepted_values |
| データ整合性テスト | `dbt test --select <model>` | relationships（外部キー整合） |
| カスタムテスト | `dbt test --select <model>` | 業務ロジック固有のバリデーション |
| 差分ビルド | `dbt build --select state:modified+` | 変更モデルとその下流モデル |

### 2.4 環境変数・シークレット管理

```yaml
# GitHub Actions Secrets（必須設定）
SNOWFLAKE_ACCOUNT:    <アカウント識別子>
SNOWFLAKE_USER:       <CI/CD専用サービスユーザー>
SNOWFLAKE_PASSWORD:   <サービスユーザーパスワード>
SNOWFLAKE_ROLE:       DBT_CI_ROLE
SNOWFLAKE_WAREHOUSE:  DBT_CI_WH
SNOWFLAKE_DATABASE:   ANALYTICS_DB
```

---

## 3. 要件2：セマンティックレイヤー評価要件（Cortex Analyst）

**目的**: Semantic Modelの定義変更がAI回答精度に与える影響を自動検出し、劣化を防ぐ。

### 3.1 評価アーキテクチャ

![Cortex Analyst 評価システム](diagrams/png/requirements_03.png)

### 3.2 評価指標（KPI）

| 指標 | 定義 | 合格閾値 |
|------|------|---------|
| **SQL一致率** | 生成SQLが正解SQLと同一結果を返す割合 | **90%以上** |
| **構文エラー率** | 生成SQLがSnowflakeで実行エラーになる割合 | **0%**（エラー許容なし） |
| **応答率** | Cortex Analystが回答を生成できた割合 | **95%以上** |

### 3.3 ゴールデンQAセット管理

| 項目 | 設計 |
|------|------|
| 保存場所 | Snowflake: `ANALYTICS_DB.EVAL.GOLDEN_QA_SET` |
| カラム | `question` / `expected_sql` / `expected_result_hash` / `category` / `version` |
| 更新ルール | Semantic Model変更時は対応する質問セットも同一PRで更新必須 |
| 最小テスト数 | 各テーブル・ディメンション当たり最低5問 |

### 3.4 評価フローの詳細手順

```
1. PRトリガー: semantic_model.yaml の変更を検知
2. 評価スクリプト起動: evaluate_cortex.py を実行
3. QAセット取得: EVAL.GOLDEN_QA_SET から全テストケースを読み込み
4. Cortex APIへ質問送信: REST API経由でSQL生成リクエスト
5. 生成SQLを実行: Snowflakeで実行し結果ハッシュを取得
6. 正解との比較: expected_result_hash と一致判定
7. 集計・レポート生成: JSON形式で評価サマリーを出力
8. PRコメント投稿: GitHub Actions からPR番号を取得し自動投稿
9. 品質ゲート: 閾値未達の場合 exit 1 でワークフローを失敗させる
```

---

## 4. データ構造・セキュリティ要件

### 4.1 データレイヤー設計

![データレイヤー構造](diagrams/png/requirements_04.png)

### 4.2 統合層（Intermediate層）の設計原則

| 設計項目 | 内容 |
|---------|------|
| **統合キー** | 会計年度 + 管理単位コード（部署コード）でJOIN |
| **重複排除** | 組織マスターの有効期間（`valid_from` / `valid_to`）でフィルタリングし、各明細に対して唯一の組織レコードを確定 |
| **唯一の正解** | 年度別組織マスターとの結合結果は `ROW_NUMBER() OVER (PARTITION BY 明細ID ORDER BY valid_from DESC) = 1` で一意に決定 |
| **null安全** | 組織コードが存在しない明細は `UNKNOWN部署` に分類し、排除せずに保持 |

### 4.3 Snowflakeオブジェクト構成

```
ANALYTICS_DB
├── RAW                    ← DL層（基幹システムからの生データ）
│   ├── RAW_SALES_DETAIL
│   ├── RAW_EXPENSE_DETAIL
│   └── RAW_ORG_MASTER
├── INTERMEDIATE           ← dbt int_ モデル（変換途中）
│   ├── INT_SALES_UNIFIED
│   └── INT_EXPENSE_UNIFIED
├── MARTS                  ← dbt mart_ モデル（最終公開テーブル）
│   └── FACT_PL_BY_UNIT    ← 管理単位明細PL（Cortex公開対象）
├── EVAL                   ← 評価用スキーマ
│   └── GOLDEN_QA_SET
└── PR_<番号>              ← CI用一時スキーマ（PR完了後に自動削除）
```

### 4.4 セキュリティ要件：行アクセスポリシー（Row Access Policy）

**目的**: 管理単位（部署）ごとにデータアクセスを制御し、ユーザーが自部署のデータのみ参照できるようにする。

```sql
-- 行アクセスポリシーの設計
CREATE OR REPLACE ROW ACCESS POLICY rap_unit_filter
  AS (unit_code VARCHAR) RETURNS BOOLEAN ->
    -- 管理者ロールは全件参照可
    IS_ROLE_IN_SESSION('ANALYST_ADMIN')
    OR
    -- 一般ユーザーは自部署コードに一致する行のみ参照
    unit_code IN (
      SELECT accessible_unit_code
      FROM ANALYTICS_DB.SECURITY.USER_UNIT_ACCESS
      WHERE login_name = CURRENT_USER()
    );

-- ポリシーをファクトテーブルに適用
ALTER TABLE ANALYTICS_DB.MARTS.FACT_PL_BY_UNIT
  ADD ROW ACCESS POLICY rap_unit_filter ON (unit_code);
```

| 設計項目 | 内容 |
|---------|------|
| **制御単位** | 管理単位コード（部署コード）単位 |
| **アクセス管理テーブル** | `SECURITY.USER_UNIT_ACCESS`（ユーザー × 部署コード のマッピング） |
| **管理者権限** | `ANALYST_ADMIN` ロール保有者は全部署データを参照可 |
| **Cortex Analystへの適用** | セマンティックレイヤー経由のクエリにも自動適用される |
| **ポリシー変更の権限** | `SECURITYADMIN` ロールのみ変更可 |

---

## 5. GitHub Actionsワークフロー定義（概要）

### 5.1 ワークフローファイル構成

```
.github/
└── workflows/
    ├── dbt_ci.yml          ← PR時: dbt差分テスト + 一時スキーマ
    ├── dbt_deploy.yml      ← mainマージ時: 本番dbt実行
    └── cortex_eval.yml     ← Semantic Model変更時: AI評価
```

### 5.2 トリガー条件まとめ

| ワークフロー | トリガー | 対象パス |
|------------|--------|---------|
| `dbt_ci.yml` | PR作成・更新 | `models/**`, `tests/**`, `dbt_project.yml` |
| `dbt_deploy.yml` | main push | 同上 |
| `cortex_eval.yml` | PR作成・更新 | `semantic_model/**`, `*.yaml` |

---

## 6. 非機能要件

| 項目 | 要件 |
|------|------|
| **CI実行時間** | dbt差分テスト: 10分以内 / Cortex評価: 15分以内 |
| **一時スキーマ削除** | PRクローズ後、自動削除（`post` ステップで実行） |
| **Warehouse選択** | CI用: `DBT_CI_WH`（XS）/ 本番用: `DBT_PROD_WH`（S以上） |
| **コスト管理** | CI Warehouseは `AUTO_SUSPEND = 60秒` で設定 |
| **通知** | 本番デプロイ成功・失敗をSlackチャンネルへ通知 |
| **ログ保持** | GitHub Actionsログ: 30日間保持 / Snowflakeクエリ履歴: 90日間 |

---

## 7. 実装ロードマップ

| フェーズ | 内容 | 期間目安 |
|---------|------|---------|
| Phase 1 | dbt CI/CDパイプライン構築（`dbt_ci.yml` + `dbt_deploy.yml`） | 1週間 |
| Phase 2 | ゴールデンQAセット作成 + Cortex評価スクリプト実装 | 2週間 |
| Phase 3 | 行アクセスポリシー適用 + セキュリティテスト | 1週間 |
| Phase 4 | 全体統合テスト + 運用手順書作成 | 1週間 |

---

*本要件定義書は 2026-03-26 時点の要件に基づく。仕様変更時はバージョンを更新すること。*
