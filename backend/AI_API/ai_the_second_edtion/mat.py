import re
import json

def extract_content(json_str, key="content"):
    """
    从 JSON 字符串中提取指定键的值（支持转义引号和跨行内容）
    
    参数:
        json_str: 原始 JSON 字符串
        key: 要提取的字段名（默认为 "content"）
    
    返回:
        匹配到的第一个内容字符串，若无则返回 None
    """
    pattern = rf'"{key}":\s*"(.*?)(?<!\\)"'
    match = re.search(pattern, json_str, re.DOTALL)
    return match.group(1) if match else None

# 示例调用
if __name__ == "__main__":
    json_data = '''
    {
        "header": {...},
        "payload": {
            "choices": {
                "text": [
                    {
                        "content": "我可以帮助你的吗？",
                        "role": "assistant"
                    }
                ]
            }
        }
    }
    '''
    content = extract_content(json_data)
    print(content)  # 输出: 我可以帮助你的吗？