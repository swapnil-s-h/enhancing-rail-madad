import io
from PIL import Image
import torch
import torch.nn as nn
from torchvision import transforms

class TrainCNN(nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        self.conv_block = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(64, 128,3, padding=1), nn.BatchNorm2d(128), nn.ReLU(), nn.MaxPool2d(2),
        )
        self.fc_block = nn.Sequential(
            nn.Dropout(0.5),
            nn.Linear(128 * 12 * 12, 256), nn.ReLU(), nn.BatchNorm1d(256),
            nn.Dropout(0.3),
            nn.Linear(256, 128), nn.ReLU(),
            nn.Linear(128, num_classes)
        )
    def forward(self, x):
        x = self.conv_block(x)
        x = x.view(x.size(0), -1)
        return self.fc_block(x)

# 2. Labels in the same order you trained with
class_names = ['cleaning', 'damage', 'electrical', 'garbage']

# 3. Instantiate & load weights (CPU‐safe)
model = TrainCNN(num_classes=len(class_names))
model.load_state_dict(torch.load(
    'saved_model/model_weights.pth', map_location=torch.device('cpu')
))
model.eval()

# 4. Preprocessing + inference
_transform = transforms.Compose([
    transforms.Resize((96, 96)),
    transforms.ToTensor(),
])

def classify_image_from_bytes(image_bytes: bytes) -> str:
    img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    tensor = _transform(img).unsqueeze(0)  # shape [1,3,96,96]
    with torch.no_grad():
        logits = model(tensor)
        pred = torch.argmax(logits, dim=1).item()
    return class_names[pred]
