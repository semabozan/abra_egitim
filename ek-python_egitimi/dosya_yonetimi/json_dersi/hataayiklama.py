"""
BOZUK VEYA EKSİK JSON DURUMLARINDA HATA AYIKLAMA  ---(try-rxcept)

dosya bulunamazsa veya dosya içindeki json bozuksa kullanıcıya daha 
anlaşılır bir hata mesajı vermek için try-except bloğu kullanılır.


NEDEN YAPIYORUZ???
kullanıcıdan veri aldıgımız veya dosya adı oluşttturdugumuz durumlarda dısardan gelen bu 
verilerin tutarlı ve dogru olup olmadıgını kontrol etmek gerekir. 
işte bu yuzden gercek hayatta da try except blogu ile hata ayıklamak oldukça önemlidir.
bu blok bize kodun neden çalışmadıgını daha net bir şekilde anlatır.


NASIL KULLANACAGIZ?

veri okunurken veya jsondan çekilirken herhangi bir noktalama hatası çalışmayı aksatabilir. 
bu yüzden hata çıkma ihtimali en yüksek olan yerler try bloğunun içine alınır.
en son yapılan küme işlemleri için zaten kümeler belirlenmiş olmalı ve burdan sonra try bloğuna geek yok.

"""

import json 

try:
    dosya_adi = input("Json dosya adını giriniz: ").strip() # strip kullanıcı dosya adının başında veya 
    #sonunda boşluk bırakırsa onları temizler. Bunun hata olarak algılanmasını önler.
    with open(dosya_adi, "r", encoding="utf-8") as de: # dosaya_adi değişkenini yazarken tırnak içine almana gerek yok. o isim degil bir değişken dosyanın knedi adı ise bir isimdi.
        veri = json.load(de)

    kume1 = set(veri["sayilar_1"])
    kume2 = set(veri["sayilar_2"])

    #Sayi listelerini çektik bunları kümeye dönüştürdük ve şimdi hata var mı kontrol ediyoruz.
    #ama bunu kontrol ettiğimizi haber vermek adına en başa try yazıyoruz. yani kontrol edecegimiz 
    # şeyi hata bayıklama bloğunun içine aldık.
    #except ile hatayı yakalyıp exit ile sonrlandırıyoruz.



except FileNotFoundError:
    print("Hata: Belirtilen Json dosyası bulunamadı.")
    exit()
except json.JSONDecodeError:
    print("Hata: Json dosaysının formatı bozuk")
    exit()
except KeyError:
    print("Hata: JSON içinde 'sayilar_1' veya 'sayilar_2' anahtarı eksik.")
    exit()

    # buraya geldiysek dosya başarıyla okunmuştur ve kümeler hazır demektir

birlesim = kume1 | kume2
print("Birleşim: ", sorted(birlesim))

