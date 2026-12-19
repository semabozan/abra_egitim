with open("log.txt", encoding="utf-8") as log: #manuel şekilde sürekli close yapmaya gerek kalmaz.
    #log buralarda dosya adı değil python içinde dosyayı kullanacağımız değişkenin adı 
    print(log.read(10)) #ilk 10 karakteri okur.
    print(log.tell()) #cursorun konumunu verir. 0 dan başlar ve dosya boyutuna kadar gider.
    print(log.read())
    print(log.tell()) #cursorun konumunu verir. 0 dan başlar ve dosya boyutuna kadar gider.

    #konumunu vermesi sıfırdan başlayıp dosya boyutuna kadar gitmesi olaylarını ayrı satırlara yazarak ilerler

# çıktılardan 10--- tell hangi karakterler okunmussa onu soyler ilk 10 karakter mi okunmuş 10 yazar
# utf-8 gibi kodlamalarda deger karakter sayısıyla birebir örtüşmeyebilir. çünkü bazı karakterler 2 byte yer kaplar. bu yüzden cursor konumu karakter sayısı ile birebir örtüşmeyebilir.
# tell geri dönülebilecek bir konum verir. seek ile de o konuma geri dönebiliriz. seek ile cursoru başa alabiliriz. seek(0) ile başa alırız. seek(10) ile 10. karaktere gideriz. seek(-10,2) ile sondan 10 karakter geri gideriz. seek(0,2) ile sona gideriz. seek(0,1) ile bulunduğu konumdan 0 karakter ileri gideriz. seek(10,1) ile bulunduğu konumdan 10 karakter ileri gideriz.


with open("log.txt", encoding="utf-8") as log:
    for i in log:
        print(i, end="") #dosyadaki tüm satırları sırayla yazdırır. her satırın sonunda \n olduğu için alt alta yazdırır.
        #boşluk bırakmadan satırları yazdırdı, printin varsayılan bir satır sonu daha ekleme olayı var onu kaldırıyor.


# hata denetlenmesi için
try:
    with open("log2.txt", encoding="utf-8") as log:
        for i in log:
            print(i, end="")
except FileNotFoundError:
    print("\nDosya bulunamadı.")



