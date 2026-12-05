"""
JSON DOSYASINDAN VERİ YAZMA ---- json.dump, set -> list dönüşümü ve türkçe karakterler.

set jsona yazılmaz çünkü json.dump onu tanımaz.

w ile ühedef json dosyasının üzerine yazarız eger yoksa da yeniden oluşturur.
indent=4 jsonun alt alta girintili ve okunaklı görünmesini sağlar.
ensure_ascii=False türkçe karakterlerin bozulmadan yazılmasını sağlar.
*************************
birleşim |
kesişim &
fark -


"""

import json 
kume1 = {1, 2, 3, 4, 5}
kume2 = {4, 5, 6, 7, 8}

birlesim = kume1 | kume2
kesisim = kume1 & kume2
fark1 = kume1 - kume2
fark2 = kume2 - kume1

cikti = {
    "birlesim": sorted(list(birlesim)), #jsona set yazamayacağımız için listeye çevirdik. sorted ile de küçükten büyüğe sıraladık.
    "kesisim": sorted(list(kesisim)),
    "1in 2den farki" : sorted(list(fark1)),
    "2nin 1den farki": sorted(fark2) #sorted kullandıgında list kullanmana gerek kalmaz. 
    # zaten hem elemanları düzenne koyar hem de list haline getirir.
}

with open("cikti.json", "w", encoding="utf-8") as ciktidosya:
    json.dump(cikti, ciktidosya, indent=4, ensure_ascii=False) #json.dump ile veriyi json dosyasına yazdırırız.

    #dosya nesnesinin atandığı değişken ciktidosya
    #ilk yazdıgımız cikti iste yazdıracağımız veridir.