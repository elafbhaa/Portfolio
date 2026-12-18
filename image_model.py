"""Elaf's Fashion-MNIST CNN, running on NumPy alone (like the emotion model).

The weights come from the trained fashion_cnn.keras, so answers match the
AI Image Recognition app without installing TensorFlow.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ASSETS = Path(__file__).parent / "assets"
CLASSES = ["T-shirt / Top", "Trouser", "Pullover", "Dress", "Coat",
           "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]
ICONS = ["👕", "👖", "🧥", "👗", "🧥", "🩴", "👔", "👟", "👜", "🥾"]


def _conv3x3(x, kernel, bias):
    """'same' 3x3 convolution + ReLU. x: (H, W, C_in) -> (H, W, C_out)."""
    h, w, _ = x.shape
    p = np.pad(x, ((1, 1), (1, 1), (0, 0)))
    patches = np.stack([p[i:i + h, j:j + w] for i in range(3) for j in range(3)], axis=2)  # (H, W, 9, C_in)
    out = patches.reshape(h, w, -1) @ kernel.reshape(-1, kernel.shape[-1]) + bias
    return np.maximum(out, 0)


def _pool(x):
    h, w, c = x.shape
    return x[:h // 2 * 2, :w // 2 * 2].reshape(h // 2, 2, w // 2, 2, c).max(axis=(1, 3))


class FashionCNN:
    def __init__(self, path=ASSETS / "fashion_cnn_weights.npz"):
        self.w = {k: v.astype(np.float32) for k, v in np.load(path).items()}

    def predict(self, img28):
        """img28: (28, 28) array scaled 0-1 -> probabilities for the 10 classes."""
        w = self.w
        x = img28.reshape(28, 28, 1).astype(np.float32)
        x = _conv3x3(x, w["c1k"], w["c1b"]) * w["n1s"] + w["n1t"]
        x = _pool(_conv3x3(x, w["c2k"], w["c2b"]))
        x = _conv3x3(x, w["c3k"], w["c3b"]) * w["n2s"] + w["n2t"]
        x = _pool(_conv3x3(x, w["c4k"], w["c4b"]))
        x = np.maximum(x.reshape(-1) @ w["d1k"] + w["d1b"], 0)
        z = x @ w["d2k"] + w["d2b"]
        e = np.exp(z - z.max())
        return e / e.sum()


def _label(mask):
    """Largest connected blob of a boolean mask (4-neighbour flood fill on a small image)."""
    h, w = mask.shape
    seen = np.zeros_like(mask)
    best = None
    for sy, sx in zip(*np.nonzero(mask)):
        if seen[sy, sx]:
            continue
        stack, blob = [(sy, sx)], []
        seen[sy, sx] = True
        while stack:
            y, x = stack.pop()
            blob.append((y, x))
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        if best is None or len(blob) > len(best):
            best = blob
    return best


def prepare_photo(img):
    """A real photo -> a 28x28 image in the Fashion-MNIST style (light item on black).
    Raises ValueError for busy backgrounds, where the model would only guess."""
    img = ImageOps.exif_transpose(img).convert("L")
    img.thumbnail((160, 160))                       # small copy keeps the blob search fast
    gray = np.array(img, np.float32)
    h, w = gray.shape
    b = max(2, int(min(h, w) * 0.04))
    edge = np.concatenate([gray[:b].ravel(), gray[-b:].ravel(), gray[:, :b].ravel(), gray[:, -b:].ravel()])
    hist = np.histogram(edge, bins=32, range=(0, 256))[0]
    bg = (np.argmax(hist) + 0.5) * 8
    if np.mean(np.abs(edge - bg) <= 22) < 0.55:
        raise ValueError("busy background")
    if bg > 127:
        gray, bg = 255 - gray, 255 - bg
    obj = np.clip(gray - bg, 0, 255)
    if obj.max() < 10:
        raise ValueError("no item found")
    blob = _label(obj > obj.max() * 0.15)
    ys, xs = zip(*blob)
    obj = obj[min(ys):max(ys) + 1, min(xs):max(xs) + 1]
    side = max(obj.shape)
    square = np.zeros((side, side), np.float32)
    y0, x0 = (side - obj.shape[0]) // 2, (side - obj.shape[1]) // 2
    square[y0:y0 + obj.shape[0], x0:x0 + obj.shape[1]] = obj
    small = np.array(Image.fromarray(square).resize((28, 28), Image.LANCZOS), np.float32)
    return np.clip(small / max(small.max(), 1), 0, 1)


def load_samples(path=ASSETS / "fashion_samples.npz"):
    """One example per class, each one the model gets right."""
    d = np.load(path)
    return d["x"].astype(np.float32) / 255.0, d["y"]
