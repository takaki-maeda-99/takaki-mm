---
id: TD-t7ae
title: 規則・用語集・ID の仕組みを他のプロジェクトで再利用できるようにする
priority: P2
status: done
---
## 目的
このリポジトリで作った文書規則と検査ツールを、他のプロジェクトでも同じ形で使い、改善を各プロジェクトへ反映できるようにする。

## 完了条件
他のプロジェクトと共有する部分（kit）とリポジトリ固有の部分の境界がファイル上で判別でき、境界の崩れを検査できる。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- ファイル全体が kit のものは .kit-files に列挙し、一部が kit のファイルは kit:begin〜kit:end のコメントで囲む
- リポジトリ固有の PREFIX は kit の外の PREFIX 一覧に登録する
- pre-commit は tools/ の各ツールの check をすべて実行する（CV-7hpq を CV-qe11 で置き換え）

## 未決

## 議論
- 仕組みが安定するまではこのリポジトリで育て、配布は TD-6zja で行う
- 配布方法は copier にする。テンプレートの更新を 3-way マージで取り込めるため、配布先で kit と固有部分が同じファイルに混ざってもよい
- copier.yml はテンプレートリポジトリ側に置く。このリポジトリに置くと固有部分までテンプレートになる
- 候補から外したもの: テンプレートリポジトリ（更新を取り込めない）、git subtree（ルートの AGENTS.md を生成する仕組みが要る）、Claude Code プラグイン（エージェント非依存の目的と合わない）
- 汎用の規則の ID は配布先でも同じにし、プロジェクトをまたいで同じ ID で参照できるようにする

## 反映先
- docs/conventions.md: CV-408e, CV-8jt7, CV-th3x, CV-qe11（CV-7hpq を置換）
- docs/glossary/rules.md: リポジトリ固有
- .kit-files, kit マーカー（AGENTS.md・docs/conventions.md・docs/glossary/・.gitignore）, tools/kit, .githooks/pre-commit
