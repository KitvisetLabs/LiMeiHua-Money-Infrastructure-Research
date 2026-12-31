# R312 — declaration metadata ของ read receipt แยกขอบเขตจาก occurrence

Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R311: declaration canonical bytes สำหรับ receipt มี metadata ของ receipt, digest ของ receipt, digest ของ occurrence declaration และชื่อ fixture-read-receipt; pin แยก จำกัด 1024 ไบต์. ทดสอบสลับชื่อ fixture, digest ผิดทั้งสอง, trailing byte, ใช้ metadata ของ occurrence และ re-pin declaration ผิด. ตรวจ digest occurrence ที่ผู้เรียกประกาศเทียบกับ args underlying; re-pin พร้อมชื่อผิดก็ถือไว้. การผ่านเป็น local synthetic match เท่านั้น continuity_verified=False.

[โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata_declaration.py), [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata_declaration.py), Python standard library original synthetic fixture. `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata_declaration`.
กรอบคิดแยกเงื่อนไขเชิงปรัชญา: Rhys Davids (1900) [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) historical public domain; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only.
ส่งต่อ: independent deliberate scope pair of occurrence/receipt declarations; no payment, history, identity, trusted time, model inference or authority.
