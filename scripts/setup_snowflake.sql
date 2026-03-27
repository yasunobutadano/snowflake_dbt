-- Snowflake 初期セットアップ SQL
-- 本番環境で一度だけ実行する（SECURITYADMINまたはSYSADMINロールで実行）

-- ========================================
-- スキーマ作成
-- ========================================
CREATE SCHEMA IF NOT EXISTS DB_DW_A001.SC_DW_BU;   -- DWH層（ソース＋中間モデル）
CREATE SCHEMA IF NOT EXISTS DB_DW_A001.SC_DM_BU;   -- DM層（BI公開用）
CREATE SCHEMA IF NOT EXISTS DB_DW_A001.SC_EVAL;    -- 評価用スキーマ
CREATE SCHEMA IF NOT EXISTS DB_DW_A001.SC_SECURITY; -- セキュリティ管理

-- ========================================
-- Warehouse 作成
-- ========================================
CREATE WAREHOUSE IF NOT EXISTS DBT_CI_WH
  WAREHOUSE_SIZE = 'X-SMALL'
  AUTO_SUSPEND = 60
  AUTO_RESUME = TRUE;

CREATE WAREHOUSE IF NOT EXISTS DBT_PROD_WH
  WAREHOUSE_SIZE = 'SMALL'
  AUTO_SUSPEND = 120
  AUTO_RESUME = TRUE;

-- ========================================
-- ロール作成
-- ========================================
CREATE ROLE IF NOT EXISTS DBT_CI_ROLE;
CREATE ROLE IF NOT EXISTS DBT_PROD_ROLE;
CREATE ROLE IF NOT EXISTS ANALYST_ADMIN;     -- 全部署データ参照可

-- ========================================
-- CI ロール権限
-- ========================================
GRANT USAGE ON WAREHOUSE DBT_CI_WH TO ROLE DBT_CI_ROLE;
GRANT USAGE ON DATABASE DB_DW_A001 TO ROLE DBT_CI_ROLE;
GRANT USAGE ON SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_CI_ROLE;
GRANT SELECT ON ALL TABLES IN SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_CI_ROLE;
GRANT CREATE TABLE ON SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_CI_ROLE;
GRANT CREATE VIEW ON SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_CI_ROLE;
GRANT USAGE ON SCHEMA DB_DW_A001.SC_DM_BU TO ROLE DBT_CI_ROLE;
GRANT CREATE TABLE ON SCHEMA DB_DW_A001.SC_DM_BU TO ROLE DBT_CI_ROLE;
GRANT CREATE VIEW ON SCHEMA DB_DW_A001.SC_DM_BU TO ROLE DBT_CI_ROLE;
GRANT CREATE SCHEMA ON DATABASE DB_DW_A001 TO ROLE DBT_CI_ROLE;  -- PR用一時スキーマ

-- ========================================
-- 本番ロール権限
-- ========================================
GRANT USAGE ON WAREHOUSE DBT_PROD_WH TO ROLE DBT_PROD_ROLE;
GRANT USAGE ON DATABASE DB_DW_A001 TO ROLE DBT_PROD_ROLE;
GRANT USAGE ON SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_PROD_ROLE;
GRANT SELECT ON ALL TABLES IN SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_PROD_ROLE;
GRANT ALL ON SCHEMA DB_DW_A001.SC_DW_BU TO ROLE DBT_PROD_ROLE;
GRANT ALL ON SCHEMA DB_DW_A001.SC_DM_BU TO ROLE DBT_PROD_ROLE;

-- ========================================
-- セキュリティ: ユーザー×部署アクセス管理テーブル
-- ========================================
CREATE TABLE IF NOT EXISTS DB_DW_A001.SC_SECURITY.USER_SECT_ACCESS (
    login_name              VARCHAR NOT NULL,
    accessible_sect_cd      VARCHAR NOT NULL,  -- CHARGE_SECT_DISPLAY_CD と対応
    granted_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
    granted_by              VARCHAR
);

-- ========================================
-- 行アクセスポリシー（計上部門コード単位）
-- ========================================
CREATE OR REPLACE ROW ACCESS POLICY DB_DW_A001.SC_SECURITY.rap_sect_filter
  AS (charge_sect_display_cd VARCHAR) RETURNS BOOLEAN ->
    -- 管理者ロールは全部署参照可
    IS_ROLE_IN_SESSION('ANALYST_ADMIN')
    OR
    -- 一般ユーザーは自部署コードのみ
    charge_sect_display_cd IN (
        SELECT accessible_sect_cd
        FROM DB_DW_A001.SC_SECURITY.USER_SECT_ACCESS
        WHERE login_name = CURRENT_USER()
    );

-- ========================================
-- 行アクセスポリシーの適用（dbtデプロイ後に実行）
-- ========================================
-- ALTER TABLE DB_DW_A001.SC_DM_BU.DM_SGA
--   ADD ROW ACCESS POLICY DB_DW_A001.SC_SECURITY.rap_sect_filter
--   ON (CHARGE_SECT_DISPLAY_CD);

-- ALTER TABLE DB_DW_A001.SC_DM_BU.DM_CUSTOMER_TXN
--   ADD ROW ACCESS POLICY DB_DW_A001.SC_SECURITY.rap_sect_filter
--   ON (CHARGE_SECT_DISPLAY_CD);

-- ========================================
-- ゴールデンQAセット（Cortex評価用）
-- ========================================
CREATE TABLE IF NOT EXISTS DB_DW_A001.SC_EVAL.GOLDEN_QA_SET (
    id                    NUMBER AUTOINCREMENT PRIMARY KEY,
    question              VARCHAR NOT NULL,
    expected_sql          VARCHAR NOT NULL,
    expected_result_hash  VARCHAR NOT NULL,
    category              VARCHAR NOT NULL,
    version               VARCHAR DEFAULT '1.0',
    created_at            TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

-- ========================================
-- セマンティックモデル用ステージ
-- ========================================
CREATE STAGE IF NOT EXISTS DB_DW_A001.SC_DW_BU.SEMANTIC_MODELS;
