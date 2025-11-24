from ultralytics import YOLO

# 加载你的自定义yaml
model1 = YOLO('ultralytics/cfg/models/11/yolo11-vit.yaml')
model =YOLO('ultralytics/cfg/models/11/yolo11.yaml')

# 输出模型结构与参数统计
model1.info(verbose=True)
# 输出模型结构
print('----------------------------------------------------------------')
model.info(verbose=True)
# 输出模型结构