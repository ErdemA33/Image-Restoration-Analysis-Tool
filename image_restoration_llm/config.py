import os
from dotenv import load_dotenv

load_dotenv()


APP_TITLE = "Görüntü Restorasyon ve Analiz Aracı"
WINDOW_SIZE = "1200x750"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

DEFAULT_OUTPUT_DIR = "outputs/enhanced"
DEFAULT_DISTORTED_DIR = "outputs/distorted"

SUPPORTED_IMAGE_TYPES = [
    "*.jpg",
    "*.jpeg",
    "*.png",
    "*.bmp",
    "*.webp",
    "*.tiff",
]

LLM_MODEL = "gpt-5.4"

DEBUG = True