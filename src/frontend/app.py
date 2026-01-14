import streamlit as st
import requests
import json

# Cấu hình trang
st.set_page_config(
    page_title="Hệ thống Dự báo Churn",
    page_icon="🔮",
    layout="wide"
)

# Tiêu đề
st.title("🔮 Telco Customer Churn Prediction")
st.markdown("---")

# Chia giao diện thành 2 cột: Cột nhập liệu (Trái) và Cột kết quả (Phải)
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📋 Thông tin khách hàng")
    
    # Nhóm thông tin nhân khẩu học
    st.subheader("1. Thông tin cá nhân")
    gender = st.selectbox("Giới tính", ["Male", "Female"])
    senior_citizen = st.selectbox("Khách hàng lớn tuổi?", [0, 1], format_func=lambda x: "Có" if x == 1 else "Không")
    partner = st.selectbox("Có vợ/chồng?", ["Yes", "No"])
    dependents = st.selectbox("Có người phụ thuộc?", ["Yes", "No"])
    
    # Nhóm thông tin dịch vụ
    st.subheader("2. Dịch vụ đang dùng")
    tenure = st.slider("Số tháng đã sử dụng (Tenure)", 0, 72, 12)
    phone_service = st.selectbox("Dịch vụ điện thoại", ["Yes", "No"])
    multiple_lines = st.selectbox("Nhiều đường dây", ["Yes", "No", "No phone service"])
    internet_service = st.selectbox("Dịch vụ Internet", ["DSL", "Fiber optic", "No"])
    
    # Các dịch vụ GTGT (Gom vào 1 hàng cho gọn)
    st.text("Các dịch vụ bảo mật & giải trí:")
    c1, c2, c3 = st.columns(3)
    with c1:
        online_security = st.checkbox("Online Security")
        online_backup = st.checkbox("Online Backup")
    with c2:
        device_protection = st.checkbox("Device Protection")
        tech_support = st.checkbox("Tech Support")
    with c3:
        streaming_tv = st.checkbox("Streaming TV")
        streaming_movies = st.checkbox("Streaming Movies")

    # Nhóm thanh toán
    st.subheader("3. Hợp đồng & Thanh toán")
    contract = st.selectbox("Loại hợp đồng", ["Month-to-month", "One year", "Two year"])
    paperless_billing = st.selectbox("Hóa đơn điện tử", ["Yes", "No"])
    payment_method = st.selectbox("Phương thức thanh toán", [
        "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
    ])
    monthly_charges = st.number_input("Cước hàng tháng ($)", min_value=0.0, value=50.0)
    total_charges = st.number_input("Tổng cước tích lũy ($)", min_value=0.0, value=500.0)

    # Nút dự đoán
    submit_btn = st.button("🚀 Phân tích Rủi ro", use_container_width=True)

# Xử lý logic khi bấm nút
if submit_btn:
    # 1. Chuẩn bị dữ liệu gửi đi (Mapping lại các checkbox thành Yes/No)
    data = {
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": "Yes" if online_security else "No",
        "OnlineBackup": "Yes" if online_backup else "No",
        "DeviceProtection": "Yes" if device_protection else "No",
        "TechSupport": "Yes" if tech_support else "No",
        "StreamingTV": "Yes" if streaming_tv else "No",
        "StreamingMovies": "Yes" if streaming_movies else "No",
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }

    # 2. Gửi request đến API
    API_URL = "http://127.0.0.1:8000/predict"
    
    with col2:
        st.header("📊 Kết quả Dự báo")
        
        try:
            # Hiện loading trong lúc chờ
            with st.spinner('Đang phân tích dữ liệu...'):
                response = requests.post(API_URL, json=data)
            
            if response.status_code == 200:
                result = response.json()
                churn_prob = result['churn_probability']
                
                # Hiển thị kết quả bằng giao diện đẹp
                if result['prediction'] == "Churn (Rời bỏ)":
                    st.error(f"⚠️ CẢNH BÁO: KHÁCH HÀNG CÓ NGUY CƠ RỜI BỎ CAO")
                    st.metric(label="Xác suất rời bỏ", value=f"{churn_prob * 100:.1f}%", delta="-High Risk")
                    st.progress(churn_prob)
                    st.image("https://media.giphy.com/media/l0HlCqV35hdEg2PGM/giphy.gif", caption="Cần hành động ngay!", width=300)
                else:
                    st.success(f"✅ AN TOÀN: KHÁCH HÀNG TRUNG THÀNH")
                    st.metric(label="Xác suất rời bỏ", value=f"{churn_prob * 100:.1f}%", delta="Safe")
                    st.progress(churn_prob)
            else:
                st.error(f"Lỗi API: {response.text}")
                
        except Exception as e:
            st.error(f"Không thể kết nối đến API. Hãy chắc chắn bạn đã chạy backend!\nLỗi: {e}")