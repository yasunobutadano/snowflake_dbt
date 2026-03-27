-- DM層: レポート表示データ更新日時マスタ（TM_REPORT_DISPLAY_DATA_MOD_DATETIME 準拠）

select
    'SGA_RPT'               as REPORT_ID,
    CURRENT_TIMESTAMP()     as DISPLAY_DATA_MOD_DATETIME,
    CURRENT_TIMESTAMP()     as DU_DATA_MOD_DATETIME,
    CURRENT_TIMESTAMP()     as DU_DATA_REG_DATETIME,
    'DBT_PIPELINE'          as DU_PGM_ID,
    '01'                    as DU_DATA_SOURCE_ID

union all

select
    'TXN_RPT',
    CURRENT_TIMESTAMP(),
    CURRENT_TIMESTAMP(),
    CURRENT_TIMESTAMP(),
    'DBT_PIPELINE',
    '01'
