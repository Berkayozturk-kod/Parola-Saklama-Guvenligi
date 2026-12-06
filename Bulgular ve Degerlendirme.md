# Bulgular ve Değerlendirme

## 1. Düz Hash Bulguları

Aynı parola her zaman aynı SHA-256 hash değerini üretir. Bu durum aynı parolaların tespit edilmesini kolaylaştırır.

## 2. Tuzlu Hash Bulguları

Her parola için farklı rastgele salt kullanıldığında aynı parolalar farklı hash değerleri üretir.

## 3. Sınırlılıklar

- Salt, zayıf parolaları güçlü hale getirmez.
- Salt, tek başına brute-force saldırılarını engellemez.
- Tuzlu SHA-256, parola saklamak için ideal değildir.
- Scrypt ve Argon2id gibi yöntemler daha uygundur.

## 4. En Az İki Çıkarım

1. Tuz kullanımı, aynı parolanın farklı hash değerlerine sahip olmasını sağlar.
2. Parola saklama işleminde yalnızca hash almak yeterli değildir; parola türetme algoritması kullanılmalıdır.
3. Rastgele salt her parola için ayrı üretilmelidir.
