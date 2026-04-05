import cv2
import numpy as np


def _strength_to_value(strength: str, low_val, medium_val, high_val):
    """
    low / medium / high seviyesini gerçek sayısal değere çevirir.
    """
    mapping = {
        "low": low_val,
        "medium": medium_val,
        "high": high_val,
    }
    return mapping.get(strength, medium_val)


def denoise(img, strength: str = "medium"):
    """
    Renkli görüntüde gürültü azaltma.
    """
    h = _strength_to_value(strength, 5, 10, 15)
    h_color = _strength_to_value(strength, 5, 10, 15)

    return cv2.fastNlMeansDenoisingColored(
        img,
        None,
        h,
        h_color,
        7,
        21
    )


def deblur(img, strength: str = "medium"):
    """
    Basit deblur yaklaşımı.
    Gerçek deconvolution değil; kontrollü keskinleştirme yapar.
    """
    sigma = _strength_to_value(strength, 1.0, 2.0, 3.0)
    amount = _strength_to_value(strength, 0.8, 1.2, 1.6)

    blurred = cv2.GaussianBlur(img, (0, 0), sigma)
    sharpened = cv2.addWeighted(img, 1.0 + amount, blurred, -amount, 0)

    return np.clip(sharpened, 0, 255).astype(np.uint8)


def exposure_fix(img, strength: str = "medium"):
    """
    Pozlamayı dengeler.
    Aşırı parlak görüntüyü biraz kısar, karanlık görüntüyü biraz açar.
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mean_val = float(np.mean(gray))

    target_mean = _strength_to_value(strength, 118, 128, 138)
    beta = target_mean - mean_val

    alpha = _strength_to_value(strength, 1.00, 1.08, 1.15)

    fixed = cv2.convertScaleAbs(img, alpha=alpha, beta=beta)
    return fixed


def jpeg_cleanup(img, strength: str = "medium"):
    """
    JPEG artefact azaltma için yumuşatma + hafif denoise.
    """
    d = _strength_to_value(strength, 5, 7, 9)
    sigma_color = _strength_to_value(strength, 30, 50, 70)
    sigma_space = _strength_to_value(strength, 30, 50, 70)

    filtered = cv2.bilateralFilter(img, d, sigma_color, sigma_space)
    return filtered


def upscale(img, strength: str = "medium"):
    """
    Basit çözünürlük artırma.
    AI super-resolution değil.
    """
    scale = _strength_to_value(strength, 1.25, 1.5, 2.0)

    h, w = img.shape[:2]
    new_w = max(1, int(w * scale))
    new_h = max(1, int(h * scale))

    return cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_CUBIC)


def face_enhance(img, strength: str = "medium"):
    """
    Yüze özel gerçek bir model değil.
    Hafif kontrast + hafif keskinlik uygular.
    Bu sahte 'AI face restoration' değildir.
    """
    # hafif kontrast
    alpha = _strength_to_value(strength, 1.03, 1.08, 1.12)
    beta = _strength_to_value(strength, 2, 5, 8)

    enhanced = cv2.convertScaleAbs(img, alpha=alpha, beta=beta)

    # hafif sharpen
    sigma = _strength_to_value(strength, 0.8, 1.2, 1.8)
    amount = _strength_to_value(strength, 0.5, 0.8, 1.0)

    blurred = cv2.GaussianBlur(enhanced, (0, 0), sigma)
    sharpened = cv2.addWeighted(enhanced, 1.0 + amount, blurred, -amount, 0)

    return np.clip(sharpened, 0, 255).astype(np.uint8)


def final_sharpen(img, strength: str = "low"):
    """
    Son rötuş keskinleştirmesi.
    Çok agresif olmamalı.
    """
    sigma = _strength_to_value(strength, 0.8, 1.2, 1.8)
    amount = _strength_to_value(strength, 0.4, 0.7, 1.0)

    blurred = cv2.GaussianBlur(img, (0, 0), sigma)
    sharpened = cv2.addWeighted(img, 1.0 + amount, blurred, -amount, 0)

    return np.clip(sharpened, 0, 255).astype(np.uint8)