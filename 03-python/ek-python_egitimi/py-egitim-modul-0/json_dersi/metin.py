"""
Elimizde jsond dosyası yoksa veri metin şeklinde dururyorsa (zeroMQ da böyle olacak)

json.dumps ve json.loads kullanılır.

"""

import json

# pythondan jsona stringe dönüştürerek aktaralım.

sozluk = {"Birlesim": [1,2,3,4], "mesaj": "tamam"} #içinde liste veya sayı olan bir python sözlüğü
# Birlesim ismi aslında jsona gittiği zaman onu temsil etcek sözlüğün adı.

metin_halinde = json.dumps(sozluk, ensure_ascii= False)
print(type(metin_halinde)) #clss: str

#json string halinden pythona çevirme
geri_gelen = json.loads(metin_halinde)
print(type(geri_gelen["Birlesim"]))
print(geri_gelen["mesaj"]) #geri_gelen içindeki mesaj anahtarının ne oldugunu yazdırıyor. tamam yazmalı