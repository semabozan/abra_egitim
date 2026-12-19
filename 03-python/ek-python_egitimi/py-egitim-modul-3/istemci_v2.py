import json 
import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://127.0.0.1:5556") #İSTEMCİDE SOCKET CONNECT KULLANMALISIN.

istek = {"islem": "kitap_listele"} # sonuçta dosyalar kendi aralarında haberlesikren sözlükleri kullanıyorşar
socket.send_string(json.dumps(istek)) #socket yazmayı unutma adresimizi belliyor cunku yoksa nasıl send_string yapacan

#e gelen istegi de okuman lazım
gelen_yanit = json.loads(socket.recv_string()) # parantez içine yanit diye yazmıyoruz cunku zaten bu fonksiyon karsıdan gelen her seyi direkt yukler
#bizim geleni aldıktan sonra mesajı ayıklammaız daha mnatıklı olur. bu yuzden bu aşamada mesaj içeriği verilmez.

print(gelen_yanit["kitap_adlari3"])

#basarili true false durumunu istemci tarafında kullanıcıya bildirim atarken kullnaırız. if gelenyanit true ise listele fasle ise hata bildirimi ver gibi
