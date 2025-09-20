"""
Flask İBAN Çözümleme Uygulaması
PHP projesinin Flask'a dönüştürülmüş versiyonu
"""

import os
from flask import Flask, render_template, request, jsonify, session
from flask_session import Session
from werkzeug.exceptions import HTTPException
from config import config
from utils import parse_iban

# Flask uygulamasını oluştur
app = Flask(__name__)

# Konfigürasyonu yükle
config_name = os.environ.get('FLASK_CONFIG', 'default')
app.config.from_object(config[config_name])

# Session'ı başlat
Session(app)


# Ana sayfa route'u
@app.route('/')
@app.route('/main')
def index():
    """Ana sayfa görünümü"""
    return render_template('index.html')


# İBAN çözümleme API endpoint'i
@app.route('/', methods=['POST'])
@app.route('/main', methods=['POST'])
def parse_iban_api():
    """İBAN çözümleme POST isteği"""
    try:
        # Form veya JSON verisi al
        if request.is_json:
            data = request.get_json()
            iban = data.get('iban')
        else:
            iban = request.form.get('iban')
        
        # İBAN kontrolü
        if not iban:
            return jsonify({'error': 'IBAN numarası girilmemiş.'}), 400
        
        # İBAN'ı çözümle
        result = parse_iban(iban)
        
        # Hata varsa HTTP 400 ile döndür
        if 'error' in result:
            return jsonify(result), 400
        
        # Başarılı sonucu döndür
        return jsonify(result), 200
        
    except Exception as e:
        app.logger.error(f"İBAN çözümleme hatası: {str(e)}")
        return jsonify({'error': 'Bir hata oluştu. Lütfen daha sonra tekrar deneyin.'}), 500


# 404 Hata handler
@app.errorhandler(404)
def not_found(error):
    """404 hata sayfası"""
    if request.path.startswith('/api'):
        return jsonify({'error': 'Endpoint bulunamadı'}), 404
    return render_template('errors/404.html'), 404


# 500 Hata handler
@app.errorhandler(500)
def internal_error(error):
    """500 hata sayfası"""
    app.logger.error(f"Internal Server Error: {error}")
    if request.path.startswith('/api'):
        return jsonify({'error': 'Sunucu hatası oluştu'}), 500
    return render_template('errors/500.html', 
                         error_message=str(error),
                         error_file='',
                         error_line='',
                         error_trace=[]), 500


# Genel exception handler
@app.errorhandler(Exception)
def handle_exception(e):
    """Genel hata yakalayıcı"""
    # HTTP hatalarını ayrı işle
    if isinstance(e, HTTPException):
        return e
    
    # Diğer hatalar için 500 döndür
    app.logger.error(f"Unhandled Exception: {e}")
    if request.path.startswith('/api'):
        return jsonify({'error': 'Beklenmeyen bir hata oluştu'}), 500
    
    return render_template('errors/500.html',
                         error_message=str(e),
                         error_file=e.__traceback__.tb_frame.f_code.co_filename if e.__traceback__ else '',
                         error_line=e.__traceback__.tb_lineno if e.__traceback__ else '',
                         error_trace=[]), 500


# Database hata sayfası (gelecekte kullanılabilir)
@app.route('/error/database')
def database_error():
    """Veritabanı hata sayfası"""
    return render_template('errors/database.html'), 500


# Favicon route (404 hatasını önlemek için)
@app.route('/favicon.ico')
def favicon():
    """Favicon için boş response"""
    return '', 204


if __name__ == '__main__':
    # Development server
    app.run(debug=True, host='0.0.0.0', port=5000)