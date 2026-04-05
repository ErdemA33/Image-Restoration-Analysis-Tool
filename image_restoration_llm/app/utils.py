import cv2
import os
from PIL import Image, ImageTk


def cv_to_tk_image(cv_img, max_size=(480, 360)):
    """
    OpenCV (BGR) görüntüsünü Tkinter'da gösterilecek formata çevirir.
    """
    rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(rgb)
    pil_img.thumbnail(max_size)
    return ImageTk.PhotoImage(pil_img)


def show_image_on_label(label, cv_img):
    """
    Bir Tkinter Label üzerine görüntü basar.
    """
    tk_img = cv_to_tk_image(cv_img)
    label.config(image=tk_img, text="")
    label.image = tk_img  # GC koruması


def safe_filename(name: str) -> str:
    """
    Dosya adını güvenli hale getirir.
    """
    return "".join(c if c.isalnum() or c in "._-" else "_" for c in name)


def ensure_dir(path: str):
    """
    Klasör yoksa oluşturur.
    """
    if not os.path.exists(path):
        os.makedirs(path)


def build_output_path(base_dir: str, filename: str, ext=".jpg") -> str:
    """
    Çıktı dosya yolu oluşturur.
    """
    ensure_dir(base_dir)
    filename = safe_filename(filename)
    return os.path.join(base_dir, filename + ext)


def save_image(path: str, img) -> bool:
    """
    Görüntüyü diske kaydeder.
    """
    try:
        return cv2.imwrite(path, img)
    except Exception as e:
        print("Kaydetme hatası:", e)
        return False


def resize_for_display(img, max_width=600):
    """
    Görüntüyü orantılı şekilde küçültür.
    """
    h, w = img.shape[:2]
    if w <= max_width:
        return img

    scale = max_width / w
    new_w = int(w * scale)
    new_h = int(h * scale)

    return cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)


def get_image_info(img):
    """
    Basit görüntü bilgileri döner.
    """
    h, w = img.shape[:2]
    channels = img.shape[2] if len(img.shape) == 3 else 1

    return {
        "width": w,
        "height": h,
        "channels": channels
    }