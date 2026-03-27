-- 年月マスタ（TM_YM の元データ）
-- DLデータから一意の年月を生成

with stg as (
    select * from {{ ref('stg_mngr_unit_detail_pl') }}
)

select distinct
    CHARGE_YM                                       as YM,
    ACCOUNTING_YEAR,
    HALF_TERM_DIV                                   as HALF_YEAR,
    HALF_TERM_DIV_NAME,
    QUARTER_TERM_DIV                                as QUARTER,
    QUARTER_TERM_DIV_NAME,
    RIGHT(CHARGE_YM, 2)                             as MONTH,
    LEFT(CHARGE_YM, 4) || '/' || RIGHT(CHARGE_YM, 2) as YM_SLASH_SEPARATE,
    CAST(ACCOUNTING_YEAR AS NUMBER(4,0))            as ACCOUNTING_YEAR_NUM

from stg
