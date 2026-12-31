# LMH-PEACE-R05 — tabletop ข้อมูลร้องเรียนขัดแย้งและการเผยแพร่สถิติที่คุ้มครองความเป็นส่วนตัว

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · ชุด A peace-finance sublane แยกจาก R319

ต่อ [R04](R04_TABLETOP_APPEALS_MISSINGNESS_2026-12-31.md). ตัวอย่างทั้งหมดสมมติ ไม่ใช่ข้อร้องเรียนหรือข้อมูลการเงินจริง.

## ข้อมูลขัดแย้งไม่ถูกลบและไม่ตัดสินแทนผู้ร้อง
แต่ละ ID สมมติมีสองรายงาน. ยอมรับสถานะ resolved/unresolved/pending ในระดับตัวอย่างเฉพาะเมื่อทั้งสองตรงและ reviewer_independent=true. รายงานขัดกันหรือหาย/ผู้ตรวจไม่อิสระ ให้ unknown_conflict; ไม่ใช้เสียงข้างมาก ลำดับใหม่สุด หรือระบบ AI ตัดสิน. ไม่รวมสองรายงานเป็นสองข้อร้องเรียน. เก็บ ID ใน denominator หนึ่งครั้ง.
ตัวอย่าง 6 ID → resolved1/unresolved1/pending1/unknown_conflict3; bounds ความละเอียดการแก้ไข 1/6–5/6 (16⅔%–83⅓%) เพราะ pending+conflict อาจเปลี่ยน; complete-case50% ไม่ใช่ผลจริง. การจัดประเภทนี้ไม่ใช่ผลการเยียวยาหรือคำวินิจฉัย. การแก้ขัดแย้งต้องมีผู้ตรวจอิสระและหลักฐานขอบเขตจริง พร้อมช่องทางอุทธรณ์ที่ไม่กดดัน.

## Privacy: primary suppression ไม่พอ
ตัวอย่างเซลล์ 8 และ 20 ถ้าปิดเฉพาะ 8 แต่เปิดรวม28 และ 20 จะอนุมาน 8 ได้. จึง hold ทั้งชุดเมื่อมีเซลล์น้อยกว่า k=10; ถ้า companion release ก่อนหน้าไม่ทราบขอบเขต/ยังไม่ตรวจ ให้ hold linked totals แม้แต่ละเซลล์ >=10. ตัวอย่าง 12/15 รวม27 เพียง review_only ไม่ใช่อนุญาตเผยแพร่; 12/15 รวม26 ถือ inconsistent. 15/25 รวม40 แต่มี companion release ถือ linked hold. เกณฑ์ k เป็นตัวอย่างไม่ใช่การรับรอง anonymity, differential privacy หรือ legal release. ผู้ตรวจอิสระต้องประเมิน differencing, data linkage, small-group harms และ secondary suppression ก่อนเปิดเผยจริง.

[JSON](r05_conflicts.json), [verifier](verify_r05.py). แหล่งทางการ: [OHCHR UNGP Principle31](https://www.ohchr.org/Documents/Publications/GuidingPrinciplesBusinessHR_EN.pdf#page=38) independent equitable grievance mechanisms; [World Bank DIME research ethics](https://dimewiki.worldbank.org/Research_Ethics) privacy and ethical review; [UN SDG16.3.3](https://unstats.un.org/sdgs/metadata/files/Metadata-16-03-03.pdf) denominator context. ลิงก์และสังเคราะห์เอง ไม่แจกจ่ายต้นฉบับหรือข้อมูลบุคคล. 
ต่อ R06: receipt การตรวจอิสระ scoped และ threat model การ infer จากหลายรุ่น aggregate; ยังเป็น tabletop เท่านั้น. No real participants, funds, actual grievance outcomes or peace causality.
