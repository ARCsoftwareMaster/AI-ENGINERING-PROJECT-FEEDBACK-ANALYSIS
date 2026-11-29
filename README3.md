# Project Feedback Analyzer

Project Feedback Analyzer, Python ile geliştirilmiş terminal sohbet uygulamasıdır. LangGraph ve OpenAI Chat modelini kullanarak kullanıcıdan gelen mesajlara etkileşimli yanıtlar üretir.

## Özellikler

- Terminal üzerinde etkileşimli sohbet
- LangGraph React agent mimarisi
- OpenAI Chat model desteği
- `.env` dosyasından API anahtarını otomatik yükleme
- Streaming biçiminde model yanıtları
- `quit` komutuyla oturumu kapatma

## Teknolojiler

- Python 3.12+
- LangChain
- LangGraph
- OpenAI API
- python-dotenv

## Proje Yapısı

```text
.
|-- main_4.py       # Terminal tabanlı LangGraph sohbet uygulaması
|-- pyproject.toml  # Proje ve bağımlılık tanımları
|-- requirements.txt
`-- README3.md
```

## Gereksinimler

- Python 3.12 veya üzeri
- OpenAI API anahtarı
- İnternet bağlantısı

## Kurulum

### 1. Depoyu klonlayın

```bash
git clone <repository-url>
cd "Project Feedback Analyzer"
```

### 2. Sanal ortam oluşturup etkinleştirin

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Bağımlılıkları yükleyin

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Ortam Değişkenleri

Proje kökünde `.env` dosyası oluşturun:

```env
OPENAI_API_KEY=your_openai_api_key
```

API anahtarını kaynak koduna eklemeyin veya GitHub'a göndermeyin.

## Çalıştırma

```powershell
python main_4.py
```

Örnek oturum:

```text
You: Merhaba

Assistant: Merhaba! Size nasıl yardımcı olabilirim?

You: quit
```

Sohbeti sonlandırmak için `quit` yazın.

## Nasıl Çalışır?

`main_4.py` aşağıdaki bileşenleri kullanır:

1. `load_dotenv()` `.env` dosyasındaki ortam değişkenlerini yükler.
2. `ChatOpenAI(temperature=0)` OpenAI sohbet modelini yapılandırır.
3. `create_react_agent(model, tools)` LangGraph agent'ını oluşturur.
4. Kullanıcı girdisi `HumanMessage` olarak agent'a gönderilir.
5. `agent_executor.stream(...)` model yanıtlarını akış biçiminde terminale yazdırır.

`tools` listesi şu anda boştur. Uygulama araç çağrısı olmadan modelle doğrudan sohbet eder.

## Bağımlılıklar

Gerekli paketleri yüklemek için:

```powershell
pip install langchain langchain-openai langgraph python-dotenv
```

Sanal ortamda kurulu bağımlılıkları kontrol etmek için:

```powershell
python -m pip freeze
```

## Güvenlik

- `.env` dosyasını Git deposuna eklemeyin.
- `.env` ve sanal ortam klasörü için `.gitignore` kullanın.
- API anahtarlarını loglara, ekran görüntülerine veya kaynak koduna yazmayın.
- Üretim kullanımında API bütçesi ve hız sınırı tanımlayın.

## Lisans

Bu proje için henüz lisans seçilmemiştir. GitHub üzerinde açık kaynak olarak yayımlamadan önce uygun bir lisans dosyası ekleyin.