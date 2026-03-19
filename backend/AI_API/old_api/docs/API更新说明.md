# API更新说明 - 星火知识库API集成

## 更新概述

根据[星火知识库API文档](https://www.xfyun.cn/doc/spark/ChatDoc-API.html)，对后端进行了重大更新，实现了专门用于文档问答的知识库功能。

## 主要变更

### 1. 新的API流程

**旧流程：**
- 用户上传文件 → 保存到本地 → 对话时再上传到星火API

**新流程：**
- 用户上传文件 → 立即上传到星火知识库 → 对话时使用kb_id

### 2. 新增API接口

#### 文件上传接口 (`POST /user/uploadFile`)
- **功能：** 上传文件到知识库并获取kb_id
- **参数：** `file` (FormData)
- **返回：** `kb_id`, `file_id`, `file_name`, `message`

#### 更新的对话接口 (`POST /user/chat`)
- **功能：** 支持纯文本对话和基于知识库的对话
- **参数：** `prompt` (必需), `kb_id` (可选), `conversation_id` (可选)
- **返回：** `response`, `conversation_id`

### 3. 代码修改

#### 修改的文件：
1. **`user/views.py`**
   - 重写了 `ChatView.ai_module()` 方法
   - 更新了 `ChatView.post()` 方法
   - 重写了 `FileUploadView.post()` 方法

2. **`user/urls.py`**
   - 添加了 `FileUploadView` 的URL配置

3. **`AI_API/knowledge_base_api.py`** (新增)
   - 实现了完整的知识库API封装
   - 支持知识库创建、文件上传、对话功能

#### 主要变更：
- 移除了file_id参数，改为kb_id参数
- 简化了AI模块逻辑，支持两种模式
- 增强了错误处理和用户提示
- 添加了文件类型和大小验证

### 4. 错误处理改进

- **文件上传错误：** 详细的错误分类和用户友好的提示
- **API配额限制：** 明确的错误信息和处理建议
- **文件类型验证：** 支持PDF、Word、TXT、MD格式
- **文件大小限制：** 最大10MB

## 技术细节

### 星火知识库API集成

根据[星火知识库API文档](https://www.xfyun.cn/doc/spark/ChatDoc-API.html)，实现了：

1. **知识库创建：** 使用 `/v1/knowledge/create` 接口
2. **文件上传：** 使用 `/v1/files` 接口
3. **对话接口：** 使用 `wss://sparkcube-api.xf-yun.com/v1/chat`
4. **请求格式：** 支持知识库对话的专用格式

### 请求格式示例

```json
{
    "header": {
        "app_id": "your_app_id",
        "uid": "123456"
    },
    "parameter": {
        "chat": {
            "domain": "general",
            "temperature": 0.5,
            "max_tokens": 4096
        }
    },
    "payload": {
        "message": {
            "text": [
                {
                    "role": "user",
                    "content": "用户的问题"
                }
            ]
        },
        "knowledge": {
            "kb_id": "kb_id_here"
        }
    }
}
```

## 前端适配

### 新的使用流程

1. **文件上传：**
   ```javascript
   const formData = new FormData();
   formData.append('file', file);
   const response = await fetch('/user/uploadFile', {
       method: 'POST',
       body: formData
   });
   const result = await response.json();
   const kbId = result.kb_id;
   ```

2. **对话请求：**
   ```javascript
   const data = {
       prompt: "用户问题",
       kb_id: kbId, // 可选
       conversation_id: "uuid"
   };
   const response = await fetch('/user/chat', {
       method: 'POST',
       headers: {'Content-Type': 'application/json'},
       body: JSON.stringify(data)
   });
   ```

### 错误处理

- 文件上传失败时提供具体错误信息
- API配额限制时的友好提示
- 网络错误的自动重试建议

## 测试

### 测试脚本
创建了 `test_new_api.py` 测试脚本，包含：
- 文件上传测试
- 纯文本对话测试
- 基于知识库的对话测试
- 错误情况测试

### 运行测试
```bash
python test_new_api.py
```

## 注意事项

1. **API配额：** 星火API有使用配额限制，超出后会返回auth limit错误
2. **知识库ID有效期：** kb_id在星火API中有一定有效期，建议及时使用
3. **并发限制：** 避免同时上传多个文件
4. **错误重试：** 对于网络错误，建议实现重试机制
5. **URL路径：** 所有API接口都在 `/user/` 前缀下

## 文档

- **前端适配文档：** `docs/前端适配文档.md`
- **API更新说明：** `docs/API更新说明.md`
- **测试脚本：** `test_new_api.py`

## 下一步

1. 前端开发者根据适配文档更新前端代码
2. 测试新的API功能
3. 根据实际使用情况优化错误处理
4. 考虑添加知识库管理功能（删除、列表等）

## 完整的API端点

| 功能 | 方法 | URL | 参数 |
|------|------|-----|------|
| 文件上传 | POST | `/user/uploadFile` | `file` (FormData) |
| 对话 | POST | `/user/chat` | `prompt`, `kb_id`(可选), `conversation_id`(可选) |

## 知识库API优势

1. **专门用于文档问答：** 星火知识库API专门设计用于文档问答场景
2. **自动文档解析：** 上传的文档会自动解析和索引
3. **多轮对话：** 支持基于知识库的多轮对话
4. **高精度回答：** 基于文档内容提供准确回答
5. **更好的上下文理解：** 相比通用API，知识库API对文档内容有更好的理解 