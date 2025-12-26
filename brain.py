import torch
import torch.nn as nn
import numpy as np
import shap

# -------------------------------
# LSTM Neural Network
# -------------------------------
class LSTMNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(input_size=3, hidden_size=16, batch_first=True)
        self.fc = nn.Linear(16, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = out[:, -1]  # last timestep
        return torch.sigmoid(self.fc(out))


# Create model instance
model = LSTMNet()


# -------------------------------
# Dropout Risk Prediction
# -------------------------------
def predict_risk(history):
    """
    history = [(attendance, marks, stress), ...]
    """
    try:
        if history is None or len(history) < 3:
            return {"risk": 0.0}

        x = torch.tensor([history], dtype=torch.float32)
        with torch.no_grad():
            r = model(x).item()

        return {"risk": float(r)}

    except Exception:
        return {"risk": 0.0}


# -------------------------------
# Explainable AI (SHAP)
# -------------------------------
def explain_student(history):
    """
    Always returns valid JSON
    """
    if history is None or len(history) < 3:
        return {
            "shap_values": [[0, 0, 0]],
            "message": "Not enough history for explainability"
        }

    try:
        data = np.array(history).astype(float)

        def model_fn(v):
            with torch.no_grad():
                return model(torch.tensor(v, dtype=torch.float32)).numpy()

        explainer = shap.Explainer(model_fn, data)
        shap_values = explainer(data)

        return {
            "shap_values": shap_values.values.tolist(),
            "message": "OK"
        }

    except Exception as e:
        # Never crash frontend
        return {
            "shap_values": [[0, 0, 0]],
            "error": str(e)
        }
