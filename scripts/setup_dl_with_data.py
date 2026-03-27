"""
DL層テーブル再作成 + サンプルデータ投入スクリプト
requirement_code.md のDDLに準拠
"""
import os
import warnings
import random
from datetime import date

warnings.filterwarnings('ignore')
import snowflake.connector

conn = snowflake.connector.connect(
    account=os.environ['SNOWFLAKE_ACCOUNT'],
    user=os.environ['SNOWFLAKE_USER'],
    password=os.environ['SNOWFLAKE_PASSWORD'],
    role='SYSADMIN',
    warehouse='COMPUTE_WH',
    database='DB_DW_A001',
    schema='SC_DW_BU',
)
cur = conn.cursor()

# ============================================================
# Step 1: DROP & CREATE TABLE
# ============================================================
print("=== Step 1: DL層テーブル再作成 ===")
cur.execute("DROP TABLE IF EXISTS DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL")
print("OK: DROP TABLE")

cur.execute("""
CREATE TABLE DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL (
  CHARGE_YM VARCHAR(6) NOT NULL,
  ACCOUNTING_YEAR VARCHAR(4),
  HALF_TERM_DIV VARCHAR(1),
  HALF_TERM_DIV_NAME VARCHAR(2),
  QUARTER_TERM_DIV VARCHAR(1),
  QUARTER_TERM_DIV_NAME VARCHAR(5),
  ALL_COMPANY_CD VARCHAR(2),
  ALL_COMPANY_NAME VARCHAR(40),
  BIZ_SECT_CD VARCHAR(4),
  BIZ_SECT_NAME VARCHAR(40),
  BIZ_IMP_SECT_CD VARCHAR(6),
  BIZ_IMP_SECT_NAME VARCHAR(40),
  SECT_CD VARCHAR(8),
  SECT_NAME VARCHAR(40),
  CHARGE_SECT_DISPLAY_CD VARCHAR(10),
  CHARGE_SECT_NAME VARCHAR(40),
  RECV_NO VARCHAR(10),
  RECV_NAME VARCHAR(100),
  RECV_DETAIL_NO NUMBER(4,0),
  INSIDE_RECV_FROM_ORDER_NO VARCHAR(10),
  RECV_AMT_DISCLOSE_STANDARD NUMBER(14,0),
  RECV_REMAIN_AMT_DISCLOSE_STANDARD NUMBER(14,0),
  RECV_AMT_CONTRACT_STANDARD NUMBER(14,0),
  RECV_REMAIN_AMT_CONTRACT_STANDARD NUMBER(14,0),
  BUDGET_SBU_CD VARCHAR(10),
  BUDGET_SBU_NAME VARCHAR(50),
  PROFITABILITY_G_CD VARCHAR(10),
  PROFITABILITY_G_NAME VARCHAR(50),
  MNGR_UNIT_NO VARCHAR(10),
  MNGR_UNIT_NAME VARCHAR(100),
  MNGR_UNIT_DETAIL_NO NUMBER(4,0),
  MNGR_UNIT_DIV VARCHAR(2),
  MNGR_UNIT_DIV_NAME VARCHAR(50),
  SALES_AMT_MNGR_UNIT_DETAIL NUMBER(14,0),
  TRANSACTION_VARIATION_DIV VARCHAR(2),
  TRANSACTION_VARIATION_DIV_NAME VARCHAR(13),
  CONTRACT_VARIATION_DIV VARCHAR(2),
  CONTRACT_VARIATION_DIV_NAME VARCHAR(8),
  STOCK_FLOW_DIV VARCHAR(1),
  STOCK_FLOW_NAME VARCHAR(4),
  TRADE_VARIATION_CATEGORY_CD VARCHAR(3),
  INTERNAL_DIV VARCHAR(2),
  INTERNAL_DIV_NAME VARCHAR(50),
  ITEM_CD VARCHAR(36),
  ITEM_NAME VARCHAR(50),
  PROFITABILITY_PRODUCT_CD VARCHAR(6),
  PROFITABILITY_PRODUCT_NAME VARCHAR(50),
  PRODUCT_GROUP_CD VARCHAR(6),
  PRODUCT_GROUP_NAME VARCHAR(50),
  PRODUCT_CD VARCHAR(6),
  PRODUCT_NAME VARCHAR(50),
  ITEM_L_DIV_CD VARCHAR(2),
  ITEM_L_DIV_NAME VARCHAR(50),
  ITEM_M_DIV_CD VARCHAR(4),
  ITEM_M_DIV_NAME VARCHAR(50),
  ITEM_S_DIV_CD VARCHAR(6),
  ITEM_S_DIV_NAME VARCHAR(50),
  HW_SW_DIV VARCHAR(2),
  HW_SW_DIV_NAME VARCHAR(50),
  SALES_OPPONENT_CD VARCHAR(15),
  SALES_OPPONENT_NAME1 VARCHAR(70),
  SALES_OPPONENT_COMPANY_CD VARCHAR(15),
  SALES_OPPONENT_COMPANY_NAME VARCHAR(70),
  SALES_OPPONENT_DOMESTIC_DIV VARCHAR(2),
  SALES_OPPONENT_DOMESTIC_DIV_NAME VARCHAR(2),
  SALES_OPPONENT_BIZ_TYPE_L_DIV_CD VARCHAR(1),
  SALES_OPPONENT_BIZ_TYPE_L_DIV_NAME VARCHAR(50),
  SALES_OPPONENT_IR_DISCLOSE_DIV VARCHAR(2),
  SALES_OPPONENT_IR_DISCLOSE_DIV_NAME VARCHAR(6),
  CURRENCY_CD VARCHAR(3),
  THIS_MONTH_RESULTS_ACCRUAL_FLG VARCHAR(1),
  THIS_YEAR_ACCOUNTBOOK_ACCRUAL_FLG VARCHAR(1),
  RESULT_PROGRESS_RATE NUMBER(38,0),
  COMPLETE_FLG VARCHAR(1),
  CLOSE_COMPLETE_FLG BOOLEAN DEFAULT FALSE,
  DEL_FLG VARCHAR(1) DEFAULT '0',
  INSIDE_WK_HOUR NUMBER(7,3),
  TEMP_STAFF_WK_HOUR NUMBER(7,3),
  OUTSIDE_COMPANY_REVENUE_AMT NUMBER(14,0),
  INSIDE_COMPANY_REVENUE_AMT NUMBER(14,0),
  REVENUE_AMT_SUM NUMBER(14,0),
  SYSTEM_PURCHASE_AMT NUMBER(14,0),
  LABOR_COSTS_AMT_DIRECT NUMBER(14,0),
  AGENCY_EXPENSE_AMT_DIRECT NUMBER(14,0),
  INSIDE_COMPANY_EXPENSE_AMT_DIRECT NUMBER(14,0),
  MATERIAL_EXPENSE_MISC_AMT_DIRECT NUMBER(14,0),
  TRANSPORT_EXPENSE_AMT_DIRECT NUMBER(14,0),
  COMMUNICATION_EXPENSE_AMT_DIRECT NUMBER(14,0),
  COMPUTER_EXPENSE_AMT_DIRECT NUMBER(14,0),
  MISC_EXPENSES_AMT_DIRECT NUMBER(14,0),
  DIRECT_COST_AMT_SUM NUMBER(14,0),
  REVENUE_PROFIT NUMBER(14,0),
  LABOR_COSTS_AMT_INDIRECT NUMBER(14,0),
  AGENCY_EXPENSE_AMT_INDIRECT NUMBER(14,0),
  INSIDE_COMPANY_EXPENSE_AMT_INDIRECT NUMBER(14,0),
  INDIRECT_COSTALLOC_AMT NUMBER(14,0),
  INDIRECT_COST_AMT_SUM NUMBER(14,0),
  WHOLLY_COST_AMT_SUM NUMBER(14,0),
  REVENUE_WHOLLY_PROFIT NUMBER(14,0),
  LABOR_COSTS_AMT_SGA NUMBER(14,0),
  MISC_LABOR_COSTS_AMT_SGA NUMBER(14,0),
  LABOR_COSTS_OVERTIME_AMT_SGA NUMBER(14,0),
  SALARY_AMT_SGA NUMBER(14,0),
  BONUS_AMT_SGA NUMBER(14,0),
  RETIRE_PAYMENT_EXPENSE_AMT_SGA NUMBER(14,0),
  LEGAL_WELFARE_EXPENSE_AMT_SGA NUMBER(14,0),
  TRAVEL_EXPENSES_AMT_SGA NUMBER(14,0),
  OVERTIME_AMT_SGA NUMBER(14,0),
  AGENCY_EXPENSE_AMT_SGA NUMBER(14,0),
  OFFICE_WORK_AGENCY_EXPENSE_AMT_TEMP_STAFF NUMBER(14,0),
  TRANSPORT_EXPENSE_AMT_SGA NUMBER(14,0),
  COMMUNICATION_EXPENSE_AMT_SGA NUMBER(14,0),
  OFFICE_CONSUMABLES_EXPENSE_AMT_SGA NUMBER(14,0),
  COMPUTER_EXPENSE_AMT_SGA NUMBER(14,0),
  EDUCATION_EXPENSE_AMT_SGA NUMBER(14,0),
  BOOKS_INVESTIGATION_EXPENSE_AMT_SGA NUMBER(14,0),
  MEMBERSHIP_FEE_AMT_SGA NUMBER(14,0),
  EQUIPMENT_RENT_AMT_SGA NUMBER(14,0),
  EQUIPMENT_RENT_DISTRIBUTION_AMT_SGA NUMBER(14,0),
  REPAIRS_EXPENSE_AMT_SGA NUMBER(14,0),
  DEPRECIATION_EXPENSE_AMT_SGA NUMBER(14,0),
  RESEARCH_EXPENSE_AMT_SGA NUMBER(14,0),
  TAX_ACCOUNTING_AMT_SGA NUMBER(14,0),
  WELFARE_COSTS_AMT_SGA NUMBER(14,0),
  ADVERTISING_EXPENSES_AMT_SGA NUMBER(14,0),
  MISC_EXPENSES_AMT_SGA NUMBER(14,0),
  BAD_DEBTS_ALLOWANCE_LOSS_AMT_SGA NUMBER(14,0),
  INSIDE_COMPANY_RECV_PAYMENT_SGA_AMT_SGA NUMBER(14,0),
  ALL_COMPANY_INDIRECT_COSTS_BEAR_AMT NUMBER(14,0),
  SGA_AMT_SUM NUMBER(14,0),
  SALES_PROFIT_AMT NUMBER(14,0),
  SALES_PROFIT_AMT_AFTER_ALLOCATION NUMBER(14,0),
  ORDINARY_PROFIT_AMT NUMBER(14,0),
  ENTERTAINMENT_EXPENSES NUMBER(14,0),
  CHARGE_YMD DATE NOT NULL,
  DU_DATA_REG_DATETIME TIMESTAMP_LTZ(9) NOT NULL DEFAULT LOCALTIMESTAMP(),
  DU_DATA_MOD_DATETIME TIMESTAMP_LTZ(9) NOT NULL DEFAULT LOCALTIMESTAMP(),
  DU_PGM_ID VARCHAR(255) NOT NULL,
  DU_DATA_SOURCE_ID VARCHAR(2) NOT NULL
) COMMENT='管理単位明細PL'
""")
print("OK: CREATE TABLE TT_MNGR_UNIT_DETAIL_PL")

cur.execute("GRANT SELECT ON TABLE DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL TO ROLE DBT_CI_ROLE")
print("OK: GRANT SELECT")

# ============================================================
# Step 2: サンプルデータ生成・INSERT
# ============================================================
print("\n=== Step 2: サンプルデータINSERT ===")

MONTHS = [
    ('202401','2024','1','上期','1','第1四半期'),
    ('202402','2024','1','上期','1','第1四半期'),
    ('202403','2024','1','上期','1','第1四半期'),
    ('202404','2024','1','上期','2','第2四半期'),
    ('202405','2024','1','上期','2','第2四半期'),
    ('202406','2024','1','上期','2','第2四半期'),
    ('202407','2024','2','下期','3','第3四半期'),
    ('202408','2024','2','下期','3','第3四半期'),
    ('202409','2024','2','下期','3','第3四半期'),
    ('202410','2024','2','下期','4','第4四半期'),
    ('202411','2024','2','下期','4','第4四半期'),
    ('202412','2024','2','下期','4','第4四半期'),
    ('202501','2025','1','上期','1','第1四半期'),
    ('202502','2025','1','上期','1','第1四半期'),
    ('202503','2025','1','上期','1','第1四半期'),
    ('202504','2025','1','上期','2','第2四半期'),
    ('202505','2025','1','上期','2','第2四半期'),
    ('202506','2025','1','上期','2','第2四半期'),
]

DEPTS = [
    ('01','全社','B001','第一営業事業部','B00101','第一営業本部','S010101','営業一部','S01010101','東京第一営業課'),
    ('01','全社','B001','第一営業事業部','B00102','第二営業本部','S010201','営業二部','S01020101','大阪第二営業課'),
    ('01','全社','B002','ソリューション事業部','B00201','SI推進本部','S020101','SI推進部','S02010101','クラウド推進課'),
]

UNITS = [
    ('MU0001001','クラウド導入プロジェクトA','01','SI案件'),
    ('MU0001002','保守サービス基盤','02','ストック'),
    ('MU0001003','ERP更改プロジェクト','01','SI案件'),
]

CUSTOMERS = [
    ('C000000001','ABC株式会社','CC00000001','ABCコーポレーション','01','国内','1','製造業'),
    ('C000000002','DEF銀行','CC00000002','DEFホールディングス','01','国内','3','金融業'),
    ('C000000003','GHI商事株式会社','CC00000003','GHI商事グループ','01','国内','5','商社'),
]

TRANS_TYPES = [
    ('01','直販（フロー）','F','フロー','001'),
    ('02','再販（フロー）','F','フロー','002'),
    ('03','保守（ストック）','S','ストック','003'),
]

ITEMS = [
    ('ITEM0001','クラウドマイグレーションサービス','SW','ソフトウェア','01','システム'),
    ('ITEM0002','サーバー保守サービス','HW','ハードウェア','02','機器'),
    ('ITEM0003','ERPパッケージ導入','SW','ソフトウェア','01','システム'),
]

random.seed(42)
rows = []
recv_seq = 1

for ym_data in MONTHS:
    charge_ym, acc_year, half_div, half_name, qtr_div, qtr_name = ym_data
    charge_ymd = date(int(charge_ym[:4]), int(charge_ym[4:]), 1)

    for dept in DEPTS:
        all_co_cd, all_co_name, biz_cd, biz_name, bizimp_cd, bizimp_name, sect_cd, sect_name, csect_cd, csect_name = dept

        for unit in UNITS:
            mu_no, mu_name, mu_div, mu_div_name = unit
            so_cd, so_name, so_co_cd, so_co_name, dom_div, dom_name, biz_l_cd, biz_l_name = random.choice(CUSTOMERS)
            tv_div, tv_name, sf_div, sf_name, tvc_cd = random.choice(TRANS_TYPES)
            item_cd, item_name, hw_sw, hw_sw_name, il_cd, il_name = random.choice(ITEMS)

            base = random.randint(50_000_000, 300_000_000)
            outside_rev = int(base * random.uniform(0.85, 1.0))
            inside_rev  = int(base * random.uniform(0.0, 0.1))
            revenue     = outside_rev + inside_rev

            labor_d   = int(revenue * random.uniform(0.15, 0.25))
            agency_d  = int(revenue * random.uniform(0.05, 0.12))
            inside_d  = int(revenue * random.uniform(0.01, 0.05))
            material_d= int(revenue * random.uniform(0.01, 0.04))
            transport_d = int(revenue * random.uniform(0.005, 0.015))
            comm_d    = int(revenue * random.uniform(0.003, 0.01))
            comp_d    = int(revenue * random.uniform(0.005, 0.02))
            misc_d    = int(revenue * random.uniform(0.01, 0.03))
            direct_sum = labor_d + agency_d + inside_d + material_d + transport_d + comm_d + comp_d + misc_d

            labor_i   = int(revenue * random.uniform(0.02, 0.06))
            agency_i  = int(revenue * random.uniform(0.01, 0.03))
            inside_i  = int(revenue * random.uniform(0.005, 0.02))
            alloc_i   = int(revenue * random.uniform(0.01, 0.04))
            indirect_sum = labor_i + agency_i + inside_i + alloc_i

            wholly_sum    = direct_sum + indirect_sum
            rev_profit    = revenue - direct_sum
            wholly_profit = revenue - wholly_sum

            salary_s   = int(revenue * random.uniform(0.03, 0.07))
            bonus_s    = int(salary_s * random.uniform(0.15, 0.25))
            labor_ot_s = int(salary_s * 0.05)
            misc_lbr_s = int(salary_s * 0.02)
            retire_s   = int(salary_s * 0.08)
            legal_s    = int(salary_s * 0.10)
            travel_s   = int(revenue * random.uniform(0.003, 0.008))
            overtime_s = int(salary_s * 0.03)
            agency_s   = int(revenue * random.uniform(0.005, 0.015))
            temp_s     = int(agency_s * 0.3)
            transport_s= int(revenue * random.uniform(0.002, 0.006))
            comm_s     = int(revenue * random.uniform(0.001, 0.004))
            consumable_s = int(revenue * 0.001)
            comp_s     = int(revenue * random.uniform(0.003, 0.008))
            edu_s      = int(revenue * 0.002)
            books_s    = int(revenue * 0.0005)
            member_s   = int(revenue * 0.001)
            equip_s    = int(revenue * random.uniform(0.003, 0.008))
            equip_dist_s = int(equip_s * 0.1)
            repairs_s  = int(revenue * 0.001)
            deprec_s   = int(revenue * random.uniform(0.005, 0.01))
            research_s = int(revenue * random.uniform(0.002, 0.006))
            tax_s      = int(revenue * 0.002)
            welfare_s  = int(salary_s * 0.015)
            adv_s      = int(revenue * random.uniform(0.002, 0.008))
            misc_s     = int(revenue * 0.002)
            bad_debt_s = 0
            inside_recv_s = int(revenue * random.uniform(-0.005, 0.005))
            all_co_s   = int(revenue * random.uniform(0.005, 0.015))
            entertainment = int(revenue * 0.001)

            sga_sum = (salary_s + bonus_s + labor_ot_s + misc_lbr_s + retire_s + legal_s +
                       travel_s + overtime_s + agency_s + temp_s + transport_s + comm_s +
                       consumable_s + comp_s + edu_s + books_s + member_s + equip_s +
                       equip_dist_s + repairs_s + deprec_s + research_s + tax_s + welfare_s +
                       adv_s + misc_s + bad_debt_s + inside_recv_s + all_co_s)

            sales_profit = wholly_profit - sga_sum
            sales_profit_after = sales_profit - all_co_s
            ordinary_profit = sales_profit

            recv_amt    = int(revenue * random.uniform(1.0, 1.2))
            recv_remain = int(recv_amt * random.uniform(0.3, 0.8))
            recv_no     = f'R{recv_seq:08d}'
            recv_seq   += 1
            sys_purchase= int(revenue * random.uniform(0.02, 0.08))
            inside_wk   = round(random.uniform(50, 500), 3)
            temp_wk     = round(random.uniform(0, 100), 3)
            progress    = random.randint(20, 100)

            row = {
                'CHARGE_YM': charge_ym,
                'ACCOUNTING_YEAR': acc_year,
                'HALF_TERM_DIV': half_div,
                'HALF_TERM_DIV_NAME': half_name,
                'QUARTER_TERM_DIV': qtr_div,
                'QUARTER_TERM_DIV_NAME': qtr_name,
                'ALL_COMPANY_CD': all_co_cd,
                'ALL_COMPANY_NAME': all_co_name,
                'BIZ_SECT_CD': biz_cd,
                'BIZ_SECT_NAME': biz_name,
                'BIZ_IMP_SECT_CD': bizimp_cd,
                'BIZ_IMP_SECT_NAME': bizimp_name,
                'SECT_CD': sect_cd,
                'SECT_NAME': sect_name,
                'CHARGE_SECT_DISPLAY_CD': csect_cd,
                'CHARGE_SECT_NAME': csect_name,
                'RECV_NO': recv_no,
                'RECV_NAME': f'{mu_name}受注件',
                'RECV_DETAIL_NO': 1,
                'INSIDE_RECV_FROM_ORDER_NO': None,
                'RECV_AMT_DISCLOSE_STANDARD': recv_amt,
                'RECV_REMAIN_AMT_DISCLOSE_STANDARD': recv_remain,
                'RECV_AMT_CONTRACT_STANDARD': recv_amt,
                'RECV_REMAIN_AMT_CONTRACT_STANDARD': recv_remain,
                'BUDGET_SBU_CD': 'SBU001',
                'BUDGET_SBU_NAME': '第一SBU',
                'PROFITABILITY_G_CD': 'PG001',
                'PROFITABILITY_G_NAME': '採算グループA',
                'MNGR_UNIT_NO': mu_no,
                'MNGR_UNIT_NAME': mu_name,
                'MNGR_UNIT_DETAIL_NO': 1,
                'MNGR_UNIT_DIV': mu_div,
                'MNGR_UNIT_DIV_NAME': mu_div_name,
                'SALES_AMT_MNGR_UNIT_DETAIL': revenue,
                'TRANSACTION_VARIATION_DIV': tv_div,
                'TRANSACTION_VARIATION_DIV_NAME': tv_name,
                'CONTRACT_VARIATION_DIV': '01',
                'CONTRACT_VARIATION_DIV_NAME': '一括',
                'STOCK_FLOW_DIV': sf_div,
                'STOCK_FLOW_NAME': sf_name,
                'TRADE_VARIATION_CATEGORY_CD': tvc_cd,
                'INTERNAL_DIV': '01',
                'INTERNAL_DIV_NAME': '社外',
                'ITEM_CD': item_cd,
                'ITEM_NAME': item_name,
                'PROFITABILITY_PRODUCT_CD': 'PP001',
                'PROFITABILITY_PRODUCT_NAME': '採算プロダクトA',
                'PRODUCT_GROUP_CD': 'PG001',
                'PRODUCT_GROUP_NAME': 'プロダクトグループA',
                'PRODUCT_CD': 'P001',
                'PRODUCT_NAME': 'プロダクトA',
                'ITEM_L_DIV_CD': il_cd,
                'ITEM_L_DIV_NAME': il_name,
                'ITEM_M_DIV_CD': '01',
                'ITEM_M_DIV_NAME': '中分類A',
                'ITEM_S_DIV_CD': '0101',
                'ITEM_S_DIV_NAME': '小分類A',
                'HW_SW_DIV': hw_sw,
                'HW_SW_DIV_NAME': hw_sw_name,
                'SALES_OPPONENT_CD': so_cd,
                'SALES_OPPONENT_NAME1': so_name,
                'SALES_OPPONENT_COMPANY_CD': so_co_cd,
                'SALES_OPPONENT_COMPANY_NAME': so_co_name,
                'SALES_OPPONENT_DOMESTIC_DIV': dom_div,
                'SALES_OPPONENT_DOMESTIC_DIV_NAME': dom_name,
                'SALES_OPPONENT_BIZ_TYPE_L_DIV_CD': biz_l_cd,
                'SALES_OPPONENT_BIZ_TYPE_L_DIV_NAME': biz_l_name,
                'SALES_OPPONENT_IR_DISCLOSE_DIV': '01',
                'SALES_OPPONENT_IR_DISCLOSE_DIV_NAME': '開示',
                'CURRENCY_CD': 'JPY',
                'THIS_MONTH_RESULTS_ACCRUAL_FLG': '1',
                'THIS_YEAR_ACCOUNTBOOK_ACCRUAL_FLG': '1',
                'RESULT_PROGRESS_RATE': progress,
                'COMPLETE_FLG': '0',
                'CLOSE_COMPLETE_FLG': False,
                'DEL_FLG': '0',
                'INSIDE_WK_HOUR': inside_wk,
                'TEMP_STAFF_WK_HOUR': temp_wk,
                'OUTSIDE_COMPANY_REVENUE_AMT': outside_rev,
                'INSIDE_COMPANY_REVENUE_AMT': inside_rev,
                'REVENUE_AMT_SUM': revenue,
                'SYSTEM_PURCHASE_AMT': sys_purchase,
                'LABOR_COSTS_AMT_DIRECT': labor_d,
                'AGENCY_EXPENSE_AMT_DIRECT': agency_d,
                'INSIDE_COMPANY_EXPENSE_AMT_DIRECT': inside_d,
                'MATERIAL_EXPENSE_MISC_AMT_DIRECT': material_d,
                'TRANSPORT_EXPENSE_AMT_DIRECT': transport_d,
                'COMMUNICATION_EXPENSE_AMT_DIRECT': comm_d,
                'COMPUTER_EXPENSE_AMT_DIRECT': comp_d,
                'MISC_EXPENSES_AMT_DIRECT': misc_d,
                'DIRECT_COST_AMT_SUM': direct_sum,
                'REVENUE_PROFIT': rev_profit,
                'LABOR_COSTS_AMT_INDIRECT': labor_i,
                'AGENCY_EXPENSE_AMT_INDIRECT': agency_i,
                'INSIDE_COMPANY_EXPENSE_AMT_INDIRECT': inside_i,
                'INDIRECT_COSTALLOC_AMT': alloc_i,
                'INDIRECT_COST_AMT_SUM': indirect_sum,
                'WHOLLY_COST_AMT_SUM': wholly_sum,
                'REVENUE_WHOLLY_PROFIT': wholly_profit,
                'LABOR_COSTS_AMT_SGA': salary_s,
                'MISC_LABOR_COSTS_AMT_SGA': misc_lbr_s,
                'LABOR_COSTS_OVERTIME_AMT_SGA': labor_ot_s,
                'SALARY_AMT_SGA': salary_s,
                'BONUS_AMT_SGA': bonus_s,
                'RETIRE_PAYMENT_EXPENSE_AMT_SGA': retire_s,
                'LEGAL_WELFARE_EXPENSE_AMT_SGA': legal_s,
                'TRAVEL_EXPENSES_AMT_SGA': travel_s,
                'OVERTIME_AMT_SGA': overtime_s,
                'AGENCY_EXPENSE_AMT_SGA': agency_s,
                'OFFICE_WORK_AGENCY_EXPENSE_AMT_TEMP_STAFF': temp_s,
                'TRANSPORT_EXPENSE_AMT_SGA': transport_s,
                'COMMUNICATION_EXPENSE_AMT_SGA': comm_s,
                'OFFICE_CONSUMABLES_EXPENSE_AMT_SGA': consumable_s,
                'COMPUTER_EXPENSE_AMT_SGA': comp_s,
                'EDUCATION_EXPENSE_AMT_SGA': edu_s,
                'BOOKS_INVESTIGATION_EXPENSE_AMT_SGA': books_s,
                'MEMBERSHIP_FEE_AMT_SGA': member_s,
                'EQUIPMENT_RENT_AMT_SGA': equip_s,
                'EQUIPMENT_RENT_DISTRIBUTION_AMT_SGA': equip_dist_s,
                'REPAIRS_EXPENSE_AMT_SGA': repairs_s,
                'DEPRECIATION_EXPENSE_AMT_SGA': deprec_s,
                'RESEARCH_EXPENSE_AMT_SGA': research_s,
                'TAX_ACCOUNTING_AMT_SGA': tax_s,
                'WELFARE_COSTS_AMT_SGA': welfare_s,
                'ADVERTISING_EXPENSES_AMT_SGA': adv_s,
                'MISC_EXPENSES_AMT_SGA': misc_s,
                'BAD_DEBTS_ALLOWANCE_LOSS_AMT_SGA': bad_debt_s,
                'INSIDE_COMPANY_RECV_PAYMENT_SGA_AMT_SGA': inside_recv_s,
                'ALL_COMPANY_INDIRECT_COSTS_BEAR_AMT': all_co_s,
                'SGA_AMT_SUM': sga_sum,
                'SALES_PROFIT_AMT': sales_profit,
                'SALES_PROFIT_AMT_AFTER_ALLOCATION': sales_profit_after,
                'ORDINARY_PROFIT_AMT': ordinary_profit,
                'ENTERTAINMENT_EXPENSES': entertainment,
                'CHARGE_YMD': charge_ymd,
                'DU_PGM_ID': 'SAMPLE_LOAD',
                'DU_DATA_SOURCE_ID': '01',
            }
            rows.append(row)

print(f"生成行数: {len(rows)}")

# 動的INSERT（辞書から列名・値を生成）
cols = list(rows[0].keys())
placeholders = ', '.join(['%s'] * len(cols))
col_names = ', '.join(cols)
insert_sql = f"INSERT INTO DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL ({col_names}) VALUES ({placeholders})"

BATCH = 50
for i in range(0, len(rows), BATCH):
    batch = rows[i:i+BATCH]
    cur.executemany(insert_sql, [tuple(r[c] for c in cols) for r in batch])
    print(f"  INSERT: {min(i+BATCH, len(rows))}/{len(rows)} 行")

conn.commit()
print(f"\n✅ 合計 {len(rows)} 行をINSERTしました")

cur.execute("SELECT COUNT(*), SUM(REVENUE_AMT_SUM), SUM(SGA_AMT_SUM) FROM DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL")
r = cur.fetchone()
print(f"件数: {r[0]}, 売上合計: {r[1]:,.0f}円, 販管費合計: {r[2]:,.0f}円")

cur.close()
conn.close()
print("\n=== 完了 ===")
