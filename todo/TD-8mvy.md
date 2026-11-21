---
id: TD-8mvy
title: host/ のセットアップスクリプト方針と AG 規則を決める
priority: P2
status: open
created: 2026-11-21
---
## 目的
コンテナではできないホストの設定を、再現可能な形で管理する。

## 完了条件


## 議論
- 対象: NVIDIA Container Toolkit、udev ルール、カーネルモジュール / CAN、DDS 用 sysctl、nvpmodel / jetson_clocks、systemd
- 案: ホストの設定の変更が必要なとき、host/ のスクリプトに書き、実行を人間に依頼する
- シミュレーション（2026-11-21）: codex がホストの /opt/ros/humble でビルド・テストし、docker グループ経由でホストに Docker イメージと named volume を作った。codex の workspace-write サンドボックスは Docker 経由の書き込みを止めない。採用に同意（ユーザー）

## 結論


## 反映先
