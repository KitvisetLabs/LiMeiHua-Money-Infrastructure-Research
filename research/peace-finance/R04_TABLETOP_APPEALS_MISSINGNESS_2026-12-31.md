# LMH-PEACE-R04 — tabletop กระบวนการอุทธรณ์และข้อมูลขาดหาย

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · ชุด A peace-finance แยกจาก R318

ต่อ [R03](R03_CONSENT_RIGHTS_REVIEW_PROTOCOL_2026-12-31.md). ตัวอย่างทั้งหมดแต่งขึ้น ไม่ใช้ข้อมูลคนจริง ไม่ติดต่อผู้เข้าร่วม ไม่ประเมินข้อร้องเรียนจริง. ให้งานนี้เป็นวิธีฝึกทดสอบกรอบการวิจัยเท่านั้น.

## อุทธรณ์: สิทธิและหลักฐานก่อนตัวเลข
สถานะ toy_resolved ได้เมื่อมีหลักฐานรับเรื่อง ผู้ตรวจอิสระ ช่องเข้าถึงได้ ไม่ตอบโต้ผู้ร้อง แจ้งผล และยืนยันการเยียวยา ทุกช่องต้อง true; false/unknown ให้ hold ไม่หายไปจาก denominator. 7 กรณีใน fixture: reference หนึ่งผ่านแบบจำลอง, pending remedy, conflicted reviewer, inaccessible channel, retaliation, unrecorded receipt, no notice ถูก hold. ไม่มีการแต่งตั้งผู้ตรวจหรือคำตัดสินจริง; ไม่แทนศาลหรือกลไกในกฎหมาย. 

## การวัด missingness
กลุ่มละ 100 ข้อร้องเรียน eligible (fiction), คง pending กับ unknown ใน denominator. Bounds ต่ำ = resolved/N, bounds สูง = (resolved+pending+unknown)/N; complete-case = resolved/(resolved+unresolved).
| กลุ่ม | resolved/unresolved/pending/unknown | bounds | complete-case |
|---|---|---|---|
| A | 60/20/10/10 | 60–80% | 75% |
| B | 50/10/20/20 | 50–90% | 83⅓% |

Complete-case B สูงกว่า A แต่ช่วง bounds ทับซ้อน; ไม่จัดอันดับความเป็นธรรมจากข้อมูลที่ไม่ครบ และไม่ตีความว่าเงินสร้างสันติภาพ. ระบุจำนวน pending/unknown และเหตุขาดหายที่ทราบ; หากไม่มี eligible denominator ให้ hold, ไม่แทนศูนย์. Withdrawals ต้องคุ้มครองสิทธิและไม่เป็นเหตุเสียบริการ.

## Privacy tabletop
ตั้งเกณฑ์ทดสอบสมมติ n<10 suppress; 0/3/9 suppress,10/25 เพียง eligible_for_review ไม่ใช่อนุมัติเปิดเผย. การป้องกัน re-identification ต้องตรวจเซลล์รอง, differencing, ข้อมูลอื่นที่เชื่อมโยงและความเสี่ยงกลุ่มเล็กแยกต่างหาก. ไม่อ้าง anonymity. 
[JSON](r04_tabletop.json), [verifier](verify_r04.py). แหล่งอ้างอิงกรอบสิทธิ: [OHCHR UNGP Principle31](https://www.ohchr.org/Documents/Publications/GuidingPrinciplesBusinessHR_EN.pdf#page=38), [OHCHR ICCPR](https://2covenants.ohchr.org/About-ICCPR.html), [World Bank DIME Research Ethics](https://dimewiki.worldbank.org/Research_Ethics), [UN SDG16.3.3 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-16-03-03.pdf); ลิงก์และสังเคราะห์เอง ไม่เผยแพร่ข้อมูลบุคคลหรือต้นฉบับ. 
ต่อ R05 tabletop conflicting records และ privacy-aware aggregate release ภายใต้ independent review; no actual human research, payment, verified peace effect, financial or spiritual authority.
