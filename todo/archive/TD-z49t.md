---
id: TD-z49t
title: docs/conventions.md を作業ごとのファイルに分割する
priority: P1
status: done
---
## 目的
TD の更新などの頻度の高い作業で、関係のない規約まで読み込むことを避け、エージェントの注意とコンテキストの消費を抑える。

## 完了条件
docs/conventions/ が作業ごとのファイルに分かれ、対応表から作業に必要なファイルが分かる。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- ids.md / writing.md / glossary.md / kit.md（kit）、prefixes.md（リポジトリ固有）、README.md（対応表）
- AG-710m は対応表で示されたファイルに従う形に書き直した。従う規約は変わらず、読む範囲だけが変わるので ID を維持した（CV-zy5p）

## 未決

## 議論
- AG-710m により、TD の起票・更新のたびに conventions.md 全体（約 2,600 文字・39 規則）が読まれていた
- トークンの消費（1セッション 2〜3K）より、関係のない規則が注意を奪うことのほうが問題
- 分割すると、汎用の規約がファイル単位になり、kit マーカーなしで .kit-files に列挙できる
- CV の ID は変えず、定義場所を `docs/conventions/*.md` のパターンに広げた

## 反映先
- docs/conventions/: CV-pqet, CV-nv6d（パターンに登録した PREFIX）
- AGENTS.md: AG-710m（文言）
- tools/ids, .kit-files, docs/glossary/ のヘッダ
