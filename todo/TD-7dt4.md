---
id: TD-7dt4
title: TODO のデータ形式と開発状況 GUI を決める
priority: P2
status: open
created: 2026-11-21
---
## 目的
TODO を人とエージェントが追跡でき、GUI で一覧できるようにする。

## 完了条件
TODO の形式が docs/conventions/todo.md に定義され、docs/conventions/README.md の対応表に載り、GUI で一覧できる。

## 議論
- 1項目1ファイル + YAML frontmatter（id / title / priority / status / created）で暫定運用中
- open / doing は todo/、done / dropped は todo/archive/。status との整合はスクリプトで検査する
- TD は ID で参照し、パスで参照しない
- 正は反映先の文書。TD は経緯・理由・反映先を記録する
- 一覧は手で保守せず、ファイル群から生成する
- GUI は静的 HTML の想定。識別子台帳の表示（TD-vfpm）と同じ場所にまとめる

## 結論


## 反映先
