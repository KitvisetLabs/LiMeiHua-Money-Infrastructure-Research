# LMH-PEACE-R03 — ร่างพิธีการความยินยอม สิทธิ และการตรวจอิสระ

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · ชุด A สายย่อย peace-finance แยกจาก R317

ต่อ [R02](R02_ADVERSE_WEIGHT_GATES_2026-12-31.md). ยังไม่มีผู้เข้าร่วม ไม่มีการติดต่อ เก็บข้อมูล หรือทดลองระบบเงินจริง. จัดทำข้อกำหนดล่วงหน้าเพื่อทบทวนก่อนศึกษาเท่านั้น; ไม่ใช่การอนุมัติ IRB/สถานะทางกฎหมาย.

## บทบาทและกระบวนการก่อนเริ่ม
- ผู้เสนองานจัดร่างคำถามและข้อมูลจำเป็น; ผู้ตรวจจริยธรรมและกฎหมายอิสระต้องอนุมัติขอบเขตจริงแยกจากผู้สร้างระบบ. ผู้ตรวจสิทธิอิสระตรวจความเสี่ยงเลือกปฏิบัติ การเข้าถึงและการเยียวยา; เปิดเผยผลประโยชน์ทับซ้อน. ผู้ถูกประเมินไม่เป็นผู้ตัดสินข้อร้องเรียนของตนเอง.
- ผู้เข้าร่วมเข้าใจจุดประสงค์/ความเสี่ยง/สิ่งไม่ทราบ ภาษาและช่องทางเหมาะสม, ปฏิเสธ/ถอนตัวโดยไม่สูญสิทธิหรือบริการพื้นฐาน; ไม่บังคับใช้ token, ศาสนา, ตัวตนทางการเมือง หรือคะแนนความศักดิ์สิทธิ์. ไม่มี incentive ที่ทำให้การยินยอมไม่สมัครใจ.
- อุทธรณ์: มีช่องทางเข้าถึงได้โดยไม่ต้องผ่านผู้ถูกกล่าวหา, แจ้งการรับเรื่องและกรอบเวลา, แยกผู้ตรวจอิสระ, ให้ข้อมูลเหตุผลและช่องทางทบทวนเพิ่มเติม, ห้ามตอบโต้ผู้ร้อง. ไม่แทนระบบยุติธรรมหรือเยียวยาที่มีอยู่. 
- ข้อมูล: ไม่เก็บเลขบัญชี/กุญแจ/ประวัติเงิน/ตัวตนละเอียด; ใช้ข้อมูลจำลองก่อน. หากศึกษาในอนาคตแยก identity mapping ออกจากผลและจำกัดสิทธิอ่าน, มี retention/delete plan และช่องทางถอน consent, ไม่รายงานเซลล์ที่ระบุตัวบุคคลได้. ไม่ใช้ข้อมูลฝึก AI หรือเผยแพร่โดยไม่มีสิทธิแยก.
- หยุดและทบทวนหากพบ coercion, exclusion, data leak, complaint suppression หรือ conflict of interest. การแก้ไขต้องผ่านผู้ตรวจอิสระก่อนพิจารณาเริ่มใหม่. ไม่มีผู้อนุมัติจริงถูกแต่งตั้ง.

## แผนวัดผลและ missingness
รายงาน success/fee/appeal/access แยกกลุ่มและช่องทางช่วยเหลือ; consent withdrawal ไม่ถูกตีความเป็นความล้มเหลวของบุคคล. Denominator หลักคือ eligible attempts ทั้งหมด; รายงาน missing แยกและ bounds แบบไม่สมมติ missing at random. ตัวอย่างแต่งขึ้น eligible100, success72, fail18, missing10: complete-case 72/90=80%; bounds 72%–82% เมื่อคิดครบ 100. ข้อมูลจริงยังไม่มี. การลด missingness หรือค่าธรรมเนียมไม่ใช่หลักฐานสันติภาพ. ตัวชี้วัด SDG16 ใช้กำหนดกรอบแยกจากการทดสอบระบบและต้องมีแผน causal identification ก่อนกล่าวถึงผลกระทบจริง.

## ประตูทบทวนแบบไม่ชดเชย
8 ประตู: ethics approval, legal review, independent rights review, accessible consent, withdrawal path, privacy plan, independent appeal, incident stop plan. จริงทั้งหมดพร้อม reviewer_independent และไม่มี withdrawal penalty จึงเพียง desk_check_only; ไม่ใช่อนุญาตจริง. ทุกช่อง unknown วันนี้เป็น held. 12 fictional cases: baseline unknown, hypothetical complete, 8 missing gates, conflicted reviewer, withdrawal penalty. [JSON](r03_protocol.json), [verifier](verify_r03.py). ไม่ใช้คะแนนรวม. 
แหล่งทางการ: [OHCHR UN Guiding Principles on Business and Human Rights Principle31](https://www.ohchr.org/Documents/Publications/GuidingPrinciplesBusinessHR_EN.pdf#page=38) กรอบความเป็นธรรมและช่องร้องเรียน; [OHCHR ICCPR](https://2covenants.ohchr.org/About-ICCPR.html) privacy/non-discrimination/remedy เป็นสิทธิที่ต้องคุ้มครองตามบริบท; [World Bank DIME Research Ethics](https://dimewiki.worldbank.org/Research_Ethics) consent และ privacy/ethics review; [SDG16](https://sdgs.un.org/goals/goal16). อ้างอิงและสังเคราะห์เอง ไม่แจกจ่ายฉบับเต็มหรือข้อมูลบุคคล; ไม่ถือเป็นคำแนะนำกฎหมาย. 
ต่อ R04 ทดสอบ tabletop missingness/appeal workflow แบบสังเคราะห์เท่านั้น. No actual human study authorization, finance, empirical peace effect, spiritual scoring or production readiness.
