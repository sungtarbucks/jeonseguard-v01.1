import streamlit as st
from utils import generate_report

st.title('전세가드 리포트 v0.1.1')
uploaded_file = st.file_uploader('등기부 등본 업로드', type='txt')
if uploaded_file:
    content = uploaded_file.read().decode('utf-8')
    summary = generate_report(content)
    st.write(summary)
