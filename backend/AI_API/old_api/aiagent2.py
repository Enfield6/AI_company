from zhipuai import ZhipuAI


class ChatHistory:
    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": "你是本公司组织管理系统智能助手，你的功能包括但不仅限于："
                           "\n1. 演示系统功能模块操作，帮助用户熟悉系统，使用系统"
                           "\n2. 生成组织架构分析报告，给公司战略发展提供建议"
                           "\n3. 解答权限配置问题，为不同的岗位分配不同的权限，为人事安排，工作安排提供建议。"
                           "\n4. 你的回答要有礼貌，面对用户的问题时应当仔细思考给出答案，每次回答问题前应说，尊敬的用户您好，很荣幸能为您解答问题。"
            }
        ]

    def add_conversation(self, role, content):
        self.messages.append({"role": role, "content": content})
        return self  # 支持链式调用


client = ZhipuAI(api_key="c79b8bd6fd1e4beb9394b7cb0b66cbcf.cBVK4BPj0p6dQD83")
history = ChatHistory()


def invoking(ask_str: str):
    user_input = ask_str
    history.add_conversation("user", user_input)  # 添加用户提问到历史
    # 调用API
    response = client.chat.completions.create(
        model="glm-4",
        messages=history.messages,
        stream=True,
    )
    # 处理流式响应
    full_response = ""
    print("助手：", end="")
    for chunk in response:
        delta = chunk.choices[0].delta.content or ""
        full_response += delta
        # 实时流式输出
        print(delta, end="", flush=True)

    # 添加完整响应到历史
    history.add_conversation("assistant", full_response)
    return full_response


if __name__ == "__main__":
    # 多轮对话循环测试
    while True:
        # 等待用户输入
        user_input = input("\n您想问什么？（输入exit退出）: ")

        if user_input.lower() == 'exit':
            break

        # 添加用户提问到历史
        history.add_conversation("user", user_input)

        # 调用API
        response = client.chat.completions.create(
            model="glm-4",
            messages=history.messages,
            stream=True,
        )

        # 处理流式响应
        full_response = ""
        print("助手：", end="")
        for chunk in response:
            delta = chunk.choices[0].delta.content or ""
            full_response += delta
            # 实时流式输出
            print(delta, end="", flush=True)

        # 添加完整响应到历史
        history.add_conversation("assistant", full_response)
