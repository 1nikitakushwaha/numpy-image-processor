import os
import matplotlib.pyplot as plt
import numpy as np


def load_image(image_path):
    """Loads an image and converts it to floating-point values between 0 and 1."""

    if not os.path.exists(image_path):
        raise FileNotFoundError(
            f"Could not find '{image_path}'. Please make sure your image is in the correct folder!"
        )

    img = plt.imread(image_path)

    if img.dtype == np.uint8:
        img = img / 255.0

    return img


def convert_to_grayscale(rgb_image):
    """Converts RGB image to grayscale."""

    r_channel = rgb_image[:, :, 0]
    g_channel = rgb_image[:, :, 1]
    b_channel = rgb_image[:, :, 2]

    grayscale_image = (
        (0.299 * r_channel)
        + (0.587 * g_channel)
        + (0.114 * b_channel)
    )

    return grayscale_image


def save_image(output_path, image_array):
    """Saves the grayscale image."""

    plt.imsave(output_path, image_array, cmap="gray")

    print(f"🎉 Success! Grayscale image saved at: {output_path}")


# -------- Main Program --------

if __name__ == "__main__":

    input_path = os.path.join("images", "input.jpg")
    output_path = os.path.join("images", "output_grayscale.jpg")

    print("📸 Loading image...")

    try:
        color_img = load_image(input_path)
        print(f"Original Array Shape: {color_img.shape}")

        print("⚙️ Processing pixels via NumPy vectorization...")
        gray_img = convert_to_grayscale(color_img)
        print(f"New Grayscale Array Shape: {gray_img.shape}")

        print("💾 Saving results...")
        save_image(output_path, gray_img)

    except Exception as e:
        print(f"❌ Error: {e}")