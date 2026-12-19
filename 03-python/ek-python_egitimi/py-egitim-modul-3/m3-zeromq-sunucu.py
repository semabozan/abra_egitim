"""
ZeroMQ

REP sunucu belli bir porta baglanır(bind) ,
gelen mesajı alır (recv_string)
işler ve mutlaka bir cevap gonderir. (send_string)

REQ istemci 
sunucuya baglanır (connnect)
bir mesaj gonderir (send_string)
cevabı bekler (recv_string) -- ykarıda da vardı
NOT : req tarafında arka arkaya iki send yapılamaz. her gonderimden sonra bir recv gelir.

buralardaki context recvstring gibi ifadeler küyüphaneye ait ifadelerdir.

------ Jsonu okuyup guncelleyen SUNUCUDUR.
Alttaki çalışmada iki dosyanın zeromq baglantısını test ettiğimizden json cagırmıyoruz. normalde burda okunacaktı yani .

SUNUCU TUM İŞLEMLERİ YAPAR. ARAYUZ SADECE KULLANICININ İSTEGİNİ ALIR İLETİR SUNUCUNUN DA CEVABINI GOSTERİR.

"""

#SUNUCU OLSUN 

import json
import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555") #sunucunun beklediği adrestir. gelen istekleri buradan yakalar. zero burdan aprotokol adres port formatı bekledigi için rastgele yazınca hata veriyor.

print("Sunucu dinlenmede...")

while True:
    gelen_metin = socket.recv_string() # mesajı alır 
    istek = json.loads(gelen_metin) # py a cevirir. tek satırda yazsan da bi farkı yok. sadecec ayrı yazarsan gelen ham metni inceleme acısından kolaylık saglar.

    if istek.get("islem") == "selam":
        yanit = {"basarili": True, "mesaj": "Sunucudan merhaba!"}
    else:
        yanit = {"basarili": False, "mesaj": "Bilinmeyen İŞlem"}

    #oluşturdgumuz yanıtı dumps ile stringe cevirecegiz. 

    socket.send_string(json.dumps(yanit, ensure_ascii=False))


 
"""
İKİ DOSYANIN KONUSMASI İÇİN TERMİNALDE İKİSİNİN DE AÇIK OLMASI GEREKİYOR.

-- Elif sunucuya yeni işlemler tanımlammaızı saglar. 
if istek.get("islem") == "selam" selamlaşma cevabı verir.
elif istek.get("islem") == "kitap_listele" : ornek json içindeki kitapları okuyup gonderir.

kitap ekle, odunc al gibi diger işlemleri de elifle alt alta ekleyecegiz.
else ise en snda bu sıraladıgımı seylerin hicbiri olmazsa bilinmeyen işlem demek için kalır. yani if elif ve else seklinde kalmsında bir sorun yok. 


"""