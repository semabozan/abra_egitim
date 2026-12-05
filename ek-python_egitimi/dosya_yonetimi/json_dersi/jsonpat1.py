"""

jsonda anahtarlar ve metin değerler çift tırnak içine yazılır.

jsonda set yani küme yoktur işlemleri pythonda yapıp daha sonra jsona kaydederken tekrar listeye çevireceğiz.
jsonda set yoksa da liste [...] ve sözlük {...} vardır.

json deneme girdisinde listeye verdiğimiz ad string olduğundan tırnak içine almalıyız


JSON DOSYASINDAN VERİ OKUMA-jsondaki dosyayı python programına almak için...
-burada with open as file ve json.load(dosya) kullanırız. ilki json dosyasını açar okur ve kapatır.
ikincisi json dosyasındaki veriyi python programına alır. -verileri sözlük veya liste yapısına dönüştürür.

NOTT: json adında dosya olusturursan ve json kütüphanesini import edersen hata verir. çünkü önce senin var olan dosyanı açmaya çalışır. 
"""

import json 

with open("de1de.json", "r", encoding="utf-8") as deneme: #dosya adını da tırnakla girmelisin!!!!!!
    veri = json.load(deneme) #json dosyasındaki veriyi python programına alır. veriler liste ya da sözlüğe dönüştü.
    
    #print(veri)
    #print(veri["sayilar_1"]) #jsondaki sayilar_1 anahtarına karşılık gelen değeri yazdırır. HATIRLA : TIRNAK İÇİNDEKİ ŞEYLER YA STRİNG YA DA ANAHTARLARDI BU YÜZDEN BUDA BİR ANAHTARA DENK GELMİŞ OLDU.
    #print(veri["sayilar_2"])

kume1 = set(veri["sayilar_1"]) # burada artık listeyi kümeye çevirmiş olduk.
kume2 = set(veri["sayilar_2"])

print(kume1, "ve", kume2) # türleri farklı olduğu için + yazpmıyoruz. + ile birleştirseydin type error alırdınnn
print(type(kume1))

#-------------------------------------------------------------




#F5 HATA VERİYOR AMA TERMİNALDE KENDİM ÇALIŞTIRDIĞIMDA ÇALIŞIYOR.