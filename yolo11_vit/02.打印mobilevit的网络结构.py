from transformers import MobileViTForImageClassification,MobileViTModel

model_path = "mobilemodel"
model_name = "apple/mobilevit-small"
model = MobileViTForImageClassification.from_pretrained(
    pretrained_model_name_or_path = model_name,
    cache_dir=model_path
)

print("------------conv_stem 卷积层-------------")
print(model.mobilevit.conv_stem)
print("------------encoder 归一化层-------------")
for i,layer in enumerate(model.mobilevit.encoder.layer):
    print(f"第{i}层归一化层:")
    print(layer)
    print(model.mobilevit.encoder)

'''
    有0-4层
    Mobile Vit block分别对应234层 
    这个 2 3 4 层用来替换YOLO主干网络的p3p4p5
'''
