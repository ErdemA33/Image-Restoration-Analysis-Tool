import cv2

from core.metrics import (
    prepare_gray,
    variance_of_laplacian,
    estimate_noise_std,
    mean_brightness,
    exposure_ratio,
    estimate_jpeg_blockiness,
    edge_density,
    image_dimensions,
)


def detect_face(img):
    """
    Basit yüz tespiti.
    Haar cascade kullanır.
    """
    gray = prepare_gray(img)
    cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    faces = cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    return len(faces) > 0, len(faces)


def classify_blur_score(score: float) -> str:
    """
    Blur skoru yorumu.
    Düşük score = daha bulanık.
    """
    if score < 50:
        return "very_blurry"
    elif score < 120:
        return "blurry"
    else:
        return "sharp"


def classify_noise_score(score: float) -> str:
    """
    Noise skoru yorumu.
    """
    if score < 8:
        return "low"
    elif score < 20:
        return "medium"
    else:
        return "high"


def classify_exposure(mean_val: float, dark_ratio: float, bright_ratio: float) -> str:
    """
    Pozlama durumunu sınıflandırır.
    """
    if bright_ratio > 0.25 or mean_val > 185:
        return "overexposed"
    elif dark_ratio > 0.25 or mean_val < 70:
        return "underexposed"
    else:
        return "normal"


def classify_jpeg_blockiness(score: float) -> str:
    """
    JPEG artefact yorumu.
    """
    if score < 3:
        return "low"
    elif score < 8:
        return "medium"
    else:
        return "high"


def classify_resolution(width: int, height: int) -> str:
    """
    Çözünürlük seviyesini sınıflandırır.
    """
    pixels = width * height

    if pixels < 300_000:
        return "low"
    elif pixels < 1_000_000:
        return "medium"
    else:
        return "high"


def analyze_image(img):
    """
    Görüntüyü analiz eder ve LLM/pipeline için kullanılacak özet veriyi döner.
    """
    gray = prepare_gray(img)

    dims = image_dimensions(img)

    blur_score = variance_of_laplacian(gray)
    noise_score = estimate_noise_std(gray)
    brightness = mean_brightness(gray)
    exp = exposure_ratio(gray)
    jpeg_score = estimate_jpeg_blockiness(gray)
    edge_score = edge_density(gray)

    face_detected, face_count = detect_face(img)

    analysis = {
        "image_info": dims,

        "blur_score": round(blur_score, 2),
        "blur_level": classify_blur_score(blur_score),

        "noise_score": round(noise_score, 2),
        "noise_level": classify_noise_score(noise_score),

        "brightness_mean": round(brightness, 2),
        "dark_ratio": round(exp["dark_ratio"], 4),
        "bright_ratio": round(exp["bright_ratio"], 4),
        "exposure": classify_exposure(
            brightness,
            exp["dark_ratio"],
            exp["bright_ratio"]
        ),

        "jpeg_score": round(jpeg_score, 2),
        "jpeg_artifact_level": classify_jpeg_blockiness(jpeg_score),

        "edge_density": round(edge_score, 4),

        "resolution_level": classify_resolution(
            dims["width"],
            dims["height"]
        ),

        "face_detected": face_detected,
        "face_count": face_count,
    }

    return analysis