# docs/conventions/audit.md

ID prefix: CV (ConVentions)

## 棚卸
- CV-jwx2: 前回の棚卸から 20 コミット、または 14 日が経ったとき、棚卸を行う
- CV-283f: kit を配布するとき、配布の前に棚卸を行う
- CV-2v89: 棚卸を行うとき、TD を起票する
- CV-cjbd: 棚卸の TD に、`tools/audit report` の各項目とそれぞれへの対応を書く
- CV-8v9z: 棚卸を行うとき、AG-3ts7 の判定1〜4を満たさない AG 規則の削除または書き換えの案を、棚卸の TD に書く
- CV-abpz: 棚卸を行うとき、lint・CI・スクリプトで確かめられる CV 規則を、`tools/` に実装する
- CV-cyka: 棚卸を行うとき、重複または矛盾する規則・要件の統合または削除の案を、棚卸の TD に書く
- CV-dhhh: 棚卸を行うとき、tools/site.html の「メタモデル」の図と表が docs/conventions/ の規則と食い違っていないかを確かめ、食い違いを棚卸の TD に書く
- CV-3x2s: 棚卸を完了するコミットのメッセージに、`Audit: done` の行を書く
- CV-7fa1: `tools/audit check` は、CV-jwx2 の条件を満たしたとき、コミットを止めずに警告を出す
