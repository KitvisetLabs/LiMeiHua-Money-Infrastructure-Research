# R313 — คู่ declaration แบบเรียงลำดับ occurrence กับ receipt

Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R312: แยก canonical bytes ของคู่ declaration ที่ประกอบด้วย slot occurrence และ slot receipt พร้อม digest แต่ละรายการตามลำดับ. pin ของคู่แยกจาก pin รายการ; จำกัด 1024 ไบต์และไม่ยอมให้สอง digest เท่ากัน. กรณีสลับ slot, ซ้ำ digest, digest ผิด, trailing byte แม้ re-pin ก็ไม่ผ่าน. ตรวจ underlying R312 ต่อ. การเรียกซ้ำที่ผ่านเหมือนเดิมเป็น local synthetic match เท่านั้น continuity_verified=False.

[โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_read_receipt_declaration_pair.py), [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_read_receipt_declaration_pair.py), Python standard library original synthetic fixture. `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_read_receipt_declaration_pair`.
กรอบคิดแยกเงื่อนไขเชิงปรัชญา: Rhys Davids (1900) [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) historical public domain; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only.
ส่งต่อ: แยกไฟล์คู่ declaration จาก bytes ที่ผู้เรียกส่ง; no actual finance/history, identity, trusted time, model inference or authority.
