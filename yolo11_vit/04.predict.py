from ultralytics import YOLO
import os
import cv2
import matplotlib.pyplot as plt

def predict_images(model_path, image_folder, output_folder):
    """
    使用 YOLO 模型对指定文件夹中的图片进行预测，并保存结果。
    """
    model = YOLO(model_path)
    os.makedirs(output_folder, exist_ok=True)

    for image_name in os.listdir(image_folder):
        image_path = os.path.join(image_folder, image_name)
        if not image_name.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
            continue

        image = cv2.imread(image_path)
        results = model.predict(source=image, save=False, verbose=False)

        for result in results:
            names = result.names
            boxes = result.boxes

            for box in boxes:
                class_name = names[int(box.cls.item())]
                conf = round(box.conf.item(), 2)
                x_min, y_min, x_max, y_max = map(int, box.xyxy[0].tolist())
                cv2.rectangle(image, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)
                cv2.putText(image, f"{class_name} {conf}", (x_min, y_min - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        output_path = os.path.join(output_folder, image_name)
        cv2.imwrite(output_path, image)
        print(f"✅ 预测完成：{image_name} -> {output_path}")


def evaluate_model(model_path, data_yaml, save_dir="runs/val"):
    """
    对模型进行验证集评估，并输出mAP、Precision、Recall等指标及可视化曲线。
    """
    model = YOLO(model_path)
    metrics = model.val(data=data_yaml, save_json=True, project=save_dir)

    # 提取关键指标
    precision = metrics.results_dict["metrics/precision(B)"]
    recall = metrics.results_dict["metrics/recall(B)"]
    map50 = metrics.results_dict["metrics/mAP50(B)"]
    map5095 = metrics.results_dict["metrics/mAP50-95(B)"]

    print("\n📊 模型评估结果：")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"mAP@0.5: {map50:.4f}")
    print(f"mAP@0.5:0.95: {map5095:.4f}")

    # 画指标柱状图
    labels = ['Precision', 'Recall', 'mAP@0.5', 'mAP@0.5:0.95']
    values = [precision, recall, map50, map5095]

    plt.figure(figsize=(7, 5))
    plt.bar(labels, values, color=['skyblue', 'orange', 'limegreen', 'violet'])
    plt.ylim(0, 1)
    plt.title('YOLO Model Evaluation Metrics')
    plt.ylabel('Score')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()

    os.makedirs(save_dir, exist_ok=True)
    plot_path = os.path.join(save_dir, "metrics_bar.png")
    plt.savefig(plot_path)
    plt.close()
    print(f"📈 指标可视化图已保存到: {plot_path}")


if __name__ == '__main__':
    # ✅ 模型权重路径
    model_path = "weights/best.pt"

    # ✅ 待预测图片文件夹
    image_folder = "datasets/hemocyte/val/images"

    # ✅ 预测结果输出路径
    output_folder = "runs/predict"

    # ✅ 数据集配置文件（用于计算mAP/Precision/Recall）
    data_yaml = "datasets/hemocyte/hemocyte.yaml"

    # 1️⃣ 批量预测
    # predict_images(model_path, image_folder, output_folder)

    # 2️⃣ 模型性能评估 + 可视化
    evaluate_model(model_path, data_yaml)
