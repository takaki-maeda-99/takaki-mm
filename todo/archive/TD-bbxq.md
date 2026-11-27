---
id: TD-bbxq
title: 検証レベルを定義し、報告の AG 規則を追加する
priority: P2
status: dropped
created: 2026-11-21
---
## 目的
実施していない検証を「確認済み」と報告することを防ぐ。

## 完了条件

## 結論
- TD-mzb2 に統合する

## 未決

## 議論
- 案: L0 ビルド・静的解析 / L1 モックテスト / L2 シミュレーション / L3 実機
- 案: 変更を報告するとき、実施した最も高い検証レベルを書く
- 設計への要求: ハードウェアとの接点を mock / sim / real で差し替え可能にする（ros2_control の hardware interface）

## 反映先
