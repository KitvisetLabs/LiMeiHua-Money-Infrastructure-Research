# LMH-PEACE-ACCESS-R10 — sensitivity เมื่อขยายช่วงและเปลี่ยนน้ำหนักกลุ่ม
Kanutsanan Pongpanna · 31 ธันวาคม 2026 · original A access lane แยก R330/R16

ต่อ ACCESS-R09: สร้าง fee ranges สมมติ G1/G2 ของ rail A [3,4]/[5,6], B [4,5]/[3,4], ใช้น้ำหนัก G1 เท่ากันทั้งสอง rail ภายใต้ required all-in scope. 
|G1 weight|A interval|B interval|ผลเฉพาะ toy|
|---|---|---|---|
|20%|4.6–5.6|3.2–4.2|B ต่ำภายใต้สมมติฐาน|
|50%|4–5|3.5–4.5|hold overlap|
|80%|3.4–4.4|3.8–4.8|hold overlap|

หากขยาย B upper ในกรณี20% เพิ่ม1 เป็น5.2 จะทับซ้อน A และ hold. ไม่มีข้อสรุป dominance ทุกกลุ่มหรือราคาจริง; ไม่ตีความ interval สมมติเป็น CI เชิงสถิติ. Rights-held1 คงเดิม ไม่แลกสิทธิกับราคา. หาก group weights ไม่ทราบหรือไม่เท่ากัน ห้ามใช้ ranking รวม. 
[JSON](r10_group_mix.json), [verifier](verify_r10.py), exact R09 fixture. [FSB G20 cross-border targets](https://www.fsb.org/work-of-the-fsb/financial-innovation-and-structural-change/cross-border-payments/g20-targets-for-enhancing-cross-border-payments-2/) และ [World Bank RPW methodology](https://remittanceprices.worldbank.org/methodology) comparable fees/availability scope and snapshot; original synthesis/link only, no RPW data. ต่อ ACCESS-R11 unknown denominator mix. No actual users, fees, access, authority or peace.
