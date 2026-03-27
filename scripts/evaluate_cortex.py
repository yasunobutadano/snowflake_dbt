"""
Cortex Analyst 評価スクリプト
ゴールデンQAセットを使ってセマンティックモデルの回答精度を評価する
"""
import hashlib
import json
import os
import sys

import requests
import snowflake.connector


def get_snowflake_connection():
    return snowflake.connector.connect(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        password=os.environ["SNOWFLAKE_PASSWORD"],
        role=os.environ.get("SNOWFLAKE_ROLE", "DBT_CI_ROLE"),
        warehouse=os.environ.get("SNOWFLAKE_WAREHOUSE", "DBT_CI_WH"),
        database=os.environ.get("SNOWFLAKE_DATABASE", "ANALYTICS_DB"),
    )


def fetch_golden_qa_set(conn):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT question, expected_sql, expected_result_hash, category, version
        FROM ANALYTICS_DB.EVAL.GOLDEN_QA_SET
        ORDER BY category, question
    """)
    return cursor.fetchall()


def call_cortex_analyst(account, token, question, semantic_model_path):
    """Cortex Analyst REST API を呼び出してSQLを生成する"""
    url = f"https://{account}.snowflakecomputing.com/api/v2/cortex/analyst/message"
    headers = {
        "Authorization": f"Snowflake Token=\"{token}\"",
        "Content-Type": "application/json",
    }
    payload = {
        "messages": [{"role": "user", "content": [{"type": "text", "text": question}]}],
        "semantic_model_file": semantic_model_path,
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    # レスポンスからSQLを抽出
    for item in data.get("message", {}).get("content", []):
        if item.get("type") == "sql":
            return item.get("statement", "")
    return None


def execute_sql_and_hash(conn, sql):
    """SQLを実行して結果のハッシュを返す"""
    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        rows = cursor.fetchall()
        result_str = json.dumps(sorted([list(r) for r in rows], key=str))
        return hashlib.md5(result_str.encode()).hexdigest()
    except Exception as e:
        return None, str(e)


def get_jwt_token(conn):
    """Snowflake JWT トークンを取得（Cortex API 用）"""
    cursor = conn.cursor()
    cursor.execute("SELECT SYSTEM$GENERATE_SCOPED_MANAGED_ACCESS_TOKEN('cortex')")
    return cursor.fetchone()[0]


def main():
    conn = get_snowflake_connection()
    account = os.environ["SNOWFLAKE_ACCOUNT"]
    semantic_model_path = "@ANALYTICS_DB.PUBLIC.SEMANTIC_MODELS/fact_pl_by_unit.yaml"

    qa_set = fetch_golden_qa_set(conn)
    if not qa_set:
        print("警告: ゴールデンQAセットが空です")
        sys.exit(0)

    token = get_jwt_token(conn)

    results = []
    for question, expected_sql, expected_hash, category, version in qa_set:
        result = {"question": question, "category": category}

        # Cortex Analyst に質問送信
        generated_sql = call_cortex_analyst(account, token, question, semantic_model_path)

        if generated_sql is None:
            result["status"] = "no_response"
            results.append(result)
            continue

        result["generated_sql"] = generated_sql

        # 生成SQLを実行してハッシュ取得
        result_hash = execute_sql_and_hash(conn, generated_sql)

        if result_hash is None:
            result["status"] = "syntax_error"
        elif result_hash == expected_hash:
            result["status"] = "pass"
        else:
            result["status"] = "fail"
            result["expected_hash"] = expected_hash
            result["actual_hash"] = result_hash

        results.append(result)

    # KPI 集計
    total = len(results)
    no_response = sum(1 for r in results if r["status"] == "no_response")
    syntax_errors = sum(1 for r in results if r["status"] == "syntax_error")
    passed = sum(1 for r in results if r["status"] == "pass")
    failed = sum(1 for r in results if r["status"] == "fail")

    response_rate = (total - no_response) / total if total > 0 else 0
    syntax_error_rate = syntax_errors / total if total > 0 else 0
    sql_match_rate = passed / (total - no_response - syntax_errors) if (total - no_response - syntax_errors) > 0 else 0

    # 閾値チェック
    quality_passed = (
        sql_match_rate >= 0.90
        and syntax_error_rate == 0.0
        and response_rate >= 0.95
    )

    report = {
        "passed": quality_passed,
        "total_cases": total,
        "passed_cases": passed,
        "failed_cases": failed + syntax_errors + no_response,
        "sql_match_rate": sql_match_rate,
        "syntax_error_rate": syntax_error_rate,
        "response_rate": response_rate,
        "details": results,
    }

    with open("eval_report.json", "w") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(json.dumps({k: v for k, v in report.items() if k != "details"}, indent=2, ensure_ascii=False))

    if not quality_passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
