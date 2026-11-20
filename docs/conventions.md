# docs/conventions.md

<!-- kit:begin -->
ID prefix: CV (ConVentions)

## ID
- CV-23kt: ID の形式を `<PREFIX>-<SUFFIX>` とする
- CV-5289: PREFIX を大文字 2〜4 文字とする
- CV-qbzf: SUFFIX を Crockford base32 小文字（0-9 と、i・l・o・u を除く a-z）4 文字とする
- CV-71zt: SUFFIX を `tools/ids new <PREFIX>` で生成する
- CV-0k88: SUFFIX に意味（分類・順序・優先度・日付）を持たせない
- CV-yxvf: 削除した ID を再利用しない
- CV-qq20: 規則・要件の意味を変えるとき、新しい ID の規則・要件で置き換える
- CV-zy5p: 規則・要件の文言だけを修正するとき、ID を維持する
- CV-q8q4: ID を持つ規則・要件を `- <ID>: <本文>` の形の行で定義する
- CV-sv2s: ファイルに登録した PREFIX の ID を、そのファイルの中だけで定義する
- CV-9vz0: ファイルに登録した PREFIX のファイルの冒頭に `ID prefix: <PREFIX> (<由来>)` を書く
- CV-09tk: ディレクトリに登録した PREFIX の ID を、そのディレクトリ下の `<ID>.md` の frontmatter の `id` で定義する
- CV-rf76: PREFIX を追加するとき、PREFIX 一覧に登録する
- CV-9s3r: ID を持つものを、ID で参照し、ファイルパスで参照しない

## PREFIX 一覧（共通）
| PREFIX | 由来 | 定義場所 |
|---|---|---|
| AG | AGents | `AGENTS.md` |
| CV | ConVentions | `docs/conventions.md` |
| TD | ToDo | `todo/` |

## 記述形式
- CV-avh7: この節を、ID を持つすべての規則・要件に適用する
- CV-pcte: 規則・要件を、次のいずれかの形で書く
  - 常時: `<主語>は<行動>する`
  - 事象: `<事象>のとき、<主語>は<行動>する`
  - 状態: `<状態>の間、<主語>は<行動>する`
  - 例外: `<望ましくない条件>なら、<主語>は<行動>する`
  - 任意機能: `<機能>を持つ場合、<主語>は<行動>する`
- CV-581s: 要件の主語を、システム・コンポーネント名で書く
- CV-89ja: 規則の主語を省略したとき、主語をエージェントとする
- CV-j0yx: 1つの ID に、条件を1つ以下、行動を1つ書く。行動の対象は列挙してよい
- CV-gwqb: 規則・要件に、`tools/rules` の語リストに載っている程度語を使わない

## 検査
- CV-qe11: pre-commit で `tools/` の各ツールの `check` を実行する

## 用語集
- CV-x4js: 用語集を docs/glossary/ に置き、規則用語を rules.md、要件・設計用語を requirements.md、識別子を identifiers.yaml、人の学習用の一般用語を domain/<語>.md に書く
- CV-gc0j: rules.md に、ID を持つ規則の中で通常の語義では2つの解釈が生じる語を載せる
- CV-k1xf: rules.md に語を追加するとき、対象の規則 ID と2つの解釈をコミットメッセージに書く
- CV-qb4h: requirements.md に、要件の合否を左右する語を載せる
- CV-177n: requirements.md の定義を、観察できる基準と単位で書く
- CV-y9zy: rules.md・requirements.md の項目を `- <語>: <定義>。含まない: <定義から除くもの>` の形で書く
- CV-dfx8: requirements.md の定義を変更するとき、人間の承認を得る
- CV-edq9: identifiers.yaml に、外部から見える名前（frame・topic・service・action・joint・node）をすべて載せる
- CV-n3ty: identifiers.yaml の各項目に name・kind・ja・desc を書く
- CV-dcha: domain/ に、人が説明を求めた語と議論で初めて出た分野用語を載せる
- CV-9mf3: domain/ のファイル名を英小文字・数字・ハイフンにする
- CV-mvnv: domain/ の各ファイルに「概要」「このプロジェクトでの使われ方」「参考」の節を書く
- CV-e7pz: domain/ の各ファイルの「参考」に出典の URL を書く
- CV-fbkj: 1つの語を rules.md・requirements.md・identifiers.yaml の2か所以上で定義しない
- CV-rp86: 用語集の中の参照を、requirements.md から identifiers.yaml へ、domain/ から他の3つへの向きに限る

## kit（他のプロジェクトと共有する部分）
- CV-408e: 他のプロジェクトと共有する部分（kit）を、`.kit-files` に列挙したファイルと、`kit:begin`〜`kit:end` のコメントで囲んだ範囲に置く
- CV-8jt7: kit に、リポジトリ固有の内容を書かない
- CV-th3x: リポジトリ固有の PREFIX を、kit の外の PREFIX 一覧に登録する
<!-- kit:end -->

## PREFIX 一覧（このリポジトリ固有）
| PREFIX | 由来 | 定義場所 |
|---|---|---|
