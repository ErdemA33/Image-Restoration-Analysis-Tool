"""
Core katmanı.

Bu paket:
- görüntü analizi yapar (analyzer)
- kalite metriklerini hesaplar (metrics)
- iyileştirme işlemlerini uygular (enhancement)
- işlem sırasını yönetir (pipeline)
- bozulma üretir (distortions)
"""

from .analyzer import analyze_image
from .pipeline import run_pipeline