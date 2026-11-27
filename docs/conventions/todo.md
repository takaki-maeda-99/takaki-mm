# docs/conventions/todo.md

ID prefix: CV (ConVentions)

## TD の形式
- CV-ap0j: TD の frontmatter に id・title・priority・status を書く
- CV-98kz: priority に、着手したい順に P1・P2・P3 のいずれかを書く
- CV-rx2a: status に open・doing・done・dropped のいずれかを書く
- CV-6kde: status が open・doing の TD を todo/ に置き、done・dropped の TD を todo/archive/ に置く
- CV-n7pj: TD の本文に、目的・完了条件・結論・未決・議論・反映先の節をこの順で置く
- CV-y6gk: TD の status を done にするとき、目的・完了条件・結論・議論・反映先の節に内容を書く
- CV-7mtz: TD の status を done にするとき、未決の節を空にする
- CV-mxht: TD の status を done にするとき、完了条件の節に、`確かめた方法:` で始まる行で各条件を確かめた方法を書く
- CV-erbg: TD の status を dropped にするとき、結論にやめた理由を書く
- CV-wafz: TD を他の TD に統合するとき、統合した TD の status を dropped にし、結論に統合先の TD の ID を書く

## 決定と未決
- CV-mrzz: TD の論点が決まったとき、結論の節に `- <決まった日付>（<決めた人>）: <決定>` の形の項目を書く
- CV-2ds0: TD の議論の節に、論点の決定を書かない
- CV-7fny: TD の未決の節に、まだ決まっていない論点を書き、決まった論点を消す

## 依存
- CV-dwd1: 他の TD の決定を待つ TD の frontmatter の blocked-by に、待つ TD の ID を書く
- CV-9fef: 待たれる側の TD に、待つ側の TD の ID を書かない

## 機械による確認
- CV-4km9: `tools/site check` で CV-ap0j・CV-98kz・CV-rx2a・CV-6kde・CV-n7pj・CV-y6gk・CV-7mtz・CV-mxht・CV-erbg と、blocked-by の存在しない ID・循環を確かめる
