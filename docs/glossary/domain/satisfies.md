# satisfies

## 概要
設計の要素が、ある要件を満たす責任を負うことを示す関係。SysML の要件の関係の一つ（satisfy）で、「この要素がこの要件を満たす」と要素の側から要件を指す。SysML には、要件どうしの deriveReqt（下位の要件が上位の要件から導かれる）と、テストから要件への verify（このテストが要件を確かめる）もある。

## このプロジェクトでの使われ方
- model.yaml の要素に `satisfies: [REQ-…]` と書き、要件をその要素に割り当てる（CV-te7r・CV-p901）
- 書けるのは、子のディレクトリを持たない要素だけ。分解した要素では、子の requirements.md の REQ が `- 由来:` で親の REQ を指す
- 由来は SysML の deriveReqt、テストの `検証: REQ-…` のコメントは verify にあたる
- `tools/trace check` が、satisfies の指す REQ の存在と、分解した要素に書いていないことを確かめる。`tools/trace report` が、どの要素にも割り当てられていない要件を挙げる

## 参考
- OMG SysML 仕様（Requirements の章）: https://www.omg.org/spec/SysML/
