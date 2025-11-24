from ultralytics import YOLO
import os

# 加载模型
model = YOLO("weights/yolo11s.pt")

# 导出 ONNX 并明确保存路径
output_path = model.export(
    format="onnx",
    imgsz=640,
    opset=13,
    simplify=True,
    dynamic=False,
    half=True,
    project="weights/onnx",
    name="best_onnx"
)
print("\n✅ 模型导出完成！")
print(f"ONNX 文件路径：{output_path}")

# 手动检查保存路径
if not os.path.exists(str(output_path)):
    print("\n⚠️ 未找到 .onnx 文件，请检查目录：weights/onnx/best_onnx/weights/")
    print("或手动搜索： *.onnx")
