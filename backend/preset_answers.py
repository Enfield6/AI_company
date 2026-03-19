PRESET_ANSWERS = {
    "权限配置": {
        "patterns": [
            r"权限.*(分配|配置)",
            r"岗位.*权限",
            r"如何设置.*权限"
        ],
        "answer": "权限配置需通过【系统管理-角色管理】模块操作：\n1. 选择目标岗位角色\n2. 勾选功能权限范围\n3. 设置数据权限维度\n4. 提交审核生效"
    },
    "组织架构报告": {
        "patterns": [
            r"生成.*(组织架构|部门结构)",
            r"(部门|岗位).*分析报告"
        ],
        "answer": "组织架构报告包含以下内容：\n- 部门树状结构图\n- 岗位编制与实际人数对比\n- 管理层级分析\n- 跨部门协作建议\n请确认需要导出的时间范围"
    }
}

def match_preset_question(user_input):
    """
    匹配用户输入与预设问题
    :param user_input: 用户输入内容
    :return: 匹配到的预设答案，未匹配返回None
    """
    import re
    for category, data in PRESET_ANSWERS.items():
        for pattern in data['patterns']:
            if re.search(pattern, user_input):
                return data['answer']
    return None