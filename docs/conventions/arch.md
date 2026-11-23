# docs/conventions/arch.md

ID prefix: CV (ConVentions)

## 文書の層
- CV-2psk: システムの目的を、docs/arch/purpose.md に NEED の ID を持つ行で書く
- CV-2ybr: システムの要件を、docs/arch/requirements.md に REQ の ID を持つ行で書く
- CV-31kn: システムの要素・要素間の関係・子のディレクトリを持たない要素への要件の割り当てを、docs/arch/ に書く
- CV-krgp: 指示である topic の関係に、`directs: true` を書く

## 要素の分解
- CV-39t3: 要素の内部の分け方に、コードから復元できない決定があるとき、親の要素のディレクトリの下に、その要素の名前のディレクトリを作る
- CV-64dk: 要素のディレクトリに、その要素の requirements.md と、その要素の内部の要素・関係・割り当てを書く

## リンク
- CV-geq4: REQ の ID 行の下に、`- 由来: <ID>` の行で、上位の REQ または NEED の ID を書く
- CV-551y: REQ の由来に、同じディレクトリの NEED・REQ か、親のディレクトリの REQ を書く
- CV-kb77: REQ の ID 行の下に、`- 検証: <方法>` または `- 検証: <方法>（<レベル>）` の行を1つ書く
- CV-kqgz: 検証の方法を、検査・解析・実演・試験のいずれかにする
- CV-qhw0: 検証の方法が実演・試験のとき、検証のレベルを mock・sim・real のいずれかにする
- CV-sbpa: 上位の REQ・NEED の側に、下位の REQ・要素・テストへのリンクを書かない
- CV-te7r: 子のディレクトリを持たない要素に要件を割り当てるとき、親の要素のディレクトリで、その要素に REQ の ID を書く
- CV-ae31: satisfies に、同じディレクトリの requirements.md の REQ を書く
- CV-vpk8: 要件を検証するテストの直前に、`検証: <REQ の ID>` のコメントを書く

## 図
- CV-p901: CV-31kn・CV-64dk の要素・関係・割り当てを、そのディレクトリの model.yaml に書く
- CV-mp0w: 図を、そのディレクトリの views.yaml に、図が答える問い（question）とともに定義する
- CV-2g5r: docs/generated/ のファイルを手で編集せず、`tools/diagram build` で生成する

## 機械による確認
- CV-16te: `tools/trace check` で CV-geq4・CV-551y・CV-kb77・CV-kqgz・CV-qhw0・CV-te7r・CV-ae31 と、由来・テストのコメント・satisfies が指す ID の存在を確かめる
- CV-metf: `tools/diagram check` で model.yaml・views.yaml の誤りと、生成した図が入力より古くないことを確かめる
