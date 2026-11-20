# docs/conventions.md

ID prefix: CV (ConVentions)

## ID
- CV-h8qq: ID の形式を <PREFIX>-<SUFFIX> とする。PREFIX は大文字 2〜4 文字、SUFFIX は Crockford base32 小文字（0-9 と、i・l・o・u を除く a-z）4 文字とする
- CV-71zt: SUFFIX を `tools/ids new <PREFIX>` で生成する
- CV-0k88: SUFFIX に意味（分類・順序・優先度・日付）を持たせない
- CV-yxvf: 削除した ID を再利用しない
- CV-3jdv: 規則の意味を変えるとき、新しい ID を発行して旧 ID を削除する。文言だけを修正するとき、ID を維持する
- CV-q8q4: ID を持つ規則・要件を `- <ID>: <本文>` の形の行で定義する
- CV-8whw: ファイルに登録した PREFIX の ID を、そのファイルの中だけで定義し、ファイルの冒頭に `ID prefix: <PREFIX> (<由来>)` を書く。ディレクトリに登録した PREFIX の ID を、そのディレクトリ下の `<ID>.md` の frontmatter の `id` で定義する
- CV-rf76: PREFIX を追加するとき、PREFIX 一覧に登録する
- CV-9s3r: ID を持つものを、ID で参照し、ファイルパスで参照しない
- CV-8zss: `tools/ids check` で CV-h8qq・CV-yxvf・CV-8whw・CV-rf76 への違反と ID の重複を検出し、pre-commit（`.githooks/pre-commit`）で実行する

## PREFIX 一覧
| PREFIX | 由来 | 定義場所 |
|---|---|---|
| AG | AGents | `AGENTS.md` |
| CV | ConVentions | `docs/conventions.md` |
| TD | ToDo | `todo/` |
