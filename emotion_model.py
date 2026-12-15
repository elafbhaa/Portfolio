"""Elaf's SHEIN emotion LSTM, running on NumPy alone.

The weights come straight from final_lstm_model.keras, so predictions match the
original notebook without installing TensorFlow (which is slow to start and
heavy on Streamlit Community Cloud).
"""
import json
import re
from pathlib import Path

import numpy as np

ASSETS = Path(__file__).parent / "assets"
MAX_LEN = 120
LABELS = ("sad", "neutral", "happy")


def clean_text(text: str) -> str:
    """Same cleaning as in training."""
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-z0-9\s'!?]", " ", text)
    text = re.sub(r"([!?])", r" \1 ", text)
    return re.sub(r"\s+", " ", text).strip()


def _sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -60, 60)))


def _lstm(x, kernel, recurrent, bias):
    """x: (batch, time, features) -> hidden state at every step."""
    units = bias.shape[0] // 4
    h = np.zeros((x.shape[0], units), np.float32)
    c = np.zeros_like(h)
    out = np.empty((x.shape[0], x.shape[1], units), np.float32)
    wx = x @ kernel + bias
    for t in range(x.shape[1]):
        z = wx[:, t] + h @ recurrent
        i, f, g, o = (z[:, k * units:(k + 1) * units] for k in range(4))
        c = _sigmoid(f) * c + _sigmoid(i) * np.tanh(g)
        h = _sigmoid(o) * np.tanh(c)
        out[:, t] = h
    return out


class EmotionModel:
    def __init__(self, folder: Path = ASSETS):
        with np.load(folder / "lstm_weights.npz") as z:
            self.w = {k: z[k].astype(np.float32) for k in z.files}
        self.index = json.loads((folder / "vocabulary.json").read_text("utf-8"))

    def _encode(self, words):
        return [self.index.get(w, 1) for w in words]  # 1 = unknown word

    def read(self, text: str):
        """Return (words, probabilities), one row of probabilities per word.

        Row t is what the model believes after reading words 0..t. The last row
        is its final answer.
        """
        words = clean_text(text).split()[:MAX_LEN]
        if not words:
            return [], np.empty((0, 3), np.float32)
        w = self.w
        x = w["embedding"][self._encode(words)][None]
        h = _lstm(_lstm(x, w["k1"], w["r1"], w["b1"]), w["k2"], w["r2"], w["b2"])[0]
        # Training reviews were zero-padded to 120 steps, so for anything shorter
        # the max-pooling layer also saw zeros. Keep that behaviour here.
        pooled = np.maximum.accumulate(h, axis=0)
        pooled[: MAX_LEN - 1] = np.maximum(pooled[: MAX_LEN - 1], 0)
        d = np.maximum(pooled @ w["d1"] + w["db1"], 0) @ w["d2"] + w["db2"]
        e = np.exp(d - d.max(axis=1, keepdims=True))
        return words, e / e.sum(axis=1, keepdims=True)
