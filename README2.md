# Project Feedback Analyzer

Project Feedback Analyzer, müşteri yorumlarını Google Gemini ile analiz eden, sonuçları Streamlit arayüzünde gösteren ve SQLite veritabanına kaydedebilen bir Python uygulamasıdır.

Uygulama iki katmandan oluşur:

- **FastAPI API:** Yorumları Gemini modeline gönderir ve JSON formatında pozitiflik etiketi, puan ve tema döndürür.
- **Streamlit arayüzü:** Birden fazla yorumu gönderir, özet istatistikler üretir ve analizleri SQLite içinde saklar.

## Özellikler

- Birden fazla müşteri yorumunu satır satır analiz etme
- Duygu sınıflandırması: `positive`, `negative` veya `neutral`
- 1–5 arası ürün veya hizmet puanı
- Ana konu/theme bilgisi
- Ortalama puan ve pozitif yorum oranı
- En sık geçen tema özeti
- SQLite üzerinde geçmiş analizleri görüntüleme ve kaydetme
- FastAPI üzerinden JSON API

## Teknolojiler

- Python 3.12+
- FastAPI
- Streamlit
- Google Gemini (`google-genai`)
- Pydantic
- SQLite
- Requests
- python-dotenv

## Proje Dosyaları

```text
.
|-- api.py         # Gemini destekli FastAPI analiz servisi
|-- main_2.py      # Streamlit kullanıcı arayüzü
|-- database.py    # SQLite tablo ve veri işlemleri
|-- feedback.db    # SQLite veritabanı
|-- pyproject.toml
|-- requirements.txt
`-- README.md
```

## Gereksinimler

- Python 3.12 veya üzeri
- Google Gemini API anahtarı

## Kurulum

### 1. Projeyi klonlayın

```bash
git clone <repository-url>
cd "Project Feedback Analyzer"
```

### 2. Sanal ortam oluşturup etkinleştirin

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows (Command Prompt):

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Bağımlılıkları yükleyin

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Alternatif olarak, proje bağımlılıklarını `pyproject.toml` üzerinden kurmak da mümkündür:

```powershell
pip install .
```

## Ortam Değişkenleri

Proje kökünde `.env` dosyası oluşturun ve Gemini API anahtarını ekleyin:

```env
GEMINI_API_KEY=your_gemini_api_key
```

API anahtarını kaynak koduna eklemeyin veya sürüm kontrolüne göndermeyin.

## Çalıştırma

Uygulama iki ayrı terminalde çalıştırılmalıdır.

### Terminal 1: FastAPI

```powershell
uvicorn api:app --reload
```

API varsayılan olarak `http://127.0.0.1:8000` adresinde çalışır.

### Terminal 2: Streamlit

`main_2.py` içindeki API adresini yerel FastAPI sunucusuna ayarlayın:

```python
API = "http://127.0.0.1:8000/analyze"
```

Ardından Streamlit uygulamasını başlatın:

```powershell
streamlit run main_2.py
```

Arayüz varsayılan olarak `http://localhost:8501` adresinde açılır.

## API Kullanımı

### Analiz endpoint'i

```http
POST /analyze
Content-Type: application/json
```

İstek gövdesi:

```json
{
  "text": "Teslimat çok hızlıydı ve paketleme mükemmeldi."
}
```

API uygulaması Pydantic şeması olarak şu alanları tanımlar:

```json
{
  "label": "positive",
  "score": 5,
  "themes": "delivery"
}
```

Örnek `curl` isteği:

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"Teslimat çok hızlıydı ve paketleme mükemmeldi.\"}"
```

FastAPI interaktif belgelerine şu adreslerden ulaşabilirsiniz:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Veritabanı

Uygulama proje kökündeki `feedback.db` dosyasını kullanır ve ilk çalıştırmada şu tabloyu oluşturur:

| Kolon | Tip |
|---|---|
| id | INTEGER |
| review | TEXT |
| label | TEXT |
| score | INTEGER |
| theme | TEXT |

SQLite veritabanını incelemek için:

```powershell
python -c "from database import init_db, load_historical; init_db(); print(load_historical())"
```

## Entegrasyon Notları

Mevcut kaynak dosyalarında `api.py` Pydantic modelinde alan adı `themes` iken `main_2.py` API cevabındaki `theme` alanını beklemektedir. Streamlit uygulamasının kararlı çalışması için API şeması ve arayüzün aynı alan adını kullanması gerekir:

- API cevabı `theme` kullanılıyorsa `Analysis` sınıfındaki alan adı `theme` olmalıdır.
- API cevabı `themes` kullanılıyorsa `main_2.py` içindeki `data["theme"]` erişimi `data["themes"]` olarak güncellenmelidir.

`main_2.py` içindeki pozitif yorum hesabı da gerçekte `label == "positive"` ölçütünü kullanmalıdır; mevcut kod puanı string `"positive"` ile karşılaştırmaktadır.

## Güvenlik

- Gemini API anahtarını `.env` dosyasında tutun.
- `.env`, sanal ortam klasörleri ve yerel çıktılar için `.gitignore` kullanın.
- Üretim ortamında API endpoint'i için CORS ve kimlik doğrulama ekleyin.
- FastAPI uygulamasını hata ayıklama modunu kapatarak dışa açın.

## Lisans

Bu proje için henüz lisans belirlenmemiştir. Açık kaynak olarak yayımlanmadan önce uygun bir lisans dosyası ekleyin.
