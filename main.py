import streamlit as st
import pandas as pd
import numpy as np

# --- 1. CẤU HÌNH GIAO DIỆN CHUYÊN NGHIỆP ---
st.set_page_config(page_title="AURA BAND - Health Ecosystem", page_icon="🌸", layout="wide")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; background-color: #FFF5F7; }
    .stApp { background-color: #FFF5F7; }
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
    
    /* Card Styles */
    .metric-card {
        background: white; padding: 25px; border-radius: 25px;
        box-shadow: 0 10px 20px rgba(255, 179, 193, 0.2);
        border: 1px solid #FFE5EC; text-align: center; margin-bottom: 10px;
    }
    .metric-val { font-size: 2.8rem; font-weight: 800; color: #FF758F; margin: 0; }
    .medical-alert { background: linear-gradient(90deg, #FF4D6D, #FF8FAB); color: white; padding: 15px; border-radius: 15px; font-weight: bold; text-align: center; margin-bottom: 20px; }
    
    /* Sidebar & Buttons */
    .stSidebar { background-color: #FFE5EC !important; border-right: 1px solid #FFD1DC; }
    .stButton>button {
        background: linear-gradient(135deg, #FF8FAB 0%, #FF4D6D 100%);
        color: white; border-radius: 15px; border: none; padding: 12px; font-weight: bold; width: 100%;
        transition: 0.3s;
    }
    .stButton>button:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(255, 77, 109, 0.4); }
    
    .status-tag { padding: 5px 12px; border-radius: 10px; font-size: 0.8rem; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. HỆ THỐNG ĐĂNG NHẬP PHÂN QUYỀN ---
if 'user_name' not in st.session_state: st.session_state.user_name = ""
if 'user_role' not in st.session_state: st.session_state.user_role = ""

# MÀN HÌNH CHÀO (WELCOME GATE)
if not st.session_state.user_name:
    st.markdown("<br><h1 style='text-align: center; color: #FF8FAB;'>🌸 AURA BAND</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #888;'>Hệ sinh thái Y tế & Chữa lành thông minh</p>", unsafe_allow_html=True)
    
    with st.container():
        st.markdown("<div style='background: white; padding: 40px; border-radius: 35px; box-shadow: 0 15px 40px rgba(0,0,0,0.05); max-width: 500px; margin: auto;'>", unsafe_allow_html=True)
        name_input = st.text_input("Họ và tên của bạn:", placeholder="Ví dụ: Ngọc Trâm")
        role_input = st.selectbox("Truy cập với tư cách:", 
                                 ["👤 Người dùng cá nhân", 
                                  "💎 Nhà đầu tư / Doanh nghiệp", 
                                  "🤝 Đối tác (Y tế & Workshop)"])
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("BẮT ĐẦU TRẢI NGHIỆM"):
            if name_input:
                st.session_state.user_name = name_input
                st.session_state.user_role = role_input
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

# --- 3. ĐIỀU HƯỚNG SIDEBAR ---
with st.sidebar:
    st.markdown(f"<div style='text-align: center;'><img src='https://cdn-icons-png.flaticon.com/512/3062/3062634.png' width='70'></div>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align: center; color: #FF4D6D;'>{st.session_state.user_name}</h3>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; font-size: 0.8rem; color: #888;'>{st.session_state.user_role}</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Menu thay đổi theo Role
    if "Người dùng" in st.session_state.user_role:
        menu = st.radio("Menu", ["🏠 Dashboard", "🩺 Y tế & Đột quỵ", "🎨 Workshop Chữa lành", "💳 AURA Pass"])
    elif "Nhà đầu tư" in st.session_state.user_role:
        menu = st.radio("Menu", ["📊 Business Model", "📈 Chỉ số Thị trường", "💎 Lợi thế Cạnh tranh"])
    else: # Đối tác
        menu = st.radio("Menu", ["📋 Quản lý Lịch hẹn", "👥 Data Khách hàng", "💰 Tài chính & Hoa hồng"])

    if st.button("Đăng xuất"):
        st.session_state.user_name = ""; st.rerun()

# --- 4. NỘI DUNG CHI TIẾT ---

# --- PHÂN HỆ NGƯỜI DÙNG ---
if "Người dùng" in st.session_state.user_role:
    if menu == "🏠 Dashboard":
        st.header(f"Sức khỏe của {st.session_state.user_name} ✨")
        st.markdown("<div class='medical-alert'>⚠️ CẢNH BÁO: Stress cao kéo dài. Nguy cơ ảnh hưởng huyết áp!</div>", unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        c1.markdown("<div class='metric-card'><small>ESI</small><p class='metric-val'>42</p><p style='color:red'>Kém</p></div>", unsafe_allow_html=True)
        c2.markdown("<div class='metric-card'><small>NHỊP TIM</small><p class='metric-val'>98</p><p style='color:red'>Cao</p></div>", unsafe_allow_html=True)
        c3.markdown("<div class='metric-card'><small>ESI</small><p class='metric-val'>82%</p><p style='color:green'>Tốt</p></div>", unsafe_allow_html=True)
        c4.markdown("<div class='metric-card'><small>ESI</small><p class='metric-val'>5h30</p><p style='color:orange'>Thiếu</p></div>", unsafe_allow_html=True)

    elif menu == "🩺 Y tế & Đột quỵ":
        st.header("Kết nối Y tế khẩn cấp")
        st.info("Hệ thống phát hiện dấu hiệu bất thường. Bạn có muốn kết nối bác sĩ?")
        st.markdown("""
        <div style='background: white; padding: 20px; border-radius: 20px; border-left: 10px solid #FF4D6D;'>
            <b>Bệnh viện Tâm Anh (Đối tác liên kết)</b><br>
            Tầm soát đột quỵ chuyên sâu: <s>2.500.000đ</s> -> <b>1.800.000đ</b> (Dành cho thành viên AURA)
        </div>
        """, unsafe_allow_html=True)
        if st.button("ĐẶT LỊCH KHÁM NGAY"):
            st.success("Đã gửi dữ liệu sức khỏe cho Bác sĩ. Lịch khám dự kiến: 15:00 hôm nay.")

    elif menu == "🎨 Workshop Chữa lành":
        st.header("Cân bằng tâm hồn")
        st.write("Giải tỏa stress nhẹ nhàng để ổn định tim mạch:")
        w1, w2 = st.columns(2)
        with w1:
            st.image("https://images.unsplash.com/photo-1460661419201-fd4cecdf8a8b?w=400")
            st.subheader("Vẽ tranh trị liệu")
            st.button("Đăng ký (Giảm 15%)")
        with w2:
            st.image("https://images.unsplash.com/photo-1591034080738-95240294e773?w=400")
            st.subheader("Làm nến thơm")
            st.button("Xem lịch học")

# --- PHÂN HỆ NHÀ ĐẦU TƯ ---
elif "Nhà đầu tư" in st.session_state.user_role:
    if menu == "📊 Business Model":
        st.header("Chiến lược Hệ sinh thái Y tế")
        st.write("AURA BAND không bán thiết bị, chúng tôi bán giải pháp Quản trị rủi ro.")
        st.image("https://img.freepik.com/free-vector/business-model-canvas-concept-illustration_114360-6014.jpg", width=600)
        st.markdown("""
        - **Dòng tiền:** Phí thành viên (SaaS) + Chiết khấu y tế (Affiliate) + Bán phần cứng.
        - **Lợi thế:** Độc quyền dữ liệu sức khỏe thời gian thực để dự báo đột quỵ.
        """)

# --- PHÂN HỆ ĐỐI TÁC ---
elif "Đối tác" in st.session_state.user_role:
    if menu == "📋 Quản lý Lịch hẹn":
        st.header("Cổng tiếp nhận Khách hàng")
        st.write("Danh sách người dùng cần hỗ trợ y tế/workshop khẩn cấp:")
        df_partner = pd.DataFrame({
            'Khách hàng': ['Lê Văn A', 'Trần Thị B', 'Nguyễn Ngọc C'],
            'Dịch vụ': ['Tầm soát đột quỵ', 'Workshop Vẽ', 'Tư vấn Tâm lý'],
            'Chỉ số báo động': ['BPM 115', 'Stress 80', 'ESI 25'],
            'Trạng thái': ['Chờ bác sĩ', 'Đã đặt cọc', 'Khẩn cấp']
        })
        st.table(df_partner)
    
    elif menu == "💰 Tài chính & Hoa hồng":
        st.header("Đối soát doanh thu")
        c_p1, c_p2 = st.columns(2)
        c_p1.metric("Doanh thu qua AURA", "24.500.000đ", "+12%")
        c_p2.metric("Hoa hồng hệ thống (10%)", "2.450.000đ", "Chờ thanh toán")

st.markdown("<p style='text-align: center; color: #BBB; font-size: 0.7rem; margin-top: 50px;'>AURA BAND PROTOTYPE V7.0 - TDTU STARTUP DAY 2026</p>", unsafe_allow_html=True)
