import os
import cv2
from tkinter import filedialog, messagebox

from app.utils import show_image_on_label, save_image, build_output_path
from core.analyzer import analyze_image
from core.pipeline import run_pipeline
from ai.planner import get_plan


class AppController:
    """
    Uygulamanın kontrol katmanı.

    Sorumlulukları:
    - görüntü yükleme
    - görüntü kaydetme
    - analiz başlatma
    - LLM planı alma
    - pipeline çalıştırma
    - sonucu GUI üzerinde gösterme
    """

    def __init__(self, view):
        self.view = view

        self.original_img = None
        self.result_img = None
        self.image_path = None
        self.analysis_result = None
        self.plan_result = None

    # -------------------------------------------------
    # Yardımcılar
    # -------------------------------------------------

    def set_status(self, text: str):
        if hasattr(self.view, "status_var"):
            self.view.status_var.set(text)

    def _require_image(self) -> bool:
        if self.original_img is None:
            messagebox.showwarning("Uyarı", "Önce bir görüntü seç.")
            return False
        return True

    # -------------------------------------------------
    # Görüntü yükleme / gösterme
    # -------------------------------------------------

    def load_image(self):
        path = filedialog.askopenfilename(
            title="Görüntü Seç",
            filetypes=[
                ("Görüntü Dosyaları", "*.jpg *.jpeg *.png *.bmp *.webp *.tiff"),
                ("Tüm Dosyalar", "*.*"),
            ],
        )

        if not path:
            return

        img = cv2.imread(path)
        if img is None:
            messagebox.showerror("Hata", "Görüntü okunamadı.")
            return

        self.image_path = path
        self.original_img = img
        self.result_img = None
        self.analysis_result = None
        self.plan_result = None

        if hasattr(self.view, "original_label"):
            show_image_on_label(self.view.original_label, self.original_img)

        if hasattr(self.view, "result_label"):
            self.view.result_label.config(image="", text="Sonuç yok")
            self.view.result_label.image = None

        filename = os.path.basename(path)
        self.set_status(f"Görüntü yüklendi: {filename}")

    # -------------------------------------------------
    # Analiz
    # -------------------------------------------------

    def analyze_current_image(self):
        if not self._require_image():
            return None

        try:
            self.analysis_result = analyze_image(self.original_img)

            if hasattr(self.view, "analysis_text"):
                self.view.analysis_text.delete("1.0", "end")
                self.view.analysis_text.insert("end", self._format_analysis(self.analysis_result))

            self.set_status("Görüntü analizi tamamlandı.")
            return self.analysis_result

        except Exception as e:
            messagebox.showerror("Analiz Hatası", str(e))
            self.set_status("Analiz başarısız.")
            return None

    def _format_analysis(self, analysis: dict) -> str:
        lines = ["=== ANALİZ SONUCU ===", ""]
        for key, value in analysis.items():
            lines.append(f"{key}: {value}")
        return "\n".join(lines)

    # -------------------------------------------------
    # LLM planı
    # -------------------------------------------------

    def create_plan(self):
        if not self._require_image():
            return None

        if self.analysis_result is None:
            self.analysis_result = self.analyze_current_image()
            if self.analysis_result is None:
                return None

        try:
            self.set_status("LLM planı oluşturuluyor...")
            self.plan_result = get_plan(self.analysis_result)

            if hasattr(self.view, "plan_text"):
                self.view.plan_text.delete("1.0", "end")
                self.view.plan_text.insert("end", self._format_plan(self.plan_result))

            self.set_status("İyileştirme planı hazır.")
            return self.plan_result

        except Exception as e:
            messagebox.showerror("Plan Hatası", str(e))
            self.set_status("Plan oluşturulamadı.")
            return None

    def _format_plan(self, plan: dict) -> str:
        lines = ["=== İYİLEŞTİRME PLANI ===", ""]
        lines.append(f"primary_issue: {plan.get('primary_issue', 'unknown')}")
        lines.append(f"secondary_issues: {plan.get('secondary_issues', [])}")
        lines.append("")

        pipeline = plan.get("pipeline", [])
        lines.append("pipeline:")
        for i, step in enumerate(pipeline, start=1):
            lines.append(
                f"{i}. {step.get('step')} | strength={step.get('strength')} | reason={step.get('reason', '')}"
            )

        return "\n".join(lines)

    # -------------------------------------------------
    # Pipeline çalıştırma
    # -------------------------------------------------

    def process_image(self):
        if not self._require_image():
            return

        if self.plan_result is None:
            self.plan_result = self.create_plan()
            if self.plan_result is None:
                return

        try:
            pipeline = self.plan_result.get("pipeline", [])
            self.set_status("İyileştirme uygulanıyor...")

            self.result_img = run_pipeline(self.original_img.copy(), pipeline)

            if hasattr(self.view, "result_label"):
                show_image_on_label(self.view.result_label, self.result_img)

            self.set_status("İyileştirme tamamlandı.")

        except Exception as e:
            messagebox.showerror("İşleme Hatası", str(e))
            self.set_status("İyileştirme başarısız.")

    # -------------------------------------------------
    # Tek tuşla tüm akış
    # -------------------------------------------------

    def analyze_plan_and_process(self):
        if not self._require_image():
            return

        self.analyze_current_image()
        self.create_plan()
        self.process_image()

    # -------------------------------------------------
    # Kayıt
    # -------------------------------------------------

    def save_result(self):
        if self.result_img is None:
            messagebox.showwarning("Uyarı", "Kaydedilecek sonuç yok.")
            return

        path = filedialog.asksaveasfilename(
            title="Sonucu Kaydet",
            defaultextension=".jpg",
            filetypes=[
                ("JPEG", "*.jpg"),
                ("PNG", "*.png"),
                ("BMP", "*.bmp"),
                ("Tüm Dosyalar", "*.*"),
            ],
        )

        if not path:
            return

        ok = save_image(path, self.result_img)
        if ok:
            self.set_status(f"Kaydedildi: {os.path.basename(path)}")
            messagebox.showinfo("Başarılı", "Görüntü kaydedildi.")
        else:
            messagebox.showerror("Hata", "Görüntü kaydedilemedi.")

    def quick_save_result(self, folder="outputs/enhanced", filename="enhanced_result"):
        if self.result_img is None:
            messagebox.showwarning("Uyarı", "Kaydedilecek sonuç yok.")
            return

        out_path = build_output_path(folder, filename, ext=".jpg")
        ok = save_image(out_path, self.result_img)

        if ok:
            self.set_status(f"Hızlı kayıt: {out_path}")
        else:
            messagebox.showerror("Hata", "Hızlı kayıt başarısız.")

    # -------------------------------------------------
    # Sıfırlama
    # -------------------------------------------------

    def clear_all(self):
        self.original_img = None
        self.result_img = None
        self.image_path = None
        self.analysis_result = None
        self.plan_result = None

        if hasattr(self.view, "original_label"):
            self.view.original_label.config(image="", text="Görüntü yok")
            self.view.original_label.image = None

        if hasattr(self.view, "result_label"):
            self.view.result_label.config(image="", text="Sonuç yok")
            self.view.result_label.image = None

        if hasattr(self.view, "analysis_text"):
            self.view.analysis_text.delete("1.0", "end")

        if hasattr(self.view, "plan_text"):
            self.view.plan_text.delete("1.0", "end")

        self.set_status("Temizlendi.")