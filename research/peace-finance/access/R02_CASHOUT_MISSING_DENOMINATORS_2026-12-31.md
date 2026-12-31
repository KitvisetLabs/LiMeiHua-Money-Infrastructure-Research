# LMH-PEACE-ACCESS-R02 — ค่า cash-out ที่จำเป็นและ denominator ที่ข้อมูลไม่ครบ

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · original A access lane, แยก R322 และ R08.

ต่อ [ACCESS-R01](README.md) ตัวเลขยังแต่งขึ้นทั้งหมด. กลุ่มละ50 attempts; สมมติแบ่งสถานะ unknown ออกจาก known unusable โดยคง numerator ที่เคยแสดง. ไม่ตัด unknown ออกจาก denominator.
|กรณี|usable G1/G2|known unusable G1/G2|unknown G1/G2|bounds usable รวม|bounds G1/G2|
|---|---|---|---|---|---|
|A|45/25|2/15|3/10|70–83%|90–96% / 50–70%|
|B|43/41|5/5|2/4|84–90%|86–90% / 82–90%|

Bounds = known usable/N ถึง (known usable+unknown)/N; ภายใต้ inputs สมมตินี้ไม่ทับซ้อนรวม แต่ G1 แตะกันที่90. ไม่ตีความเป็นผลเชิงสถิติ/ความแตกต่างจริง. หาก eligible N ไม่ทราบ, 0, หรือ partition ไม่รวมตรง ให้ hold ไม่ใช้เปอร์เซ็นต์. Missingness อาจไม่สุ่ม จึงไม่ใช้ complete-case เพื่อประกาศผล. 

ค่าธรรมเนียมสมมติ required base A4/B3 ต่อ100. หากไม่จำเป็นต้องถอนเงิน optional cashout ไม่เพิ่ม required total. หากต้องถอนเพื่อใช้จริงและ fee A unknown, B1 → A unknown/B4; ไม่จัดอันดับ. หากถอนจำเป็น fee A1/B2 → A5/B5. หากไม่ทราบว่าต้องถอนหรือไม่ hold ทั้งคู่. FX margin คิดใน base เพียงครั้งเดียว. Optional user preference ต่างจาก mandatory necessity; ต้องมีเส้นทางใช้เงินอย่างเข้าถึงได้จริงในเวลาที่กำหนด ไม่บังคับ token. สิทธิ/appeal/privacy ผ่านแยก ไม่ชดเชยด้วยราคา.

[JSON](r02_cashout.json), [verifier](verify_r02.py). [FSB G20 cross-border targets](https://www.fsb.org/work-of-the-fsb/financial-innovation-and-structural-change/cross-border-payments/g20-targets-for-enhancing-cross-border-payments-2/) (13 ต.ค.2026 update) แยก availability และ total charges; [World Bank RPW methodology](https://remittanceprices.worldbank.org/methodology) อธิบาย snapshot, receiver fees ที่อาจไม่รวม, receiver availability. อ้างลิงก์และสังเคราะห์เอง ไม่คัดลอกฐานข้อมูลราคา. ตัวเลขสมมติไม่ใช่ข้อมูล RPW.
ต่อ ACCESS-R03 deadline and cashout operational definitions; no real people, transactions, authority or peace claim.
