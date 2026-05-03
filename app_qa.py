import streamlit as st
from  RAGService  import RagService
import time
import config as cf
st.title("智能客服")#写标题
st.divider()#分割器
if "message" not in st.session_state:#相当于状态标识，保存历史，没有message就初始化
    st.session_state["message"] = [{"role": "assistant", "content": "你好，有什么可以帮助你？"}]
if "rag" not in st.session_state:#同上
     st.session_state["rag"] = RagService()
for message in st.session_state["message"]:#遍历message的信息，使得页面会保留历史信息
    st.chat_message(message["role"]).write(message["content"])
prompt = st.chat_input()#聊天框组件
if prompt:

    # 在页面输出用户的提问
    st.chat_message("user").write(prompt)#页面输出提问
    st.session_state["message"].append({"role": "user", "content": prompt})#增加历史信息

    ai_res_list = []
    with st.spinner("AI思考中..."):
        res_stream = st.session_state["rag"].chain.stream({"input": prompt}, cf.session_config)#流式生成回答
        # yield

        def capture(generator, cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("assistant").write_stream(capture(res_stream, ai_res_list))#在页面输出回答
        st.session_state["message"].append({"role": "assistant", "content": "".join(ai_res_list)})#增加历史回答