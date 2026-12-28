import os
from openai import OpenAI
from dotenv import load_dotenv

def load_api_key():
    load_dotenv()  #相当于把.env打开读取里面的内容
    key = os.getenv("DEEPSEEK_API_KEY") #取出里面该key对应的内容
    if not key:
        raise ValueError("未找到DEEPSEEK_API_KEY，请检查.env") #没取出则抛出错误
    return key

def chat():
    client = OpenAI(           #openai提供的客户端类和deepseek兼容
        api_key=load_api_key(),  #apikey
        base_url="https://api.deepseek.com", #要发送的服务器
    )  #得到一个发送请求的工具对象

    messages=[
                {"role": "system", "content": "你是一个课程助手，要收录和告知用户的课程信息"}
            ]

    while True:
        user_input = input("你：").strip()
        if user_input.lower() in ("exit","q") or "退出" in user_input:
            print("程序结束")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model="deepseek-flash",
                messages=messages,
                stream=True,
                reasoning_effort="high",
                extra_body={"thinking": {"type": "enabled"}},
            )

            print("AI：",end="")
            answer = ""

            for chunk in response:
                content = chunk.choices[0].delta.content  #取出新增的内容，可能有的块没有内容
                if content:
                    print(content,end="",flush=True)  #flush = True代表强制立即打印
                    answer += content
            print()
            messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            print("调用出错",e)
            
def main():
    try:
        chat()
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()

#message里的信息用来放置每条消息的对应的role和content