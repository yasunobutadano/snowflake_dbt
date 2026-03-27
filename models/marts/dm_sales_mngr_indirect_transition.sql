-- DM層: 販管費・間接費推移ファクトテーブル
-- requirement_code.md: TT_SALES_MNGR_INDIRECT_TRANSITION 準拠
-- キー: YM × YEAR_SECT_DISPLAY_CD × SALES_MNGR_INDIRECT_ITEMIZE_CD
-- 行アクセスポリシー適用対象: CHARGE_SECT_DISPLAY_CD

with unpivot as (
    select * from {{ ref('int_sga_unpivot') }}
),

with_last_year as (
    select
        *,
        LAG(AMT, 12) OVER (
            PARTITION BY CHARGE_SECT_DISPLAY_CD, ITEMIZE_CD
            ORDER BY CHARGE_YM
        ) as LAST_YEAR_AMT
    from unpivot
)

select
    CHARGE_YM                                               as YM,
    ACCOUNTING_YEAR || '-' || CHARGE_SECT_DISPLAY_CD        as YEAR_SECT_DISPLAY_CD,
    CHARGE_SECT_DISPLAY_CD,
    ITEMIZE_CD                                              as SALES_MNGR_INDIRECT_ITEMIZE_CD,
    ACCOUNTING_YEAR,
    HALF_TERM_DIV,
    HALF_TERM_DIV_NAME,
    QUARTER_TERM_DIV,
    QUARTER_TERM_DIV_NAME,
    0                                                       as BUDGET_AMT,
    COALESCE(AMT, 0)                                        as RESULTS_PROSPECTIVE_AMT,
    COALESCE(LAST_YEAR_AMT, 0)                              as LAST_YEAR_RESULTS_AMT,
    CHARGE_YM                                               as PROSPECT_CLOSE_YM,
    CHARGE_YM                                               as RESULTS_DISPLAY_MONTH,
    CURRENT_TIMESTAMP()                                     as DU_DATA_REG_DATETIME,
    CURRENT_TIMESTAMP()                                     as DU_DATA_MOD_DATETIME,
    'DBT_PIPELINE'                                          as DU_PGM_ID,
    '01'                                                    as DU_DATA_SOURCE_ID

from with_last_year
