from openai import OpenAI

# 1. 必须是 OpenAI 官网 https://platform.openai.com/api-keys 创建的 key
API_KEY = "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"

# 2. 客户端初始化：用官方接口
client = OpenAI(
    api_key=API_KEY,
    # base_url 默认为 https://api.openai.com/v1，可省略
)

def chat_with_gpt():
    print("欢迎使用 GPT 日记！输入 'exit' 退出。")
    conversation_history = [
        {
            "role": "system",
            "content": "你是日记助手，由 OpenAI 提供，擅长中文对话。"
        }
    ]

    while True:
        user_input = input("你: ")
        if user_input.lower() == "exit":
            print("再见！")
            break

        conversation_history.append({"role": "user", "content": user_input})

        try:
            # 3. 模型名必须是 OpenAI 账号里可用的，如 gpt-3.5-turbo
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",   # 或 gpt-4、gpt-4o 等
                messages=conversation_history,
                temperature=0.3,
            )
            assistant_message = response.choices[0].message.content
            print(f"助手: {assistant_message}")
            conversation_history.append({"role": "assistant", "content": assistant_message})
        except Exception as e:
            print(f"请求失败：{e}")

if __name__ == "__main__":
    chat_with_gpt()