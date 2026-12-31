# LMH-PEACE-R02 — แผนล่วงหน้าทดสอบ adverse cases และ sensitivity ของกลุ่ม

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · original A peace-finance sublane, แยกจาก R316

ต่อ [R01](README.md) exact parent c277ab7d6b27a7a18889eb220c0ca7cac7a4fbcf. ตรึงชุดตัวอย่างที่แต่งขึ้นเดิม กลุ่ม G1/G2 แยกกันและใช้สัดส่วน G1 = 20%,50%,80% เพื่อดูความไวของเลขรวมเท่านั้น. ไม่ใช่การวัดประชากรหรือการประเมิน causal. ค่าธรรมเนียมเป็นสมมติเปอร์เซ็นต์ต่อ face value, ไม่รวม FX risk; ไม่ใช้ตัดสินเงินจริง.

|กรณี|success 20/50/80%|fee 20/50/80%|appeal resolution 20/50/80%|
|---|---|---|---|
|A|66/75/84|5.4/4.5/3.6|32/50/68|
|B|80/86/92|3.6/3/2.4|40/55/70|
|C|89.2/91/92.8|2.9/2.75/2.6|80/80/80|

B กับ C ใน G1-heavy มีผล success ใกล้กัน (92 vs 92.8) และ B fee ต่ำกว่า C (2.4 vs 2.6), จึงไม่ประกาศ dominance. ช่องว่างภายในกลุ่มและ appeals ต้องรายงานแยก. ไม่มีช่วงความเชื่อมั่นจากตัวเลขแต่งขึ้น; หากทำข้อมูลจริงต้อง sampling frame, missingness, clustered uncertainty, consent และการทบทวนจริยธรรมก่อน.

## ประตูสิทธิที่ห้ามแลกกับ throughput
กำหนดไว้ก่อนทดสอบตัวอย่าง: access, appeal, privacy, voluntary, FX disclosure, liquidity resilience, research consent ต้อง true ทั้งหมดจึงผ่าน *synthetic*; false/unknown/invalid ให้ held. ไม่มีตัวชี้วัดรวมที่ชดเชยสิทธิด้วยต้นทุน. แยกเจ็ด adverse scenarios: outage ไม่มีทางสำรอง, ปฏิเสธผิดไม่มีอุทธรณ์, ข้อมูลรั่ว, บังคับ token, FX spread ไม่เปิดเผย, liquidity outage, consent ไม่ทราบ. ทุกกรณี hold แม้สมมติ throughput 100%. Reference all true เป็นการทดสอบกติกา ไม่ยืนยันว่าระบบจริงผ่าน. [JSON](r02_fixtures.json), [verifier](verify_r02.py). 

### เหตุผลทางประวัติศาสตร์และแหล่งข้อมูล
[CPMI/BIS cross-border payment programme](https://www.bis.org/committees/cpmi/cross-border-payments/overview), [World Bank Global Findex](https://www.worldbank.org/en/publication/globalfindex), [UN SDG16](https://sdgs.un.org/goals/goal16) เป็นกรอบการเข้าถึงและสิทธิ; ไม่ใช่ผลของ LMH. [US–Japan 1857 Art III](https://www.govinfo.gov/content/pkg/STATUTE-11/pdf/STATUTE-11-Pg723.pdf), [1858 Art V](https://www.govinfo.gov/content/pkg/STATUTE-18/pdf/STATUTE-18-PgT449.pdf#page=3), [BOJ currency museum](https://www.imes.boj.or.jp/cm/english/history/content/index.html) เป็นโจทย์เปรียบเทียบประวัติศาสตร์ว่าค่าธรรมเนียม/การเชื่อมต่อไม่เท่ากับมูลค่าที่เป็นธรรม; ไม่ใช่ราคา/ธุรกรรมร่วมสมัยและไม่อ้างผลสันติภาพ. อ้างลิงก์ original synthesis เท่านั้น ไม่มีการแจกจ่ายข้อมูลดิบ.

ส่งต่อ R03: independently reviewed appeal/access/privacy scenario design and missing-data protocol, preregister error rates and evidence requirements; ไม่มีการศึกษากับคนหรือเงินจริงจนกว่าจะได้รับอนุมัติที่เหมาะสม. No empirical peace effect, actual finance, production readiness or spiritual scoring.
