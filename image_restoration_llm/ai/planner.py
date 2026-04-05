import json
from ai.llm_client import ask_llm
from ai.prompts import RESTORATION_PROMPT


VALID_STEPS = {
    "denoise",
    "deblur",
    "exposure_fix",
    "jpeg_cleanup",
    "upscale",
    "face_enhance",
    "final_sharpen",
}

VALID_STRENGTHS = {"low", "medium", "high"}


def _extract_json(text: str) -> dict:
    """
    Model bazen JSON dışında fazladan metin döndürebilir.
    Bu fonksiyon ilk '{' ile son '}' arasını alıp parse etmeye çalışır.
    """
    text = text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start == -1 or end == -1 or end <= start:
            raise ValueError("LLM çıktısında geçerli JSON bulunamadı.")
        return json.loads(text[start:end + 1])


def _validate_pipeline(pipeline: list) -> list:
    """
    Pipeline içindeki step ve strength değerlerini doğrular.
    Geçersiz olanları atar.
    """
    validated = []

    for item in pipeline:
        if not isinstance(item, dict):
            continue

        step = item.get("step")
        strength = item.get("strength", "medium")
        reason = item.get("reason", "")

        if step not in VALID_STEPS:
            continue

        if strength not in VALID_STRENGTHS:
            strength = "medium"

        validated.append({
            "step": step,
            "strength": strength,
            "reason": reason
        })

    return validated


def _fallback_plan(analysis: dict) -> dict:
    """
    LLM hata verirse veya saçma çıktı döndürürse kullanılacak güvenli yedek plan.
    """
    pipeline = []

    blur_score = analysis.get("blur_score", 0)
    noise_score = analysis.get("noise_score", 0)
    exposure = str(analysis.get("exposure", "")).lower()
    jpeg = str(analysis.get("jpeg", "")).lower()
    face = analysis.get("face", False)

    if noise_score > 15:
        pipeline.append({
            "step": "denoise",
            "strength": "medium" if noise_score < 25 else "high",
            "reason": "Noise skoru yüksek."
        })

    if blur_score < 120:
        pipeline.append({
            "step": "deblur",
            "strength": "medium" if blur_score > 50 else "high",
            "reason": "Bulanıklık tespit edildi."
        })

    if "parlak" in exposure or "karanlık" in exposure or "under" in exposure or "over" in exposure:
        pipeline.append({
            "step": "exposure_fix",
            "strength": "medium",
            "reason": "Pozlama problemi tespit edildi."
        })

    if "jpeg" in jpeg or "artifact" in jpeg:
        pipeline.append({
            "step": "jpeg_cleanup",
            "strength": "medium",
            "reason": "JPEG artefaktı tespit edildi."
        })

    if face:
        pipeline.append({
            "step": "face_enhance",
            "strength": "low",
            "reason": "Yüz tespit edildi."
        })

    pipeline.append({
        "step": "final_sharpen",
        "strength": "low",
        "reason": "Son rötuş."
    })

    return {
        "primary_issue": "unknown",
        "secondary_issues": [],
        "pipeline": pipeline
    }


def get_plan(analysis: dict) -> dict:
    """
    Analiz verisini LLM'e gönderir ve temizlenmiş planı döner.

    Dönen format:
    {
        "primary_issue": str,
        "secondary_issues": list[str],
        "pipeline": [
            {"step": str, "strength": str, "reason": str}
        ]
    }
    """
    prompt = RESTORATION_PROMPT.format(
        analysis=json.dumps(analysis, ensure_ascii=False, indent=2)
    )

    try:
        raw_response = ask_llm(prompt)
        parsed = _extract_json(raw_response)

        primary_issue = parsed.get("primary_issue", "unknown")
        secondary_issues = parsed.get("secondary_issues", [])
        pipeline = parsed.get("pipeline", [])

        if not isinstance(secondary_issues, list):
            secondary_issues = []

        pipeline = _validate_pipeline(pipeline)

        if not pipeline:
            return _fallback_plan(analysis)

        return {
            "primary_issue": primary_issue,
            "secondary_issues": secondary_issues,
            "pipeline": pipeline
        }

    except Exception as e:
        print("Planner hatası:", e)
        return _fallback_plan(analysis)