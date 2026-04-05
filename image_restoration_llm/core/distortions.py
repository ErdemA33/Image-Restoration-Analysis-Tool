import cv2
import numpy as np


def gaussian_noise(img, strength="medium"):
    sigma = {"low": 10, "medium": 25, "high": 50}.get(strength, 25)
    noise = np.random.normal(0, sigma, img.shape).astype(np.float32)
    return np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)


def salt_pepper_noise(img, strength="medium"):
    amount = {"low": 0.01, "medium": 0.03, "high": 0.07}.get(strength, 0.03)

    out = img.copy()
    h, w = img.shape[:2]
    num = int(h * w * amount)

    # salt
    coords = (np.random.randint(0, h, num), np.random.randint(0, w, num))
    out[coords] = 255

    # pepper
    coords = (np.random.randint(0, h, num), np.random.randint(0, w, num))
    out[coords] = 0

    return out


def gaussian_blur(img, strength="medium"):
    k = {"low": 3, "medium": 7, "high": 11}.get(strength, 7)
    if k % 2 == 0:
        k += 1
    return cv2.GaussianBlur(img, (k, k), 0)


def motion_blur(img, strength="medium"):
    size = {"low": 5, "medium": 11, "high": 21}.get(strength, 11)

    kernel = np.zeros((size, size))
    kernel[size // 2, :] = np.ones(size)
    kernel = kernel / size

    return cv2.filter2D(img, -1, kernel)


def brightness_contrast(img, strength="medium"):
    alpha = {"low": 0.9, "medium": 0.7, "high": 0.5}.get(strength, 0.7)
    beta = {"low": -20, "medium": -40, "high": -70}.get(strength, -40)

    return cv2.convertScaleAbs(img, alpha=alpha, beta=beta)


def resolution_reduction(img, strength="medium"):
    scale = {"low": 0.75, "medium": 0.5, "high": 0.25}.get(strength, 0.5)

    h, w = img.shape[:2]
    small = cv2.resize(img, (int(w * scale), int(h * scale)))
    return cv2.resize(small, (w, h))


def jpeg_compression(img, strength="medium"):
    quality = {"low": 70, "medium": 40, "high": 15}.get(strength, 40)

    _, enc = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, quality])
    return cv2.imdecode(enc, cv2.IMREAD_COLOR)


def rotation(img, strength="medium"):
    angle = {"low": 5, "medium": 15, "high": 30}.get(strength, 15)

    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1)
    return cv2.warpAffine(img, M, (w, h))


def occlusion(img, strength="medium"):
    ratio = {"low": 0.1, "medium": 0.2, "high": 0.35}.get(strength, 0.2)

    h, w = img.shape[:2]
    bw = int(w * ratio)
    bh = int(h * ratio)

    x = (w - bw) // 2
    y = (h - bh) // 2

    out = img.copy()
    out[y:y+bh, x:x+bw] = 0
    return out


def grayscale(img, strength="medium"):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)


def binary_bw(img, strength="medium"):
    thresh = {"low": 160, "medium": 120, "high": 80}.get(strength, 120)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, bw = cv2.threshold(gray, thresh, 255, cv2.THRESH_BINARY)
    return cv2.cvtColor(bw, cv2.COLOR_GRAY2BGR)