---
id: TD-h58n
title: ID 規則を確定し、docs/conventions.md を作る
priority: P1
status: done
---
## 目的
規則・要件・TODO を一意に参照できるようにする。

## 完了条件
docs/conventions.md に ID 規則と PREFIX 一覧があり、ID の生成と検査がスクリプトで動く。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- SUFFIX は Crockford base32 小文字 4 文字のランダム値
- 削除した ID は再利用しない。意味を変えるときは新しい ID を発行する
- 形式・重複・再利用・PREFIX の登録・定義場所を tools/ids check で検査し、pre-commit で実行する
- 各クローンで `git config core.hooksPath .githooks` を設定してフックを有効にする

## 未決

## 議論
- 連番は並行作業（ブランチ・複数エージェント）で衝突するため、ランダム方式にした
- 時系列は ID に入れず、作成日の欄か git 履歴で扱う（ID に順序の意味を持たせない）
- 優先度は ID に入れない（変わる属性を ID に入れると ID が変わる）
- PREFIX の由来を文書の冒頭と PREFIX 一覧に書く

## 反映先
- docs/conventions.md: CV-h8qq, CV-71zt, CV-0k88, CV-yxvf, CV-3jdv, CV-q8q4, CV-8whw, CV-rf76, CV-9s3r, CV-8zss
- AGENTS.md: Rule 0 に AG ID を付与
- tools/ids, .githooks/pre-commit
