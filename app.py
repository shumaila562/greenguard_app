
# app.py
import streamlit as st
import pandas as pd
from datetime import datetime

# ----------------------------
# App Config
# ----------------------------
st.set_page_config(page_title="GreenGuard — Tech for Environment", layout="centered")

# Branding
st.markdown("<h1 style='text-align:center;'>🌿 GreenGuard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px;'>เทคโนโลยีเพื่อสิ่งแวดล้อมสำหรับทุกชุมชน • Low‑bandwidth friendly</p>", unsafe_allow_html=True)

# Low-bandwidth toggle
low_bw = st.toggle("โหมดประหยัดเน็ต (Low‑bandwidth mode)", value=False, help="ซ่อนสื่อหนักและใช้ข้อความล้วน เพื่อใช้งานในพื้นที่สัญญาณอ่อน")

st.divider()

# ----------------------------
# Sidebar Navigation
# ----------------------------
st.sidebar.title("เมนู")
page = st.sidebar.radio("ไปที่", ["🏠 หน้าแรก", "🔥 Heat Risk Checker", "💧 Water Quality Checker", "📝 บันทึกข้อมูลชุมชน", "📊 รายงานข้อมูล", "ℹ️ เกี่ยวกับโครงการ"], index=0)

# Session store
if "logs" not in st.session_state:
    st.session_state["logs"] = []

# ----------------------------
# Utility Functions
# ----------------------------
def classify_heat_risk(temp_c: float, humidity: float):
    """Simple heat index style scoring. For demonstration purposes only."""
    # Basic proxy: heat score = temp + 0.1*humidity
    score = temp_c + 0.1 * humidity
    if score >= 41:
        return "High", score, "ควรหลบแดด ดื่มน้ำมาก ๆ พักในที่ร่ม และสังเกตอาการเพลียแดด"
    elif score >= 37:
        return "Moderate", score, "ระมัดระวัง ออกกลางแจ้งให้น้อยลง พกน้ำและสวมหมวก/เสื้อสีอ่อน"
    else:
        return "Low", score, "ความเสี่ยงต่ำ แต่ยังควรดื่มน้ำสม่ำเสมอและหลบแดดช่วงเที่ยง"

def classify_water_tds(tds: float):
    if tds <= 300:
        return "Good", "คุณภาพดี — โดยทั่วไปดื่มได้"
    elif tds <= 600:
        return "Fair", "พอใช้ — ควรกรองก่อนดื่ม"
    else:
        return "Unsafe", "ไม่เหมาะสำหรับดื่ม — ใช้เพื่อการชำระล้างจะปลอดภัยกว่า"

def add_log(kind, location, reporter, **vals):
    rec = {"ts": datetime.now().isoformat(timespec="seconds"), "type": kind, "location": location, "reporter": reporter}
    rec.update(vals)
    st.session_state["logs"].append(rec)

# ----------------------------
# Pages
# ----------------------------
if page == "🏠 หน้าแรก":
    st.subheader("ยินดีต้อนรับสู่ GreenGuard")
    st.write("GreenGuard เป็นแอปต้นแบบ (MVP) เพื่อช่วยให้ชุมชนตรวจสอบความเสี่ยงจากความร้อน (Heat Risk) และประเมินคุณภาพน้ำเบื้องต้น (TDS) พร้อมทั้งบันทึกข้อมูลเป็นรายชุมชนเพื่อใช้ประกอบการตัดสินใจเชิงนโยบาย")
    if not low_bw:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Leaf_icon_02.svg/320px-Leaf_icon_02.svg.png", caption="Environment", use_column_width=True)
    st.info("คำเตือน: เครื่องมือประเมินนี้เป็นตัวอย่างเพื่อการศึกษา ไม่ใช่คำแนะนำทางการแพทย์/วิชาชีพ โปรดใช้วิจารณญาณและข้อมูลท้องถิ่นประกอบการตัดสินใจ")

elif page == "🔥 Heat Risk Checker":
    st.header("🔥 Heat Risk Checker")
    col1, col2 = st.columns(2)
    with col1:
        temp = st.number_input("อุณหภูมิอากาศ (°C)", value=35.0, min_value=-20.0, max_value=60.0, step=0.1)
    with col2:
        humidity = st.slider("ความชื้นสัมพัทธ์ (%)", 0, 100, 60)
    risk, score, advice = classify_heat_risk(temp, humidity)
    st.metric("ผลการประเมิน", risk, help=f"Heat score ≈ {score:.1f}")
    st.write(f"**คำแนะนำ:** {advice}")
    st.caption("หมายเหตุ: สูตรนี้เป็น proxy อย่างง่ายเพื่อใช้ในการสาธิตเท่านั้น")

    with st.expander("บันทึกเป็นข้อมูลชุมชน"):
        c1, c2 = st.columns(2)
        with c1:
            loc = st.text_input("ชุมชน/ตำบล", "บ้านโคก")
        with c2:
            rep = st.text_input("ผู้รายงาน", "นักเรียน A")
        if st.button("บันทึก Heat Risk"):
            add_log("heat", loc, rep, temp_c=temp, humidity=humidity, risk=risk, score=round(score,1))
            st.success("บันทึกเรียบร้อย")

elif page == "💧 Water Quality Checker":
    st.header("💧 Water Quality Checker (TDS)")
    tds = st.number_input("ค่า TDS (mg/L)", value=300, min_value=0, step=10)
    lvl, advice = classify_water_tds(tds)
    st.metric("คุณภาพน้ำ", lvl)
    st.write(f"**คำแนะนำ:** {advice}")
    st.caption("TDS = Total Dissolved Solids (ปริมาณสารละลายรวม) — ใช้เป็นดัชนีเบื้องต้นเท่านั้น")

    with st.expander("บันทึกเป็นข้อมูลชุมชน"):
        c1, c2 = st.columns(2)
        with c1:
            loc = st.text_input("ชุมชน/ตำบล", "บ้านโคก", key="loc_tds")
        with c2:
            rep = st.text_input("ผู้รายงาน", "นักเรียน A", key="rep_tds")
        if st.button("บันทึกคุณภาพน้ำ"):
            add_log("water", loc, rep, tds=tds, level=lvl)
            st.success("บันทึกเรียบร้อย")

elif page == "📝 บันทึกข้อมูลชุมชน":
    st.header("📝 แบบฟอร์มบันทึกข้อมูลชุมชน (รวดเร็ว)")
    with st.form("quick_form"):
        col1, col2 = st.columns(2)
        with col1:
            loc = st.text_input("ชุมชน/ตำบล", "บ้านโคก", key="loc_form")
            temp = st.number_input("อุณหภูมิ (°C)", value=35.0, key="temp_form")
            tds = st.number_input("TDS (mg/L)", value=300, min_value=0, key="tds_form")
        with col2:
            rep = st.text_input("ผู้รายงาน", "นักเรียน A", key="rep_form")
            humidity = st.slider("ความชื้น (%)", 0, 100, 60, key="hum_form")
            date_str = st.text_input("วันที่ (อิสระ)", datetime.now().strftime("%Y-%m-%d"))
        submitted = st.form_submit_button("บันทึก")
        if submitted:
            risk, score, _ = classify_heat_risk(temp, humidity)
            level, _ = classify_water_tds(tds)
            add_log("combined", loc, rep, date=date_str, temp_c=temp, humidity=humidity, heat_risk=risk, heat_score=round(score,1), tds=tds, water_level=level)
            st.success("บันทึกเรียบร้อย")

elif page == "📊 รายงานข้อมูล":
    st.header("📊 รายงานข้อมูลที่บันทึกไว้ (ในเซสชันนี้)")
    logs = st.session_state.get("logs", [])
    if not logs:
        st.warning("ยังไม่มีข้อมูลที่บันทึก")
    else:
        df = pd.DataFrame(logs)
        st.dataframe(df, use_container_width=True)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("ดาวน์โหลด CSV", data=csv, file_name="greenguard_logs.csv", mime="text/csv")

elif page == "ℹ️ เกี่ยวกับโครงการ":
    st.header("เกี่ยวกับ GreenGuard")
    st.write("""
- แอปนี้เป็นต้นแบบเพื่อการแข่งขัน/การศึกษา (Info‑Inno: เทคโนโลยีเพื่อสิ่งแวดล้อม)
- ฟีเจอร์หลัก: Heat Risk, Water Quality, Data Logger
- จุดมุ่งหมาย: ช่วยชุมชนประเมินความเสี่ยงและจัดการตนเองได้ดีขึ้น พร้อมข้อมูลสำหรับท้องถิ่น
- ผู้พัฒนา: ทีม GreenGuard (นักเรียน)
""")
    st.write("**ข้อจำกัด:** โมเดลประเมินในแอปนี้เป็นแบบอย่างง่ายเพื่อสาธิต — หากใช้งานจริงควรเชื่อมต่อข้อมูลสภาพอากาศ/น้ำจากอุปกรณ์หรือแหล่งข้อมูลที่เชื่อถือได้ และปรับเทียบตามบริบทท้องถิ่น")
    st.caption("© 2025 GreenGuard Team — MIT License")
