import json 
import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5556")

while True:
    gelen = json.loads(socket.recv_string()) 
    islem = gelen.get("islem")




#LİSTELE
    if islem == "kitaplari_listele":
        with open("ornek.json", "r", encoding="utf-8") as f:
            veri = json.load(f)
        yanit = {"basarili": True, "kitaplar": veri.get("kitaplar", [])} #anahtar varsa yazar yoksa da null dondurmmek için boş liste koyar sona





#ARAMA  
    elif islem == "kitap_ara":
        aranan = gelen.get("aranan", "").strip().lower() # strip aramanın başındaki ve sonundaki boşlukları temizlr lower ile aranan kelimeleri küçültüyoruz ki upcase lere takılmayalım.
        with open("ornek.json", "r", encoding="utf-8") as f:
            veri = json.load(f)
            bulunanlar =[]
            for kitap in veri.get("kitaplar",[]):
                ad = str(kitap.get("ad", "")).lower()
                yazar = str(kitap.get("yazar", "")).lower()
                if aranan in ad or aranan in yazar:
                    bulunanlar.append(kitap)
        yanit = {"basarili": True, "kitaplar": bulunanlar}     #true aramanın hatasız çalıştığını gösterir.       
            #eğer hata varsa zaten true kısmına gelmeyecegi için hep true calışmıs gibi olmaz.






#EKLEME
    elif islem == "kitap_ekle":
        ad = str(gelen.get("ad","")).strip()
        isbn = str(gelen.get("isbn", "")).strip()
        yazar = str(gelen.get("yazar", "")).strip() # gelen get dediğimiz için kullanıcıdan gelen boşluklar çıkarılmamıs varsa eger
        
        try:
            adet = int(str(gelen.get("adet","")).strip())
        except (TypeError, ValueError):
            yanit = {"basarili": False, "mesaj": "Tüm alanları geçerli girin."}
        
        else:
            if not ad or not isbn or not yazar or adet <= 0:
                yanit = {"basarili": False, "mesaj": "Tüm alanları geçerli girin."}
            else:
                with open("ornek.json", "r", encoding="utf-8") as f:
                    veri = json.load(f)
                    kitaplar = veri.setdefault("kitaplar",[]) # veri sözlüğünde kitaplar var mı diye emin olur varsa direkt onun değerini alır.
                    mevcut_kitap = next((k for k in kitaplar if k.get("isbn") == isbn), None) #next ise isbn ile eşleşen kitap arar. 

                if mevcut_kitap: #burda none donseydi koşul yanlış kabul edilirdi.
                    mevcut_kitap["mevcut"] = int(mevcut_kitap.get("mevcut",0)) + adet #listede varsa adedi arttırır
                else:
                    kitaplar.append(
                        {"isbn": isbn, "ad": ad, "yazar": yazar, "mevcut": adet}
                    )    #listede yoksa ekler.

                with open("ornek.json","w",encoding="utf-8") as f:
                    json.dump(veri, f, indent=4, ensure_ascii=False)

                yanit = {"basarili": True, "mesaj": "Kitap Kaydedildi."}




            


#ODUNC (bir kitap alınabilsin.)
    elif islem == "odunc_al":
        ad = str(gelen.get("ad","")).strip()
        isbn = str(gelen.get("isbn","")).strip() # get metoda erişmek için [] ise anahtarın değerini almak için.
        kisi = str(gelen.get("kisi","")).strip()

        if not ad or not kisi:
            yanit ={"basarili": False, "mesaj": "Kitap ve kişi adı zorunlu."}
        else:
            with open("ornek.json", "r", encoding="utf-8") as f:
                veri = json.load(f)

                kitaplar = veri.get("kitaplar",[]) # [] append kullnamana olanak tanır. boş listede dolaşmak gibi
                mevcut_kitap = next((k for k in kitaplar if k.get("ad","").lower() == ad.lower()),None)
                adet = int(mevcut_kitap.get("mevcut",0)) if mevcut_kitap else 0 
                #kontrol

                #kayitlar ve zaten ödünçte mi kontrolü
                kayitlar = veri.setdefault("odunc_kayitlari", [])
                isbn = mevcut_kitap.get("isbn", isbn) if mevcut_kitap else isbn
                ad = mevcut_kitap.get("ad", ad) if mevcut_kitap else ad
                zaten_oduncte = any (
                    not k.get("iade_edildi_mi", False)
                    and str(k.get("kisi", "")).strip().lower() == kisi.lower()
                    and (
                        str(k.get("isbn","")).strip() == str(isbn).strip() 
                        or str(k.get("ad","")).strip().lower() == ad.lower()
                        )
                    for k in kayitlar
                )
            

                if not mevcut_kitap or adet <= 0 : #tek eşittir kullanırsan atama olarak algılar hata verir.
                    yanit = { "basarili": False, "mesaj": "Kİtap stokta yok veya bulunamadı."}
                elif zaten_oduncte:
                    yanit = {"basarili": False, "mesaj": "Bu kitap zaten sizde ödünçte."}
                else:
                    mevcut_kitap["mevcut"] = adet - 1
                    #odunc kayıtlarını guncelleyelim 
                    kayitlar = veri.setdefault("odunc_kayitlari", [])
                    kayitlar.append({"isbn": isbn, "kisi": kisi, "iade_edildi_mi": False, "ad": ad})

                    with open("ornek.json", "w", encoding="utf-8") as f:
                        json.dump(veri,f,indent=4, ensure_ascii=False)
                    yanit = {"basarili": True, "mesaj": "Kitap ödünç verildi."}
                    
                        




#İADE ET

    elif islem == "iade_et":
        ad = str(gelen.get("ad", "")).strip()
        isbn = str(gelen.get("isbn", "")).strip()
        kisi = str(gelen.get("kisi", "")).strip()

        if not kisi or not (isbn or ad):
            yanit = {"basarili": False, "mesaj": "Kişi ve kitap bilgisi zorunlu."}
        else:
            with open("ornek.json", "r", encoding="utf-8") as f:
                veri = json.load(f)

            kitaplar = veri.get("kitaplar", [])
            kayitlar = veri.get("odunc_kayitlari", [])

            if isbn:
                iade_kaydi = next(
                    (
                        k for k in kayitlar
                        if not k.get("iade_edildi_mi", False)
                        and str(k.get("kisi", "")).strip().lower() == kisi.lower()
                        and str(k.get("isbn", "")).strip() == isbn
                    ),
                    None,
                )
            else:
                iade_kaydi = next(
                    (
                        k for k in kayitlar
                        if not k.get("iade_edildi_mi", False)
                        and str(k.get("kisi", "")).strip().lower() == kisi.lower()
                        and str(k.get("ad", "")).strip().lower() == ad.lower()
                    ),
                    None,
                )

            if not iade_kaydi:
                yanit = {"basarili": False, "mesaj": "Aktif ödünç kaydı bulunamadı."}
            else:
                kitap_isbn = str(iade_kaydi.get("isbn", "")).strip()
                kitap_ad = str(iade_kaydi.get("ad", "")).strip()
                kitap = next(
                    (
                        k for k in kitaplar
                        if str(k.get("isbn", "")).strip() == kitap_isbn
                    ),
                    None,
                )
                if not kitap:
                    kitap = next(
                        (
                            k for k in kitaplar
                            if str(k.get("ad", "")).strip().lower() == kitap_ad.lower()
                        ),
                        None,
                    )

                if not kitap:
                    yanit = {"basarili": False, "mesaj": "Kitap kaydı bulunamadı."}
                else:
                    kitap["mevcut"] = int(kitap.get("mevcut", 0)) + 1
                    iade_kaydi["iade_edildi_mi"] = True

                    with open("ornek.json", "w", encoding="utf-8") as f:
                        json.dump(veri, f, indent=4, ensure_ascii=False)

                    yanit = {"basarili": True, "mesaj": "Kitap iade edildi."}

#ODUNC LİSTESİ GROUNTULEME
    elif islem == "odunc_listele":
        with open("ornek.json", "r", encoding="utf-8") as f:
            veri = json.load(f)
        kayitlar = veri.get("odunc_kayitlari", [])
        yanit = {"basarili": True, "kayitlar": kayitlar}


    else:
        yanit = {"basarili": False, "mesaj":"Bilinmeyen işlem"}

    socket.send_string(json.dumps(yanit, ensure_ascii=False))