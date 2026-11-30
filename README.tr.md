# 🧠 Beyin Tümörü Tespiti: birkaç satır Python ile beyin MR görüntülerinde tümörü işaretleyin

<p>
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Roboflow-6706CE?logo=roboflow&logoColor=white" />
  <img src="https://img.shields.io/badge/supervision-CV-blue" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" />
</p>

**Roboflow'da barınan bir nesne tespiti modeli** ile MR görüntülerinde beyin tümörü tespiti.
Betikler örnek bir MR görüntüsünde çıkarım yapar, işaretli sonucu kaydeder ve tespit edilen tümör
bölgelerini [`supervision`](https://github.com/roboflow/supervision) ile sayar.

> ⚕️ **Not:** Bu bir öğrenme/araştırma projesidir, **tıbbi cihaz değildir**. Klinik tanı için
> kullanılmamalıdır.

[English](README.md) · **Türkçe**

## Bu nedir?

MR görüntülerini okumak zaman ve deneyim ister. Bu proje, hazır bir nesne tespiti modelinin bir beyin MR görüntüsüne bakıp tümör gördüğünde onu nasıl işaretleyebildiğini yalnızca birkaç satır Python ile gösteriyor. Barındırılan bir görü modelini çağırmanın, işaretli görüntüyü kaydetmenin ve bulunanları saymanın kısa ve kolay takip edilen bir örneği.

- **Eğitim gerekmez:** model zaten eğitilmiş ve Roboflow'da barınıyor; yalnızca ücretsiz bir API anahtarı yeterli.
- **İki küçük betik:** `main.py` işaretli görüntüyü kaydeder, `count.py` kaç tümör bölgesi bulunduğunu yazar.
- **Örnek görüntüler hazır:** repodaki örnek MR görüntüleriyle hemen deneyebilirsiniz.

![MR görüntüsünden işaretli sonuca](docs/images/how_it_works_tr.svg)

## 👀 Örnek sonuç

Solda orijinal görüntü, sağda modelden geçtikten sonra üzerine **BrainTumor** etiketi çizilmiş hali.

| Orijinal görüntü | Model çıktısı |
|:---:|:---:|
| <img src="Brain-Tumor-Detection/a.jpg" width="260" /> | <img src="Brain-Tumor-Detection/aa.jpg" width="260" /> |
| <img src="Brain-Tumor-Detection/b.jpg" width="260" /> | <img src="Brain-Tumor-Detection/bb.jpg" width="260" /> |

---

## 🏗️ Nasıl Çalışır

<details>
<summary>Ayrıntılı akış</summary>

```mermaid
flowchart LR
    IMG["🧠 MR görüntüsü (b.jpg)"] --> API["Roboflow modeli<br/>(güven 40 · örtüşme 30)"]
    API --> JSON["Tespit JSON'u"]
    JSON --> SAVE["main.py → işaretli görüntü (bb.jpg)"]
    JSON --> SV["supervision.Detections"]
    SV --> CNT["count.py → tümör bölgesi sayısı"]
```

</details>

---

## 📁 Proje Yapısı

```text
Brain-Tumor-Detection/
├── main.py        # Örnek görüntüde tespit yapar, JSON yazdırır + işaretli çıktıyı kaydeder
├── count.py       # Tespit yapar ve tümör bölgelerini supervision ile sayar
├── b.jpg …        # Örnek MR görüntüleri
└── bb.jpg         # Örnek işaretli çıktı
```

---

## 🔑 API Anahtarı (Gerekli)

Betikler Roboflow'da barınan bir model kullandığı için ücretsiz bir [Roboflow](https://roboflow.com) API
anahtarına ihtiyacınız var. **Anahtar bir ortam değişkeninden okunur; asla koda yazmayın.**

```bash
# Linux / macOS
export ROBOFLOW_API_KEY="roboflow_api_anahtariniz"

# Windows PowerShell
$env:ROBOFLOW_API_KEY="roboflow_api_anahtariniz"
```

---

## 🚀 Kurulum ve Kullanım

```bash
git clone https://github.com/yagmurtncr/Brain-Tumor-Detection.git
cd Brain-Tumor-Detection/Brain-Tumor-Detection
pip install -r ../requirements.txt

# API anahtarını ayarlayın (yukarıya bakın), sonra:
python main.py     # tespit + işaretli görüntüyü kaydet (bb.jpg)
python count.py    # tespit + tümör bölgesi sayısını yazdır
```

Betikler `b.jpg` dosyasını göreli yolla yükler, bu yüzden onları `Brain-Tumor-Detection/`
klasörünün içinden çalıştırın (ya da koddaki görüntü yolunu değiştirin).

---

## 🛠️ Teknolojiler

- **Python**
- **Roboflow**: barındırılan nesne tespiti modeli ve çıkarım API'si
- **supervision**: tespitleri okuma ve sayma
