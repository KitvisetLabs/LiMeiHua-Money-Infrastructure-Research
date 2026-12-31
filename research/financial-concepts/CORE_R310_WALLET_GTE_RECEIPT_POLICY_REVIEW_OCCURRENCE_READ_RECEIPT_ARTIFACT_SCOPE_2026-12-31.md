# R310 — receipt แยกไฟล์จากการเรียกตรวจ metadata สังเคราะห์

Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R309: เพิ่ม temporary file ชื่อ read-receipt.fixture ที่มี bytes ของ receipt และ digest แยก. อ่านจำกัด 1025 ไบต์เพื่อเพดาน 1024; ตรวจ digest และเทียบกับ bytes ในคำขอ จากนั้นตรวจ canonical R309. ทดสอบไฟล์หาย, ไบต์ผู้เรียกผิด, ไฟล์ผิด, ทั้งคู่แก้และ re-pin, ไฟล์เกินขนาด. คืน bytes เดิมแล้วผ่านได้โดย continuity_verified=False จึงไม่ใช่หลักฐานประวัติหรือเวลา. ไม่มีการเข้าถึงเงินหรือระบบจริง.

[โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_read_receipt_artifact.py) / [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_read_receipt_artifact.py), standard library original synthetic fixture. `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_read_receipt_artifact`.
กรอบคิดแยกเงื่อนไขเชิงปรัชญา: Rhys Davids (1900) [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) public-domain historical translation; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only.
ส่งต่อ: ทดสอบ receipt-artifact metadata scope แบบแยกจาก occurrence artifact; ไม่มี production file API, races, payment, trusted time, identity or authority.
