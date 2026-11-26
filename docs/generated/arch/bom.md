<!-- inputs: 60c2cd60dda03d75 -->
# 部品表（BOM）

`docs/arch/model.yaml` から `tools/diagram build` で生成。使う場所の名前は全体図（`docs/arch/overview.drawio`）の箱と同じ。

| 部品 ID | 品名 | 型番 | 仕様 | 数量 | 使う場所 | 発注数 | 単価 | 小計（円） | 購入先 | リンク | 単価を確かめた日 |
|---|---|---|---|---:|---|---:|---:|---:|---|---|---|
| anker-solix-c300 | Anker Solix C300 DC（288Wh） | A1726 | リン酸鉄リチウム 288Wh・合計最大 300W、USB-C・USB-A・シガーソケット（AC なし）、2.8kg | 1 | power_station | 1 | 23740 JPY | 23740 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0D5XCRK6K) | 2026-11-27 |
| usb-pd-trigger | Euogeudel USB-PD トリガボード | ASDS-ZH357 | USB-C 入力・PD 3.1、5/9/12/15/20/28V を DIP スイッチで選ぶ・最大 28V 5A（140W） | 2 | pd_20v, pd_28v | 1（2 個入り） | 4659 JPY | 4659 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0H1BSSGKS) | 2026-11-27 |
| dcdc-28v-12v | Leehitech DC-DC 降圧コンバーター | JPLH-9540 | 入力 20–72V / 出力 12V 20A（240W）、IP68 | 1 | dcdc_12v | 1（2 個入り） | 2469 JPY | 2469 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0H4V96DHD) | 2026-11-27 |
| jetson-agx-orin-32gb | Seeed reComputer Classic J5011（Jetson AGX Orin 32GB） | J5011（SKU 100006184） | 入力 9–20V DC ジャック・15–60W、USB-A ×4・USB-C ×2・RJ45 10GbE、110×110×73mm | 1 | jetson | 1 | 2699 USD | 429843 | Seeed Studio | [購入先](https://jp.seeedstudio.com/reComputer-Classic-J5011-p-6880.html) | 2026-11-27 |
| raspberry-pi-5 | TRASKIT Raspberry Pi 5 キット（アクティブクーラー付き） | PI5-8G | RAM 8GB | 1 | raspi | 1 | 35435 JPY | 35435 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0CSCLPTQ4) | 2026-11-27 |
| usb-hub | UGREEN USB 3.0 ハブ 4 ポート | CM219（90879） | USB-A ×4（5Gbps）、USB-C 給電入力（セルフパワー・バスパワー両用）、ケーブル 150cm | 3 | usb_hub_utility, usb_hub_cam, usb_hub_servo | 3 | 2192 JPY | 6576 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0C4DCWV7C) | 2026-11-27 |
| ethernet-switch | TP-Link LAN 分配器 | EH210 | 1000Mbps・RJ45 ×3（入力 1・出力 2）、USB-C 給電 | 1 | eth_switch | 1 | 1700 JPY | 1700 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0GJZXYKFP) | 2026-11-27 |
| lidar-2d | youyeetoo LakiBeam1 | LakiBeam1 | dToF・測距 25m・270°・30Hz、60×60×80mm・160g | 1 | lidar | 1 | 27600 JPY | 27600 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0C3VJJT9V) [Wiki](https://wiki.youyeetoo.com/) | 2026-11-27 |
| rgbd-camera | Orbbec Gemini 335 | G40155-170 | ステレオ（850nm）・深度 1280×800@30fps・最適距離 0.26–3m、RGB 1920×1080@30fps、IMU 付き、USB 3.0 Type-C（給電も）・3W 未満・97g | 1 | head_camera | 1 | 48580 JPY | 48580 | AliExpress | [購入先](https://ja.aliexpress.com/item/1005009466410032.html) [仕様](https://www.orbbec.com/products/stereo-vision-camera/gemini-335/) | 2026-11-27 |
| usb-camera | ELP USB カメラモジュール 170° 魚眼 | ELP-USBFHD01M-L170-JP | OV2710・1920×1080@30fps / 1280×720@60fps / 640×480@100fps、MJPEG・YUY2、UVC、USB 2.0、38×38mm | 2 | wrist_camera ×2 | 2 | 5718 JPY | 11436 | Amazon | [購入先](https://www.amazon.co.jp/dp/B08FWXHMY2) | 2026-11-27 |
| iphone-13 | iPhone 13 | ? | ? | 1 | iphone | 1 | ?  | ? | ? | ? | ? |
| meta-quest-3s | Meta Quest 3S | ? | ? | 1 | vr_goggles | 1 | ?  | ? | Meta ストア | [購入先](https://www.meta.com/jp/quest/quest-3s/) | ? |
| estop-button-nc | Xiatiaosann 22mm 非常停止ボタン | CO-XT-064A | B 接点 ×2（2NC）・10A 440V・ロック式・取付穴 22mm | 1 | estop | 1（2 個入り） | 1659 JPY | 1659 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0DTXYCWXT) | 2026-11-27 |
| relay | lewaul 1ch リレーモジュール | c1 | コイル 5V・High/Low トリガをジャンパで切替・フォトカプラ付き、接点 10A（AC250V / DC30V） | 2 | relay_arms, relay_head_base | 1（5 個入り） | 750 JPY | 750 | Amazon | [購入先](https://www.amazon.co.jp/dp/B09L5LQPZC) | 2026-11-27 |
| serial-bus-servo-driver | QMQJIA シリアルバスサーボドライバボード | ? | STS・SCS シリーズ用、入力 9–12.6V（サーボと同じ電圧）、最大 253 台 | 3 | servo_ctrl_left, servo_ctrl_right, servo_ctrl_head_base | 3 | 1594 JPY | 4782 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0CKV5BBJ1) | 2026-11-27 |
| sts3215 | Feetech STS3215（12V 版） | STS3215 | 12V・最大 30kg·cm、12bit 磁気エンコーダー、TTL シリアルバス 38400bps–1Mbps、位置・速度・負荷・電圧を読める | 28 | left_arm ×8, right_arm ×8, head_arm ×4, base ×8 | 5（6 個入り） | 18340 JPY | 91700 | Amazon | [購入先](https://www.amazon.co.jp/dp/B0FLPQQ4FR) | 2026-11-27 |
| cigar-plug | シガーソケット用プラグ（ケーブル付き） | ? | 12V 10A 以上（power_station → relay_head_base） | 1 | cigar_plug | 1 | ?  | ? | ? | ? | ? |

合計: 690,929 円（単価が分からない 3 品目を除く）
外貨は円に直した（1 USD = 159.26 円、2026-11-26 の ECB 参考レート（frankfurter.dev））
