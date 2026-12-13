import torch, gradio as gr
from torchvision.models import mobilenet_v2, MobileNet_V2_Weights
device = "cuda" if torch.cuda.is_available() else "cpu"
weights = MobileNet_V2_Weights.DEFAULT
model = mobilenet_v2(weights=weights).to(device).eval()
def predict(image):
    if image is None: return {}
    x = weights.transforms()(image.convert("RGB")).unsqueeze(0).to(device)
    with torch.inference_mode(): p = model(x).softmax(1)[0]
    vals, idx = p.topk(5)
    return {weights.meta["categories"][int(i)]: float(v) for v, i in zip(vals.cpu(), idx.cpu())}
gr.Interface(predict, gr.Image(type="pil"), gr.Label(num_top_classes=5), title="MobileNetV2 Image Classification").launch()
