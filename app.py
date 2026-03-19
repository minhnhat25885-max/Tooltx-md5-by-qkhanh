import streamlit as st
import hashlib
import re
import pandas as pd
from datetime import datetime

# Cấu hình trang
st.set_page_config(page_title="MD5 AI Predictor", page_icon="🤖", layout="wide")

if 'history' not in st.session_state:
    st.session_state.history = []

def predict_next(history):
    if len(history) < 3: return "Cần thêm 3 phiên", "#888"
    last_results = [h['Loại'] for h in history[:5]]
    tai_count = last_results.count("TÀI")
    xiu_count = last_results.count("XỈU")
    if last_results[:3] == ["TÀI", "TÀI", "TÀI"]: return "CẦU BỆT: Tiếp TÀI", "#ff4b4b"
    if last_results[:3] == ["XỈU", "XỈU", "XỈU"]: return "CẦU BỆT: Tiếp XỈU", "#1e90ff"
    return "XU HƯỚNG: Ưu tiên " + ("XỈU" if tai_count > xiu_count else "TÀI"), ("#1e90ff" if tai_count > xiu_count else "#ff4b4b")

st.markdown("<h1 style='text-align: center; color: #ffd700;'>🤖 MD5 AI BY QKHANH</h1>", unsafe_allow_html=True)

col_input, col_ai = st.columns([1.5, 1])
with col_ai:
    st.subheader("🧠 AI Gợi Ý")
    p_text, p_color = predict_next(st.session_state.history)
    st.markdown(f"<div style='border:2px solid {p_color};padding:20px;border-radius:15px;text-align:center;'><h2 style='color:{p_color};'>{p_text}</h2></div>", unsafe_allow_html=True)

with col_input:
    md5_nha_cai = st.text_input("Nhập mã MD5 ban đầu:").strip().lower()
    chuoi_ket_qua = st.text_input("Nhập chuỗi kết quả (VD: 6-4-1|abc):")
    if st.button("KIỂM TRA & LƯU", use_container_width=True):
        if chuoi_ket_qua:
            md5_thuc_te = hashlib.md5(chuoi_ket_qua.encode()).hexdigest()
            nums = re.findall(r'\d+', chuoi_ket_qua)[:3]
            if len(nums) == 3:
                d1, d2, d3 = map(int, nums)
                tong = d1 + d2 + d3
                kq_chu = "TÀI" if tong >= 11 else "XỈU"
                is_match = (md5_thuc_te == md5_nha_cai) if md5_nha_cai else None
                st.session_state.history.insert(0, {"Phiên": len(st.session_state.history)+1, "Kết quả": f"{d1}-{d2}-{d3}", "Tổng": tong, "Loại": kq_chu, "Khớp": "✅" if is_match is True else "❌"})
                st.rerun()

if st.session_state.history:
    st.divider()
    st.table(pd.DataFrame(st.session_state.history).head(10))
