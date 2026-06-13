import string
from password.new_password import generate_password

def test_password_characters():
    """Şifre oluşturulurken yalnızca geçerli karakterlerin kullanıldığını test eder"""
    valid_characters = string.ascii_letters + string.digits + string.punctuation
    password = generate_password(100)  # Daha güvenli bir doğrulama için uzun bir şifre oluşturuluyor
    for char in password:
        assert char in valid_characters

"""
Aşağıda önerilenlerden birini kullanarak başka bir test yazın. Alternatif olarak, kendi testinizi de oluşturabilirsiniz!
Daha fazla test yazabilirseniz harika olur!

1. Şifrenin uzunluğunun belirtilen uzunlukla eşleşip eşleşmediğini test edin  
2. Arka arkaya oluşturulan iki şifrenin farklı olup olmadığını test edin 
"""


def test_len_password():
    sayi = 100
    sifre1 = generate_password(sayi)
    assert sayi == len(sifre1)


def test_generate_password():
    sayi = 100
    sifre1 = generate_password(sayi)
    sifre2 = generate_password(sayi)
    assert sifre2 != sifre1

def test_zero():
    sifre1 = generate_password(0)
    assert sifre1 == ""