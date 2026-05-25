"""
Image processing utilities using Pillow only (no OpenCV dependency).
OpenCV replaced to keep bundle size within Lambda/deployment limits.
"""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
import os
from pathlib import Path


def load_and_preprocess_image(image_path: str, target_size=(224, 224)) -> np.ndarray:
    """
    Load and preprocess image for ML model using Pillow.

    Args:
        image_path: Path to image file
        target_size: Target image dimensions for model

    Returns:
        Preprocessed numpy array ready for model input
    """
    try:
        img = Image.open(image_path).convert('RGB')
        img = img.resize(target_size, Image.LANCZOS)
        arr = np.array(img, dtype='float32') / 255.0
        return arr
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None


def get_image_info(image_path: str) -> dict:
    """Extract image metadata."""
    try:
        img = Image.open(image_path)
        return {
            'size': img.size,
            'format': img.format,
            'mode': img.mode,
            'path': image_path
        }
    except Exception as e:
        print(f"Error getting image info: {e}")
        return None


def enhance_image_for_detection(image_path: str) -> np.ndarray:
    """
    Apply contrast and brightness enhancement for better disease detection.
    Uses Pillow instead of OpenCV.
    """
    try:
        img = Image.open(image_path).convert('RGB')
        # Enhance contrast
        img = ImageEnhance.Contrast(img).enhance(1.5)
        # Slight sharpening
        img = img.filter(ImageFilter.SHARPEN)
        return np.array(img)
    except Exception as e:
        print(f"Error enhancing image: {e}")
        return None


def extract_green_pixels(image_path: str) -> np.ndarray:
    """
    Extract green pixels (plant leaves) from image using Pillow + numpy.
    Returns a binary mask with green pixels highlighted.
    """
    try:
        img = Image.open(image_path).convert('RGB')
        arr = np.array(img)
        r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
        # Green: green channel dominant and above threshold
        mask = ((g > 60) & (g > r * 1.1) & (g > b * 1.1)).astype(np.uint8) * 255
        return mask
    except Exception as e:
        print(f"Error extracting green pixels: {e}")
        return None


def validate_image_file(file_path: str, allowed_extensions={'jpg', 'jpeg', 'png', 'bmp'}) -> bool:
    """Validate if file is a valid image."""
    if not os.path.exists(file_path):
        return False
    ext = Path(file_path).suffix.lower().lstrip('.')
    return ext in allowed_extensions


def save_image(image_array: np.ndarray, output_path: str) -> bool:
    """Save numpy array as image file."""
    try:
        img = Image.fromarray(image_array.astype(np.uint8))
        img.save(output_path)
        return True
    except Exception as e:
        print(f"Error saving image: {e}")
        return False
