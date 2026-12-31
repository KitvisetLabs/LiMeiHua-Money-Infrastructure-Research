# LMH-PEACE-R06 — receipt ขอบเขตตรวจอิสระ และ differencing threat model

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · ชุด A peace-finance แยกจาก R320

ต่อ [R05](R05_CONFLICTING_RECORDS_PRIVACY_AGGREGATES_2026-12-31.md). แบบจำลองเท่านั้น ไม่มีผู้ตรวจจริง ไม่มีประชากร/ข้อมูลเงินจริง ไม่มีการเผยแพร่จริง. Receipt ที่มีขอบเขตตรงกันเป็นหลักฐานว่า bytes ตรงแบบจำลอง ไม่ใช่ลายเซ็นหรืออำนาจอนุมัติ. 

## Scope receipt
กำหนด dataset synthetic revision, purpose, reviewer role, recipient placeholder, revision และ prior release inventory. Canonical bytes hash แยกจาก receipt. ทดสอบสลับ role/purpose/recipient/revision และ unknown history; แม้คำนวณ digest ใหม่ก็ต้องไม่ตรง scope ที่กำหนดไว้. Receipt ที่ตรงยังเป็น desk_scope_match ไม่ใช่ independent approval. หาก prior release inventory ไม่ทราบ การเผยแพร่ hold เสมอ. 

## Differencing threat model
ข้อมูลนับสมมติห้าคู่:
- 40→43 โดยเพิ่มกลุ่ม3 คืออนุมานจำนวนกลุ่มเล็กได้ แม้ยอดรวมทั้งสอง ≥10.
- 40→52 โดยเพิ่ม12: เพียง review_only ไม่ใช่อนุมัติ; ต้องตรวจกลุ่มอื่นและข้อมูลเชื่อมโยง.
- 40→43 ไม่ทราบส่วนทับซ้อน: hold_unknown.
- 40→40 โดยคนเข้า2 ออก2: net difference=0 ไม่ใช่ความปลอดภัย การเปลี่ยนกลุ่มเล็กยังต้อง hold.
- 40→42 แต่ประกาศเพิ่ม7 ออก0: ขัดกัน hold_inconsistent.
Threshold 10 เป็นค่าทดสอบสมมติเท่านั้น, ไม่ใช่ privacy guarantee. ไม่มีการใช้ข้อมูลระบุตัวคนหรือความพยายาม re-identify บุคคลจริง. ตรวจหลายเวอร์ชัน/ตาราง/ช่วงเวลาและ access logs ด้วย independent review ก่อนพิจารณาเผยแพร่.

[JSON](r06_review_scope.json), [verifier](verify_r06.py). อ้างอิงกรอบสิทธิ: [OHCHR UNGP Principle31](https://www.ohchr.org/Documents/Publications/GuidingPrinciplesBusinessHR_EN.pdf#page=38), [World Bank DIME Research Ethics](https://dimewiki.worldbank.org/Research_Ethics), [UN SDG16](https://sdgs.un.org/goals/goal16); ลิงก์และสังเคราะห์เอง ไม่แจกจ่ายเอกสารเต็ม/ข้อมูลบุคคล. สิทธิไม่ถูกแลกกับ throughput/timeliness. ต่อ R07 lineage ของหลายรุ่นและ unknown intersection tabletop; no real finance, human study, independent approval, public release or peace causality.
