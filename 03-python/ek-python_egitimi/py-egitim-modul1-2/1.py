"""
Proje-2 Ozeti

-3 dosyamız olacak 
    snucu.py, istemci.py ve bir veri dosyasi olan ornek.json

1-IKI AYRI UYGULAMA
istemci(arayüz) ve sunucu(arka plan) ayri terminallerden çalıstırlacak.


2-ZERO MQ HABERLESMESİ
Sunucu, istemci modunda belirli bir port uzerinden haberlesecek. REP VE REQ

3-JSON
istemci her isetgi jsona cevirerek gonderecek, sunucu da islem sonucunu json olarak geri dondurecek

4-VERI YONETIMI(ornek.json)
kitaplar ve odunc kayitlari burada tutulacak 

ok

5- 5 TEMEL ISLEM (ARAYUZ + SUNUCU MANTIGI)
    listeleme
    arama(kitap adi ve yazara gore filtreleme)
    ekleme(kontrolleri yapip dosyaya kaydetme)
    odunc alma
    iade etme

6-PYQT5 MASAUSTU ARAYUZU
    arayuz buton vb tasarimi


sunucuda işlemleri tanımla arayuzde işlemlere uzanan fonksiyonları butonlara bagla bu kadar


**kitap ekle 
    -zorunlu alanlar dolu mu
    -adet pozitif mi
    -aynı isbn varsa adeti arttır
    -yoksa ekler ve json.dump ile kaydeder


    


**odunc al 
    -ekle ve odunc alda zaten ısbn ad gibi kısımlar gelecek ssunucu bunları kontrol etsin ona göre mesaj dönsün
    -isbn ile kitabı bulsun 0 ise mevcut değil desin.
    -uygunsa adet degerini bir azaltsın degişiklikleri guncellesin 
-gelen istekten ad ve kisi degerlerini al, boşsa hata döndür
-jsonu oku kitap adı ile eşleşen sonuç var mı
-kitap yoksa veya adet <= 0 ise hata döndür
-kitap varsa adet değerini 1 azalt.
-odunc kayitları listesine bu kitabı ekle 
-jsona yaz ve basari yanıtı dondur.





**iade et
    -kontroller
    -iade satırı false mı bakar
    -true ise hata mesajı verir. 
    -false ise onu bulur true yapar.
    -kaydeder

-istemciden gelen girdileri al ve temzile 
-istemcinin girmesi gereken zorunlu alanları kontrol et - ad ve kisi ve isbn bossa hata ver.
-jsonu oku
-onde odunc kayıtlarının verilerini çek 
-sonra kitabı ısbn ile odunc_kayitlarinda ara
-kitap isbnsi


----- odunc alınan kitaplar listesini de oluştur ki kimde ne kitap var gorelim.
bu da odunc kayıtlarını listelesin 



not : kontrol edecegimiz gelen bilgileri degilkenlere hep atıyoruz ki o bilgiye kısaca erişelim    
"""