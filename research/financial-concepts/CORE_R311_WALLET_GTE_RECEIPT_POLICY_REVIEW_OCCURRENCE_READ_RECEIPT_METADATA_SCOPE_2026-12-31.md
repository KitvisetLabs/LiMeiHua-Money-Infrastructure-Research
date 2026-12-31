# R311 — metadata ของ receipt แยกจาก metadata ของ occurrence artifact

Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R310: receipt fixture มี metadata 4 ช่อง (size/device/inode/mtime_ns) ตรวจทั้งก่อนและหลังการตรวจ bytes. แยกจาก occurrence artifact ซึ่งมีค่า metadata ของตนเอง. ทดสอบใช้ metadata จากไฟล์ occurrence ผิดบริบท, เปลี่ยนค่าแต่ละช่อง, เปลี่ยน mtime โดย bytes คงเดิม, ลบไฟล์. คืน timestamp เดิมแล้วผ่านได้โดย continuity_verified=False; ไม่ใช่ trusted history, ไม่รับรอง race หรือความไม่เปลี่ยนแปลง.

[โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata.py), [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata.py) standard library original synthetic fixture. `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata`.
กรอบคิดแยกเงื่อนไขเชิงปรัชญาเท่านั้น: Rhys Davids (1900) [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) historical public domain; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only.
ส่งต่อ: ทดสอบ receipt metadata declaration แยกจาก occurrence declaration. No actual funds, trusted time, payment, identity, model inference or authority.
