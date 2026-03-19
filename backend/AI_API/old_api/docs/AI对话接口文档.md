# AI对话接口文档

## 基本信息
- **请求地址**: /user/chat/
- **请求方法**: POST
- **Content-Type**: application/json (请求)
- **Accept**: text/event-stream (流式响应)

## 请求参数
```json
{
  "prompt": "用户输入的问题"
}
```

## 响应说明
### 成功响应 (HTTP 200)
```
data: {"response": "AI生成的内容片段"}
```
* 持续流式返回，每个数据块以`data:`开头
* 使用EventSource接口接收

### 错误响应
- 400 Bad Request:
```json
{"code": 400, "error": "Invalid JSON格式错误描述"}
```

- 500 Server Error:
```json
{"code": 500, "error": "服务器内部错误描述"}
```

## 前端调用示例
```javascript
const eventSource = new EventSource('/user/chat/', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({prompt: '你的问题'})
});

eventSource.onmessage = (e) => {
  const data = JSON.parse(e.data);
  console.log('收到片段:', data.response);
};
```