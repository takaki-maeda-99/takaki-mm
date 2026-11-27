---
id: TD-yqnf
title: 棚卸（2026-11-22）
priority: P1
status: done
---
## 目的
CV-jwx2 の閾値（前回から 23 コミット）に達したため、規則・用語集・TD を見直す。

## 完了条件
- tools/audit report の各項目と、CV-kkat・CV-abpz・CV-s0qv の観点への対応が書かれている
- 規則の変更はユーザーの承認を得て反映している
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- AG-c6kt・AG-f4rp を、会話で案を出す場合も含む AG-wy3r・AG-xkcm で置き換える
- 作業の開始時に rules.md を読む AG-39mq を追加し、TD-s07s を閉じる
- CV-kkat・CV-s0qv を、案を棚卸の TD に書く CV-8v9z・CV-cyka で置き換え、規則の変更を AG-tbm9 に通す
- TD-e5g8 を TD-mzb2 に統合する
- 判定2は残す。生成物の例外は TD-mzb2 で扱う。CV-rp86 の検査は保留

## 未決

## 議論
### tools/audit report
- 使われていない用語: なし
- 宙に浮いた参照: なし
- 規則の量: AGENTS.md 22 規則・1598 文字。conventions 計 50 規則。対応不要
- TD: P1 は TD-mzb2 のみ（進行中）。14 日以上更新のない TD なし

### CV-kkat（AG 規則の判定1〜4）
- 対象 AG-c6kt・AG-f4rp: 条件が「TD の議論に案を書く前」のため、会話の中で先に案を出す場合に適用されない。目的（案を出す前に調べる）と食い違う（AG-rcqg）
- 対象 AG-n45v: 「復元できる」は rules.md で定義しているが、rules.md は常には読み込まれない。定義を知らずに通常の語義で解釈されうる（TD-s07s）
- AG-3ts7 の判定2: AG-n45v と重なる。判定2は AGENTS.md への追加時の具体的な判定手順で、AG-n45v は比較で判定する原則のため、両方を残す
- 対象 AG-n45v と生成物: 生成物（図・ページ）をリポジトリに置く方針（TD-mzb2）と、AG-n45v の例外の規則がまだない。生成の仕組みを作るときに TD-mzb2 で扱う

### CV-s0qv（重複・矛盾）
- AG-tbm9（人間の指示なしに規則を追加・変更しない）と、AG-sj46・CV-kkat・CV-s0qv（規則を削除・書き換える）が矛盾しうる。AG-sj46 は AG-6add により節0が優先する。CV-kkat・CV-s0qv は棚卸が人間の指示で始まるなら矛盾しないが、CV-jwx2 の警告だけで始めた棚卸では矛盾する
- TD-e5g8（識別子台帳の範囲）: TD-mzb2 で identifiers.yaml を L3 のモデルの一部と決めたため、TD-mzb2 と重なる

### CV-abpz（検査できる CV 規則の実装）
- 対象 CV-9s3r: ID を持つファイルへのパスでの参照を tools/ids で検査するように実装した
- 対象 CV-rp86: 「参照」の範囲が定義されておらず、検査の対象を決められない。対応保留
- 対象 CV-th3x: どの PREFIX がリポジトリ固有かを機械で判定できないため、実装しない

## 反映先
- AG-wy3r, AG-xkcm, AG-39mq
- CV-8v9z, CV-cyka
- tools/ids（CV-9s3r の検査）
