# docs/conventions/ids.md

ID prefix: CV (ConVentions)

## ID
- CV-23kt: ID の形式を `<PREFIX>-<SUFFIX>` とする
- CV-5289: PREFIX を大文字 2〜4 文字とする
- CV-qbzf: SUFFIX を Crockford base32 小文字（0-9 と、i・l・o・u を除く a-z）4 文字とする
- CV-71zt: SUFFIX を `tools/ids new <PREFIX>` で生成する
- CV-0k88: SUFFIX に意味（分類・順序・優先度・日付）を持たせない
- CV-yxvf: 削除した ID を再利用しない
- CV-qq20: 規則・要件の意味を変えるとき、新しい ID の規則・要件で置き換える
- CV-fewm: ID 行の下の字下げした行を、その ID の規則・要件の一部とする
- CV-zy5p: 規則・要件の文言だけを修正するとき、ID を維持する
- CV-q8q4: ID を持つ規則・要件を `- <ID>: <本文>` の形の行で定義する
- CV-sv2s: ファイルに登録した PREFIX の ID を、そのファイルの中だけで定義する
- CV-9vz0: ファイルに登録した PREFIX のファイルの冒頭に `ID prefix: <PREFIX> (<由来>)` を書く
- CV-pqet: ファイルのパターン（`*` を含む定義場所。`**` は 0 個以上のディレクトリに一致する）に登録した PREFIX の ID を、パターンに一致するファイルの中だけで定義する
- CV-nv6d: ファイルのパターンに登録した PREFIX の ID を定義するファイルの冒頭に `ID prefix: <PREFIX> (<由来>)` を書く
- CV-09tk: ディレクトリに登録した PREFIX の ID を、そのディレクトリ下の `<ID>.md` の frontmatter の `id` で定義する
- CV-rf76: PREFIX を追加するとき、PREFIX 一覧に登録する
- CV-9s3r: ID を持つものを、ID で参照し、ファイルパスで参照しない

## PREFIX 一覧（共通）
| PREFIX | 由来 | 定義場所 |
|---|---|---|
| AG | AGents | `AGENTS.md` |
| CV | ConVentions | `docs/conventions/*.md` |
| TD | ToDo | `todo/` |
| NEED | NEEDs | `docs/arch/**/purpose.md` |
| REQ | REQuirements | `docs/arch/**/requirements.md` |
