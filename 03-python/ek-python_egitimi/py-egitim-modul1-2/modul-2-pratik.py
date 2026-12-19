"""
DUMP İLE DUMPS ARASINDAKİ FARK

dump dosyayı direkt acık dosyaya yazar
dumps ise zeromq gibi yerlerde daha cok kullanılır. ikisinin de gorevi aynı sadece cıktıyı nereye gonderdikleri farklıdır.

loads metinden okurken, LOAD ise direkt dosyadan okur. json.loads(metin) , json.load(dosya)

"""

import json

istek = {
    "islem" : "kitap_ekle",
    "kitap" : {
        "ad" : "Kürk Mantolu Madonna",
        "yazar" : "Sabahattin Ali",
        "ISBN" : "0000",
        "toplam" : "3",
        "mevcut" : "2",
        "okuyucuda" : "1"

    }
} # python kütüphanesi olarak oluşturduk.

giden_islem = json.dumps(istek, ensure_ascii= False) #json metnine donusturdum ve degişkene atadım
print(type(giden_islem)) # ekranda str yazdı 

#sözlüğü geri açıp bi alan okuyalım : ornegin kitabın ismini ekrana yazdıralım 
gelen_cevap = json.loads(giden_islem) 
print(gelen_cevap["kitap"]["ad"]) # iç içe sozluklerde her anahtar için ayrı köşeli parantez kullanmak lazım. type error verir.
#artık sozlugun içine girip adı okuyor.


#KİTAPLARLA İLGİLİ BİLGİLERİ BİR JSON DOSYSAINDA TUTACAGIZ.
#-Eger verileri py dosyasına yazarsan program kapnaınca veriler gider bu yuzden json dosyasına yazıyoruz.

#sunucu calışırken bu dosyayı okur ve elindeki guncel listeyi o dosyadan alır. her işlemde doyayı gunceller ve kaydeder. 

#jsonu oluşturup kitap ekleyelim.


#mevcut veriyi oku 
try:
    with open("ornek.json","r", encoding="utf-8") as f:
        veri = json.load(f)
except FileNotFoundError:
    veri = {"kitaplar":[], "odunc_kayitlari":[]} #jsonun içindeki guncelleme yapacgımız verileri bir değişkene bagladık daha kkolay olması adına
    #yeni kitap ekleyecegimizde bu bilgileri guncellleyecegimiz için direkt veri degişkenini cagıracagız.

    #yeni kitabın bilgilerini oluşturup direkt bilgi paketi gibi ekleyecegiz.
yeni_kitap = {
    "ad" : "Donusum",
    "yazar" : "Franz Kafka",
    "ISBN" : "0001",
    "toplam" : "4",
    "mevcut" : "4"
}

veri["kitaplar"].append(yeni_kitap) #kitabı bilgileriyle braber listeye eklemiş oldk. ama bunu python uzerinde yaptık
#bir de bunu json metnine donusturup karsıda da guncellememiz gerekiyor.

with open("ornek.json", "w", encoding="utf-8") as file:
    json.dump(veri, file, indent=4,ensure_ascii=False) #düzenli şekilde karşı tarafta guncellemiş olduk.


    #BURAYA KADAR FRANZ KAFKAYI KİTAPLAR LİSTESİNE EKLEDİK. OK