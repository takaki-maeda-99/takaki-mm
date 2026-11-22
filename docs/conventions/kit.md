# docs/conventions/kit.md

ID prefix: CV (ConVentions)

## kit（他のプロジェクトと共有する部分）
- CV-408e: 他のプロジェクトと共有する部分（kit）を、`.kit-files` に列挙したファイルと、`kit:begin`〜`kit:end` のコメントで囲んだ範囲に置く
- CV-8jt7: kit に、リポジトリ固有の内容を書かない
- CV-th3x: リポジトリ固有の PREFIX を、kit の外の PREFIX 一覧に登録する

## 機械による確認
- CV-qe11: pre-commit で `tools/` の各ツールの `check` を実行する
