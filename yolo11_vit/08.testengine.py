from ultralytics import YOLO
import time
from pathlib import Path

if __name__ == '__main__':
    # 显式指定任务类型，消除警告
    model = YOLO('weights/best.engine', task='detect')

    # 图片文件夹路径（建议使用原始字符串或正斜杠）
    img_folder = Path('datasets/hemocyte/val/images')  # 相对路径更安全

    # 只保留常见图片格式
    img_files = [f for f in img_folder.glob('*') if f.suffix.lower() in ('.jpg', '.jpeg', '.png', '.bmp')]

    if not img_files:
        print(f"❌ 没有在 {img_folder} 中找到图片文件！")
        exit(1)

    times = []

    for img_path in img_files:
        try:
            start = time.time()
            results = model.predict(source=str(img_path), save=False)
            end = time.time()
            inference_time = end - start
            times.append(inference_time)

            print(f"\nImage: {img_path.name}, Inference time: {inference_time * 1000:.2f} ms")

            # 打印检测结果
            for result in results:
                if result.boxes is not None:
                    for box in result.boxes:
                        cls_id = int(box.cls.item())
                        conf = round(box.conf.item(), 2)
                        label = result.names[cls_id]
                        print(f"  Class: {label}, Confidence: {conf}")
                else:
                    print("  No detections.")
        except Exception as e:
            print(f"❌ 这张图片报错了 {img_path.name}: {e}")

    # 平均推理时间
    avg_time = sum(times) / len(times)
    print(f"\n✅ Average inference time per image: {avg_time * 1000:.2f} ms")
    print(f"✅ Average FPS: {1.0 / avg_time:.2f}")