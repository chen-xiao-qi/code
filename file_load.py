"""
基于Streamlit完成WEB网页上传服务

pip install streamlit

Streamlit：当WEB页面元素发生变化，则代码重新执行一遍
"""
import os
import streamlit as st
from knowledge_base import KnowledgeBaseService
import time
st.title("文件上传")
upload_file=st.file_uploader("上传文件",type=["txt"],accept_multiple_files=False)
if "service" not in st.session_state:
    st.session_state["service"]=KnowledgeBaseService()
#提取文件信息
if upload_file is not None:
    file_name=upload_file.name
    file_type=upload_file.type
    file_size=upload_file.size
    st.subheader(f"文件名:{file_name}")
    st.write(f"文件格式:{file_type},文件大小:{file_size}B")
    text=upload_file.getvalue().decode("utf-8")
    with st.spinner("文件上传中"):
        time.sleep(1)
        result=st.session_state["service"].upload_str(text,file_name)
        st.write(result)