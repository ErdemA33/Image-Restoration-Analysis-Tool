import tkinter as tk
from tkinter import ttk

from config import APP_TITLE, WINDOW_SIZE
from app.controller import AppController


class AppGUI:
    """
    Uygulamanın görsel katmanı.
    Burada sadece arayüz bileşenleri oluşturulur.
    İş mantığı controller içindedir.
    """

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry(WINDOW_SIZE)
        self.root.configure(bg="#16161e")
        self.root.minsize(1100, 700)

        self.status_var = tk.StringVar(value="Hazır.")

        self._build_styles()
        self._build_layout()

        self.controller = AppController(self)

    # -------------------------------------------------
    # Stil
    # -------------------------------------------------

    def _build_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        bg = "#16161e"
        panel = "#1e1e2e"
        card = "#24273a"
        fg = "#cdd6f4"
        accent = "#89b4fa"
        dim = "#6c7086"
        entry = "#313244"

        style.configure("TFrame", background=bg)
        style.configure("Panel.TFrame", background=panel)
        style.configure("Card.TFrame", background=card)

        style.configure("TLabel", background=bg, foreground=fg, font=("Consolas", 10))
        style.configure("Head.TLabel", background=bg, foreground=accent, font=("Consolas", 15, "bold"))
        style.configure("Sub.TLabel", background=bg, foreground=dim, font=("Consolas", 9))
        style.configure("CardTitle.TLabel", background=card, foreground=fg, font=("Consolas", 11, "bold"))

        style.configure(
            "TButton",
            font=("Consolas", 10, "bold"),
            padding=8,
            background=accent,
            foreground="#11111b",
            borderwidth=0
        )
        style.map(
            "TButton",
            background=[("active", "#b4d0fb"), ("pressed", "#74a8f5")]
        )

        style.configure(
            "Sec.TButton",
            font=("Consolas", 10),
            padding=8,
            background=entry,
            foreground=fg,
            borderwidth=0
        )
        style.map(
            "Sec.TButton",
            background=[("active", "#45475a")]
        )

    # -------------------------------------------------
    # Ana layout
    # -------------------------------------------------

    def _build_layout(self):
        container = ttk.Frame(self.root)
        container.pack(fill="both", expand=True, padx=14, pady=14)

        self._build_header(container)

        body = ttk.Frame(container)
        body.pack(fill="both", expand=True)

        left = ttk.Frame(body)
        left.pack(side="left", fill="both", expand=True)

        right = ttk.Frame(body, style="Panel.TFrame")
        right.pack(side="right", fill="y", padx=(14, 0))

        self._build_preview_area(left)
        self._build_info_area(left)
        self._build_controls(right)
        self._build_status(container)

    def _build_header(self, parent):
        ttk.Label(
            parent,
            text="🔬 Görüntü Restorasyon ve Analiz Aracı",
            style="Head.TLabel"
        ).pack(anchor="w", pady=(0, 10))

    # -------------------------------------------------
    # Önizleme alanı
    # -------------------------------------------------

    def _build_preview_area(self, parent):
        preview_row = ttk.Frame(parent)
        preview_row.pack(fill="both", expand=True)

        # Orijinal
        orig_card = ttk.Frame(preview_row, style="Card.TFrame")
        orig_card.pack(side="left", fill="both", expand=True, padx=(0, 8))

        ttk.Label(orig_card, text="Orijinal Görüntü", style="CardTitle.TLabel").pack(pady=(8, 4))

        self.original_label = tk.Label(
            orig_card,
            text="Görüntü yok",
            bg="#1e1e2e",
            fg="#6c7086",
            font=("Consolas", 10),
            width=42,
            height=15
        )
        self.original_label.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # Sonuç
        result_card = ttk.Frame(preview_row, style="Card.TFrame")
        result_card.pack(side="left", fill="both", expand=True)

        ttk.Label(result_card, text="İyileştirilmiş Sonuç", style="CardTitle.TLabel").pack(pady=(8, 4))

        self.result_label = tk.Label(
            result_card,
            text="Sonuç yok",
            bg="#1e1e2e",
            fg="#6c7086",
            font=("Consolas", 10),
            width=42,
            height=15
        )
        self.result_label.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    # -------------------------------------------------
    # Analiz ve plan alanı
    # -------------------------------------------------

    def _build_info_area(self, parent):
        info_row = ttk.Frame(parent)
        info_row.pack(fill="both", expand=True, pady=(12, 0))

        # Analiz kutusu
        analysis_card = ttk.Frame(info_row, style="Card.TFrame")
        analysis_card.pack(side="left", fill="both", expand=True, padx=(0, 8))

        ttk.Label(analysis_card, text="Analiz Sonucu", style="CardTitle.TLabel").pack(pady=(8, 4))

        self.analysis_text = tk.Text(
            analysis_card,
            height=12,
            wrap="word",
            bg="#1e1e2e",
            fg="#cdd6f4",
            insertbackground="#cdd6f4",
            font=("Consolas", 10),
            relief="flat"
        )
        self.analysis_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # Plan kutusu
        plan_card = ttk.Frame(info_row, style="Card.TFrame")
        plan_card.pack(side="left", fill="both", expand=True)

        ttk.Label(plan_card, text="LLM İyileştirme Planı", style="CardTitle.TLabel").pack(pady=(8, 4))

        self.plan_text = tk.Text(
            plan_card,
            height=12,
            wrap="word",
            bg="#1e1e2e",
            fg="#cdd6f4",
            insertbackground="#cdd6f4",
            font=("Consolas", 10),
            relief="flat"
        )
        self.plan_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    # -------------------------------------------------
    # Kontroller
    # -------------------------------------------------

    def _build_controls(self, parent):
        pad = {"padx": 10, "pady": 4}

        ttk.Label(
            parent,
            text="Kontroller",
            style="Head.TLabel"
        ).pack(anchor="w", padx=10, pady=(12, 10))

        ttk.Button(
            parent,
            text="📂 Görüntü Seç",
            command=lambda: self.controller.load_image()
        ).pack(fill="x", **pad)

        ttk.Button(
            parent,
            text="🧪 Analiz Et",
            command=lambda: self.controller.analyze_current_image()
        ).pack(fill="x", **pad)

        ttk.Button(
            parent,
            text="🧠 Plan Oluştur",
            command=lambda: self.controller.create_plan()
        ).pack(fill="x", **pad)

        ttk.Button(
            parent,
            text="⚡ Tek Tıkta Çalıştır",
            command=lambda: self.controller.analyze_plan_and_process()
        ).pack(fill="x", **pad)

        ttk.Button(
            parent,
            text="✨ Sonucu Üret",
            command=lambda: self.controller.process_image()
        ).pack(fill="x", **pad)

        ttk.Separator(parent).pack(fill="x", padx=10, pady=10)

        ttk.Button(
            parent,
            text="💾 Kaydet",
            style="Sec.TButton",
            command=lambda: self.controller.save_result()
        ).pack(fill="x", **pad)

        ttk.Button(
            parent,
            text="📦 Hızlı Kaydet",
            style="Sec.TButton",
            command=lambda: self.controller.quick_save_result()
        ).pack(fill="x", **pad)

        ttk.Separator(parent).pack(fill="x", padx=10, pady=10)

        ttk.Button(
            parent,
            text="🗑 Temizle",
            style="Sec.TButton",
            command=lambda: self.controller.clear_all()
        ).pack(fill="x", **pad)

    # -------------------------------------------------
    # Durum çubuğu
    # -------------------------------------------------

    def _build_status(self, parent):
        ttk.Label(
            parent,
            textvariable=self.status_var,
            style="Sub.TLabel"
        ).pack(anchor="w", pady=(10, 0))


def launch_app():
    root = tk.Tk()
    AppGUI(root)
    root.mainloop()