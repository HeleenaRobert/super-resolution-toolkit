# utils/superres_utils.py
import cv2
import os

# Supported model names mapped to their .pb files
MODEL_PATHS = {
    "fsrcnn": "models/FSRCNN_x4.pb",
    "espcn": "models/ESPCN_x4.pb",
    "lapsrn": "models/LapSRN_x4.pb",
    "edsr": "models/EDSR_x4.pb"
}

def load_superres_model(model_name, scale=4):
    model_name = model_name.lower()
    supported_models = ["edsr", "espcn", "fsrcnn", "lapsrn"]
    if model_name not in supported_models:
        raise ValueError(f"Unsupported model: {model_name}")
    if scale not in [2, 3, 4]:
        raise ValueError("Scale must be 2, 3, or 4")

    model_file = f"{model_name.upper()}_x{scale}.pb"
    model_path = os.path.join("models", model_name, model_file)

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")

    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(model_path)
    sr.setModel(model_name, scale)
    return sr


def upscale_image(sr_model, image):
    """Applies super resolution to an image using the given model."""
    return sr_model.upsample(image)
