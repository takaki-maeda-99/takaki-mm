---
id: TD-7dt4
title: TODO のデータ形式と開発状況 GUI を決める
priority: P2
status: done
---
## 目的
TODO を人とエージェントが追跡でき、GUI で一覧できるようにする。

## 完了条件
TODO の形式が docs/conventions/todo.md に定義され、docs/conventions/README.md の対応表に載り、GUI で一覧できる。
確かめた方法: docs/conventions/todo.md があり、docs/conventions/README.md の対応表に載っていること、tools/site serve の TODO タブで TD を一覧でき、ユーザーが GUI を開いて確かめたこと（2026-11-27）

## 結論
- 載せる内容（ユーザーが承認、2026-11-23）: 用語（本文の用語から定義へ飛ぶ）・規則と参照元・設計（図と NEED・REQ のディレクトリの木）・1 つの REQ を中心にしたトレースの図・状況（各ツールの check と tools/trace report、TD の状態ごとの件数）・TD の一覧。スキーマの図は「メタモデル」のタブとして tools/site.html に手で描き、規則を変えたら直す（案 A）
- サーバ（ユーザーが決定）: 自分で起動する。tools/site serve がページを開くたびに作り直すので、hook や常駐の設定はしない。起動コマンドは README.md に書く（kit の README はまだない。kit を分けるとき移す、TD-n13b）
- 図の作り直し（ユーザーが決定）: tools/site serve がページを作り直すとき、tools/diagram check が失敗すれば tools/diagram build も実行する。タブの切り替えはブラウザの中だけで行い、作り直さない
- タブの呼び名（ユーザーが決定、2026-11-23）: スキーマの図のタブを「メタモデル」と呼ぶ（成果物の種類・関係の種類とその関係の図を指す、トレーサビリティの論文の呼び方）
- 図からの詳細（ユーザーが承認、2026-11-23）: 図の要素を押すと、ページを移らずに横のパネル（モーダルでない）に、要素の関係・割り当てた要件と、内部の分解があればその図・要件・要素を出す。パネルの中の図の要素を押すと下の範囲へ移り、パンくずで上の範囲へ戻る。URL は #arch:<範囲>/<要素>
- タブの構成（ユーザーが決定、2026-11-23）: よく使う順に ダッシュボード（各ツールの check・トレースの抜け・TD の件数）| TODO | 設計 | 規則 | 用語 と並べ、説明のメタモデルを区切って右端に置く。開いたときはダッシュボード。規則（プロセスの要件: 作り方を縛る・check で確かめる・kit で配る）と要件（プロダクトの要件: システムを縛る・テストで確かめる・分解の木を持つ）は性質が違うため（SWEBOK の product / process requirement）、要件は設計タブに移し、木と表を切り替えて見る
- パネルの位置（ユーザーが決定、2026-11-23）: どのパネルも、上の段にその項目の場所をパンくずで出す（規則: ファイル › 節 › ID、NEED・REQ: 範囲の木 › ID、TD: todo › ID、用語: 用語集のファイル › 語）。移る先のある部分だけ押せる（範囲は設計のパネル、ファイル・節はそのタブのその場所）。たどった履歴はブラウザの戻るに任せる
- 形式（ユーザーが決定、2026-11-27）: status は open・doing・done・dropped のまま。統合・置き換えは本文に ID で書く。done・dropped は todo/archive/、open・doing は todo/ に置き、ずれを check で止める。5 つの節は常に置き、done にするときは 5 つとも中身を書き、dropped にするときは結論（やめた理由）を書く。open・doing は空でよい
- 依存と priority（ユーザーが決定、2026-11-27）: front matter に blocked-by（止めている TD の ID の一覧）を足し、止められている側にだけ書く。止めている側はツールが逆にたどって出す（CV-sbpa と同じ考え方）。check は存在しない ID と循環を止める。GUI は着手できる TD（blocked-by がすべて done）と止めている数を出す。操作は制限しない。priority は P1・P2・P3 の着手したい順序だけを表す
- 2026-11-27（ユーザー）: 今の GUI の構成を暫定で受け入れ、この TD を閉じる。見た目は TD-5jdt、識別子台帳の表示は TD-vfpm で扱う

## 未決

## 議論
- 1項目1ファイル + YAML frontmatter（id / title / priority / status / created）で暫定運用中
- open / doing は todo/、done / dropped は todo/archive/。status との整合はスクリプトで検査する
- TD は ID で参照し、パスで参照しない
- 正は反映先の文書。TD は経緯・理由・反映先を記録する
- 一覧は手で保守せず、ファイル群から生成する
- GUI は静的 HTML の想定。識別子台帳の表示（TD-vfpm）と同じ場所にまとめる
- 仮の値（AG-tk64、2026-11-23）: tools/site build が build/site/index.html を 1 ファイルで生成する（git の対象外。ブラウザで開く）。タブは用語・規則と要件・設計・TODO。ID を押すと定義と参照元を出す。テンプレートは tools/site.html。使った箇所: tools/site・tools/site.html・.gitignore
- GUI に何を載せるかのサーベイ（AG-wy3r、2026-11-23）:
  - Backstage TechDocs（techdocs/・configuring-ci-cd、本文）: リポジトリの Markdown をコードと一緒に置く docs-like-code。リポジトリが変わるたびに CI で静的サイトを生成して置く。検索と図（PlantUML のプラグイン）
  - Structurizr（server/documentation・server/decisions、本文）: 文書・図・ADR を同じワークスペースから表示する。ADR は ID・題・日付・状態で一覧し、決定どうしのつながりをグラフで見られる
  - StrictDoc（User Guide・Feature Map、本文の一部）: 文書の木、要件の親子関係の表示、ソースコードへのトレース、検索（実験的）、状態の統計（実験的）、版の差分（実験的）。静的な出力とサーバの両方。サーバは公開ネットワーク向けに堅牢化されていない
  - Sphinx-Needs（各 directive の頁、本文）: 絞り込める表（needtable）、1 つの項目を中心に深さを決めて描くトレースの図（needflow の root_id・root_depth）、状態などの件数のグラフ（needpie・needbar）、存在しない ID へのリンクの警告
  - 共通する考え方: 表示は全部リポジトリから生成し、GUI で別に保守しない。リポジトリが変わるたびに作り直す。読み手の問いごとに見せ方を分ける（一覧と絞り込み・1 項目の前後のつながり・件数と抜け・決定の記録・図）
- 要素が増えたときの要件・図の載せ方のサーベイ（AG-wy3r、2026-11-23）:
  - Doorstop（cli/publishing、検索結果の要約。本文は未読）: 文書（ディレクトリ）ごとに 1 つの HTML を出し、木の構造を反映した索引を付ける
  - arc42（docs.arc42.org section-5、検索結果の要約。本文は未読）: 構成要素の図を段で分ける。段 1 は全体の内部、段 2 は選んだ段 1 の要素の内部と、その中の要素の責務・インタフェース。重要な・リスクのある・変わりやすい要素だけ詳しく書く
  - Structurizr（ui/diagrams/navigation、検索結果の要約。本文は未読）: 図の要素をダブルクリックすると、その要素の内部の図や、要素に結び付いた文書・決定に移る。図は範囲ごとに並べる
  - Backstage（getting-started/viewing-catalog、検索結果の要約。本文は未読）: 要素ごとに 1 つのページ。システムのページに、属する要素・API・資源の一覧を出し、そこから各要素のページと文書に移る
  - Sphinx-Needs（filter、検索結果の要約。本文は未読）: 表を、そのページにある項目だけに絞る（c.this_doc()）か、要素の名前で絞って、要素ごとの見出しの下に置く
  - Capella Requirements viewpoint（フォーラム、検索結果の要約。本文は未読）: 要素のプロパティの欄に、その要素に割り当てた要件を出す。要素ごとの一覧の表は標準では付かない
  - Diátaxis（reference-explanation、検索結果の要約。本文は未読）: 参照の構成は、説明する対象の構成に合わせる
  - NN/g（progressive-disclosure、検索結果の要約。本文は未読）: 上のページに概要、下のページに詳細を置く。ただし、ページをまたいで見比べる作業は分けると難しくなる
  - 共通する考え方: 分解の木の節（範囲）ごとに 1 ページにし、そのページに範囲の図・要件・要素と割り当てを載せ、図の要素から子の範囲のページへ移れるようにする。全体を見比べる表示（検索・割り当てのない要件・検査の結果）は 1 か所に残す
- 詳細の見せ方のサーベイ（AG-wy3r、2026-11-23、いずれも検索結果の要約。本文は未読）:
  - Smashing Magazine（modal-separate-page-ux-decision-tree、NN/g のポップアップの分類を引く）: 既定はモーダルでない表示。モーダルは入力の確認など、利用者を立ち止まらせたいときに使う
  - Siteimprove・Wix・PatternFly（side panel・modeless overlay）: 側のパネルは本体に一部重ねて文脈を残し、開いたまま本体を操作できる。対象の詳細を出す用途
  - HubSpot（panel）: 本体を覆うモーダルのパネルは、本体の文脈が要らないときだけ使う
- スキーマの図の呼び名のサーベイ（AG-wy3r、2026-11-23、検索結果の要約。本文は未読）:
  - ISO/IEC/IEEE 42010:2022: 記述の概念モデル（conceptual model）。アーキテクチャフレームワークは、記述の規約・原則・慣行（ビューポイントやメタモデルを含む）
  - トレーサビリティの参照モデルの論文（scitepress 2019 ほか）: 成果物の種類・リンクの種類と、その関係の図をメタモデルと呼ぶ
- TODO の形式のサーベイ（AG-wy3r、2026-11-27、いずれも本文）:
  - MADR 4（template/adr-template.md、decisions/0013・0008）: YAML front matter に status・date（最後に更新した日）・decision-makers ほか。すべて任意。status の値は proposed・rejected・accepted・deprecated・superseded by ADR-xxxx と例を挙げ、閉じた一覧にしない。本文は Context and Problem Statement・Considered Options・Decision Outcome を必須、Decision Drivers・Consequences・Confirmation・Pros and Cons を任意とする。front matter を選んだ理由は、本文が短くなりツールで扱いやすいこと。欠点に、決まっていない値（status の値など）まで正確そうに見えることを挙げる
  - Backlog.md（README・CLI-INSTRUCTIONS.md・ADVANCED-CONFIG.md・backlog/tasks の実ファイル）: 1 タスク 1 ファイル、YAML front matter に id・title・status・assignee・created_date・updated_date・labels・dependencies。status の値は設定ファイルの statuses（既定 To Do・In Progress・Done）。本文は Description・Acceptance Criteria・Definition of Done・Implementation Plan・Final Summary を、ツールが書き換えるための開始・終了のコメントで囲む。アーカイブは status と別の状態で、どの status でも行え、ID と参照を保ったまま一覧から外す。ファイルを手で編集せず CLI を使うよう求める
  - PEP 1（本文）: ヘッダの必須と任意を分ける（必須: PEP・Title・Author・Status・Type・Created ほか）。Status は Draft・Active・Accepted・Provisional・Deferred・Rejected・Withdrawn・Final・Superseded。却下・取り下げも記録として残す。Superseded-By・Replaces のヘッダで置き換えの関係を書く。status の値や遷移をツールで検査するとは書いていない
  - 共通する考え方: メタデータは front matter、経緯と決定は本文に置く。値の一覧（status）を一か所で定義する。終わった・やめた項目も ID を保って残す。本文は「問題・検討した案・決定」の順に節を立てる
  - 依存の関係（PEP 1・Backlog.md は本文、ほかは検索結果の要約）: PEP は Requires ヘッダ。Backlog.md は dependencies に ID を並べ、依存先が最終の status のときだけ満たされたとみなす。GitHub Issues は blocked by / blocking の関係と is:blocked・blocking: の絞り込み（docs.github.com creating-issue-dependencies）。Google Issue Tracker は blocking を追跡と通知のためだけに使い、操作を制限しない
  - このリポジトリで使う考え方: 値の一覧と必須の節を todo.md で定義し、ツールで検査する（PEP・Backlog.md は検査を書いていない点で、ここと異なる）。updated_date・date（最後の更新）は git の履歴から復元できるため持たない（AG-n45v）

## 反映先
- docs/conventions/todo.md, docs/conventions/README.md
- tools/site, tools/site.html, .gitignore
