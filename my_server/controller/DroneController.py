import json
import os
from django.http import JsonResponse, StreamingHttpResponse
from my_server.settings import BASE_DIR
from service import DroneService as ds
from service import ChatService as cs

def detect_img(request):
    file = request.FILES.get("file")
    username = request.POST.get("username")
    print(file, username)
    return JsonResponse(
        ds.detect_img(file, username)
        )

# 检测结果展示
def find_data(request):
    # 获取的是字符串类型 要转成int类型
    page = int(request.GET.get("page"))
    size = int(request.GET.get("size"))
    return JsonResponse(
        ds.find_data(page, size)
        )


# 实时监测
def camera_detect(request):
    # isOpen是客户端传过来的参数控制摄像头的变量
    is_open = request.GET.get("isOpen")
    return StreamingHttpResponse(
        streaming_content=ds.camera_detect(is_open),
        content_type="multipart/x-mixed-replace;boundary=frame"
        )

# 视频检测
def detect_Video(request):
    data = json.loads(request.body)
    task_id = data.get("task_id")
    print("任务ID为：", task_id)
    return JsonResponse(
        ds.detect_video(task_id)
        )


# 可视化 --柱状图
'''
    检测记录中的置信度前五的数据
    x轴为时间
    y轴为置信度
'''
def load_bar(request):
    return JsonResponse(ds.load_bar())

def load_current_bar(request):
    return JsonResponse(ds.load_current_bar())

def get_realtime_data(request):
    task_id = request.GET.get("task_id")
    return JsonResponse(ds.get_realtime_data(task_id))

# 可视化 --饼状图
def load_pie(request):
    return JsonResponse(ds.load_pie())

# 聊天
def chat(request):
    return cs.chat(request)
