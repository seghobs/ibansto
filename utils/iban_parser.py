"""
IBAN Parser Module
Türkiye İBAN numaralarını çözümler ve banka bilgilerini döndürür.
"""

def get_bank_name(bank_code):
    """Banka kodundan banka adını döndürür."""
    banks = {
        '001': 'Türkiye Cumhuriyet Merkez Bankası A.Ş.',
        '004': 'İller Bankası',
        '010': 'Türkiye Cumhuriyeti Ziraat Bankası A.Ş.',
        '012': 'Türkiye Halk Bankası A.Ş.',
        '013': 'Denizbank',
        '014': 'Türkiye Sınai Kalkınma Bankası A.Ş.',
        '015': 'Türkiye Vakıflar Bankası T.A.O.',
        '016': 'Türkiye İhracat Kredi Bankası A.Ş. (Eximbank)',
        '017': 'Türkiye Kalkınma Bankası A.Ş.',
        '029': 'Birleşik Fon Bankası A.Ş. (Bayındırbank A.Ş.)',
        '032': 'Türk Ekonomi Bankası A.Ş.',
        '034': 'Aktif Yatırım Bankası A.Ş.',
        '046': 'Akbank T.A.Ş.',
        '048': 'HSBC Bank A.Ş.',
        '058': 'Sınai Yatırım Bankası A.Ş.',
        '059': 'Şekerbank T.A.Ş.',
        '062': 'Türkiye Garanti Bankası A.Ş.',
        '064': 'Türkiye İş Bankası A.Ş.',
        '067': 'Yapı ve Kredi Bankası A.Ş.',
        '071': 'Fortis Bank (TEB)',
        '087': 'Banca di Roma',
        '088': 'The Royal Bank of Scotland PLC Merkezi Amsterdam İstanbul Merkez Şubesi',
        '091': 'Arap Türk Bankası A.Ş.',
        '092': 'Citibank N.A.',
        '094': 'Bank Mellat',
        '095': 'BCCI',
        '096': 'Turkish Bank A.Ş.',
        '097': 'Habib Bank Limited',
        '098': 'JP Morgan Chase Bank İstanbul Türkiye Şubesi',
        '099': 'Oyak Bank A.Ş. - ING BANK',
        '100': 'Adabank A.Ş.',
        '101': 'Türk Sakura Bank A.Ş.',
        '103': 'Fiba Bank A.Ş.',
        '104': 'IMPEXBANK',
        '106': 'PORTIGON A.G.',
        '107': 'BNP-Ak-Dresdner Bank A.Ş.',
        '108': 'Turkland Bank A.Ş.',
        '109': 'Tekstil Bankası A.Ş.',
        '110': 'Credit Lyonnais',
        '111': 'Finansbank A.Ş.',
        '113': 'Marbank',
        '115': 'Deutsche Bank A.Ş.',
        '116': 'TAİB Yatırım Bank A.Ş.',
        '117': 'Turizm Yatırım ve Ticaret Bank A.Ş.',
        '118': 'Kıbrıs Kredi Bankası',
        '119': 'Birleşik Yatırım',
        '121': 'Standard Chartered Yatırım Bankası Türk A.Ş.',
        '122': 'Societe Generale',
        '123': 'HSBC Bank A.Ş.',
        '124': 'Alternatifbank A.Ş.',
        '125': 'Burganbank A.Ş.',
        '127': 'KentBank',
        '128': 'Park Yatırım Bankası',
        '129': 'Tat Yatırım Bankası A.Ş.',
        '132': 'IMKB Takas ve Saklama Bankası A.Ş.',
        '133': 'ING BANK',
        '134': 'Denizbank A.Ş.',
        '135': 'Anadolubank A.Ş.',
        '136': 'Okan Yatırım Bankası A Ş',
        '137': 'Rabobank Nederland İstanbul Merkez Şubesi',
        '138': 'Diler Yatırım Bankası A.Ş.',
        '139': 'GSD Yatırım Bankası A.Ş.',
        '140': 'Credit Suisse First Boston İstanbul Şubesi',
        '141': 'Nurol Yatırım Bankası A.Ş.',
        '142': 'Bank Pozitif Kredi ve Kalkınma Bankası A.Ş.',
        '144': 'Atlas Yatırım Bankası A.Ş.',
        '145': 'Morgan Guarenty Trust Company',
        '146': 'OdeaBank A.Ş.',
        '147': 'Bank of Tokyo -Mitsubishi UFJ Turkey A.Ş.',
        '148': 'Intesa SanPaolo SPA İtalya-İstanbul Merkez Şubesi',
        '203': 'Al Baraka Türk Katılım Bankası A.Ş.',
        '204': 'Family Finans Kurumu',
        '205': 'Kuveyt Türk Katılım Bankası A.Ş.',
        '206': 'Türkiye Finans Katılım Bankası A.Ş.',
        '208': 'Asya Katılım Bankası A.Ş.',
        '210': 'Vakıf Katılım Bankası A.Ş.',
        '223': 'Al Baraka Türk Katılım Bankası A.Ş.'
    }
    
    return banks.get(bank_code, None)


def parse_iban(iban):
    """
    Türkiye İBAN numarasını çözümler.
    
    Args:
        iban (str): İBAN numarası
        
    Returns:
        dict: Çözümlenmiş İBAN bilgileri veya hata mesajı
    """
    # Boşlukları kaldır ve büyük harfe çevir
    iban = iban.upper().replace(' ', '')
    
    # Uzunluk kontrolü
    if len(iban) != 26:
        return {'error': 'Geçersiz İBAN uzunluğu. Türkiye için İBAN 26 haneli olmalıdır.'}
    
    # Ülke kodu kontrolü
    country_code = iban[0:2]
    check_digits = iban[2:4]
    
    if country_code != 'TR':
        return {'error': 'Desteklenmeyen Ülke Kodu!'}
    
    # Kontrol rakamları sayısal mı?
    if not check_digits.isdigit():
        return {'error': 'Geçersiz kontrol rakamları!'}
    
    # Banka kodu ve hesap numarasını çıkar
    # TR İBAN yapısı: TR + 2 kontrol + 5 sıfır + 3 banka kodu + 16 hesap no
    bank_code = iban[6:9]
    account_number = iban[18:]
    
    # Banka adını bul
    bank_name = get_bank_name(bank_code)
    
    # İBAN'ı formatla (4'erli gruplar halinde)
    formatted_iban = ' '.join([iban[i:i+4] for i in range(0, len(iban), 4)])
    
    return {
        'bank_name': bank_name or 'Bilinmiyor',
        'bank_code': '0' + bank_code,
        'account_number': account_number.lstrip('0'),
        'iban': formatted_iban.strip()
    }


def validate_iban_mod97(iban):
    """
    İBAN'ı Mod-97 algoritması ile doğrular.
    Bu fonksiyon gelecekte eklenebilir.
    
    Args:
        iban (str): İBAN numarası
        
    Returns:
        bool: Geçerli ise True, değilse False
    """
    # TODO: Implement Mod-97 validation
    return True