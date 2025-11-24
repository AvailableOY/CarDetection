from ultralytics import YOLO

if __name__ == '__main__':
    '''
        YOLO中加载模型的三种方式
        xxx.pt
        xxx.yaml 
        xxx.yaml load pt
    '''
    # 加载自定义的模型文件 不需要使用YOLO的权重 因为已经使用MobileVit
    model = YOLO('ultralytics/cfg/models/11/yolo11s-vit.yaml')
    model.train(
        data = "datasets/hemocyte/hemocyte.yaml",
        epochs = 50,
        device = "0",
        batch = 8,
        workers = 8,
        imgsz = 640,
        save = True, 
        hsv_h=0.015, 
        hsv_s=0.7, 
        hsv_v=0.4,
    )