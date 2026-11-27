# docs/conventions/todo.md

ID prefix: CV (ConVentions)

## TD の形式
- CV-hz5d: TD の frontmatter に id・title・priority・status・created を書く
- CV-98kz: priority に、着手したい順に P1・P2・P3 のいずれかを書く
- CV-rx2a: status に open・doing・done・dropped のいずれかを書く
- CV-6kde: status が open・doing の TD を todo/ に置き、done・dropped の TD を todo/archive/ に置く
- CV-64ay: TD の本文に、目的・完了条件・議論・結論・反映先の節をこの順で置く
- CV-y6gk: TD の status を done にするとき、5 つの節すべてに内容を書く
- CV-mxht: TD の status を done にするとき、完了条件の節に、各条件を確かめた方法を書く
- CV-erbg: TD の status を dropped にするとき、結論にやめた理由を書く
- CV-wafz: TD を他の TD に統合するとき、統合した TD の status を dropped にし、結論に統合先の TD の ID を書く

## 依存
- CV-dwd1: 他の TD の決定を待つ TD の frontmatter の blocked-by に、待つ TD の ID を書く
- CV-9fef: 待たれる側の TD に、待つ側の TD の ID を書かない

## 機械による確認
- CV-4km9: `tools/site check` で CV-hz5d・CV-98kz・CV-rx2a・CV-6kde・CV-64ay・CV-y6gk・CV-erbg と、blocked-by の存在しない ID・循環を確かめる
