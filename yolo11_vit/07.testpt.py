import torch
import time
import os
from ultralytics import YOLO

# =====================
# 1. 加载你训练好的模型
# =====================
model_path = 'weights/best.pt'  # 模型路径
model = YOLO(model_path)
device = 'cuda' if torch.cuda.is_available() else 'cpu'
model.to(device)

# =====================
# 2. 指定测试图片文件夹
# =====================
img_dir = 'datasets/hemocyte/val/images'  
img_files = [os.path.join(img_dir, f) for f in os.listdir(img_dir) if f.endswith(('.jpg', '.png', '.jpeg'))]

# =====================
# 3. 推理速度测试函数
# =====================
def test_inference_speed(model, img_files, warmup=5, imgsz=640):
    total_time = 0
    count = 0

    print(f"开始推理，共 {len(img_files)} 张图片...")
    
    # 先进行几次预热，避免首次GPU调用时间异常
    for _ in range(warmup):
        _ = model.predict(source=img_files[0], imgsz=imgsz, device=device, verbose=False)

    # 正式计时
    for i, img in enumerate(img_files):
        try:    
            start = time.time()
            _ = model.predict(source=img, imgsz=imgsz, device=device, verbose=False)
            end = time.time()
            total_time += (end - start)
            count += 1
            print(f"[{i+1}/{len(img_files)}] {img} - 耗时: {end - start:.4f}s")
        except Exception as e:
            print(f"处理图片 {img} 时出错: {e}")
            continue

    avg_time = total_time / count
    fps = 1 / avg_time
    print("\n========== 推理速度结果 ==========")
    print(f"平均每张图片耗时: {avg_time:.4f} 秒")
    print(f"平均FPS（每秒推理张数）: {fps:.2f} 张/秒")

# =====================
# 4. 开始测试
# =====================
test_inference_speed(model, img_files)
