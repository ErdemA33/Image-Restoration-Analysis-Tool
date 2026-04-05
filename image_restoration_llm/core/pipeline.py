from core.enhancement import (
    denoise,
    deblur,
    exposure_fix,
    jpeg_cleanup,
    upscale,
    face_enhance,
    final_sharpen,
)


STEP_FUNCTIONS = {
    "denoise": denoise,
    "deblur": deblur,
    "exposure_fix": exposure_fix,
    "jpeg_cleanup": jpeg_cleanup,
    "upscale": upscale,
    "face_enhance": face_enhance,
    "final_sharpen": final_sharpen,
}


def _normalize_pipeline(pipeline):
    """
    Pipeline girişini temizler.
    Her adımın dict formatında olmasını garanti etmeye çalışır.
    """
    normalized = []

    if not isinstance(pipeline, list):
        return normalized

    for item in pipeline:
        if isinstance(item, str):
            normalized.append({
                "step": item,
                "strength": "medium",
                "reason": ""
            })
        elif isinstance(item, dict):
            step = item.get("step")
            strength = item.get("strength", "medium")
            reason = item.get("reason", "")

            if step:
                normalized.append({
                    "step": step,
                    "strength": strength,
                    "reason": reason
                })

    return normalized


def run_pipeline(img, pipeline):
    """
    Verilen pipeline adımlarını sırayla görüntüye uygular.

    Beklenen pipeline formatı:
    [
        {"step": "denoise", "strength": "medium", "reason": "..."},
        {"step": "deblur", "strength": "high", "reason": "..."}
    ]
    """
    steps = _normalize_pipeline(pipeline)

    if not steps:
        return img

    current = img.copy()

    for item in steps:
        step_name = item["step"]
        strength = item.get("strength", "medium")

        func = STEP_FUNCTIONS.get(step_name)
        if func is None:
            print(f"Uyarı: Bilinmeyen pipeline adımı atlandı -> {step_name}")
            continue

        try:
            current = func(current, strength=strength)
        except Exception as e:
            print(f"Hata: '{step_name}' adımı uygulanamadı -> {e}")

    return current