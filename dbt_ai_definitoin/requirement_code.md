￼
上記の要件に基づいたETLパイプラインをdbtで作りたい。
/Users/tadanoyasunobu/snowflake_dbt/dbt_ai_definitoin/image/スクリーンショット 2026-03-24 14.31.35.png
<DL層の生データ>を綺麗にデータ加工する->結果をTT_MNGR_UNIT_DETAIL_PLに保存(DWH層)->TT_MNGR_UNIT_DETAIL_PLから別で販管費合計、販管費明細、顧客別取引別推移のテーブルを個別で作成する(販管費合計、販管費明細は計算ロジックが違うので別のテーブルに保存する)。->DM層に販管費合計、販管費明細をくっつけたテーブルを作る。以下(BI)のBIを作成するため

<BI>
￼/Users/tadanoyasunobu/snowflake_dbt/dbt_ai_definitoin/image/スクリーンショット 2026-03-24 16.33.48.png





<DL層の生データ>
create or replace TABLE DB_DW_A001.SC_DW_BU.TT_MNGR_UNIT_DETAIL_PL (
  CHARGE_YM VARCHAR(6) NOT NULL COMMENT '計上年月',
  ACCOUNTING_YEAR VARCHAR(4) COMMENT '会計年度',
  HALF_TERM_DIV VARCHAR(1) COMMENT '半期区分',
  HALF_TERM_DIV_NAME VARCHAR(2) COMMENT '半期区分名称',
  QUARTER_TERM_DIV VARCHAR(1) COMMENT '四半期区分',
  QUARTER_TERM_DIV_NAME VARCHAR(5) COMMENT '四半期区分名称',
  ALL_COMPANY_CD VARCHAR(2) COMMENT '全社コード',
  ALL_COMPANY_NAME VARCHAR(40) COMMENT '全社名称',
  BIZ_SECT_CD VARCHAR(4) COMMENT '事業部門コード',
  BIZ_SECT_NAME VARCHAR(40) COMMENT '事業部門名称',
  BIZ_IMP_SECT_CD VARCHAR(6) COMMENT '事業本部コード',
  BIZ_IMP_SECT_NAME VARCHAR(40) COMMENT '事業本部名称',
  SECT_CD VARCHAR(8) COMMENT '部コード',
  SECT_NAME VARCHAR(40) COMMENT '部名称',
  CHARGE_SECT_DISPLAY_CD VARCHAR(10) COMMENT '計上部門表示コード',
  CHARGE_SECT_NAME VARCHAR(40) COMMENT '計上部署名称',
  RECV_NO VARCHAR(10) COMMENT '受注No',
  RECV_NAME VARCHAR(100) COMMENT '受注件名称',
  RECV_DETAIL_NO NUMBER(4,0) COMMENT '受注明細No',
  INSIDE_RECV_FROM_ORDER_NO VARCHAR(10) COMMENT '社内受注元発注No',
  RECV_AMT_DISCLOSE_STANDARD NUMBER(14,0) COMMENT '受注金額（開示基準）',
  RECV_REMAIN_AMT_DISCLOSE_STANDARD NUMBER(14,0) COMMENT '受注残高（開示基準）',
  BUDGET_SBU_CD VARCHAR(10) COMMENT '予算ＳＢＵコード',
  BUDGET_SBU_NAME VARCHAR(50) COMMENT '予算ＳＢＵ名称',
  PROFITABILITY_G_CD VARCHAR(10) COMMENT '採算Ｇコード',
  PROFITABILITY_G_NAME VARCHAR(50) COMMENT '採算Ｇ名称',
  MNGR_UNIT_NO VARCHAR(10) COMMENT '管理単位No',
  MNGR_UNIT_NAME VARCHAR(100) COMMENT '管理単位名称',
  MNGR_UNIT_DETAIL_NO NUMBER(4,0) COMMENT '管理単位明細No',
  SALES_AMT_MNGR_UNIT_DETAIL NUMBER(14,0) COMMENT '販売金額（管理単位明細）',
  TRANSACTION_VARIATION_DIV VARCHAR(2) COMMENT '取引形態区分',
  TRANSACTION_VARIATION_DIV_NAME VARCHAR(13) COMMENT '取引形態区分名称',
  ITEM_CD VARCHAR(36) COMMENT '商品コード',
  ITEM_NAME VARCHAR(50) COMMENT '商品名称',
  PROFITABILITY_PRODUCT_CD VARCHAR(6) COMMENT '採算プロダクトコード',
  PROFITABILITY_PRODUCT_NAME VARCHAR(50) COMMENT '採算プロダクト名称',
  PRODUCT_GROUP_CD VARCHAR(6) COMMENT 'プロダクトグループコード',
  PRODUCT_GROUP_NAME VARCHAR(50) COMMENT 'プロダクトグループ名称',
  PRODUCT_CD VARCHAR(6) COMMENT 'プロダクトコード',
  PRODUCT_NAME VARCHAR(50) COMMENT 'プロダクト名称',
  DETAIL_ITEM_NAME VARCHAR(50) COMMENT '明細商品名称',
  MAKER_CD VARCHAR(15) COMMENT 'メーカコード',
  MAKER_NAME1 VARCHAR(16777216) COMMENT 'メーカ名称１',
  MAKER_NAME2 VARCHAR(16777216) COMMENT 'メーカ名称２',
  MAKER_NAME3 VARCHAR(16777216) COMMENT 'メーカ名称３',
  ITEM_L_DIV_CD VARCHAR(2) COMMENT '商品大分類コード',
  ITEM_L_DIV_NAME VARCHAR(50) COMMENT '商品大分類名称',
  ITEM_M_DIV_CD VARCHAR(4) COMMENT '商品中分類コード',
  ITEM_M_DIV_NAME VARCHAR(50) COMMENT '商品中分類名称',
  ITEM_S_DIV_CD VARCHAR(6) COMMENT '商品小分類コード',
  ITEM_S_DIV_NAME VARCHAR(50) COMMENT '商品小分類名称',
  ITEM_SOLUTION_L_DIV_CD VARCHAR(2) COMMENT '商品ソリューション大分類コード',
  ITEM_SOLUTION_L_DIV_NAME VARCHAR(16777216) COMMENT '商品ソリューション大分類名称',
  ITEM_SOLUTION_M_DIV_CD VARCHAR(4) COMMENT '商品ソリューション中分類コード',
  ITEM_SOLUTION_M_DIV_NAME VARCHAR(50) COMMENT '商品ソリューション中分類名称',
  ITEM_SOLUTION_S_DIV_CD VARCHAR(6) COMMENT '商品ソリューション小分類コード',
  ITEM_SOLUTION_S_DIV_NAME VARCHAR(50) COMMENT '商品ソリューション小分類名称',
  HW_SW_DIV VARCHAR(2) COMMENT 'HW/SW区分',
  HW_SW_DIV_NAME VARCHAR(50) COMMENT 'HW/SW区分名称',
  SERVICE_DETAILS_DIV VARCHAR(2) COMMENT 'サービス内訳区分',
  SERVICE_DETAILS_DIV_NAME VARCHAR(50) COMMENT 'サービス内訳区分名称',
  SALES_OPPONENT_CD VARCHAR(15) COMMENT '販売先コード',
  SALES_OPPONENT_NAME1 VARCHAR(70) COMMENT '販売先名称１',
  SALES_OPPONENT_NAME2 VARCHAR(50) COMMENT '販売先名称２',
  DETAIL_SALES_OPPONENT_NAME1 VARCHAR(70) COMMENT '明細販売先名称１',
  DETAIL_SALES_OPPONENT_NAME2 VARCHAR(50) COMMENT '明細販売先名称２',
  DETAIL_SALES_OPPONENT_NAME3 VARCHAR(50) COMMENT '明細販売先名称３',
  INSIDE_COMPANY_SALES_OPPONENT_CD VARCHAR(10) COMMENT '社内販売先コード',
  INSIDE_COMPANY_SALES_OPPONENT_NAME VARCHAR(20) COMMENT '社内販売先名称',
  SALES_OPPONENT_COMPANY_CD VARCHAR(15) COMMENT '販売先企業コード',
  SALES_OPPONENT_COMPANY_NAME VARCHAR(70) COMMENT '販売先企業名称',
  SALES_OPPONENT_DOMESTIC_DIV VARCHAR(2) COMMENT '販売先国内・海外区分',
  SALES_OPPONENT_DOMESTIC_DIV_NAME VARCHAR(2) COMMENT '販売先国内・海外区分名称',
  SALES_OPPONENT_COUNTRY_CD VARCHAR(3) COMMENT '販売先国コード',
  SALES_OPPONENT_COUNTRY_NAME VARCHAR(50) COMMENT '販売先国名称',
  SALES_OPPONENT_AREA_CD VARCHAR(13) COMMENT '販売先地域コード',
  SALES_OPPONENT_AREA_NAME VARCHAR(16777216) COMMENT '販売先地域名称',
  SALES_OPPONENT_BIZ_TYPE_L_DIV_CD VARCHAR(1) COMMENT '販売先業種大分類コード',
  SALES_OPPONENT_BIZ_TYPE_L_DIV_NAME VARCHAR(50) COMMENT '販売先業種大分類名称',
  SALES_OPPONENT_BIZ_TYPE_M_DIV_CD VARCHAR(2) COMMENT '販売先業種中分類コード',
  SALES_OPPONENT_BIZ_TYPE_M_DIV_NAME VARCHAR(50) COMMENT '販売先業種中分類名称',
  SALES_OPPONENT_BIZ_TYPE_S_DIV_CD VARCHAR(4) COMMENT '販売先業種小分類コード',
  SALES_OPPONENT_BIZ_TYPE_S_DIV_NAME VARCHAR(50) COMMENT '販売先業種小分類名称',
  SALES_OPPONENT_IR_DISCLOSE_DIV VARCHAR(2) COMMENT '販売先IR開示区分',
  SALES_OPPONENT_IR_DISCLOSE_DIV_NAME VARCHAR(6) COMMENT '販売先IR開示区分名称',
  SALES_OPPONENT_SC_AFFILIATED_COMPANY_DIV_CONSOLIDATED VARCHAR(1) COMMENT '販売先SC関係会社区分（連結）',
  SALES_OPPONENT_SC_AFFILIATED_COMPANY_DIV_NAME_CONSOLIDATED VARCHAR(16) COMMENT '販売先SC関係会社区分名称（連結）',
  SALES_OPPONENT_SC_AFFILIATED_COMPANY_DIV_SECURITIES_EXCHANGE_LAW VARCHAR(2) COMMENT '販売先SC関係会社区分（証取法）',
  SALES_OPPONENT_SC_AFFILIATED_COMPANY_DIV_NAME_SECURITIES_EXCHANGE_LAW VARCHAR(6) COMMENT '販売先SC関係会社区分名称（証取法）',
  SALES_OPPONENT_SCS_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT '販売先SCS関係会社区分',
  SALES_OPPONENT_SCS_AFFILIATED_COMPANY_DIV_NAME VARCHAR(12) COMMENT '販売先SCS関係会社区分名称',
  SALES_OPPONENT_SUMITOMO_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT '販売先住友関連会社区分',
  SALES_OPPONENT_SUMITOMO_AFFILIATED_COMPANY_DIV_NAME VARCHAR(8) COMMENT '販売先住友関連会社区分名称',
  SALES_OPPONENT_BIZ_ASSOCIATE_DIV VARCHAR(1) COMMENT '販売先取引先区分',
  SALES_OPPONENT_BIZ_ASSOCIATE_DIV_NAME VARCHAR(3) COMMENT '販売先取引先区分名称',
  SALES_OPPONENT_PARENT_COMPANY_CD VARCHAR(15) COMMENT '販売先親会社コード',
  SALES_OPPONENT_PARENT_COMPANY_NAME1 VARCHAR(70) COMMENT '販売先親会社名称１',
  SALES_OPPONENT_PARENT_COMPANY_NAME2 VARCHAR(50) COMMENT '販売先親会社名称２',
  BILL_OPPONENT_CD VARCHAR(15) COMMENT '請求先コード',
  BILL_OPPONENT_NAME1 VARCHAR(70) COMMENT '請求先名称１',
  BILL_OPPONENT_NAME2 VARCHAR(50) COMMENT '請求先名称２',
  DETAIL_BILL_OPPONENT_NAME1 VARCHAR(70) COMMENT '明細請求先名称１',
  DETAIL_BILL_OPPONENT_NAME2 VARCHAR(50) COMMENT '明細請求先名称２',
  DETAIL_BILL_OPPONENT_NAME3 VARCHAR(50) COMMENT '明細請求先名称３',
  BILL_OPPONENT_COMPANY_CD VARCHAR(15) COMMENT '請求先企業コード',
  BILL_OPPONENT_COMPANY_NAME VARCHAR(70) COMMENT '請求先企業名称',
  BILL_OPPONENT_DOMESTIC_DIV VARCHAR(2) COMMENT '請求先国内・海外区分',
  BILL_OPPONENT_DOMESTIC_DIV_NAME VARCHAR(2) COMMENT '請求先国内・海外区分名称',
  BILL_OPPONENT_COUNTRY_CD VARCHAR(3) COMMENT '請求先国コード',
  BILL_OPPONENT_COUNTRY_NAME VARCHAR(50) COMMENT '請求先国名称',
  BILL_OPPONENT_AREA_CD VARCHAR(13) COMMENT '請求先地域コード',
  BILL_OPPONENT_AREA_NAME VARCHAR(16777216) COMMENT '請求先地域名称',
  BILL_OPPONENT_BIZ_TYPE_L_DIV_CD VARCHAR(1) COMMENT '請求先業種大分類コード',
  BILL_OPPONENT_BIZ_TYPE_L_DIV_NAME VARCHAR(50) COMMENT '請求先業種大分類名称',
  BILL_OPPONENT_BIZ_TYPE_M_DIV_CD VARCHAR(2) COMMENT '請求先業種中分類コード',
  BILL_OPPONENT_BIZ_TYPE_M_DIV_NAME VARCHAR(50) COMMENT '請求先業種中分類名称',
  BILL_OPPONENT_BIZ_TYPE_S_DIV_CD VARCHAR(4) COMMENT '請求先業種小分類コード',
  BILL_OPPONENT_BIZ_TYPE_S_DIV_NAME VARCHAR(50) COMMENT '請求先業種小分類名称',
  BILL_OPPONENT_IR_DISCLOSE_DIV VARCHAR(2) COMMENT '請求先IR開示区分',
  BILL_OPPONENT_IR_DISCLOSE_DIV_NAME VARCHAR(6) COMMENT '請求先IR開示区分名称',
  BILL_OPPONENT_SC_AFFILIATED_COMPANY_DIV_CONSOLIDATED VARCHAR(1) COMMENT '請求先SC関係会社区分（連結）',
  BILL_OPPONENT_SC_AFFILIATED_COMPANY_DIV_NAME_CONSOLIDATED VARCHAR(16) COMMENT '請求先SC関係会社区分名称（連結）',
  BILL_OPPONENT_SC_AFFILIATED_COMPANY_DIV_SECURITIES_EXCHANGE_LAW VARCHAR(2) COMMENT '請求先SC関係会社区分（証取法）',
  BILL_OPPONENT_SC_AFFILIATED_COMPANY_DIV_NAME_SECURITIES_EXCHANGE_LAW VARCHAR(6) COMMENT '請求先SC関係会社区分名称（証取法）',
  BILL_OPPONENT_SCS_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT '請求先SCS関係会社区分',
  BILL_OPPONENT_SCS_AFFILIATED_COMPANY_DIV_NAME VARCHAR(12) COMMENT '請求先SCS関係会社区分名称',
  BILL_OPPONENT_SUMITOMO_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT '請求先住友関連会社区分',
  BILL_OPPONENT_SUMITOMO_AFFILIATED_COMPANY_DIV_NAME VARCHAR(8) COMMENT '請求先住友関連会社区分名称',
  BILL_OPPONENT_BIZ_ASSOCIATE_DIV VARCHAR(1) COMMENT '請求先取引先区分',
  BILL_OPPONENT_BIZ_ASSOCIATE_DIV_NAME VARCHAR(16777216) COMMENT '請求先取引先区分名称',
  BILL_OPPONENT_PARENT_COMPANY_CD VARCHAR(15) COMMENT '請求先親会社コード',
  BILL_OPPONENT_PARENT_COMPANY_NAME1 VARCHAR(70) COMMENT '請求先親会社名称１',
  BILL_OPPONENT_PARENT_COMPANY_NAME2 VARCHAR(50) COMMENT '請求先親会社名称２',
  SUPPLY_OPPONENT_CD VARCHAR(15) COMMENT '納入先コード',
  SUPPLY_OPPONENT_NAME1 VARCHAR(70) COMMENT '納入先名称１',
  SUPPLY_OPPONENT_NAME2 VARCHAR(50) COMMENT '納入先名称２',
  DETAIL_SUPPLY_OPPONENT_NAME1 VARCHAR(70) COMMENT '明細納入先名称１',
  DETAIL_SUPPLY_OPPONENT_NAME2 VARCHAR(50) COMMENT '明細納入先名称２',
  DETAIL_SUPPLY_OPPONENT_NAME3 VARCHAR(50) COMMENT '明細納入先名称３',
  SUPPLY_OPPONENT_COMPANY_CD VARCHAR(15) COMMENT '納入先企業コード',
  SUPPLY_OPPONENT_COMPANY_NAME VARCHAR(70) COMMENT '納入先企業名称',
  SUPPLY_OPPONENT_DOMESTIC_DIV VARCHAR(2) COMMENT '納入先国内・海外区分',
  SUPPLY_OPPONENT_DOMESTIC_DIV_NAME VARCHAR(16777216) COMMENT '納入先国内・海外区分名称',
  SUPPLY_OPPONENT_COUNTRY_CD VARCHAR(3) COMMENT '納入先国コード',
  SUPPLY_OPPONENT_COUNTRY_NAME VARCHAR(50) COMMENT '納入先国名称',
  SUPPLY_OPPONENT_AREA_CD VARCHAR(13) COMMENT '納入先地域コード',
  SUPPLY_OPPONENT_AREA_NAME VARCHAR(16777216) COMMENT '納入先地域名称',
  SUPPLY_OPPONENT_BIZ_TYPE_L_DIV_CD VARCHAR(1) COMMENT '納入先業種大分類コード',
  SUPPLY_OPPONENT_BIZ_TYPE_L_DIV_NAME VARCHAR(50) COMMENT '納入先業種大分類名称',
  SUPPLY_OPPONENT_BIZ_TYPE_M_DIV_CD VARCHAR(2) COMMENT '納入先業種中分類コード',
  SUPPLY_OPPONENT_BIZ_TYPE_M_DIV_NAME VARCHAR(50) COMMENT '納入先業種中分類名称',
  SUPPLY_OPPONENT_BIZ_TYPE_S_DIV_CD VARCHAR(4) COMMENT '納入先業種小分類コード',
  SUPPLY_OPPONENT_BIZ_TYPE_S_DIV_NAME VARCHAR(50) COMMENT '納入先業種小分類名称',
  SUPPLY_OPPONENT_IR_DISCLOSE_DIV VARCHAR(2) COMMENT '納入先IR開示区分',
  SUPPLY_OPPONENT_IR_DISCLOSE_DIV_NAME VARCHAR(16777216) COMMENT '納入先IR開示区分名称',
  SUPPLY_OPPONENT_SC_AFFILIATED_COMPANY_DIV_CONSOLIDATED VARCHAR(1) COMMENT '納入先SC関係会社区分（連結）',
  SUPPLY_OPPONENT_SC_AFFILIATED_COMPANY_DIV_NAME_CONSOLIDATED VARCHAR(16777216) COMMENT '納入先SC関係会社区分名称（連結）',
  SUPPLY_OPPONENT_SC_AFFILIATED_COMPANY_DIV_SECURITIES_EXCHANGE_LAW VARCHAR(16777216) COMMENT '納入先SC関係会社区分（証取法）',
  SUPPLY_OPPONENT_SC_AFFILIATED_COMPANY_DIV_NAME_SECURITIES_EXCHANGE_LAW VARCHAR(16777216) COMMENT '納入先SC関係会社区分名称（証取法）',
  SUPPLY_OPPONENT_SCS_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT '納入先SCS関係会社区分',
  SUPPLY_OPPONENT_SCS_AFFILIATED_COMPANY_DIV_NAME VARCHAR(16777216) COMMENT '納入先SCS関係会社区分名称',
  SUPPLY_OPPONENT_SUMITOMO_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT '納入先住友関連会社区分',
  SUPPLY_OPPONENT_SUMITOMO_AFFILIATED_COMPANY_DIV_NAME VARCHAR(16777216) COMMENT '納入先住友関連会社区分名称',
  SUPPLY_OPPONENT_BIZ_ASSOCIATE_DIV VARCHAR(1) COMMENT '納入先取引先区分',
  SUPPLY_OPPONENT_BIZ_ASSOCIATE_DIV_NAME VARCHAR(16777216) COMMENT '納入先取引先区分名称',
  SUPPLY_OPPONENT_PARENT_COMPANY_CD VARCHAR(15) COMMENT '納入先親会社コード',
  SUPPLY_OPPONENT_PARENT_COMPANY_NAME1 VARCHAR(70) COMMENT '納入先親会社名称１',
  SUPPLY_OPPONENT_PARENT_COMPANY_NAME2 VARCHAR(50) COMMENT '納入先親会社名称２',
  END_USR_CD VARCHAR(15) COMMENT 'エンドユーザコード',
  END_USR_NAME1 VARCHAR(70) COMMENT 'エンドユーザ名称１',
  END_USR_NAME2 VARCHAR(50) COMMENT 'エンドユーザ名称２',
  DETAIL_END_USR_NAME1 VARCHAR(70) COMMENT '明細エンドユーザ名称１',
  DETAIL_END_USR_NAME2 VARCHAR(50) COMMENT '明細エンドユーザ名称２',
  DETAIL_END_USR_NAME3 VARCHAR(50) COMMENT '明細エンドユーザ名称３',
  END_USR_COMPANY_CD VARCHAR(15) COMMENT 'エンドユーザ企業コード',
  END_USR_COMPANY_NAME VARCHAR(70) COMMENT 'エンドユーザ企業名称',
  END_USR_DOMESTIC_DIV VARCHAR(2) COMMENT 'エンドユーザ国内・海外区分',
  END_USR_DOMESTIC_DIV_NAME VARCHAR(16777216) COMMENT 'エンドユーザ国内・海外区分名称',
  END_USR_COUNTRY_CD VARCHAR(3) COMMENT 'エンドユーザ国コード',
  END_USR_COUNTRY_NAME VARCHAR(50) COMMENT 'エンドユーザ国名称',
  END_USR_AREA_CD VARCHAR(13) COMMENT 'エンドユーザ地域コード',
  END_USR_AREA_NAME VARCHAR(16777216) COMMENT 'エンドユーザ地域名称',
  END_USR_BIZ_TYPE_L_DIV_CD VARCHAR(1) COMMENT 'エンドユーザ業種大分類コード',
  END_USR_BIZ_TYPE_L_DIV_NAME VARCHAR(50) COMMENT 'エンドユーザ業種大分類名称',
  END_USR_BIZ_TYPE_M_DIV_CD VARCHAR(2) COMMENT 'エンドユーザ業種中分類コード',
  END_USR_BIZ_TYPE_M_DIV_NAME VARCHAR(50) COMMENT 'エンドユーザ業種中分類名称',
  END_USR_BIZ_TYPE_S_DIV_CD VARCHAR(4) COMMENT 'エンドユーザ業種小分類コード',
  END_USR_BIZ_TYPE_S_DIV_NAME VARCHAR(50) COMMENT 'エンドユーザ業種小分類名称',
  END_USR_IR_DISCLOSE_DIV VARCHAR(2) COMMENT 'エンドユーザIR開示区分',
  END_USR_IR_DISCLOSE_DIV_NAME VARCHAR(16777216) COMMENT 'エンドユーザIR開示区分名称',
  END_USR_SC_AFFILIATED_COMPANY_DIV_CONSOLIDATED VARCHAR(1) COMMENT 'エンドユーザSC関係会社区分（連結）',
  END_USR_SC_AFFILIATED_COMPANY_DIV_NAME_CONSOLIDATED VARCHAR(16777216) COMMENT 'エンドユーザSC関係会社区分名称（連結）',
  END_USR_SC_AFFILIATED_COMPANY_DIV_SECURITIES_EXCHANGE_LAW VARCHAR(2) COMMENT 'エンドユーザSC関係会社区分（証取法）',
  END_USR_SC_AFFILIATED_COMPANY_DIV_NAME_SECURITIES_EXCHANGE_LAW VARCHAR(16777216) COMMENT 'エンドユーザSC関係会社区分名称（証取法）',
  END_USR_SCS_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT 'エンドユーザSCS関係会社区分',
  END_USR_SCS_AFFILIATED_COMPANY_DIV_NAME VARCHAR(16777216) COMMENT 'エンドユーザSCS関係会社区分名称',
  END_USR_SUMITOMO_AFFILIATED_COMPANY_DIV VARCHAR(2) COMMENT 'エンドユーザ住友関連会社区分',
  END_USR_SUMITOMO_AFFILIATED_COMPANY_DIV_NAME VARCHAR(16777216) COMMENT 'エンドユーザ住友関連会社区分名称',
  END_USR_BIZ_ASSOCIATE_DIV VARCHAR(1) COMMENT 'エンドユーザ取引先区分',
  END_USR_BIZ_ASSOCIATE_DIV_NAME VARCHAR(16777216) COMMENT 'エンドユーザ取引先区分名称',
  END_USR_PARENT_COMPANY_CD VARCHAR(15) COMMENT 'エンドユーザ親会社コード',
  END_USR_PARENT_COMPANY_NAME1 VARCHAR(70) COMMENT 'エンドユーザ親会社名称１',
  END_USR_PARENT_COMPANY_NAME2 VARCHAR(50) COMMENT 'エンドユーザ親会社名称２',
  INTERNAL_DIV VARCHAR(2) COMMENT '社内外区分',
  INTERNAL_DIV_NAME VARCHAR(16777216) COMMENT '社内外区分名称',
  CONTRACT_VARIATION_DIV VARCHAR(2) COMMENT '契約形態区分',
  CONTRACT_VARIATION_DIV_NAME VARCHAR(8) COMMENT '契約形態区分名称',
  REVENUE_CHARGE_STANDARD_DIV VARCHAR(2) COMMENT '売上計上基準区分',
  REVENUE_CHARGE_STANDARD_DIV_NAME VARCHAR(16777216) COMMENT '売上計上基準区分名称',
  INSPECTION_VARIATION_DIV VARCHAR(2) COMMENT '検収形態区分',
  INSPECTION_VARIATION_DIV_NAME VARCHAR(16777216) COMMENT '検収形態区分名称',
  SETTLE_VARIATION_DIV VARCHAR(2) COMMENT '精算形態区分',
  SETTLE_VARIATION_DIV_NAME VARCHAR(16777216) COMMENT '精算形態区分名称',
  MNGR_UNIT_DIV VARCHAR(2) COMMENT '管理単位区分',
  MNGR_UNIT_DIV_NAME VARCHAR(16777216) COMMENT '管理単位区分名称',
  SALES_CONTRACT_OUTSTANDING_FLG VARCHAR(1) COMMENT '売契約未済フラグ',
  SALES_CONTRACT_OUTSTANDING_FLG_NAME VARCHAR(16777216) COMMENT '売契約未済フラグ名称',
  RECV_PERIOD_CHARGE_FLG VARCHAR(1) COMMENT '受注期間計上フラグ',
  RECV_PERIOD_CHARGE_FLG_NAME VARCHAR(16777216) COMMENT '受注期間計上フラグ名称',
  CURRENCY_CD VARCHAR(3) COMMENT '通貨コード',
  SALES_OPERATOR_NO VARCHAR(6) COMMENT '営業担当者No',
  SALES_OPERATOR_NAME VARCHAR(101) COMMENT '営業担当者名称',
  OFFICE_WORK_OPERATOR_NO VARCHAR(6) COMMENT '事務担当者No',
  OFFICE_WORK_OPERATOR_NAME VARCHAR(101) COMMENT '事務担当者名称',
  THIS_MONTH_RESULTS_ACCRUAL_FLG VARCHAR(1) COMMENT '当月実績発生フラグ',
  THIS_MONTH_ACCOUNTBOOK_ACCRUAL_FLG_NAME VARCHAR(16777216) COMMENT '当月実績発生フラグ名称',
  THIS_YEAR_ACCOUNTBOOK_ACCRUAL_FLG VARCHAR(1) COMMENT '年度内実績発生フラグ',
  THIS_YEAR_ACCOUNTBOOK_ACCRUAL_FLG_NAME VARCHAR(16777216) COMMENT '年度内実績発生フラグ名称',
  PAST_F_YEAR_ACCOUNTBOOK_ACCRUAL_FLG VARCHAR(1) COMMENT '過年度実績発生フラグ',
  PAST_F_YEAR_ACCOUNTBOOK_ACCRUAL_FLG_NAME VARCHAR(16777216) COMMENT '過年度実績発生フラグ名称',
  RESULT_PROGRESS_RATE NUMBER(38,0) COMMENT 'WBS進捗率',
  WORKS_EXPENSE_RATE NUMBER(38,0) COMMENT '工事費用割合',
  COMPLETE_FLG VARCHAR(1) COMMENT '完了フラグ',
  COMPLETE_FLG_NAME VARCHAR(16777216) COMMENT '完了フラグ名称',
  DEL_FLG VARCHAR(1) COMMENT '削除フラグ',
  INSIDE_WK_HOUR NUMBER(7,3) COMMENT '社員工数',
  TEMP_STAFF_WK_HOUR NUMBER(7,3) COMMENT '派遣工数',
  OUTSIDE_COMPANY_REVENUE_AMT NUMBER(14,0) COMMENT '社外売上高',
  PROGRESS_STANDARD_REVENUE_AMT NUMBER(14,0) COMMENT '進行基準売上高',
  OUTSIDE_COMPANY_REVENUE_AMT_SUM NUMBER(14,0) COMMENT '社外売上高合計',
  INSIDE_COMPANY_REVENUE_AMT NUMBER(14,0) COMMENT '社内売上高',
  REVENUE_AMT_SUM NUMBER(14,0) COMMENT '売上高合計',
  REVENUE_AMT_SUM_PROSPECT NUMBER(14,0) COMMENT '売上高合計（見込）',
  REVENUE_AMT_SUM_DIFFERENCE NUMBER(14,0) COMMENT '売上高合計差異',
  BEFORE_PRORATE_OUTSIDE_COMPANY_REVENUE_AMT NUMBER(14,0) COMMENT '按分前社外売上高',
  BEFORE_PRORATE_INSIDE_COMPANY_REVENUE_AMT NUMBER(14,0) COMMENT '按分前社内売上高',
  SYSTEM_PURCHASE_AMT NUMBER(14,0) COMMENT 'システム仕入',
  LABOR_COSTS_AMT_DIRECT NUMBER(14,0) COMMENT '人件費（直接）',
  LABOR_COSTS_OVERTIME_AMT_DIRECT NUMBER(14,0) COMMENT '人件費残業（直接）',
  AGENCY_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '委託費（直接）',
  INSIDE_COMPANY_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '社内費用（直接）',
  MATERIAL_EXPENSE_MISC_AMT_DIRECT NUMBER(14,0) COMMENT '資材費その他（直接）',
  COMMUNICATION_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '通信費（直接）',
  COMPUTER_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '電算機及び関連費（直接）',
  EQUIPMENT_RENT_AMT_DIRECT NUMBER(14,0) COMMENT '設備賃借料（直接）',
  EQUIPMENT_RENT_DISTRIBUTION_AMT_DIRECT NUMBER(14,0) COMMENT '設備賃借料付替（直接）',
  MISC_EXPENSES_AMT_DIRECT NUMBER(14,0) COMMENT '諸雑費（直接）',
  TRANSPORT_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '旅費交通費（直接）',
  OFFICE_CONSUMABLES_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '事務消耗品費（直接）',
  REPAIRS_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '営繕費（直接）',
  DEPRECIATION_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '減価償却費（直接）',
  OTHER_CALCULATION_TRANSFER_AMT_DIRECT NUMBER(14,0) COMMENT '他勘定振替（直接）',
  MEMBERSHIP_FEE_EXPENSE_AMT_DIRECT NUMBER(14,0) COMMENT '諸会費（直接）',
  WK_PROGRESS_ITEM_PL_AMT NUMBER(14,0) COMMENT '仕掛品P/L',
  DIRECT_COST_AMT_SUM NUMBER(14,0) COMMENT '直接原価合計',
  DIRECT_COST_AMT_PROSPECT NUMBER(14,0) COMMENT '直接原価（見込）',
  DIRECT_COST_AMT_DIFFERENCE NUMBER(14,0) COMMENT '直接原価差異',
  REVENUE_PROFIT NUMBER(14,0) COMMENT '売上粗利益',
  REVENUE_PROFIT_AMT_PROSPECT NUMBER(14,0) COMMENT '売上粗利益（見込）',
  REVENUE_PROFIT_AMT_DIFFERENCE NUMBER(14,0) COMMENT '売上粗利益差異',
  LABOR_COSTS_AMT_INDIRECT NUMBER(14,0) COMMENT '人件費（間接）',
  LABOR_COSTS_OVERTIME_AMT_INDIRECT NUMBER(14,0) COMMENT '人件費残業（間接）',
  AGENCY_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '委託費（間接）',
  OFFICE_WORK_AGENCY_EXPENSE_AMT NUMBER(14,0) COMMENT '事務委託費',
  INSIDE_COMPANY_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '社内費用（間接）',
  INSIDE_COMPANY_EXPENSE_AMT_INDIRECT_DM NUMBER(14,0) COMMENT '社内費用（間接）（割掛）',
  MATERIAL_EXPENSE_MISC_AMT_INDIRECT NUMBER(14,0) COMMENT '資材費その他（間接）',
  TRANSPORT_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '旅費・交通費（間接）',
  COMMUNICATION_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '通信費（間接）',
  COMPUTER_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '電算機及び関連費（間接）',
  EQUIPMENT_RENT_AMT_INDIRECT NUMBER(14,0) COMMENT '設備賃借料（間接）',
  EQUIPMENT_RENT_DISTRIBUTION_AMT_INDIRECT NUMBER(14,0) COMMENT '設備賃借料付替（間接）',
  PAY_FEE_AMT_INDIRECT NUMBER(14,0) COMMENT '支払手数料（間接）',
  FARE_EXPENSES_AMT_INDIRECT NUMBER(14,0) COMMENT '運賃諸掛（間接）',
  IMPORT_ITEM_PURCHASE_EXPENSES_AMT_INDIRECT NUMBER(14,0) COMMENT '輸入商品仕入諸掛（間接）',
  LOGISTICS_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '物流費（間接）',
  MISC_EXPENSES_AMT_INDIRECT NUMBER(14,0) COMMENT '諸雑費（間接）',
  OFFICE_CONSUMABLES_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '事務消耗品費（間接）',
  EDUCATION_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '教育訓練費（間接）',
  MEMBERSHIP_FEE_AMT_INDIRECT NUMBER(14,0) COMMENT '諸会費（間接）',
  REPAIRS_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '営繕費（間接）',
  DEPRECIATION_EXPENSE_AMT_INDIRECT NUMBER(14,0) COMMENT '減価償却費（間接）',
  OTHER_CALCULATION_TRANSFER_AMT_INDIRECT NUMBER(14,0) COMMENT '他勘定振替（間接）',
  INDIRECT_COSTALLOC_AMT NUMBER(14,0) COMMENT '間接配賦',
  INDIRECT_COST_AMT_SUM NUMBER(14,0) COMMENT '間接原価合計',
  WHOLLY_COST_AMT_SUM NUMBER(14,0) COMMENT '総原価合計',
  WHOLLY_COST_AMT_PROSPECT NUMBER(14,0) COMMENT '総原価（見込）',
  WHOLLY_COST_AMT_DIFFERENCE NUMBER(14,0) COMMENT '総原価差異',
  REVENUE_WHOLLY_PROFIT NUMBER(14,0) COMMENT '売上総利益',
  LABOR_COSTS_AMT_SGA NUMBER(14,0) COMMENT '人件費（販管費）',
  MISC_LABOR_COSTS_AMT_SGA NUMBER(14,0) COMMENT 'その他人件費（販管費）',
  LABOR_COSTS_OVERTIME_AMT_SGA NUMBER(14,0) COMMENT '人件費残業（販管費）',
  SALARY_AMT_SGA NUMBER(14,0) COMMENT '給与（販管費）',
  BONUS_AMT_SGA NUMBER(14,0) COMMENT '賞与（販管費）',
  RETIRE_PAYMENT_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '退職給付費用（販管費）',
  LEGAL_WELFARE_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '法定福利費（販管費）',
  TRAVEL_EXPENSES_AMT_SGA NUMBER(14,0) COMMENT '定期代等（販管費）',
  OVERTIME_AMT_SGA NUMBER(14,0) COMMENT '残業（販管費）',
  AGENCY_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '委託費（販管費）',
  OFFICE_WORK_AGENCY_EXPENSE_AMT_TEMP_STAFF NUMBER(14,0) COMMENT '事務委託費（派遣等）',
  TRANSPORT_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '旅費交通費（販管費）',
  COMMUNICATION_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '通信費（販管費）',
  OFFICE_CONSUMABLES_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '事務用消耗品費（販管費）',
  COMPUTER_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '電算機及び関連費（販管費）',
  EDUCATION_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '教育訓練費（販管費）',
  BOOKS_INVESTIGATION_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '図書調査費（販管費）',
  MEMBERSHIP_FEE_AMT_SGA NUMBER(14,0) COMMENT '諸会費（販管費）',
  EQUIPMENT_RENT_AMT_SGA NUMBER(14,0) COMMENT '設備賃借料（販管費）',
  EQUIPMENT_RENT_DISTRIBUTION_AMT_SGA NUMBER(14,0) COMMENT '設備賃借料付替（販管費）',
  REPAIRS_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '営繕費（販管費）',
  DEPRECIATION_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '減価償却費（販管費）',
  RESEARCH_EXPENSE_AMT_SGA NUMBER(14,0) COMMENT '研究開発費（販管費）',
  TAX_ACCOUNTING_AMT_SGA NUMBER(14,0) COMMENT '租税課金（販管費）',
  WELFARE_COSTS_AMT_SGA NUMBER(14,0) COMMENT '厚生費（販管費）',
  ADVERTISING_EXPENSES_AMT_SGA NUMBER(14,0) COMMENT '広告費（販管費）',
  MISC_EXPENSES_AMT_SGA NUMBER(14,0) COMMENT '諸雑費（販管費）',
  BAD_DEBTS_ALLOWANCE_LOSS_AMT_SGA NUMBER(14,0) COMMENT '貸倒引当金繰入損（販管費）',
  INSIDE_COMPANY_RECV_PAYMENT_SGA_AMT_SGA NUMBER(14,0) COMMENT '社内受払販管費（販管費）',
  INSIDE_COMPANY_RECV_PAYMENT_SGA_AMT_SGA_DM NUMBER(14,0) COMMENT '社内受払販管費（販管費）（割掛）',
  ALL_COMPANY_INDIRECT_COSTS_BEAR_AMT NUMBER(14,0) COMMENT '全社間接費用負担額',
  SGA_AMT_SUM NUMBER(14,0) COMMENT '販管費合計',
  SALES_PROFIT_AMT NUMBER(14,0) COMMENT '営業利益',
  NON_OPERATING_PROFIT_AMT NUMBER(14,0) COMMENT '営業外収益',
  NON_OPERATING_EXPENSE_AMT NUMBER(14,0) COMMENT '営業外費用',
  NON_OPERATING_PROFIT_AND_LOSS_AMT NUMBER(14,0) COMMENT '営業外損益',
  ORDINARY_PROFIT_AMT NUMBER(14,0) COMMENT '経常利益',
  SPECIAL_PROFIT_AMT NUMBER(14,0) COMMENT '特別利益',
  SPECIAL_AMT NUMBER(14,0) COMMENT '特別損失',
  SPECIAL_PROFIT_AND_LOSS_AMT NUMBER(14,0) COMMENT '特別損益',
  BEFORE_TAX_CURRENT_PERIOD_PROFIT_AMT NUMBER(14,0) COMMENT '税引前当期利益',
  CORPORATION_TAX_AMT_AMT NUMBER(14,0) COMMENT '法人税等',
  AFTER_TAX_CURRENT_PERIOD_PROFIT_AMT NUMBER(14,0) COMMENT '税引後当期利益',
  WK_PROGRESS_ITEM_PL_AMT_INDIRECT NUMBER(14,0) COMMENT '仕掛品P/L（間接）',
  RECV_AMT_CONTRACT_STANDARD NUMBER(14,0) COMMENT '受注金額（契約基準）',
  RECV_REMAIN_AMT_CONTRACT_STANDARD NUMBER(14,0) COMMENT '受注残高（契約基準）',
  AUTO_ONGOING_FLG VARCHAR(1) COMMENT '自動継続有無フラグ',
  AUTO_ONGOING_FLG_NAME VARCHAR(16777216) COMMENT '自動継続有無フラグ名称',
  RECV_VER_NUM VARCHAR(4) COMMENT '受注最新版数',
  RECV_DEL_FLG VARCHAR(1) COMMENT '受注削除フラグ',
  DEL_FLG_NAME VARCHAR(16777216) COMMENT '受注削除フラグ名称',
  RECRUIT_EXPENSES_AMT NUMBER(14,0) COMMENT '募集費',
  FINANCE_PROFIT_AMT NUMBER(14,0) COMMENT '金融収益',
  FINANCE_EXPENSE_AMT NUMBER(14,0) COMMENT '金融費用',
  FINANCE_PROFIT_AND_LOSS_AMT NUMBER(14,0) COMMENT '金融損益',
  OTHER_PROFIT_AMT NUMBER(14,0) COMMENT 'その他の収益',
  OTHER_EXPENSE_AMT NUMBER(14,0) COMMENT 'その他の費用',
  OTHER_PROFIT_AND_LOSS_AMT NUMBER(14,0) COMMENT 'その他損益',
  BEFORE_TAX_CURRENT_PERIOD_PROFIT_AMT_2 NUMBER(14,0) COMMENT '税引前当期利益２',
  AFTER_TAX_CURRENT_PERIOD_PROFIT_AMT_2 NUMBER(14,0) COMMENT '税引後当期利益２',
  ENTERTAINMENT_EXPENSES NUMBER(14,0) COMMENT '交際費',
  SALES_PROFIT_AMT_AFTER_ALLOCATION NUMBER(14,0) COMMENT '営業利益（負担後）',
  CONTRACT_SCHEDULED_D DATE COMMENT '契約締結予定日',
  SALES_OUTSTANDING_LICENSE_D DATE COMMENT '売未済申請許可日',
  CONTRACT_PERIOD_FROM_D DATE COMMENT '契約期間開始日',
  CONTRACT_PERIOD_TO_D DATE COMMENT '契約期間終了日',
  WK_PERIOD_FROM_D DATE COMMENT '作業期間開始日',
  WK_PERIOD_TO_D DATE COMMENT '作業期間終了日',
  CONTRACT_D DATE COMMENT '契約締結日',
  RECV_MOD_D DATE COMMENT '受注変更日',
  UNOFFICIAL_NOTICE_TAKE_D DATE COMMENT '内示受領日',
  MNGR_UNIT_PERIOD_FROM_D DATE COMMENT '管理単位期間開始日',
  MNGR_UNIT_PERIOD_TO_D DATE COMMENT '管理単位期間終了日',
  PERIOD_CHARGE_CANCEL_D DATE COMMENT '期間計上解約日',
  DELIVERY_DEADLINE DATE COMMENT '納期',
  OPERATIONAL_DATETIME TIMESTAMP_LTZ(9) COMMENT '処理日時',
  CONTRACT_PERIOD_FROM_YMD DATE COMMENT '受注契約期間開始日',
  CONTRACT_PERIOD_TO_YMD DATE COMMENT '受注契約期間終了日',
  WK_PERIOD_FROM_YMD DATE COMMENT '受注作業期間開始日',
  WK_PERIOD_TO_YMD DATE COMMENT '受注作業期間終了日',
  MOD_DATETIME TIMESTAMP_LTZ(9) COMMENT '受注最終更新日時',
  PRIME_MNGR_UNIT_NO VARCHAR(10) COMMENT 'プライム管理単位No',
  PRIME_MNGR_UNIT_NAME VARCHAR(100) COMMENT 'プライム管理単位名称',
  PRIME_MNGR_DIVISION_CD VARCHAR(10) COMMENT 'プライム管理課コード',
  PRIME_MNGR_DIVISION_NAME VARCHAR(40) COMMENT 'プライム管理課名称',
  PRIME_MNGR_UNIT_SALES_OPPONENT_CD VARCHAR(15) COMMENT 'プライム管理単位（販売先コード）',
  PRIME_MNGR_UNIT_SALES_OPPONENT_NAME1 VARCHAR(70) COMMENT 'プライム管理単位（販売先名１）',
  PRIME_MNGR_UNIT_SALES_OPPONENT_NAME2 VARCHAR(50) COMMENT 'プライム管理単位（販売先名２）',
  PRIME_MNGR_UNIT_SALES_OPPONENT_COMPANY_CD VARCHAR(15) COMMENT 'プライム管理単位（販売先企業コード）',
  PRIME_MNGR_UNIT_SALES_OPPONENT_COMPANY_NAME VARCHAR(70) COMMENT 'プライム管理単位（販売先企業名称）',
  PRIME_END_USR_COMPANY_CD VARCHAR(15) COMMENT 'プライムエンドユーザー企業コード',
  PRIME_END_USR_COMPANY_NAME VARCHAR(70) COMMENT 'プライムエンドユーザー企業名',
  PRIME_RECV_NO NUMBER(10,0) COMMENT 'プライム受注No',
  PRIME_RECV_NAME VARCHAR(100) COMMENT 'プライム受注件名',
  PRIME_MNGR_UNIT_DETAIL_NO NUMBER(4,0) COMMENT 'プライム管理単位明細No',
  PRIME_SALES_OPPONENT_COMPANY_CD VARCHAR(15) COMMENT 'プライム販売先企業コード',
  PRIME_SALES_OPPONENT_COMPANY_NAME VARCHAR(70) COMMENT 'プライム販売先企業名',
  PRIME_STOCK_FLOW_DIV VARCHAR(1) COMMENT 'プライムストックフロー区分',
  PRIME_STOCK_FLOW_NAME VARCHAR(4) COMMENT 'プライムストックフロー名',
  PRIME_TRADE_VARIATION_CATEGORY_CD VARCHAR(3) COMMENT 'プライム取引形態カテゴリコード',
  CHARGE_YMD DATE NOT NULL COMMENT '計上年月月初日',
  STOCK_FLOW_DIV VARCHAR(1) COMMENT 'ストックフロー区分',
  STOCK_FLOW_NAME VARCHAR(4) COMMENT 'ストックフロー名',
  TRADE_VARIATION_CATEGORY_CD VARCHAR(3) COMMENT '取引形態カテゴリコード',
  RECENT_SECT_DISPLAY_CD VARCHAR(10) COMMENT '最新部門表示コード',
  RECENT_APPLY_FROM_YMD DATE COMMENT '最新部門適用開始年月日',
  CLOSE_COMPLETE_FLG BOOLEAN COMMENT '締済フラグ',
  DU_DATA_REG_DATETIME TIMESTAMP_LTZ(9) NOT NULL DEFAULT LOCALTIMESTAMP() COMMENT 'データ登録日時',
  DU_DATA_MOD_DATETIME TIMESTAMP_LTZ(9) NOT NULL DEFAULT LOCALTIMESTAMP() COMMENT 'データ更新日時',
  DU_PGM_ID VARCHAR(255) NOT NULL COMMENT 'プログラムID',
  DU_DATA_SOURCE_ID VARCHAR(2) NOT NULL COMMENT 'データソースID'
)COMMENT='管理単位明細PL'
;



<DM層のデータ>
name: TT_SALES_MNGR_INDIRECT_TRANSITION_VIEW
description: 販売管理費・間接費の予算実績推移を分析するためのセマンティックビュー。年度・部門・科目別に予算、実績見込、前年実績を比較分析可能。予実差異や前年比の計算メトリクスを含む
tables:
  - name: TM_SALES_MNGR_INDIRECT_TRANSITION_BUDGET_ITEMIZE
    base_table:
      database: DB_DM_I001
      schema: SC_DM_IBU
      table: TM_SALES_MNGR_INDIRECT_TRANSITION_BUDGET_ITEMIZE
    dimensions:
      - name: BUDGET_ITEMIZE_NAME
        description: 予算科目名
        expr: BUDGET_ITEMIZE_NAME
        data_type: VARCHAR(50)
      - name: DU_DATA_SOURCE_ID
        description: データソースID
        expr: DU_DATA_SOURCE_ID
        data_type: VARCHAR(2)
      - name: DU_PGM_ID
        description: プログラムID
        expr: DU_PGM_ID
        data_type: VARCHAR(255)
      - name: SALES_MNGR_INDIRECT_DIV
        description: 販管・間接費区分
        expr: SALES_MNGR_INDIRECT_DIV
        data_type: VARCHAR(1)
      - name: SALES_MNGR_INDIRECT_ITEMIZE_CD
        description: 販管・間接費推移予算科目コード
        expr: SALES_MNGR_INDIRECT_ITEMIZE_CD
        data_type: VARCHAR(10)
    time_dimensions:
      - name: DU_DATA_MOD_DATETIME
        description: データ更新日時
        expr: DU_DATA_MOD_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_REG_DATETIME
        description: データ登録日時
        expr: DU_DATA_REG_DATETIME
        data_type: TIMESTAMP_LTZ(9)
    facts:
      - name: DISPLAY_ASC
        description: 表示順序
        expr: DISPLAY_ASC
        data_type: NUMBER(3,0)
        access_modifier: public_access
    primary_key:
      columns:
        - SALES_MNGR_INDIRECT_ITEMIZE_CD
    unique_keys:
      - columns:
          - BUDGET_ITEMIZE_NAME
  - name: TM_YEAR_SECT
    base_table:
      database: DB_DM_I001
      schema: SC_DM_IBU
      table: TM_YEAR_SECT
    dimensions:
      - name: ACCOUNTING_YEAR
        description: 会計年度
        expr: ACCOUNTING_YEAR
        data_type: VARCHAR(4)
      - name: ACCOUNTING_YEAR_YEAR
        description: 会計年度（年度付）
        expr: ACCOUNTING_YEAR_YEAR
        data_type: VARCHAR(6)
      - name: BEFORE_YEAR_RESULTS_REVENUE_ONE_HUNDRED_MILLION_OR_MORE_FLG
        description: 前年実績売上一億以上フラグ
        expr: BEFORE_YEAR_RESULTS_REVENUE_ONE_HUNDRED_MILLION_OR_MORE_FLG
        data_type: BOOLEAN
      - name: DISPLAY_ACCOUNTING_YEAR
        description: 表示用会計年度
        expr: DISPLAY_ACCOUNTING_YEAR
        data_type: VARCHAR(10)
      - name: DISPLAY_FLG
        description: 表示フラグ
        expr: DISPLAY_FLG
        data_type: BOOLEAN
      - name: DU_DATA_SOURCE_ID
        description: データソースID
        expr: DU_DATA_SOURCE_ID
        data_type: VARCHAR(2)
      - name: DU_PGM_ID
        description: プログラムID
        expr: DU_PGM_ID
        data_type: VARCHAR(255)
      - name: MANUFACTURE_SALES_SECT_AND_PERFORMANCE_MNGR_SECT_FLG
        description: 製造販売部門かつ業績管理対象部門フラグ
        expr: MANUFACTURE_SALES_SECT_AND_PERFORMANCE_MNGR_SECT_FLG
        data_type: BOOLEAN
      - name: RECENT_TRANSFER_SECT_DISPLAY_CD
        description: 最新移管先部門表示コード
        expr: RECENT_TRANSFER_SECT_DISPLAY_CD
        data_type: VARCHAR(10)
      - name: SECT_DISPLAY_ASC
        description: 部門表示順序
        expr: SECT_DISPLAY_ASC
        data_type: VARCHAR(30)
      - name: SECT_DISPLAY_CD_LAYER_2
        description: 部門表示コード（事業グループ）
        expr: SECT_DISPLAY_CD_LAYER_2
        data_type: VARCHAR(4)
      - name: SECT_DISPLAY_CD_LAYER_3
        description: 部門表示コード（事業本部）
        expr: SECT_DISPLAY_CD_LAYER_3
        data_type: VARCHAR(6)
      - name: SECT_DISPLAY_CD_LAYER_4
        description: 部門表示コード（部）
        expr: SECT_DISPLAY_CD_LAYER_4
        data_type: VARCHAR(8)
      - name: SECT_DISPLAY_CD_LAYER_5
        description: 部門表示コード（課）
        expr: SECT_DISPLAY_CD_LAYER_5
        data_type: VARCHAR(10)
      - name: SECT_NAME_AB
        description: 部門名称（略称）
        expr: SECT_NAME_AB
        data_type: VARCHAR(20)
      - name: SECT_NAME_AB_ASC
        description: 部門名称ソート用（略称）
        expr: SECT_NAME_AB_ASC
        data_type: VARCHAR(20)
      - name: SECT_NAME_ALL
        description: 部門名称（全体）
        expr: SECT_NAME_ALL
        data_type: VARCHAR(160)
      - name: SECT_NAME_ALL_ASC
        description: 部門名称ソート用（全体）
        expr: SECT_NAME_ALL_ASC
        data_type: VARCHAR(160)
      - name: SECT_NAME_LAYER_2
        description: 部門名称（事業グループ）
        expr: SECT_NAME_LAYER_2
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_2_ASC
        description: 部門名称ソート用（事業グループ）
        expr: SECT_NAME_LAYER_2_ASC
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_3
        description: 部門名称（事業本部）
        expr: SECT_NAME_LAYER_3
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_3_ASC
        description: 部門名称ソート用（事業本部）
        expr: SECT_NAME_LAYER_3_ASC
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_4
        description: 部門名称（部）
        expr: SECT_NAME_LAYER_4
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_4_ASC
        description: 部門名称ソート用（部）
        expr: SECT_NAME_LAYER_4_ASC
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_5
        description: 部門名称（課）
        expr: SECT_NAME_LAYER_5
        data_type: VARCHAR(40)
      - name: SECT_NAME_LAYER_5_ASC
        description: 部門名称ソート用（課）
        expr: SECT_NAME_LAYER_5_ASC
        data_type: VARCHAR(40)
      - name: YEAR_OUTSIDE_COMPANY_REVENUE_COMPLETE_FLG
        description: 年度内社外売上計上済フラグ
        expr: YEAR_OUTSIDE_COMPANY_REVENUE_COMPLETE_FLG
        data_type: BOOLEAN
      - name: YEAR_REVENUE_COMPLETE_FLG
        description: 年度内売上計上済フラグ
        expr: YEAR_REVENUE_COMPLETE_FLG
        data_type: BOOLEAN
      - name: YEAR_SECT_DISPLAY_CD
        description: 年度-部門表示コード
        expr: YEAR_SECT_DISPLAY_CD
        data_type: VARCHAR(15)
    time_dimensions:
      - name: DU_DATA_MOD_DATETIME
        description: データ更新日時
        expr: DU_DATA_MOD_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_REG_DATETIME
        description: データ登録日時
        expr: DU_DATA_REG_DATETIME
        data_type: TIMESTAMP_LTZ(9)
    primary_key:
      columns:
        - YEAR_SECT_DISPLAY_CD
  - name: TM_YM
    base_table:
      database: DB_DM_I001
      schema: SC_DM_IBU
      table: TM_YM
    dimensions:
      - name: DISPLAY_ACCOUNTING_YEAR
        description: 表示用会計年度
        expr: DISPLAY_ACCOUNTING_YEAR
        data_type: VARCHAR(5)
      - name: DISPLAY_ACCOUNTING_YEAR_YEAR
        description: 表示用会計年度（年度付）
        expr: DISPLAY_ACCOUNTING_YEAR_YEAR
        data_type: VARCHAR(6)
      - name: DU_DATA_SOURCE_ID
        description: データソースID
        expr: DU_DATA_SOURCE_ID
        data_type: VARCHAR(2)
      - name: DU_PGM_ID
        description: プログラムID
        expr: DU_PGM_ID
        data_type: VARCHAR(255)
      - name: HALF_YEAR
        description: 半期
        expr: HALF_YEAR
        data_type: VARCHAR(2)
      - name: MONTH
        description: 月
        expr: MONTH
        data_type: VARCHAR(3)
      - name: QUARTER
        description: 四半期
        expr: QUARTER
        data_type: VARCHAR(2)
      - name: YM
        description: 年月
        expr: YM
        data_type: VARCHAR(6)
      - name: YM_SLASH_SEPARATE
        description: 年月（スラッシュ区切り）
        expr: YM_SLASH_SEPARATE
        data_type: VARCHAR(7)
    time_dimensions:
      - name: DU_DATA_MOD_DATETIME
        description: データ更新日時
        expr: DU_DATA_MOD_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_REG_DATETIME
        description: データ登録日時
        expr: DU_DATA_REG_DATETIME
        data_type: TIMESTAMP_LTZ(9)
    facts:
      - name: ACCOUNTING_YEAR
        description: 会計年度
        expr: ACCOUNTING_YEAR
        data_type: NUMBER(4,0)
        access_modifier: public_access
      - name: HALF_YEAR_DISPLAY_ASC
        description: 半期表示順序
        expr: HALF_YEAR_DISPLAY_ASC
        data_type: NUMBER(1,0)
        access_modifier: public_access
      - name: MONTH_DISPLAY_ASC
        description: 月表示順序
        expr: MONTH_DISPLAY_ASC
        data_type: NUMBER(2,0)
        access_modifier: public_access
    primary_key:
      columns:
        - YM
  - name: TT_SALES_MNGR_INDIRECT_TRANSITION
    synonyms:
      - 管理費推移
      - 間接費推移
      - 経費推移
      - 販管間接費
      - 販管費推移
    description: 販売管理費および間接費の予算・実績・見込の推移を管理するテーブル。年度・部門別に月次の予算金額、実績見込金額、前年実績金額を保持
    base_table:
      database: DB_DM_I001
      schema: SC_DM_IBU
      table: TT_SALES_MNGR_INDIRECT_TRANSITION
    dimensions:
      - name: DU_DATA_MOD_DATETIME
        synonyms:
          - データ更新日時
          - 更新日時
          - 最終更新日時
        description: レコードが最後に更新された日時
        expr: DU_DATA_MOD_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_REG_DATETIME
        synonyms:
          - データ登録日時
          - 作成日時
          - 登録日時
        description: レコードが登録された日時
        expr: DU_DATA_REG_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_SOURCE_ID
        synonyms:
          - ソースシステムID
          - データソースID
          - データ元ID
        description: データの取得元を示すID（例：SA）
        expr: DU_DATA_SOURCE_ID
        data_type: VARCHAR(2)
      - name: DU_PGM_ID
        synonyms:
          - プログラムID
          - 処理プログラムID
          - 登録プログラム
        description: データを登録・更新したプログラムのID
        expr: DU_PGM_ID
        data_type: VARCHAR(255)
      - name: PROSPECT_CLOSE_YM
        synonyms:
          - 見込確定月
          - 見込締切月
          - 見込締年月
        description: 見込を締める年月。YYYYMM形式
        expr: PROSPECT_CLOSE_YM
        data_type: VARCHAR(6)
      - name: RESULTS_DISPLAY_MONTH
        synonyms:
          - 実績基準月
          - 実績締月
          - 実績表示月
        description: 実績を表示する基準月。YYYYMM形式（例：202512）
        expr: RESULTS_DISPLAY_MONTH
        data_type: VARCHAR(6)
      - name: SALES_MNGR_INDIRECT_ITEMIZE_CD
        synonyms:
          - 科目コード
          - 費目コード
          - 予算科目コード
        description: 販管費・間接費の予算科目を識別するコード（例：0000000001）
        expr: SALES_MNGR_INDIRECT_ITEMIZE_CD
        data_type: VARCHAR(10)
      - name: YEAR_SECT_DISPLAY_CD
        synonyms:
          - 年度セクションコード
          - 年度区分表示コード
          - 年度部門コード
        description: 年度と部門の組み合わせを示す表示コード。形式は「年度-部門ID」（例：2020-S101Y1Y1）
        expr: YEAR_SECT_DISPLAY_CD
        data_type: VARCHAR(15)
      - name: YM
        synonyms:
          - 計上年月
          - 対象年月
          - 年月
        description: 対象年月。YYYYMM形式（例：202004は2020年4月）
        expr: YM
        data_type: VARCHAR(6)
      - name: YM_MONTH
        synonyms:
          - 会計月
          - 月
          - 対象月
        description: 年月から抽出した月（1-12）。月次トレンド分析に使用
        expr: MONTH(TO_DATE(YM, 'YYYYMM'))
        data_type: NUMBER(2,0)
      - name: YM_YEAR
        synonyms:
          - 会計年度
          - 対象年
          - 年度
        description: 年月から抽出した年。年次分析に使用
        expr: YEAR(TO_DATE(YM, 'YYYYMM'))
        data_type: NUMBER(4,0)
    facts:
      - name: BUDGET_ACHIEVEMENT_RATE
        synonyms:
          - 予算消化率
          - 予算達成率
          - 予実比率
        description: 予算に対する実績見込の達成率。単位はパーセント
        expr: RESULTS_PROSPECTIVE_AMT / NULLIF(BUDGET_AMT, 0) * 100
        data_type: NUMBER(29,9)
        access_modifier: public_access
      - name: BUDGET_AMT
        synonyms:
          - 計画金額
          - 予算額
          - 予算金額
        description: 当該年月の予算金額。単位は円。サンプルでは178,835,000円などの値を保持
        expr: BUDGET_AMT
        data_type: NUMBER(17,3)
        access_modifier: public_access
      - name: BUDGET_VARIANCE
        synonyms:
          - 予算差異
          - 予算乖離額
          - 予実差異
        description: 実績見込金額と予算金額の差異。正の値は予算超過、負の値は予算未達を示す
        expr: RESULTS_PROSPECTIVE_AMT - BUDGET_AMT
        data_type: NUMBER(18,3)
        access_modifier: public_access
      - name: LAST_YEAR_RESULTS_AMT
        synonyms:
          - 昨年実績
          - 前期実績
          - 前年実績額
        description: 前年同月の実績金額。単位は円。前年比較分析に使用
        expr: LAST_YEAR_RESULTS_AMT
        data_type: NUMBER(17,3)
        access_modifier: public_access
      - name: RESULTS_PROSPECTIVE_AMT
        synonyms:
          - 見込金額
          - 実績見込額
          - 着地見込
        description: 実績見込金額。単位は円。実績と見込を合わせた着地予測額
        expr: RESULTS_PROSPECTIVE_AMT
        data_type: NUMBER(17,3)
        access_modifier: public_access
      - name: YOY_GROWTH_RATE
        synonyms:
          - 前年成長率
          - 前年比伸び率
          - 対前年増減率
        description: 前年実績に対する増減率。単位はパーセント
        expr: (RESULTS_PROSPECTIVE_AMT - LAST_YEAR_RESULTS_AMT) / NULLIF(LAST_YEAR_RESULTS_AMT, 0) * 100
        data_type: NUMBER(30,9)
        access_modifier: public_access
      - name: YOY_VARIANCE
        synonyms:
          - 前年差異
          - 前年比差額
          - 対前年増減額
        description: 実績見込金額と前年実績金額の差異。前年対比の増減額
        expr: RESULTS_PROSPECTIVE_AMT - LAST_YEAR_RESULTS_AMT
        data_type: NUMBER(18,3)
        access_modifier: public_access
    metrics:
      - name: AVG_BUDGET_AMT
        synonyms:
          - 平均予算額
          - 予算金額平均
          - 予算平均
        description: 予算金額の平均値。科目や部門別の平均予算を算出
        expr: AVG(BUDGET_AMT)
        access_modifier: public_access
      - name: AVG_RESULTS_PROSPECTIVE_AMT
        synonyms:
          - 見込平均
          - 実績見込金額平均
          - 平均見込額
        description: 実績見込金額の平均値。科目や部門別の平均見込を算出
        expr: AVG(RESULTS_PROSPECTIVE_AMT)
        access_modifier: public_access
      - name: COUNT_RECORDS
        synonyms:
          - データ件数
          - レコード件数
          - 明細数
        description: レコードの件数。科目数や部門数のカウントに使用
        expr: COUNT(*)
        access_modifier: public_access
      - name: TOTAL_BUDGET_AMT
        synonyms:
          - 総予算額
          - 予算金額合計
          - 予算総額
        description: 予算金額の合計。期間や部門別の予算総額を算出
        expr: SUM(BUDGET_AMT)
        access_modifier: public_access
      - name: TOTAL_BUDGET_VARIANCE
        synonyms:
          - 総予実差異
          - 予算差異合計
          - 予算乖離総額
        description: 予算差異の合計。全体の予算超過または未達の総額
        expr: SUM(RESULTS_PROSPECTIVE_AMT - BUDGET_AMT)
        access_modifier: public_access
      - name: TOTAL_LAST_YEAR_RESULTS_AMT
        synonyms:
          - 昨年実績総額
          - 前年実績金額合計
          - 前年総額
        description: 前年実績金額の合計。前年比較分析用の総額
        expr: SUM(LAST_YEAR_RESULTS_AMT)
        access_modifier: public_access
      - name: TOTAL_RESULTS_PROSPECTIVE_AMT
        synonyms:
          - 見込総額
          - 実績見込金額合計
          - 総見込額
        description: 実績見込金額の合計。期間や部門別の見込総額を算出
        expr: SUM(RESULTS_PROSPECTIVE_AMT)
        access_modifier: public_access
  - name: TM_REPORT_DISPLAY_DATA_MOD_DATETIME
    base_table:
      database: DB_DM_I001
      schema: SC_DM_IBU
      table: TM_REPORT_DISPLAY_DATA_MOD_DATETIME
    dimensions:
      - name: DU_DATA_SOURCE_ID
        description: データソースID
        expr: DU_DATA_SOURCE_ID
        data_type: VARCHAR(2)
      - name: DU_PGM_ID
        description: プログラムID
        expr: DU_PGM_ID
        data_type: VARCHAR(255)
      - name: REPORT_ID
        description: レポートID
        expr: REPORT_ID
        data_type: VARCHAR(8)
    time_dimensions:
      - name: DISPLAY_DATA_MOD_DATETIME
        description: 表示用データ更新日時
        expr: DISPLAY_DATA_MOD_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_MOD_DATETIME
        description: データ更新日時
        expr: DU_DATA_MOD_DATETIME
        data_type: TIMESTAMP_LTZ(9)
      - name: DU_DATA_REG_DATETIME
        description: データ登録日時
        expr: DU_DATA_REG_DATETIME
        data_type: TIMESTAMP_LTZ(9)
    primary_key:
      columns:
        - REPORT_ID
relationships:
  - name: TT_SALES_MNGR_INDIRECT_TRANSITION_TO_TM_SALES_MNGR_INDIRECT_TRANSITION_BUDGET_ITEMIZE
    left_table: TT_SALES_MNGR_INDIRECT_TRANSITION
    right_table: TM_SALES_MNGR_INDIRECT_TRANSITION_BUDGET_ITEMIZE
    relationship_columns:
      - left_column: SALES_MNGR_INDIRECT_ITEMIZE_CD
        right_column: BUDGET_ITEMIZE_NAME
  - name: TT_SALES_MNGR_INDIRECT_TRANSITION_TO_TM_YEAR_SECT
    left_table: TT_SALES_MNGR_INDIRECT_TRANSITION
    right_table: TM_YEAR_SECT
    relationship_columns:
      - left_column: YEAR_SECT_DISPLAY_CD
        right_column: YEAR_SECT_DISPLAY_CD
  - name: TT_SALES_MNGR_INDIRECT_TRANSITION_TO_TM_YM
    left_table: TT_SALES_MNGR_INDIRECT_TRANSITION
    right_table: TM_YM
    relationship_columns:
      - left_column: YM
        right_column: YM














