#İSTEMCİ
"""
tanımlamamları yaptıktan sonra bi istek atmalısın bir de gelen yanıtı gostermelisin.

"""
import json 
import zmq

context = zmq.Context() #zeromq baglantıları için bir çalışma ortamı olışturur. sketlerin çalışabilmesi için temel ortam . sonra kullanırken kolya olsun diye bir degişkene bagldık.
#amaç tek bir motor oluşturp soketleri onun üzerinden yönetebilmektir.
socket = context.socket(zmq.REQ) #iletişim kanalı açıyor request ile istek gonderir ve yanıtı bekler.
socket.connect("tcp://127.0.0.1:5555") #adrese baglar. 127li olan aynı bilgisayar oldugunu ifade ediyordu 5li olansa porttur. bu porttaki sunucuya bizi baglar.

istek = {"islem": "selam"} #buraya elif yazarsak ne olur ve elif ne işe yarar???
#ELİF sunucuya yeni bir iş kuralı eklmek için kullanırız.
socket.send_string(json.dumps(istek, ensure_ascii=False)) #sendstring metni sunucuya gönderir

gelen_yanit = json.loads(socket.recv_string()) #recv_stringden gelen mesajı yukluyoruz.
print("Sunucu cevabı: ", gelen_yanit)


#ONEMLİ :
#İSTEMCİDE SOCKET.CONNECT KULLAN , SUNCU DA SOCKET.BİND KULLANIRSIN.