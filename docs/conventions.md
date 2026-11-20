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

## 用語集
- CV-x4js: 用語集を docs/glossary/ に置き、規則用語を rules.md、要件・設計用語を requirements.md、識別子を identifiers.yaml、人の学習用の一般用語を domain/<語>.md に書く
- CV-39qt: rules.md に、ID を持つ規則の中で通常の語義では2つの解釈が生じる語を載せる。追加するとき、対象の規則 ID と2つの解釈をコミットメッセージに書く
- CV-fzn7: requirements.md に要件の合否を左右する語を載せ、定義を観察できる基準と単位で書く
- CV-y9zy: rules.md・requirements.md の項目を `- <語>: <定義>。含まない: <定義から除くもの>` の形で書く
- CV-dfx8: requirements.md の定義を変更するとき、人間の承認を得る
- CV-4yrw: identifiers.yaml に外部から見える名前（frame・topic・service・action・joint・node）をすべて載せ、各項目に name・kind・ja・desc を書く
- CV-aqgb: domain/ に人が説明を求めた語と議論で初めて出た分野用語を載せ、ファイル名を英小文字・数字・ハイフンにし、「概要」「このプロジェクトでの使われ方」「参考」の節を書き、「参考」に出典の URL を書く
- CV-fbkj: 1つの語を rules.md・requirements.md・identifiers.yaml の2か所以上で定義しない
- CV-rp86: requirements.md から identifiers.yaml を、domain/ から他の3つを参照してよい。それ以外の向きで用語集の中を参照しない
- CV-6784: `tools/glossary check` で CV-y9zy・CV-4yrw・CV-aqgb・CV-fbkj への違反を検出し、pre-commit で実行する
