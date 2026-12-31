# R307 — เปรียบเทียบ metadata ของไฟล์ชุดเหตุการณ์สังเคราะห์ก่อน/หลังการตรวจ bytes

Kanutsanan Pongpanna · 31 ธันวาคม 2026

ต่อ R306 ด้วย metadata 4 ช่องจาก temporary file: size, device, inode และ mtime_ns. ตรวจว่าตรงกับค่าที่แยกกำหนดไว้ทั้งก่อนและหลังตรวจอาร์ติแฟกต์ R306. ผลทดสอบครอบคลุมค่าผิดทีละช่อง, type ไม่ตรง, boolean, ไฟล์หาย และกรณีไบต์เดิมแต่ mtime เปลี่ยน. ตั้งค่า mtime กลับตามเดิมแล้วผ่านได้; ไม่มีการอ้างว่าไฟล์ไม่เคยเปลี่ยน ไม่มี trusted timestamp หรือการป้องกัน race. การตรวจ local metadata เป็นเพียงเงื่อนไขประกอบ ไม่รับรองตัวตนหรือข้อมูลการเงิน.

[โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_file_metadata.py) · [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_file_metadata.py), standard library fixture; `cd research/financial-concepts/core-r04 && python -m unittest test_wallet_gte_receipt_policy_review_occurrence_file_metadata`.
อ้างอิงการแยกเงื่อนไขเชิงปรัชญาเท่านั้น: Rhys Davids (1900) [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) public-domain historical translation; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only, rights unconfirmed. 

ส่งต่อ: แยก declaration ของ tuple metadata ที่ตรวจแบบ canonical bytes และทดสอบ wrong fixture binding. No real payment, identity, trustworthy history, external authority or model inference.
