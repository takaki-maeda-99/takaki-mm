---
id: TD-ncpk
title: EARS 形式の記述規則を、AG 規則だけでなく設計文書全体の規則・要件に適用する
priority: P1
status: done
---
## 目的
設計文書の規則・要件を、読み手によらず同じ意味で読め、合否を判定できる形で書く。

## 完了条件
docs/conventions.md に記述形式の規則があり、AGENTS.md から参照されている。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- EARS の5パターン（常時・事象・状態・例外・任意機能）。要件の主語は必須、規則の主語は省略時にエージェント
- 削除: AG-1v2w, AG-p5pc, AG-h7r7, AG-jt7t, CV-h8qq, CV-3jdv, CV-8whw, CV-8zss, CV-6784, CV-39qt, CV-fzn7, CV-4yrw, CV-aqgb

## 未決

## 議論
- 記述形式は書き手の規則なので conventions.md に置き、AGENTS.md からは参照の1行だけにした
- 適用範囲は ID を持つ規則・要件に限る。地の文（説明・設計の理由）は対象外
- ISO/IEC/IEEE 29148 の singular を「1つの ID に条件1つ以下・行動1つ、対象の列挙は可」と定義し、既存の規則に適用した
- 分割した規則は旧 ID を削除して新しい ID を発行し、同じ意味のまま書き直せた規則は ID を維持した
- 程度語の禁止は語リストで機械検査できるため tools/rules に実装した。語リストの正はツール側に置く

## 反映先
- AGENTS.md: AG-710m, AG-ert7, AG-t1ca, AG-r5fc, AG-rcqg, AG-zbcy（文言）, AG-syv0（文言）
- docs/conventions.md: 記述形式（CV-avh7, CV-pcte, CV-581s, CV-89ja, CV-j0yx, CV-gwqb）、検査（CV-7hpq）、ID と用語集の分割（CV-23kt, CV-5289, CV-qbzf, CV-qq20, CV-zy5p, CV-sv2s, CV-9vz0, CV-09tk, CV-gc0j, CV-k1xf, CV-qb4h, CV-177n, CV-edq9, CV-n3ty, CV-dcha, CV-9mf3, CV-mvnv, CV-e7pz）、CV-rp86（文言）
- tools/rules, tools/ids・tools/glossary（エラーの CV ID）, .githooks/pre-commit
