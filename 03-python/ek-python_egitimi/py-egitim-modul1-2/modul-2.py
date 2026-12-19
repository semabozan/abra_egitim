"""
json.dumps(veri,ensure=n false)
veri içine dict veya list yazarız ve bunu JSON FORMATINDA BİR METNE CEVİRİR. ZeroMQ ile mesaj gonderirken bunu kulanırız.
yani veriyi str olarak paketlemiş oluyoruz.

sunucu istemcinin girdiği isteklerin işlemlerini yapar aslında.
kitabı eklerme işini ödünç alma vb. ve durumu göre de bir sonuç doner.
ekleme basarılı yada stok dolu gib.

istemci gişeye gelen müşteridir.kullanıcı butona basar jsonu gonderiri ve cevabı bekler.

her syei sunucudan ister ve gelen cevabı ekranda gosterir.

req mesajı gosteren ve cevabı alandır.

rep de arkada işlemleri yapan sunucu.

---
2. projede istemci ve sunucu birbirine json gondreip alır. (str) olarak


"""
import json 

#İstemci tarafında kitap eklensin (kitap_ekle isteği oluşturuluyor.) # PYTHON SÖZLÜĞÜ
istemci_istegi = {
    "islem" : "kitap_ekle",
    "kitap" : {
        "isbn" : "00000000000",
        "ad" :"Donusum",
        "toplam" : "4",
        "mevcut_adet" : "4"
    }
}

#agdan ZeroMQdan gondermek için JSON METNİNE cevririyoruz.

giden_mesaj = json.dumps(istemci_istegi, ensure_ascii= False) #ensure asc : rukce karakterlerin anlamsız işaretlere donusmesşni engeller.
print("Giden mesaj tipi: ",type(giden_mesaj))

#SUNUCU TARAFINDA - gelen mesajı tekrar python sozlugune cevir.
gelen_istek = json.loads(giden_mesaj) #burda sadece cevirdi yazdırmadı.
print("Gelen işlem adı: ", gelen_istek["islem"])

#SUNUCU TARAFINDA ornek.json dosyasını okuyup guncelleyelim.
ornek_veri = {
    "kitaplar" : [],
    "odunc_kayitlari" :[]
}

#yeni kitabı listeye ekleyelim.
gelen_istek["kitap"]["mevcut_adet"] = gelen_istek["kitap"]["toplam"]
ornek_veri["kitaplar"].append(gelen_istek["kitap"])

#guncel veriyi ornek json dosyasına yazalım.




