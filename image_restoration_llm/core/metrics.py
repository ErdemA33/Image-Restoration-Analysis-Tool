import cv2
import numpy as np


def variance_of_laplacian(gray_img: np.ndarray) -> float:
    """
    Blur tespiti için Laplacian varyansı.
    Düşük değer = daha bulanık görüntü.
    """
    return float(cv2.Laplacian(gray_img, cv2.CV_64F).var())


def estimate_noise_std(gray_img: np.ndarray) -> float:
    """
    Basit noise tahmini.
    Görüntünün blur versiyonu ile farkının standart sapmasını ölçer.
    """
    blurred = cv2.GaussianBlur(gray_img, (5, 5), 0)
    noise = gray_img.astype(np.float32) - blurred.astype(np.float32)
    return float(np.std(noise))


def mean_brightness(gray_img: np.ndarray) -> float:
    """
    Ortalama parlaklık değeri.
    """
    return float(np.mean(gray_img))


def exposure_ratio(gray_img: np.ndarray, low_thresh: int = 30, high_thresh: int = 225) -> dict:
    """
    Çok karanlık ve çok parlak piksel oranlarını döner.
    """
    total = gray_img.size
    dark_ratio = float(np.sum(gray_img < low_thresh) / total)
    bright_ratio = float(np.sum(gray_img > high_thresh) / total)

    return {
        "dark_ratio": dark_ratio,
        "bright_ratio": bright_ratio
    }


def estimate_jpeg_blockiness(gray_img: np.ndarray, block_size: int = 8) -> float:
    """
    JPEG bloklaşmasını kabaca tahmin eder.
    8x8 blok sınırlarında ani farkları ölçer.
    """
    h, w = gray_img.shape
    diffs = []

    # Dikey blok sınırları
    for x in range(block_size, w, block_size):
        left_col = gray_img[:, x - 1].astype(np.float32)
        right_col = gray_img[:, x].astype(np.float32)
        diffs.append(np.mean(np.abs(left_col - right_col)))

    # Yatay blok sınırları
    for y in range(block_size, h, block_size):
        top_row = gray_img[y - 1, :].astype(np.float32)
        bottom_row = gray_img[y, :].astype(np.float32)
        diffs.append(np.mean(np.abs(top_row - bottom_row)))

    if not diffs:
        return 0.0

    return float(np.mean(diffs))


def edge_density(gray_img: np.ndarray, low_threshold: int = 100, high_threshold: int = 200) -> float:
    """
    Kenar yoğunluğu.
    Çok düşükse görüntü aşırı düz, bulanık veya detaysız olabilir.
    """
    edges = cv2.Canny(gray_img, low_threshold, high_threshold)
    return float(np.count_nonzero(edges) / edges.size)


def image_dimensions(img: np.ndarray) -> dict:
    """
    Görüntü boyut bilgileri.
    """
    h, w = img.shape[:2]
    c = img.shape[2] if len(img.shape) == 3 else 1

    return {
        "width": int(w),
        "height": int(h),
        "channels": int(c)
    }


def prepare_gray(img: np.ndarray) -> np.ndarray:
    """
    Giriş görüntüsünü güvenli şekilde grayscale'e çevirir.
    """
    if img is None:
        raise ValueError("Görüntü boş.")
    if len(img.shape) == 2:
        return img
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)