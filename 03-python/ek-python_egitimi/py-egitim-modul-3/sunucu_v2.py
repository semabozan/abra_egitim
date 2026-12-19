"""
Kitap_listele işlemini çalıştıralım. projenin geneli zaten bu işlemleri çalıştırmaya dayalı.
"""


import json
import zmq

context = zmq.Context()
socket = context.socket(zmq.REP) #context ortamını hazırladık haliyle burda bir adres de olmalı. bu adres de hazırlanan ortamda bulunmalı. 
#bu yuzden nokta kullanarak socket alt birimine gitttik ve buraya sen reply edeceksin diyerek görevini tanımladık.
socket.bind("tcp://127.0.0.1:5556") # aynı adres olması onemli degil terminaller aynı anda calışmazsa sıkıntı yok.

#SUNUCU HAZIR ADRES BELLİ. görevleri ve işlemleri yazacagız.

#while içinde mesajı alalım loads edelim ve içini okuyup if boyle ise sunu yap diyerek işlemleri tanımlayalım.

while True: # sunucunun kapanmadan diğer gelen isteklere de cevap vermseini saglar
    # metni almak için önce adrese gitmesi gerekir o yüzden socket. diyerek o adrese bi gidek
    gelen_metin = socket.recv_string() #dosyayı aldık 

    try:

        istek = json.loads(gelen_metin) #dosyayı cevirdik.
        #load ederken dışta json.loads oluyor. önce içteki parantezler çalışıp dosyayı cekiyor sonra onu python sözlüğüne çeviriyoruz.
        #istek = json.loads(socket.recv_string()) gibi

        if istek.get("islem") == "selam": 
            yanit = {"basarili": True, "mesaj": "Sunucudan merhaba!"}

        elif istek.get("islem") == "kitap_listele":
            #json dosyasını load ile okuyup istemciye listeler ve gonderir.
            with open("test1.json", "r", encoding="utf-8") as f:
                veri = json.load(f)
                kitap_adlari = [kitap.get("ad", "İsimsiz") for kitap in veri.get("kitaplar",[])] #kitap değişkeni her kitabın sözlüğünü dolaşıyor.
                #veri.getkitaplar direk jsondaki kitaplar sozlugunun bilgilerini aldı her bir kitabın kendi sözlüğüne kitap değişkenini geçici olarak atadı
                yanit = {"basarili": True, "kitap_adlari3": kitap_adlari} #burdaki kitap_adları yeni bir sözlük sadece adların olduğu

        else: 
            yanit = {"basarili": False, "mesaj": "Bilinmeyen İşlem"} 

    except FileNotFoundError:
        # print yazmıyoruz cunku print sadece sunucu ekranına yazdırır. istemciye cevap gondermez.
        yanit = {"basarili": False, "mesaj": "Hata: Belirtilen dosya bulunamadı"} #*** SÖZLÜK İSTEMCİYE GONDERİLECEK YANITI HAZIRLAR BU YUZDEN PRİNTTEN ZİYADE BUNU KULLANMAN ÖNEMLİ.

#exit kullanmadık yoksa program direkt kapanırdı ve istemci cevapsız klaabilirdi.

    socket.send_string(json.dumps(yanit, ensure_ascii=False)) 

    #dosyayı alıp sonra stringe cevirirsin. 
    #gonderirken de once strimge cevirip sonra gonderrirsin. işlemler iç parantezden başladıgı için sendli komutlar bir içerde bir dışarda yazılır kafan karışmasın.



#NOT
# sadece json.load kullnarak dosyayı açamazsın with open kullnaman gerek mutlka. s li olanlar dosyalar sadece dosyalar arası aktarımlarda kullnalıyor.

#NOT2 ÖNEMLİ
# while bloğunun dışına try alırsak hata sonucu dongu kırılıp program calışmayı aksatabilri.sunucu dongu bitince sonraki
#istekleri işlemez. recv_string hataalrı için de ayrı try blokları oluşturabiliriz. mesaj işleme hatasından farklı bir durumdur.

#HER KİTABIN KENDİ SÖZLÜĞÜNÜN İÇİNDEN AD BİLGİSİNİ ÇEKİP LİSTELEMEK İÇİN FOR DONGUSU KULLNIAIRIZ

# exceptler try ile aynı hizada olmalı. alttaki else de önemli eğer tam exceptin altına gelirse ona ait bir koşul gibi algılanır.

#anahtarları degiştirdin ama hata varsa sunucu erken başladıysa eski kodu kullanıyor olabilir.