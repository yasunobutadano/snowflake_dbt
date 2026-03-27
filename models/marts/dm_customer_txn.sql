-- DM層: 顧客別取引別推移
-- 行アクセスポリシー適用対象: CHARGE_SECT_DISPLAY_CD
-- Power BI / Snowflake Intelligence（Cortex Analyst）公開対象

select * from {{ ref('int_customer_txn_trend') }}
