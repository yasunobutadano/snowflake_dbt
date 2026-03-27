# AWS CI/CD アーキテクチャ設計書
## dbt + Snowflake + Cortex Analyst + Claude Code on Bedrock

> **背景:** 会社ポリシーによりGitHub Actionsは使用不可。AWS CodePipeline/CodeBuild/EventBridgeで代替し、ローカルで使用しているClaude CodeもAmazon Bedrockに移行する。

---

## 1. 現状 vs 移行後 比較

| | 現状（ローカル） | 移行後（AWS） |
|---|---|---|
| **IDE・開発環境** | VS Code / Cursor（Mac） | ローカルIDE継続 または AWS Cloud9 |
| **コーディング支援AI** | Claude Code（Anthropic API） | Claude Code（Amazon Bedrock） |
| **CI/CDトリガー** | 開発者が手動実行 | GitHubイベントを自動検知 |
| **CI/CDエンジン** | GitHub Actions（使用不可） | AWS CodePipeline + CodeBuild |
| **CI/CD内のClaude Code** | なし（手動のみ） | AWS CodeBuild上で自動実行 |
| **LLM認証** | Anthropic APIキー | Amazon Bedrock（IAMロール、キー不要） |
| **Snowflake認証** | `.env` / `settings.local.json` | AWS Secrets Manager |
| **ログ管理** | ローカル | CloudWatch Logs（30日保持） |

---

## 2. IDE の位置づけ — 開発者の仕事机

IDEはパイプラインの「入り口よりさらに上流」に位置する。コードを書いてGitHubにpushすることでCI/CDが動き始める。

```
  ────────────────────────────────────────────────────────────────────────
  開発者の手元（IDE層）                  GitHub経由でAWS CI/CDへ渡す
  ────────────────────────────────────────────────────────────────────────

  選択肢A: ローカルIDE (現状・継続可)
  ┌──────────────────────────────────────┐
  │  VS Code / Cursor (Mac)              │
  │                                      │
  │  ┌────────────────────────────────┐  │
  │  │  Claude Code CLI               │  │    git push / PR作成
  │  │  (Anthropic API または Bedrock) │  │ ──────────────────────▶  GitHub
  │  └────────────────────────────────┘  │
  │  dbt, Python, Snowflake CLI          │
  │  MCP: mcp-snowflake-server           │
  └──────────────────────────────────────┘

  選択肢B: クラウドIDE (オプション)
  ┌──────────────────────────────────────┐
  │  AWS Cloud9 または                    │
  │  Amazon CodeCatalyst (Dev Env)        │
  │                                      │
  │  ┌────────────────────────────────┐  │
  │  │  Claude Code CLI               │  │    git push / PR作成
  │  │  (Amazon Bedrock / IAMロール)   │  │ ──────────────────────▶  GitHub
  │  └────────────────────────────────┘  │
  │  dbt, Python: 環境構築済みコンテナ   │
  │  ブラウザから操作可能                │
  └──────────────────────────────────────┘

  ※ どちらの選択肢でも GitHub にpushした後の動作は同一
  ※ 選択肢Bはローカル環境不要・チーム共通の開発環境を持てる利点がある
```

---

## 3. 全体アーキテクチャ図（IDE → AWS → Snowflake）

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                       開発者 IDE（ローカル or Cloud9）                           │
│              コード編集 → Claude Code でレビュー・修正 → git push               │
└─────────────────────────────────────┬───────────────────────────────────────────┘
                                      │ git push / PR作成
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              GitHub Repository                                  │
│                          PR opened / Push to main                               │
└───────────────┬──────────────────────┬──────────────────────┬───────────────────┘
                │                      │                      │
         PR: models/**          Push: main             PR: semantic_model/**
                │                      │                      │
                ▼                      ▼                      ▼
┌──────────────────────────────────────────────────────────────────────────────────┐
│                           AWS エントリー層                                        │
│                                                                                  │
│   API Gateway  ──▶  Lambda: WebhookRouter  ──▶  EventBridge (dbt-cicd-bus)      │
│   (Webhook受信)       (HMAC検証・振り分け)       (イベントルーティング)            │
└───────────────┬──────────────────────┬──────────────────────┬───────────────────┘
                │                      │                      │
         dbt-ci イベント         dbt-cd イベント        cortex-eval イベント
                │                      │                      │
                ▼                      ▼                      ▼
┌──────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│  CodePipeline    │    │  CodePipeline     │    │  CodePipeline       │
│  dbt-ci-pipeline │    │  dbt-cd-pipeline  │    │  cortex-eval-       │
│                  │    │                   │    │  pipeline           │
│ 1. FetchState    │    │ 1. Source         │    │ 1. Source           │
│    (S3 manifest) │    │    (main branch)  │    │    + Stage upload   │
│ 2. CIBuild       │    │ 2. ProdBuild      │    │ 2. EvalBuild        │
│    (dbt test)    │    │    (dbt run/test) │    │    (eval_cortex.py) │
│ 3. Notify        │    │ 3. Notify         │    │ 3. Notify           │
└────────┬─────────┘    └────────┬──────────┘    └──────────┬──────────┘
         │                       │                           │
         ▼                       ▼                           ▼
┌──────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   CodeBuild      │    │   CodeBuild       │    │   CodeBuild         │
│   dbt-ci-build   │    │   dbt-cd-build    │    │   cortex-eval-build │
│                  │    │                   │    │                     │
│ + Claude Code    │    │ + Claude Code     │    │ + Claude Code       │
│   on Bedrock     │    │   on Bedrock      │    │   on Bedrock        │
│   (エラー分析)   │    │   (サマリー生成)  │    │   (レポート生成)    │
└────────┬─────────┘    └────────┬──────────┘    └──────────┬──────────┘
         │                       │                           │
         ▼                       ▼                           ▼
┌──────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│    Snowflake     │    │    Snowflake      │    │    Snowflake        │
│   DBT_CI_WH(XS)  │    │  DBT_PROD_WH(S+) │    │  Cortex Analyst API │
│   PR_<N> schema  │    │  SC_DW_BU        │    │  ANALYTICS_DB.EVAL  │
│   (一時・自動削除)│    │  SC_DM_BU        │    │  GOLDEN_QA_SET      │
└────────┬─────────┘    └────────┬──────────┘    └──────────┬──────────┘
         │                       │                           │
         ▼                       ▼                           ▼
┌──────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│     GitHub       │    │     Slack        │    │     GitHub          │
│  Commit Status   │    │  #data-pipeline  │    │  PR Comment         │
│  success/failure │    │  -alerts         │    │  (評価レポート)      │
│  (マージ制御)    │    │  (デプロイ通知)  │    │  (マージ制御)       │
└──────────────────┘    └──────────────────┘    └─────────────────────┘

共通インフラ:
  ┌──────────────────────────────────────────────────────────┐
  │  AWS Secrets Manager  │  Amazon S3           │  CloudWatch │
  │  snowflake/ci-creds   │  state/main/         │  Logs       │
  │  snowflake/prod-creds │  manifest.json       │  30日保持   │
  │  github/integration   │  reports/cortex/<PR>/│             │
  │  slack/notifications  │                      │             │
  └──────────────────────────────────────────────────────────┘
```

---

## 3. Claude Code on Bedrock — ローカルからAWSへの移行

```
  現状: ローカル環境                      移行後: AWS環境
  ─────────────────────                  ─────────────────────────────────

  ┌──────────────────┐                   ┌──────────────────────────────┐
  │  Developer (Mac) │                   │  AWS CodeBuild               │
  │                  │                   │  (Amazon Linux 2023)         │
  │  Claude Code CLI │                   │                              │
  │  (手動起動)      │                   │  Claude Code CLI             │
  └────────┬─────────┘                   │  (buildspec で自動起動)      │
           │                             └──────────────┬───────────────┘
           │ APIキー認証                               │ IAMロール認証
           ▼                                           ▼ (APIキー不要)
  ┌──────────────────┐                   ┌──────────────────────────────┐
  │  Anthropic API   │                   │  Amazon Bedrock              │
  │  claude-sonnet   │                   │  anthropic.claude-sonnet-4-6 │
  └────────┬─────────┘                   └──────────────┬───────────────┘
           │                                           │
           ▼                                           ▼
  ┌──────────────────┐                   ┌──────────────────────────────┐
  │  ツール群        │                   │  ツール群（同一）             │
  │  dbt             │  ─── 同じ ──▶    │  dbt                         │
  │  Python          │                   │  Python                      │
  │  Snowflake CLI   │                   │  Snowflake CLI               │
  │  MCP: snowflake  │                   │  MCP: mcp-snowflake-server   │
  └────────┬─────────┘                   └──────────────┬───────────────┘
           │ 手動                                       │ 自動
           ▼                                           ▼
  ┌──────────────────┐                   ┌──────────────────────────────┐
  │  Snowflake       │                   │  Snowflake                   │
  │  (手動実行)      │                   │  (パイプライン内で自動実行)  │
  └──────────────────┘                   └──────────────────────────────┘

  認証情報の管理:
  .env / settings.local.json     →     AWS Secrets Manager
```

### Claude Codeが自動実行するタスク

| タスク | タイミング |
|---|---|
| dbtテスト失敗の原因分析とレポート生成 | CI パイプライン（テスト失敗時） |
| 本番デプロイのサマリー生成 | CD パイプライン（デプロイ後） |
| Cortex評価レポートのMarkdown整形・改善提案 | Cortex Eval パイプライン |

---

## 4. CI パイプライン — PR ベース dbt テスト

```
  PR opened / synchronize  (models/** または tests/**)
           │
           ▼
  ┌─────────────────────┐
  │    API Gateway       │  GitHubからWebhookを受信
  │    POST /webhook     │  HMAC署名検証
  └────────┬────────────┘
           │
           ▼
  ┌─────────────────────┐
  │ Lambda: WebhookRouter│  PR番号・HEAD_SHA を抽出
  └────────┬────────────┘  GitHub Commit Status → pending
           │
           ▼
  ┌─────────────────────┐
  │    EventBridge       │  dbt-ci イベント発火
  └────────┬────────────┘  PR_NUMBER, HEAD_SHA を付与
           │
           ▼
  ┌───────────────────────────────────────────────────────┐
  │              CodePipeline: dbt-ci-pipeline             │
  │                                                        │
  │  Stage 1: FetchState                                   │
  │  ─────────────────────────────────────────────         │
  │  S3 から main の manifest.json を取得                  │
  │  (差分ビルドのベースライン)                            │
  │                                                        │
  │  Stage 2: CIBuild                                      │
  │  ─────────────────────────────────────────────         │
  │  Secrets Manager → Snowflake認証情報取得               │
  │  CREATE SCHEMA PR_<N> in Snowflake                     │
  │  dbt build --select state:modified+ --state ./state    │
  │  --vars target_schema: PR_42                           │
  └────────────────┬──────────────────────────────────────┘
                   │
         ┌─────────┴─────────┐
      成功                  失敗
         │                   │
         ▼                   ▼
  ┌──────────────┐   ┌──────────────────────────────┐
  │   GitHub     │   │  Claude Code on Bedrock      │
  │  Status:     │   │  run_results.json を分析      │
  │  ✅ success  │   │  失敗原因レポートを生成        │
  │  マージ可能  │   └──────────────┬───────────────┘
  └──────┬───────┘                  │
         │                          ▼
         │                 ┌──────────────────────────────┐
         │                 │   GitHub                      │
         │                 │  Status: ❌ failure           │
         │                 │  PRコメント: 分析レポート投稿  │
         │                 │  マージブロック               │
         │                 └──────────────┬───────────────┘
         │                                │
         └──────────────┬─────────────────┘
                        ▼
              ┌─────────────────┐
              │   EventBridge   │  パイプライン完了を検知
              │  + Lambda       │  (SUCCEEDED / FAILED)
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │    Snowflake    │
              │  DROP SCHEMA    │
              │  PR_42 CASCADE  │  一時スキーマ削除
              └─────────────────┘
              ※ PR close時にも同様に発火（二重安全）
```

---

## 5. CD パイプライン — 本番デプロイ

```
  Push to main (PR マージ完了)
           │
           ▼
  ┌─────────────────────┐
  │    API Gateway       │  ref: refs/heads/main を確認
  └────────┬────────────┘
           │
           ▼
  ┌─────────────────────┐
  │ Lambda: WebhookRouter│
  └────────┬────────────┘
           │
           ▼
  ┌─────────────────────┐
  │    EventBridge       │  dbt-cd イベント発火
  └────────┬────────────┘
           │
           ▼
  ┌───────────────────────────────────────────────────────┐
  │              CodePipeline: dbt-cd-pipeline             │
  │                                                        │
  │  Stage 1: Source                                       │
  │  main ブランチ checkout (CodeStar Connections)         │
  │                                                        │
  │  Stage 2: ProductionBuild                              │
  │  Secrets Manager → 本番認証情報取得                    │
  │  dbt run --target prod   (全モデル実行)                │
  │  dbt test --target prod  (16件テスト実行)              │
  │  S3 に manifest.json を保存 (次回CI用ベースライン更新) │
  └────────────────┬──────────────────────────────────────┘
                   │
         ┌─────────┴─────────┐
      成功                  失敗
         │                   │
         ▼                   ▼
  ┌──────────────────────────────────────────────────────┐
  │                Claude Code on Bedrock                 │
  │  成功時: デプロイサマリー生成 (モデル数・テスト結果)  │
  │  失敗時: 失敗原因分析 + CloudWatch URLを付与          │
  └────────────────┬─────────────────────────────────────┘
                   │
                   ▼
  ┌─────────────────────────────────┐
  │  Lambda: SlackNotifier          │
  │  ✅ 成功: 本番デプロイ完了通知  │
  │  ❌ 失敗: 失敗原因・ログURL通知 │
  └─────────────────────────────────┘
                   │
                   ▼
          Slack: #data-pipeline-alerts
```

---

## 6. Cortex Eval パイプライン — セマンティックモデル評価

```
  PR: semantic_model/*.yaml 変更
           │
           ▼
  ┌─────────────────────┐
  │    API Gateway       │  パス判定: semantic_model/**
  └────────┬────────────┘
           │
           ▼
  ┌─────────────────────┐
  │ Lambda: WebhookRouter│  GitHub Status → pending
  └────────┬────────────┘
           │
           ▼
  ┌─────────────────────┐
  │    EventBridge       │  cortex-eval イベント発火
  └────────┬────────────┘
           │
           ▼
  ┌───────────────────────────────────────────────────────┐
  │           CodePipeline: cortex-eval-pipeline           │
  │                                                        │
  │  Stage 1: Source + Prepare                             │
  │  PRブランチ checkout                                   │
  │  semantic_model/*.yaml を Snowflake Internal Stage     │
  │  (@ANALYTICS_DB.PUBLIC.SEMANTIC_MODELS/) へアップロード│
  │                                                        │
  │  Stage 2: EvalBuild                                    │
  │  ANALYTICS_DB.EVAL.GOLDEN_QA_SET からQAセット取得     │
  │  evaluate_cortex.py 実行                               │
  │    Cortex Analyst REST API → SQL生成                   │
  │    生成SQL実行 → 結果ハッシュ比較                      │
  │    KPI集計:                                            │
  │      SQL一致率    ≥ 90%?                               │
  │      構文エラー率  = 0%?                               │
  │      応答率       ≥ 95%?                               │
  └────────────────┬──────────────────────────────────────┘
                   │
                   ▼
  ┌──────────────────────────────────────────────────────┐
  │                Claude Code on Bedrock                 │
  │  eval_report.json を解析                              │
  │  人間が読みやすいMarkdownレポートを生成               │
  │  改善提案を付与                                       │
  └────────────────┬─────────────────────────────────────┘
                   │
         ┌─────────┴─────────┐
     品質ゲート通過         品質ゲート失敗
         │                   │
         ▼                   ▼
  ┌──────────────┐   ┌──────────────────────────────┐
  │   GitHub     │   │   GitHub                      │
  │  Status:     │   │  Status: ❌ failure            │
  │  ✅ success  │   │  PRコメント: 失敗レポート      │
  │  マージ可能  │   │           + 改善提案           │
  └──────────────┘   │  マージブロック               │
                     └──────────────────────────────┘
```

---

## 7. GitHub Actions → AWS サービス対応表

| GitHub Actions の機能 | AWS での代替 |
|---|---|
| `on: pull_request` | API Gateway + Lambda + EventBridge |
| `on: push: branches: [main]` | API Gateway + Lambda + EventBridge |
| `actions/checkout@v4` | AWS CodeStar Connections（Source Stage）|
| `secrets.SNOWFLAKE_*` | AWS Secrets Manager |
| `if: always()`（Cleanup） | EventBridge でパイプライン完了を検知 → Lambda |
| PRコメント投稿 | Lambda → GitHub Issues Comments API |
| PRステータス更新（マージブロック） | Lambda → GitHub Commit Statuses API |
| Slack通知 | Lambda → Slack Incoming Webhook |
| ログ30日保持 | CloudWatch Logs（retention policy） |
| アーティファクト管理 | Amazon S3（ライフサイクルポリシーで自動削除） |
| **Claude Code（ローカル実行）** | **CodeBuild + Amazon Bedrock（IAMロール認証）** |

---

## 8. 実装ロードマップ

```
  Phase 1: AWS基盤          Phase 2: CD (優先)       Phase 3: CI
  ──────────────────        ────────────────────     ─────────────────────
  ┌────────────────┐        ┌────────────────────┐   ┌─────────────────────┐
  │ IAM Role 設計  │        │ CodeBuild          │   │ CodeBuild           │
  │ Bedrock アクセス│───▶   │ dbt-cd-build       │──▶│ dbt-state-fetch     │
  │ 有効化         │        │                    │   │ dbt-ci-build        │
  ├────────────────┤        ├────────────────────┤   ├─────────────────────┤
  │ Secrets Manager│        │ Claude Code on     │   │ CodePipeline        │
  │ 登録           │        │ Bedrock 動作確認   │   │ dbt-ci-pipeline     │
  ├────────────────┤        ├────────────────────┤   ├─────────────────────┤
  │ S3 バケット    │        │ CodePipeline       │   │ Lambda              │
  │ 設定           │        │ dbt-cd-pipeline    │   │ StatusUpdater       │
  ├────────────────┤        ├────────────────────┤   │ PRCleanupHandler    │
  │ API Gateway    │        │ Lambda             │   └─────────────────────┘
  │ + Lambda       │        │ SlackNotifier      │
  │ Webhook        │        └────────────────────┘
  └────────────────┘

  Phase 4: Cortex Eval      Phase 5: 監視
  ──────────────────        ──────────────────
  ┌────────────────┐        ┌────────────────┐
  │ CodeBuild      │        │ CloudWatch     │
  │ cortex-eval    │───▶    │ Dashboard      │
  ├────────────────┤        │ + Alarm        │
  │ CodePipeline   │        ├────────────────┤
  │ cortex-eval    │        │ コスト確認     │
  ├────────────────┤        │ 最適化         │
  │ Lambda         │        └────────────────┘
  │ PRCommentPoster│
  └────────────────┘
```

---

## 9. 使用AWSサービス一覧

| サービス | 用途 |
|---|---|
| **Amazon API Gateway** | GitHubからのWebhookを受信するエンドポイント |
| **AWS Lambda** | Webhook解析・イベントルーティング・PR通知・Slack通知・Cleanup |
| **Amazon EventBridge** | イベントを種別で振り分けてCodePipelineをトリガー |
| **AWS CodePipeline** | CI/CD/Cortex Evalの3本のパイプラインオーケストレーション |
| **AWS CodeBuild** | dbtコマンド・Pythonスクリプト・Claude Codeの実行環境 |
| **AWS CodeStar Connections** | GitHubリポジトリからソースコードを取得 |
| **Amazon Bedrock** | Claude Code CLIのバックエンドLLM（IAMロールで認証） |
| **AWS Secrets Manager** | Snowflake/GitHub/Slack認証情報の安全な管理 |
| **Amazon S3** | dbt stateファイル・Cortex評価レポートの保存 |
| **Amazon CloudWatch Logs** | CodeBuildのビルドログ管理（30日保持） |
