from ultralytics import YOLO

model = YOLO('yolov8n.pt')

results = model.train(
    data='data.yaml',
    epochs=25,
    imgsz=640,
    batch=8,
    name='kuromi_volqueta_model',
    patience=10
)