---
id: TD-h58n
title: ID 規則を確定し、docs/conventions.md を作る
priority: P1
status: open
created: 2026-11-21
---
## 目的
規則・要件・TODO を一意に参照できるようにする。

## 完了条件
docs/conventions.md に ID 規則と PREFIX 一覧があり、tools/new-id と tools/check-ids が動く。

## 議論
- 形式 <PREFIX>-<SUFFIX>。SUFFIX は Crockford base32 小文字 4 文字のランダム値（連番は並行作業で衝突するため）
- SUFFIX に意味（分類・順序・優先度）を持たせない。新旧は作成日の欄か git 履歴で扱う
- 削除した ID は再利用しない。意味を変えるときは新しい ID を発行する
- 各文書の冒頭に「ID prefix: <PREFIX> (<由来>)」を書く
- 違反は tools/check-ids で検査し、CI（当面は pre-commit）で実行する

## 結論


## 反映先
