# R306 — แยกไฟล์ชุดเหตุการณ์ทดสอบจากไบต์ที่ผู้เรียกส่ง

เจ้าของงานวิจัย: Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R305 ที่ตรวจลำดับและ pin ของ occurrence set. รอบนี้ทดสอบไฟล์สังเคราะห์แยกใน temporary directory: อ่านไม่เกิน 1025 ไบต์เพื่อจำกัดเพดาน 1024 ตรวจ SHA256 ที่กำหนดแยก เทียบไบต์จากไฟล์กับไบต์ที่ผู้เรียกส่ง แล้วจึงตรวจ R305. ไม่มีการเปิดบัญชีหรือเงินจริง.

กรณีบวกคือไฟล์และ pin ตรงกัน; กรณีกักไว้ ได้แก่ ไฟล์หาย, ผู้เรียกแก้ไบต์และคำนวณ pin ใหม่, pin แยกผิด, ไฟล์แก้, ไฟล์และผู้เรียกแก้พร้อมคำนวณ pin ใหม่ที่ไม่ผ่าน canonical R305, และไฟล์เกินขนาด. การลบแล้วคืนค่าไบต์เดิมผ่านได้ จึงไม่ใช่หลักฐานประวัติความต่อเนื่องหรือแหล่งข้อมูลภายนอก. ไม่ใช่ production file API; ไม่มีข้อรับรอง race resistance หรือ trusted time.

- [โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_artifact.py) / [ทดสอบ](core-r04/test_wallet_gte_receipt_policy_review_occurrence_artifact.py) — Python standard library, original synthetic fixtures.
- มุมมองอภิธรรมเชิงปรัชญา/การแยกเงื่อนไข: Rhys Davids 1900 [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) งานแปลเก่าสาธารณสมบัติ; [Agganyani 2016 Paṭṭhāna](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) อ้างอิงเท่านั้น ไม่ยืนยันสิทธิแจกจ่าย; ไม่ถือเป็นข้อพิสูจน์ทางการเงินหรืออำนาจ.
- ตรวจซ้ำ `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_artifact`.

ส่งต่อ: ทดลองประเภท metadata ของไฟล์และการเปลี่ยนลำดับการอ่านใน fixture ที่ควบคุมได้; ไม่อนุมานเวลา ประวัติ หรือการชำระเงินจริง. English scope: local synthetic byte equality only; no payment, identity, model inference, trusted history or authority.
