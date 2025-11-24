from ultralytics import YOLO
import os

# 加载模型
model = YOLO("weights/yolo11s.pt")

# 导出 TensorRT 引擎
output_path = model.export(
    format="engine", 
    opset=18,      # 导出 TensorRT
    imgsz=640,             # 输入尺寸
    device=0,              # GPU 设备号
    half=True,             # 使用 FP16 半精度（大幅加速）
    workspace=4096,        # 分配 TensorRT 构建内存（MB）
    project="weights/trt", # 输出路径
    name="best_trt"        # 文件名
)

print("\n✅ TensorRT 引擎导出完成！")
print(f"Engine 文件路径：{output_path}")

if not os.path.exists(str(output_path)):
    print("\n⚠️ 未找到 .engine 文件，请检查目录：weights/trt/best_trt/weights/")
