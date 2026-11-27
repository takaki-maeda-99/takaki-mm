---
id: TD-s07s
title: 規則用語（docs/glossary/rules.md）を常に読み込まれるようにするか決める
priority: P2
status: done
---
## 目的
AG-gheh（定義のある語を定義だけで解釈する）を、エージェントが用語集を開かなくても守れるようにする。

## 完了条件
AGENTS.md に、作業の開始時に docs/glossary/rules.md を読む規則がある。
確かめた方法: 記録なし（CV-mxht より前に done にした）

## 結論
- 作業の開始時に rules.md を読む AG 規則を置く。CLAUDE.md での読み込みは Claude 専用になるため使わない

## 未決

## 議論
- AG-gheh を守るには、どの語が定義されているかを知っている必要がある。今は用語集を開くかどうかがエージェント任せになっている
- 規則用語は少なく保つ方針（CV-gc0j）なので、常に読み込んでもコストは小さい。要件用語・識別子は増えていくので、必要なときに読む形を保つ
- 案: CLAUDE.md で @docs/glossary/rules.md を読み込み、他のエージェント向けには AGENTS.md に読む規則を置く
- 棚卸 TD-yqnf: AG-n45v の「復元できる」が rules.md にあり、読まれないと通常の語義で解釈される

## 反映先
- AG-39mq
