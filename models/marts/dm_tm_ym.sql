-- DM層: 年月マスタ（TM_YM 準拠）

select
    YM,
    ACCOUNTING_YEAR,
    ACCOUNTING_YEAR_NUM,
    HALF_YEAR,
    HALF_TERM_DIV_NAME,
    QUARTER,
    QUARTER_TERM_DIV_NAME,
    MONTH,
    YM_SLASH_SEPARATE,
    CURRENT_TIMESTAMP()     as DU_DATA_REG_DATETIME,
    CURRENT_TIMESTAMP()     as DU_DATA_MOD_DATETIME,
    'DBT_PIPELINE'          as DU_PGM_ID,
    '01'                    as DU_DATA_SOURCE_ID

from {{ ref('int_ym') }}
