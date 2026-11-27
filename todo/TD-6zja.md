---
id: TD-6zja
title: kit を copier テンプレートとして切り出して配布する
priority: P3
status: open
blocked-by: [TD-7dt4, TD-vfpm, TD-5jdt, TD-mzb2]
---
## 目的
kit を他のプロジェクトで使い始められ、kit の改善を各プロジェクトへ取り込めるようにする。

## 完了条件
テンプレートリポジトリから `copier copy` で新しいプロジェクトを作れ、`copier update` で kit の更新を取り込める。このリポジトリもテンプレートから更新を取り込む側になる。

## 結論
- TD-w33z・TD-xr9j の AG 規則は、基本は配布の後から配る。内容によって配布の前に入れる（ユーザー、2026-11-27）
- 2026-11-27（ユーザー）: 本番の配布の前に、エージェントの挙動に効く最小限のファイル（CLAUDE.md・AGENTS.md・docs/glossary/rules.md・docs/conventions/ の README・ids・todo・writing・tools/ids・tools/repotree.py・todo/ の骨組み）を、private の新しいリポジトリ agents-kit に暫定で置き、会社の PC へ持ち込む。copier は使わず、手で写す
- 2026-11-27（ユーザー）: agents-kit に GUI（tools/site・tools/site.html）も入れる

## 未決
- テンプレートリポジトリの置き場所（会社の PC から読めるか、個人のものを会社のプロジェクトに入れてよいか）
- kit を、汎用の核とロボット向けの追加分（CV-edq9 の ROS の識別子、検証レベル mock・sim・real、tools/diagram の部品表と為替）に分け、copier の質問で選べるようにするか

## 議論
- 着手の条件: このリポジトリで kit の規則とツールの変更が落ち着いたこと
- 切り出し: .kit-files のファイルと、kit:begin〜kit:end の範囲を抽出する
- 用語集・todo は骨格（kit の範囲）だけを含める

## 反映先
