# demo_user_select.py
import cv2
import os
from utils.user_utils import load_superres_model, upscale_image
from utils.visualizer import show_comparison

def get_user_input():
    print("Available models: edsr, espcn, fsrcnn, lapsrn")
    model = input("Enter model name: ").strip().lower()
    scale = input("Enter scale factor [2/3/4]: ").strip()
    try:
        scale = int(scale)
    except ValueError:
        print("Invalid scale. Defaulting to 4.")
        scale = 4
    return model, scale

def main():
    image_path = "input/bulb.jpg"     # Change this to your input image path
    image = cv2.imread(image_path)
    if image is None:
        print(f"Image not found at {image_path}")
        return

    # Resize down to simulate low-res input
    low_res = cv2.resize(image, (image.shape[1] // 4, image.shape[0] // 4))

    # User input
    model, scale = get_user_input()

    try:
        sr_model = load_superres_model(model, scale)
    except Exception as e:
        print(f"Error: {e}")
        return

    upscaled = upscale_image(sr_model, low_res)

    # Save the upscaled image
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    output_filename = f"{model}_x{scale}_upscaled_output.png"
    output_path = os.path.join(output_dir, output_filename)
    cv2.imwrite(output_path, upscaled)
    print(f"Upscaled image saved to {output_path}")

    results = {
        "Bicubic": cv2.resize(low_res, (image.shape[1], image.shape[0]), interpolation=cv2.INTER_CUBIC),
        f"{model.upper()}_x{scale}": upscaled
    }

    show_comparison(results, title="Your Super Resolution Result", crop=False)

if __name__ == '__main__':
    main()
