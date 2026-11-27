---
id: TD-vfpm
title: 識別子台帳の GUI 表示と、アーキテクチャ文書からの識別子参照の方式を決める
priority: P2
status: open
blocked-by: [TD-mzb2]
created: 2026-11-21
---
## 目的
アーキテクチャを書くときに識別子を参照でき、設計と実装のずれを防ぐ。

## 完了条件

## 結論

## 未決
- 台帳に関係（topic の型・publisher・subscriber、frame の親）を持たせ、ノードグラフや TF ツリーを生成するか
- 文書から識別子を参照する記法（例 id:base_link）と、存在しない参照の検出
- 実行中のグラフと台帳を照合するか
- 完了条件

## 議論
- 台帳に関係（topic の型・publisher・subscriber、frame の親）を持たせ、ノードグラフや TF ツリーを生成する案
- 文書から `id:base_link` のような記法で参照し、存在しない参照をツールで検出する案
- L2 / L3 で実行中のグラフと台帳を照合する案
- 仮の値（AG-tk64、2026-11-23）: tools/site build が build/site/index.html を 1 ファイルで生成する（git の対象外。ブラウザで開く）。タブは用語・規則と要件・設計・TODO。ID を押すと定義と参照元を出す。テンプレートは tools/site.html。使った箇所: tools/site・tools/site.html・.gitignore

## 反映先
