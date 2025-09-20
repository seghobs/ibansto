# 🏦 Flask İBAN Çözümleme Uygulaması

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Theme](https://img.shields.io/badge/Theme-Dark-purple)

Modern, animasyonlu ve dark tema tasarımlı Türkiye İBAN numarası çözümleme uygulaması. 70'ten fazla Türk bankasını destekler.

## 📸 Ekran Görüntüleri

🌙 **Dark Theme Interface**
- Modern gradient arkaplan
- Glassmorphism kartlar
- Smooth animasyonlar
- Responsive tasarım

## ✨ Demo

```
http://localhost:5000
```

## 🎯 Özellikler

- ✅ Türkiye İBAN numaralarını çözümleme
- ✅ 70+ Türk bankasını tanıma
- ✅ AJAX ile sayfa yenileme olmadan işlem
- ✅ Responsive Bootstrap tasarım
- ✅ Hata yönetimi ve özel hata sayfaları
- ✅ Session yönetimi

## 📋 Gereksinimler

- Python 3.8+
- Flask 3.0.0
- pip

## 🚀 Kurulum

### 1. Projeyi klonlayın veya indirin
```bash
cd flask-iban-cozumleme
```

### 2. Virtual environment oluşturun (önerilen)
```bash
python -m venv venv
```

### 3. Virtual environment'ı aktifleştirin

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Gerekli paketleri yükleyin
```bash
pip install -r requirements.txt
```

### 5. Environment değişkenlerini ayarlayın (opsiyonel)
```bash
# .env dosyası oluşturun
cp .env.example .env

# .env dosyasını düzenleyin
```

## 🏃 Çalıştırma

### Development modunda çalıştırma:
```bash
python app.py
```

Uygulama varsayılan olarak `http://localhost:5000` adresinde çalışacaktır.

### Production modunda çalıştırma:

**Linux/Mac:**
```bash
export FLASK_CONFIG=production
export FLASK_APP=app.py
flask run --host=0.0.0.0 --port=5000
```

**Windows PowerShell:**
```powershell
$env:FLASK_CONFIG="production"
$env:FLASK_APP="app.py"
flask run --host=0.0.0.0 --port=5000
```

### Gunicorn ile çalıştırma (Linux/Mac):
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📁 Proje Yapısı

```
flask-iban-cozumleme/
├── app.py                  # Ana Flask uygulaması
├── requirements.txt        # Python bağımlılıkları
├── README.md              # Proje dokümantasyonu
├── .env.example           # Örnek environment dosyası
├── config/
│   ├── __init__.py
│   └── config.py          # Uygulama konfigürasyonu
├── utils/
│   ├── __init__.py
│   └── iban_parser.py     # İBAN çözümleme fonksiyonları
├── templates/
│   ├── index.html         # Ana sayfa
│   └── errors/
│       ├── 404.html       # 404 hata sayfası
│       ├── 500.html       # 500 hata sayfası
│       └── database.html  # Database hata sayfası
└── static/
    └── css/
        └── style.css      # CSS stilleri
```

## 🔧 Konfigürasyon

`config/config.py` dosyasından uygulama ayarlarını değiştirebilirsiniz:

- `SECRET_KEY`: Session güvenliği için gizli anahtar
- `SESSION_TYPE`: Session saklama tipi
- `DATABASE`: Veritabanı ayarları (şu an kullanılmıyor)

## 🛠 Teknolojiler

### Backend
- **Python 3.8+**
- **Flask 3.0.0** - Web framework
- **Flask-Session** - Session yönetimi
- **Werkzeug** - WSGI utility library

### Frontend
- **HTML5 & CSS3**
- **JavaScript (jQuery)**
- **Bootstrap 4.5.2** - UI framework
- **Font Awesome 6.4.0** - İkonlar
- **SweetAlert2** - Modern alert kutuları
- **Google Fonts (Inter)** - Typography

### Design
- **Dark Theme** - Modern dark gradient tema
- **Glassmorphism** - Cam efekti kartlar
- **CSS Animations** - Smooth geçişler
- **Responsive Design** - Tüm cihazlarda uyumlu

## 📚 API Kullanımı

### İBAN Çözümleme Endpoint'i

**URL:** `/` (POST)

**Request:**
```json
{
    "iban": "TR330006100519786457841326"
}
```

**Response (Başarılı):**
```json
{
    "bank_name": "Türkiye İş Bankası A.Ş.",
    "bank_code": "0064",
    "account_number": "519786457841326",
    "iban": "TR33 0006 1005 1978 6457 8413 26"
}
```

**Response (Hatalı):**
```json
{
    "error": "Geçersiz İBAN uzunluğu. Türkiye için İBAN 26 haneli olmalıdır."
}
```

## 🛡️ Güvenlik

- Session cookie'ler HttpOnly ve SameSite=Strict olarak ayarlanmıştır
- Production modunda SESSION_COOKIE_SECURE=True kullanın (HTTPS gerekli)
- SECRET_KEY'i production'da güçlü ve gizli tutun

## 🤝 Katkıda Bulunma

Pull request'ler kabul edilir. Büyük değişiklikler için lütfen önce bir issue açın.

## 📄 Lisans

Bu proje açık kaynaklıdır ve ücretsiz kullanıma açıktır.

## 🔄 PHP'den Flask'a Dönüşüm Notları

Bu proje orijinal PHP MVC yapısından Flask'a dönüştürülmüştür:
- PHP Controller'lar → Flask route'lar
- PHP View'lar → Jinja2 template'ler
- .htaccess URL yönlendirmeleri → Flask URL routing
- PHP Session → Flask-Session

## 🐛 Bilinen Sorunlar

- Mod-97 İBAN doğrulaması henüz implement edilmemiştir
- Veritabanı bağlantısı aktif değildir (gelecekte eklenebilir)

## 📞 İletişim

Sorularınız veya önerileriniz için issue açabilirsiniz.