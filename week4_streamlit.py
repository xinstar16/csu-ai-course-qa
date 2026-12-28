import streamlit as st
import os
from openai import OpenAI
from dotenv import load_dotenv

def load_api_key():  #得到apikey
    load_dotenv()  #相当于把.env打开读取里面的内容
    key = os.getenv("DEEPSEEK_API_KEY") #取出里面该key对应的内容
    if not key:
        st.error("未找到DEEPSEEK_API_KEY，请检查.env") #没取出则抛出错误
        st.stop()
    return key

def stream_response(client,messages):  #流式输出的函数
    response = client.chat.completions.create(
                    model="deepseek-flash",
                    messages=messages,
                    stream=True,
                    reasoning_effort="high",
                    extra_body={"thinking": {"type": "enabled"}},
                )
    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            yield content

try:
    st.title("课程查询助手")  

    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "system", "content": "你是一个课程助手，要收录和告知用户的课程信息"}]

    #侧边栏：清空对话
    with st.sidebar:  
        st.header("操作")
        if st.button("清空对话"):
            st.session_state.messages = [{"role": "system", "content": "你是一个课程助手，要收录和告知用户的课程信息"}]
            st.rerun()

    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.write(message["content"])
        
    client = OpenAI(           #openai提供的客户端类和deepseek兼容
            api_key=load_api_key(),  #apikey
            base_url="https://api.deepseek.com", #要发送的服务器
        )  #得到一个发送请求的工具对象

    ip = st.chat_input("说点什么")

    if ip:
        st.session_state.messages.append({"role":"user","content":ip})
        with st.chat_message("user"):
            st.write(ip)
        
        with st.chat_message("assistant"):
            answer = st.write_stream(stream_response(client,st.session_state.messages))
            st.session_state.messages.append({"role":"assistant","content":answer})
except Exception as e:
    print("调用出错",e)