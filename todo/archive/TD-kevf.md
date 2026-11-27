---
id: TD-kevf
title: 用語集を作る
priority: P1
status: done
---
## 目的
規則の解釈を一つに定め（判定4）、人とエージェントが同じものを同じ名前で呼べるようにし、人のキャッチアップを助ける。

## 完了条件
docs/glossary/ が作られ、AGENTS.md に解釈規則がある。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
| レイヤー | ファイル | 載せる基準 |
|---|---|---|
| ① 規則用語 | rules.md | ある規則に2つの解釈が生じる語 |
| ② 要件・設計用語 | requirements.md | 要件の合否を左右する語。変更に人間の承認が要る |
| ③ 識別子 | identifiers.yaml | 外部から見える名前すべて |
| ④ 一般用語（人の学習用） | domain/<語>.md | 人が説明を求めた語・議論で初めて出た分野用語。規則の解釈に使わない |

## 未決

## 議論
- 用語のニーズはレイヤーごとに異なり、載せる基準が逆向きになる（規則用語は少なく、開発用語は辞書的に増える）
- 項目に ID を付けない。①② は語、③ は名前、④ はファイル名が鍵になり、重複は検査で防ぐ
- 解釈規則は、確実に読み込まれる AGENTS.md に置く（案 A）。語の定義は docs/glossary/ に置く
- 用語集の書き方（載せる基準・形式）は書き手の規則なので conventions.md に置き、用語集のファイルには項目だけを書く
- 目的ベースの判断と類推の禁止は衝突しうるため、目的は食い違いを報告する根拠に限定した

## 反映先
- AGENTS.md: AG-02p9, AG-gheh, AG-h7r7, AG-p8nd, AG-jt7t, AG-syv0
- docs/conventions.md: CV-x4js, CV-39qt, CV-fzn7, CV-y9zy, CV-dfx8, CV-4yrw, CV-aqgb, CV-fbkj, CV-rp86, CV-6784
- docs/glossary/, tools/glossary, tools/repotree.py, .githooks/pre-commit
