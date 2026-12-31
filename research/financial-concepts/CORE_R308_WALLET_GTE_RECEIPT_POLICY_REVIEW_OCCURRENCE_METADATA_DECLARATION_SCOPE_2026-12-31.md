# R308 — declaration ของ metadata แบบ canonical bytes ใน fixture

Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R307: แยก declaration สังเคราะห์ที่ระบุ metadata 4 ช่อง, digest อาร์ติแฟกต์ และชื่อ fixture ที่กำหนดแน่นอน ตรวจ SHA256 แยกและ byte equality ก่อนตรวจไฟล์จริงใน temporary test. กรณีลบ: fixture อื่น, digest อาร์ติแฟกต์ผิด, trailing byte, metadata ผิด แม้คำนวณ digest declaration ใหม่ก็ต้องไม่ผ่าน; pin แยกผิดต้องไม่ผ่าน. ไม่มีการพิสูจน์แหล่งกำเนิดอิสระ, trusted history, การจ่ายเงิน, ตัวตน หรืออำนาจ.

[โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_metadata_declaration.py), [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_metadata_declaration.py), standard library original synthetic fixture. `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_metadata_declaration`.
กรอบคิดแยกเงื่อนไขเชิงปรัชญา: Rhys Davids (1900) [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) public-domain historical translation; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only; no scientific or financial inference.

ส่งต่อ: ทดสอบ separate canonical read receipt for declaration and file; คงขอบเขต synthetic. No real finance/history/model run.
