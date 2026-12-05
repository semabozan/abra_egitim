import json
import time

try:
    dosya_adi = input("Json dosyasinin adini giriniz:")

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        veri = json.load(dosya)

    kume1 = set(veri["sayilar_1"]) # vernin icindeki elemandan bahsettigin icin köşeli parantez
    kume2 = set(veri["sayilar_2"])

except FileNotFoundError:
    print("Hata: Belirtilen dosya bulunamadi")
    exit()
except json.JSONDecodeError:
    print("Hata: Belirtilen json dosya formati bozuk.")
    exit()
except KeyError:
    print("Hata: Json dosyasi icinde 'sayilar_1' veya 'sayilar_2' klasoru eksik.")
    exit()

#buradaysak kod okundu kumeler olustu

t1 = time.perf_counter()
birlesim = kume1 | kume2
t1s = time.perf_counter()
tbirlesim = t1s - t1

t2 = time.perf_counter()
kesisim = kume1 & kume2
t2s = time.perf_counter()
tkesisim = t2s -t2

t3 = time.perf_counter()
fark1 = kume1 - kume2
t3s = time.perf_counter()
tfark1 = t3s -t3

t4 = time.perf_counter()
fark2 = kume2 - kume1
t4s = time.perf_counter()
tfark2 = t4s - t4

sonuclar = {
    "birlesim": sorted(birlesim), #listeye dönüştürüldü ve düzenlendi
    "birlesim_suresi": tbirlesim, 
    "kesisim": sorted(kesisim),
    "kesisim_suresi": tkesisim,
    "fark1": sorted(fark1),
    "fark1_suresi": tfark1,
    "fark2": sorted(fark2),
    "fark2_suresi": tfark2
}

#hedef json dosyasını aç ve yazma moduna almayı unutma 
with open("cikti1.json", "w", encoding="utf-8") as de:
    json.dump(sonuclar, de, ensure_ascii=False) # json biçimine serileştirip yazıyor. 
    

