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
def test_password_length():
    sayi = 100
    password = generate_password(sayi)
    assert len(password) == sayi

def test_password_uniqueness():
    sayi = 100
    password1 = generate_password(sayi)
    password2 = generate_password(sayi)
    assert password1 != password2

def test_zero():
    password = generate_password(0)

    assert password == ""
def test_negative_length():
    try:
        generate_password(-1)
        assert False, "Negative length should raise an exception"
    except ValueError:
        pass  # Beklenen durum, ValueError fırlatılmalı

def test_non_integer_length():
    try:
        generate_password("ten")
        assert False, "Non-integer length should raise an exception"
    except TypeError:
        pass  # Beklenen durum, TypeError fırlatılmalı

def test_non_integer_length_float():
        try:
            generate_password(10.5)
            assert False, "Non-integer length should raise an exception"
        except TypeError:
            pass  # Beklenen durum, TypeError fırlatılmalı
    
def test_non_integer_length_none():
        try:
            generate_password(None)
            assert False, "Non-integer length should raise an exception"
        except TypeError:
            pass  # Beklenen durum, TypeError fırlatılmalı
def test_non_integer_length_list():
        try:
            generate_password([10])
            assert False, "Non-integer length should raise an exception"
        except TypeError:
            pass  # Beklenen durum, TypeError fırlatılmalı
def test_non_integer_length_dict():
        try:
            generate_password({"length": 10})
            assert False, "Non-integer length should raise an exception"
        except TypeError:
            pass  # Beklenen durum, TypeError fırlatılmalı

def test_non_integer_length_tuple():  
        try:
            generate_password((10,))
            assert False, "Non-integer length should raise an exception"
        except TypeError:
            pass  # Beklenen durum, TypeError fırlatılmalı

def test_zero_length():
    password = generate_password(0)
    assert password == ""

def test_large_length():
    large_length = 10000
    password = generate_password(large_length)
    assert len(password) == large_length

def test_special_characters():
    password = generate_password(100)
    special_characters = string.punctuation
    assert any(char in special_characters for char in password), "Password should contain at least one special character"

def test_numeric_characters():
    password = generate_password(100)
    numeric_characters = string.digits
    assert any(char in numeric_characters for char in password), "Password should contain at least one numeric character"

def test_uppercase_characters():
    password = generate_password(100)
    uppercase_characters = string.ascii_uppercase
    assert any(char in uppercase_characters for char in password), "Password should contain at least one uppercase character"

def test_lowercase_characters():
    password = generate_password(100)
    lowercase_characters = string.ascii_lowercase
    assert any(char in lowercase_characters for char in password), "Password should contain at least one lowercase character"

def test_password_uniqueness_multiple():
    passwords = set()
    for _ in range(100):
        password = generate_password(100)
        assert password not in passwords, "Generated password should be unique"
        passwords.add(password)

def test_password_length_edge_cases():
    for length in [1, 2, 3, 4, 5]:
        password = generate_password(length)
        assert len(password) == length, f"Password length should be {length}"