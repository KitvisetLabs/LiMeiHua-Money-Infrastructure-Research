# R315 — metadata แยกของไฟล์คู่ declaration สังเคราะห์

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · ชุด A original retrieval lane
ต่อ R314: ตรวจ metadata 4 ช่อง (size/device/inode/mtime_ns) ของไฟล์คู่ก่อนและหลังตรวจ bytes. ทดสอบใช้ metadata ของ occurrence และ receipt ผิดขอบเขต, ค่าแต่ละช่องผิด, timestamp เปลี่ยนแล้วคืน. คืน timestamp เดิมแล้วผ่าน continuity_verified=False; ไม่รับรองประวัติหรือ race. [โค้ด](core-r04/wallet_gte_receipt_policy_review_occurrence_declaration_pair_metadata.py), [test](core-r04/test_wallet_gte_receipt_policy_review_occurrence_declaration_pair_metadata.py), original synthetic standard library fixture. ต่อ independent declaration ของ pair metadata. 
กรอบคิดเชิงปรัชญา: [Dhammasaṅgaṇī §§981–983](https://www.wisdomlib.org/buddhism/book/dhammasangani/d/doc4403.html) historical public domain; [Agganyani 2016](https://dhammatalks.net/suttacentral/sc2016/sc/en/patthana1.1.html) citation only. No actual funds, payment, identity, trusted time/history or authority.
