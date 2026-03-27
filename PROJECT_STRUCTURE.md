# プロジェクト構成ガイド

## 概要

Snowflake上でdbtを使ってDL→DWH→DMのデータパイプラインを構築するプロジェクト。
販管費・間接費推移データをBI/Cortex Analyst向けに加工・公開する。

---

## データフロー

```
Snowflake生データ（DL層）
  DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL  ← 管理単位明細PL（162行）
        ↓ stg_mngr_unit_detail_pl（クレンジング）
DWH層（intermediate）SC_DW_BU
  int_sga_unpivot         ← 販管費・間接費を科目別縦持ちに変換（00001〜20001）
  int_pl_unpivot          ← 売上・原価・粗利・利益を科目別縦持ちに変換（30001〜40002）
  int_customer_txn_trend  ← 顧客別取引推移
  int_year_sect           ← 年度×部門マスタ生成
  int_ym                  ← 年月マスタ生成
        ↓
DM層（marts）SC_DM_BU  ← BI / Cortex Analyst 公開対象
  DM_SALES_MNGR_INDIRECT_TRANSITION       ← 販管費・間接費推移ファクト（縦持ち・ITEMIZE_CDキー）
  DM_PL_TRANSITION                         ← P&L推移ファクト（売上/原価/粗利/営業利益）
  DM_CUSTOMER_TXN                          ← 顧客別取引推移（143行）
  TM_BUDGET_ITEMIZE                        ← 販管費・間接費科目マスタ（33行）
  TM_PL_ITEMIZE                            ← P&L科目マスタ（9行）
  DM_TM_YEAR_SECT                          ← 年度×部門マスタ（6行）
  DM_TM_YM                                 ← 年月マスタ（18行）
  DM_TM_REPORT_DISPLAY                     ← レポート更新日時（2行）
```

---

## フォルダ構成

### `models/staging/`

| ファイル | 役割 |
|---------|------|
| `stg_mngr_unit_detail_pl.sql` | DL層の生データをクレンジング。DEL_FLG='0'でフィルタ、NULL安全処理、CHARGE_YM形式チェック |
| `sources.yml` | ソーステーブル定義（DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL）とnot_nullテスト |

**出力スキーマ**: SC_DW_BU（ビュー）

---

### `models/intermediate/`

| ファイル | 役割 | 集計粒度 |
|---------|------|---------|
| `int_sga_unpivot.sql` | 販管費・間接費を縦持ちに変換（UNION ALL）。ITEMIZE_CD 00001〜20001 | 計上年月 × 計上部門 × 科目コード |
| `int_pl_unpivot.sql` | P&L（売上・原価・粗利・営業利益）を縦持ちに変換。ITEMIZE_CD 30001〜40002 | 計上年月 × 計上部門 × P&L科目コード |
| `int_customer_txn_trend.sql` | 顧客別・取引形態別の売上推移 | 計上年月 × 販売先企業 × 取引形態 |
| `int_year_sect.sql` | YEAR_SECT_DISPLAY_CD（会計年度-部門コード）を生成 | 年度 × 部門（一意） |
| `int_ym.sql` | 年月マスタ生成（YM, ACCOUNTING_YEAR, HALF/QUARTER/MONTHなど） | 年月（一意） |
| `schema.yml` | intermediateモデルのnot_nullテスト定義 | - |

**出力スキーマ**: SC_DW_BU（テーブル）

---

### `models/marts/`

| ファイル | Snowflakeテーブル名 | 内容 |
|---------|------------------|------|
| `dm_sales_mngr_indirect_transition.sql` | DM_SALES_MNGR_INDIRECT_TRANSITION | 販管費・間接費推移ファクト。YM × YEAR_SECT_DISPLAY_CD × ITEMIZE_CDのキー構造。LAST_YEAR_RESULTS_AMT（前年同月）をLAGで計算 |
| `dm_pl_transition.sql` | DM_PL_TRANSITION | P&L推移ファクト。YM × YEAR_SECT_DISPLAY_CD × PL_ITEMIZE_CDのキー構造。売上/原価/粗利/営業利益をLAGで前年比較 |
| `dm_customer_txn.sql` | DM_CUSTOMER_TXN | 顧客別取引別売上推移。Power BI / Cortex Analyst公開対象 |
| `dm_tm_year_sect.sql` | DM_TM_YEAR_SECT | 年度×部門マスタ。BI側でスライサーに使用 |
| `dm_tm_ym.sql` | DM_TM_YM | 年月マスタ。半期/四半期/月のラベル含む |
| `dm_tm_report_display.sql` | DM_TM_REPORT_DISPLAY | レポート更新日時マスタ（SGA_RPT, TXN_RPT） |
| `schema.yml` | - | martsモデルのnot_nullテスト定義 |

**出力スキーマ**: SC_DM_BU（テーブル）

---

### `seeds/`

| ファイル | Snowflakeテーブル名 | 内容 |
|---------|------------------|------|
| `tm_budget_itemize.csv` | TM_BUDGET_ITEMIZE | 販管費・間接費の科目マスタ（33行）。SALES_MNGR_INDIRECT_ITEMIZE_CD（00001〜20001）と科目名・区分・表示順 |
| `tm_pl_itemize.csv` | TM_PL_ITEMIZE | P&L科目マスタ（9行）。PL_ITEMIZE_CD（30001〜40002）と科目名・区分・表示順 |

**出力スキーマ**: SC_DM_BU

---

### `macros/`

| ファイル | 役割 |
|---------|------|
| `generate_schema_name.sql` | dbtがカスタムスキーマ名にターゲットスキーマを prefix するデフォルト動作を無効化。`SC_DW_BU` や `SC_DM_BU` をそのまま使う |

---

### `scripts/`

| ファイル | 役割 |
|---------|------|
| `setup_dl_with_data.py` | DL層テーブル（TT_MNGR_UNIT_DETAIL_PL）をDROP→CREATE→INSERT。162行のサンプルデータを生成（18ヶ月 × 3部門 × 3管理単位）。P&Lの数値整合性（売上−原価=粗利 等）を担保して挿入 |
| `setup_snowflake.sql` | Snowflake初期環境構築SQL（DB/スキーマ/ウェアハウス/ロール/権限の作成） |
| `evaluate_cortex.py` | Cortex Analystのセマンティックモデル評価スクリプト |

---

### `semantic_model/`

| ファイル | 役割 |
|---------|------|
| `dm_sga.yaml` | Snowflake Cortex Analyst向けセマンティックモデル定義。DM層テーブルのカラムの意味・メトリクス・ディメンションを定義 |

---

### `dbt_ai_definitoin/`

| ファイル/フォルダ | 役割 |
|---------|------|
| `requirement_code.md` | DL層のDDL定義（TT_MNGR_UNIT_DETAIL_PL 全カラム）とDM層のCortex Analystセマンティックモデル仕様。このプロジェクトの設計原本 |
| `requirements.md` | 要件定義書（概要・目的・データフロー図） |
| `diagrams/mmd/` | Mermaid形式のフロー図ソース（.mmdファイル） |
| `diagrams/png/` | Mermaid→PNG変換済み図（requirements_01〜04.png） |
| `image/` | スクリーンショット等の参考画像 |

---

### 設定ファイル

| ファイル | 役割 |
|---------|------|
| `dbt_project.yml` | dbtプロジェクト設定。モデル・seedのスキーマとmaterializationを定義 |
| `profiles.yml` | Snowflake接続設定。環境変数（SNOWFLAKE_ACCOUNT等）から読み込み |
| `.env.example` | 必要な環境変数のサンプル |
| `.github/workflows/dbt_ci.yml` | CI: PRごとにdbt run + dbt test を実行 |
| `.github/workflows/dbt_deploy.yml` | CD: mainマージ時にdbt run を本番実行 |
| `.github/workflows/cortex_eval.yml` | Cortex Analystのセマンティックモデル評価CI |

---

## Snowflake リソース

| リソース | 名前 | 用途 |
|---------|------|------|
| データベース | DB_DW_A001 | 全層のデータ格納 |
| スキーマ（DL/DWH） | SC_DW_BU | 生データ・中間テーブル |
| スキーマ（DM） | SC_DM_BU | BI公開テーブル |
| ウェアハウス | DBT_CI_WH | dbt実行用（CI） |
| ウェアハウス | DBT_PROD_WH | 本番実行用 |
| ロール | DBT_CI_ROLE | dbt実行権限（SELECT/CREATE TABLE等） |

---

## dbt テスト（16件 全PASS）

| テスト対象 | テスト内容 |
|-----------|----------|
| source: TT_MNGR_UNIT_DETAIL_PL | CHARGE_YM, CHARGE_YMD, DU_DATA_REG_DATETIME の not_null |
| int_customer_txn_trend | CHARGE_YM, SALES_OPPONENT_COMPANY_CD, TRANSACTION_VARIATION_DIV の not_null |
| dm_customer_txn | CHARGE_YM, SALES_OPPONENT_COMPANY_CD の not_null |
