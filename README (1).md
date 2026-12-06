# 🔐 Parola Saklama Güvenliği

**Plaintext (Düz Metin), Düz Hash ve Tuzlu Hash (Salted Hash)
Karşılaştırması**

## 📌 Proje Hakkında

Bu proje, sentetik parolalar kullanarak düz hash ve tuzlu hash (Salted
Hash) yaklaşımlarını karşılaştıran bir parola güvenliği çalışmasıdır.

Çalışmada Python programlama dilinin `hashlib` modülü kullanılarak
farklı parola saklama yöntemleri incelenmektedir.

## 🎯 Projenin Amaçları

1.  Düz hash kavramını açıklamak.
2.  Tuzlu hash (Salted Hash) kavramını açıklamak.
3.  Düz hash ve tuzlu hash yöntemlerinin sonuçlarını karşılaştırmak.
4.  Güvenli parola saklama şeması oluşturmak.

## 📚 Temel Kavramlar

### 1. Plaintext (Düz Metin)

Parolanın herhangi bir şifreleme veya hash işlemine tabi tutulmadan,
doğrudan okunabilir şekilde saklanmasıdır.

### 2. Hash

Bir veriyi sabit uzunlukta bir özete dönüştüren matematiksel işlemdir.
Hash işlemi sonucunda elde edilen değer, orijinal verinin özeti
niteliğindedir.

### 3. Düz Hash (Plain Hash)

Bir parolanın herhangi bir Salt (tuz) eklenmeden doğrudan hash
algoritmasından geçirilmesiyle elde edilen hash değeridir.

### 4. Tuzlu Hash (Salted Hash)

Parolaya ek güvenlik sağlamak amacıyla rastgele veriler (Salt) eklenerek
hash işleminin uygulanmasıdır. Her parola için farklı bir Salt
kullanılması, aynı parolanın farklı hash değerleri üretmesini sağlar.

## 🛠️ Kullanılan Araçlar

  Araç                 Açıklama
  -------------------- -----------------------------------
  Python               Programlama dili
  hashlib              Hash işlemleri için Python modülü
  Sentetik Parolalar   Test verileri

## 📊 Beklenen Sonuç

Tuz kullanılması, aynı parolanın farklı hash değerleri üretmesini
sağlar.

Bu çalışma sonucunda düz hash ve tuzlu hash yöntemleri arasındaki
farkların gözlemlenmesi ve tuz kullanımının parola saklama güvenliğine
katkısının anlaşılması beklenmektedir.

## 🔒 Güvenli Parola Saklama

Güvenli parola saklama sürecinde:

1.  Kullanıcı parolası alınır.
2.  Rastgele bir Salt oluşturulur.
3.  Parola ve Salt birlikte hash işlemine tabi tutulur.
4.  Elde edilen Salt ve hash değeri saklanır.
5.  Kullanıcı giriş yaptığında parola doğrulaması yapılır.

## ⚠️ Güvenlik Notu

Bu projede gerçek kullanıcı parolaları yerine yalnızca sentetik
parolalar kullanılmaktadır.

Gerçek sistemlerde parola saklamak için SHA-256 gibi genel amaçlı hash
algoritmaları tek başına kullanılmamalı; Argon2id, scrypt veya PBKDF2
gibi parola türetme algoritmaları tercih edilmelidir.

## 👨‍💻 Proje Türü

Eğitim ve araştırma amaçlı parola güvenliği çalışması.
