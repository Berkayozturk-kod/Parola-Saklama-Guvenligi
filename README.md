# Parola-Saklama-Guvenligi:Plaintext(Düz metin),Düz Hash ve Tuzlu Hash
Sentetik Parolalarda , düz hash ve tuzlu hash (salt hash) yaklaşımlarını Python'ın  "hashlib" modülü  ile karşılaştıran parola güvenliği saklama çalışması.
##Kullanılan Araçlar
 -Dil/Modül:Python,"hashlib"
 -Veri:Sentetik parolalar
##Güvenli Saklama Şeması
1.Kullanıcı parolası kayıt sırasında "sectets.token_hex(16)"ile üretilen benzersiz ve rastgele bir "salt"değeriyle eşleştirir.
2."salt"ve parola birleştirilerek hash hesaplanır.
3.Doğrulama sırasında gelen parola,saklanan "salt" ile tekrar hashlenir ve sabit zamanlı karşılaştırma ile kontrol edilir.
