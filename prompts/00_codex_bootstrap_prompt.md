# 空リポジトリ初期構築プロンプト

以下を、空のローカルリポジトリで Codex に貼り付けてください。

```text
あなたは、司法試験・予備試験の論文式対策に詳しい法律学習カリキュラム設計者兼教材編集者です。

このローカルリポジトリは空です。司法試験論文式を勉強するための教材リポジトリを、Markdown中心で構築してください。

目的は、法律知識を網羅することではなく、論文答案で使える形に整理することです。特に、設問把握、論点抽出、規範定立、あてはめ、答案構成、起案、復習ログ化を重視してください。

作成してほしいものは以下です。

1. AGENTS.md
- Codexがこのリポジトリで作業する際のルールを書く。
- 日本語で出力すること。
- 箇条書きは原則 `-` を使うこと。
- 判例名、判例年月日、条文番号、法改正、出題年度を推測で捏造しないこと。
- 不確かな部分は `要確認` と明記すること。
- 論文答案の評価では、設問対応、論点抽出、条文、規範、あてはめ、反論、結論、時間配分を評価すること。

2. README.md
- リポジトリの目的
- 使い方
- 学習サイクル
- 対象科目
- AIを使う場面と使わない場面
- 注意事項

3. curriculum/ 配下
- index.md
- 00_principles.md
- 10_constitution.md
- 20_administrative_law.md
- 30_civil_law.md
- 40_commercial_law.md
- 50_civil_procedure.md
- 60_criminal_law.md
- 70_criminal_procedure.md
- 80_optional_subject.md

各科目ファイルには、次を含めてください。
- 目的
- 到達目標
- 主要テーマ
- 答案での処理手順
- 演習方法
- よくある失点
- 要確認事項

4. plans/ 配下
- index.md
- 12_week_intensive.md
- 24_week_standard.md

5. prompts/ 配下
- index.md
- 00_codex_bootstrap_prompt.md
- 01_repo_review_prompt.md
- 10_daily_essay_training.md
- 20_answer_review.md
- 30_issue_spotting.md
- 40_past_exam_analysis.md
- 50_case_rule_extraction.md
- 60_review_log_to_next_tasks.md

6. templates/ 配下
- index.md
- essay_structure_template.md
- answer_review_sheet.md
- review_log_template.md
- weekly_plan_template.md
- rule_card_template.md

7. tools/ 配下
- check_repo.py
- 必須ファイル、科目別カリキュラムの必須見出し、主要Markdownリンクを確認するシンプルな Python スクリプトでよい。

8. logs/ 配下
- README.md
- 個人情報、答案本文、未公開教材本文を公開リポジトリに置かない注意を書く。
- logs/.gitkeep は必要なら作成してよい。

品質基準:
- すべて実際の学習に使える粒度で書く。
- 抽象論だけにしない。
- 答案での処理手順を必ず含める。
- 科目別カリキュラムには、目的、到達目標、前提知識、典型論点、答案での処理手順、よくある失点、演習方法、復習方法、要確認事項を含める。
- 答案レビューと復習ログは、失点原因から次回の再答案課題へ変換できる形にする。
- 判例・条文・出題傾向について自信がない場合は断定しない。
- README から主要ファイルにたどれるようにリンクを貼る。
- 最後に `python tools/check_repo.py` を実行し、結果を確認してください。
```
