-- DM層: P&L推移ファクトテーブル
-- キー: YM × YEAR_SECT_DISPLAY_CD × PL_ITEMIZE_CD
-- 行アクセスポリシー適用対象: CHARGE_SECT_DISPLAY_CD
-- PL_ITEMIZE_CD体系: 30001〜30007=売上/原価/粗利、40001〜40002=営業利益

with pl_unpivot as (
    select * from {{ ref('int_pl_unpivot') }}
),

with_last_year as (
    select
        *,
        LAG(AMT, 12) OVER (
            PARTITION BY CHARGE_SECT_DISPLAY_CD, ITEMIZE_CD
            ORDER BY CHARGE_YM
        ) as LAST_YEAR_AMT
    from pl_unpivot
)

select
    CHARGE_YM                                               as YM,
    ACCOUNTING_YEAR || '-' || CHARGE_SECT_DISPLAY_CD        as YEAR_SECT_DISPLAY_CD,
    CHARGE_SECT_DISPLAY_CD,
    ITEMIZE_CD                                              as PL_ITEMIZE_CD,
    ACCOUNTING_YEAR,
    HALF_TERM_DIV,
    HALF_TERM_DIV_NAME,
    QUARTER_TERM_DIV,
    QUARTER_TERM_DIV_NAME,
    COALESCE(AMT, 0)                                        as RESULTS_PROSPECTIVE_AMT,
    COALESCE(LAST_YEAR_AMT, 0)                              as LAST_YEAR_RESULTS_AMT,
    CHARGE_YM                                               as RESULTS_DISPLAY_MONTH,
    CURRENT_TIMESTAMP()                                     as DU_DATA_REG_DATETIME,
    CURRENT_TIMESTAMP()                                     as DU_DATA_MOD_DATETIME,
    'DBT_PIPELINE'                                          as DU_PGM_ID,
    '01'                                                    as DU_DATA_SOURCE_ID

from with_last_year
