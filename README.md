
# GreenGuard — Tech for Environment (MVP)

แอปต้นแบบสำหรับการแข่งขัน/การศึกษา: ประเมิน **Heat Risk** และ **คุณภาพน้ำ (TDS)** พร้อมบันทึกข้อมูลชุมชน

## รันทันที
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (ฟรี)
1. สร้าง GitHub repo แล้วอัปโหลดไฟล์ทั้งหมด
2. ไปที่ https://share.streamlit.io/ → Connect กับ repo → เลือกไฟล์ `app.py`
3. หรือใช้ Hugging Face Spaces → Template: Streamlit → อัปโหลดไฟล์

## โครงสร้าง
- `app.py` — ตัวแอป Streamlit
- `requirements.txt` — ไลบรารีที่ใช้

## หมายเหตุ
- โมเดลประเมินเป็นแบบง่ายเพื่อการสาธิต (ไม่ใช่คำแนะนำทางการแพทย์/วิชาชีพ)
- เปิดโหมด Low-bandwidth ได้เพื่อใช้งานในพื้นที่เน็ตช้า
