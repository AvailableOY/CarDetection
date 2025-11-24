import json
import os
from django.http import HttpResponse, JsonResponse, StreamingHttpResponse
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from django.views.decorators.csrf import csrf_exempt
# 调用模型
model = ChatOpenAI(
    model="qwen-max-2025-01-25",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
@csrf_exempt
def chat(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST allowed"}, status=405)

    try:
        data = json.loads(request.body.decode('utf-8'))
        user_input = data.get("question", "")
    except Exception as e:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    def event_stream():
        # 使用 LangChain 的 stream 方法
        for chunk in model.stream([HumanMessage(content=user_input)]):
            if chunk.content:
                # 构造 SSE 格式：data: {json}\n\n
                yield f"data: {json.dumps({'content': chunk.content})}\n\n"
                print(chunk.content)
        # 发送结束标记（可选）
        yield "data: [DONE]\n\n"

    response = StreamingHttpResponse(
        event_stream(),
        content_type='text/event-stream'
    )
    response['Cache-Control'] = 'no-cache'
    response['X-Accel-Buffering'] = 'no'  # 禁用 Nginx 缓冲
    return response