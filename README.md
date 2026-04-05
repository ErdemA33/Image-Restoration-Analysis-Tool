# 🧠 IMAGE RESTORATION & ANALYSIS TOOL

## 🇹🇷 TÜRKÇE

### 📌 PROJE TANIMI
Bu proje, bozulmuş görüntüleri analiz eden ve uygun iyileştirme adımlarını otomatik olarak uygulayan bir görüntü işleme sistemidir. Sistem, klasik görüntü işleme yöntemleri ile yapay zekayı (LLM) birleştirir.

### ⚙️ ÇALIŞMA MANTIĞI
**Görüntü → 🔍 Analiz → 🧠 LLM → ⚡ Pipeline → ✅ Sonuç**

1. Görüntü analiz edilir (blur, noise, exposure vb.)
2. LLM en uygun işlem sırasını belirler
3. Pipeline bu işlemleri uygular
4. Sonuç kullanıcıya gösterilir

### 🚀 ÖZELLİKLER
- 🔹 Blur (bulanıklık) tespiti  
- 🔹 Noise (gürültü) analizi  
- 🔹 Exposure (ışık) analizi  
- 🔹 JPEG artefact tespiti  
- 🔹 Yüz tespiti  
- 🔹 Otomatik iyileştirme pipeline  
- 🔹 LLM destekli karar sistemi  
- 🔹 Tkinter tabanlı GUI  

### 🧪 UYGULANAN İŞLEMLER
- Denoising  
- Deblurring  
- Exposure correction  
- JPEG cleanup  
- Upscaling  
- Face enhancement  
- Final sharpening  

### 📂 PROJE YAPISI
project/
├── app/
├── core/
├── ai/
├── outputs/
├── config.py
├── main.py
└── requirements.txt

### 📦 KURULUM
pip install -r requirements.txt

### 🔑 .ENV DOSYASI
OPENAI_API_KEY=your_api_key_here

### ▶️ ÇALIŞTIRMA
python main.py

### 🖥️ KULLANIM
1. 📂 Görüntü Seç  
2. 🔍 Analiz Et  
3. 🧠 Plan Oluştur  
4. ⚡ Sonucu Üret  

👉 Tek Tıkta Çalıştır seçeneği de vardır.

### ⚠️ NOTLAR
- Gerçek veri geri getirilmez  
- Tahmini iyileştirme yapılır  
- LLM bazen yanlış karar verebilir  
- Sonuç kalitesi giriş görüntüsüne bağlıdır  

### 🎯 AMAÇ
Bu proje şu alanları birleştirir:
- Görüntü işleme  
- Yapay zeka entegrasyonu  
- Sistem mimarisi  

---

## 🇬🇧 ENGLISH

### 📌 PROJECT DESCRIPTION
This project analyzes degraded images and automatically applies restoration steps using computer vision and LLM-based decision making.

### ⚙️ HOW IT WORKS
**Image → 🔍 Analysis → 🧠 LLM → ⚡ Pipeline → ✅ Output**

1. Image is analyzed (blur, noise, exposure, etc.)
2. LLM decides optimal steps
3. Pipeline applies them
4. Output is displayed

### 🚀 FEATURES
- 🔹 Blur detection  
- 🔹 Noise estimation  
- 🔹 Exposure analysis  
- 🔹 JPEG artifact detection  
- 🔹 Face detection  
- 🔹 Automatic restoration pipeline  
- 🔹 LLM-based decision system  
- 🔹 GUI (Tkinter)  

### 🧪 OPERATIONS
- Denoising  
- Deblurring  
- Exposure correction  
- JPEG cleanup  
- Upscaling  
- Face enhancement  
- Final sharpening  

### 📂 PROJECT STRUCTURE
project/
├── app/
├── core/
├── ai/
├── outputs/
├── config.py
├── main.py
└── requirements.txt

### 📦 INSTALLATION
pip install -r requirements.txt

### 🔑 .ENV FILE
OPENAI_API_KEY=your_api_key_here

### ▶️ RUN
python main.py

### 🖥️ USAGE
1. 📂 Select Image  
2. 🔍 Analyze  
3. 🧠 Generate Plan  
4. ⚡ Process Image  

### ⚠️ NOTES
- Does not recover lost data  
- Performs estimated restoration  
- LLM may produce imperfect decisions  
- Output depends on input quality  

### 🎯 PURPOSE
This project combines:
- Computer vision  
- AI integration  
- System architecture  
