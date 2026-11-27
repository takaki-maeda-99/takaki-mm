---
id: TD-y9ym
title: 規則の棚卸を定期的に行う仕組みを作る
priority: P1
status: done
---
## 目的
規則・用語集・TD が増えても、不要な規則・機械化できる規則・矛盾が残り続けず、エージェントの注意を奪わない状態を保つ。

## 完了条件
棚卸の時期をツールが判定して警告し、棚卸の手順と、機械的に出せる項目のレポートがある。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- きっかけ: 前回の棚卸から 20 コミット、または 14 日。kit の配布前にも行う
- tools/audit check は pre-commit で警告だけを出す。tools/audit report は、使われていない用語・宙に浮いた参照・規則の量・滞留した TD を出す
- 人とエージェントが判断する項目: Rule 0 の判定の当て直し、機械化できる CV 規則、重複・矛盾

## 未決

## 議論
- AG-sj46 はコード・設定・CI の変更をきっかけにした削除だけを扱い、規則全体を見直す機会がなかった
- エージェントは時間の経過を知らず、「定期的に」は程度語に近いので、時期の判定はツールに任せる
- 棚卸の記録は、コミットメッセージの `Audit: done` の行で残し、別ファイルを作らない
- コミットを止めると作業が途中で止まるため、警告だけにする

## 反映先
- docs/conventions/audit.md: CV-jwx2, CV-283f, CV-2v89, CV-cjbd, CV-kkat, CV-abpz, CV-s0qv, CV-3x2s, CV-7fa1
- docs/conventions/README.md（対応表）, .kit-files
- tools/audit, tools/repotree.py（rule_lines・definitions を共有化）
