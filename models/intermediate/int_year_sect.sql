-- 年度×部門 マスタ（TM_YEAR_SECT の元データ）
-- DLデータから一意の年度×部門の組み合わせを生成

with stg as (
    select * from {{ ref('stg_mngr_unit_detail_pl') }}
)

select
    ACCOUNTING_YEAR || '-' || CHARGE_SECT_DISPLAY_CD  as YEAR_SECT_DISPLAY_CD,
    ACCOUNTING_YEAR,
    CHARGE_SECT_DISPLAY_CD,
    MAX(CHARGE_SECT_NAME)    as CHARGE_SECT_NAME,
    MAX(ALL_COMPANY_CD)      as ALL_COMPANY_CD,
    MAX(ALL_COMPANY_NAME)    as ALL_COMPANY_NAME,
    MAX(BIZ_SECT_CD)         as BIZ_SECT_CD,
    MAX(BIZ_SECT_NAME)       as BIZ_SECT_NAME,
    MAX(BIZ_IMP_SECT_CD)     as BIZ_IMP_SECT_CD,
    MAX(BIZ_IMP_SECT_NAME)   as BIZ_IMP_SECT_NAME,
    MAX(SECT_CD)             as SECT_CD,
    MAX(SECT_NAME)           as SECT_NAME,
    FALSE                    as DISPLAY_FLG

from stg
group by
    ACCOUNTING_YEAR,
    CHARGE_SECT_DISPLAY_CD
