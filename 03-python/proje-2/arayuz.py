import json
import zmq
import sys
from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class KutuphanePenceresi(QWidget): #qwidget yazmasaydık açılan pencere özelliği olmazdı. 

    def __init__(self):
        super().__init__() #Bursaı ana widget olan qwidget sınıfının kurulumunu başlatır. pencereye ait temel özellikler hazırlanır.
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(450,350)

        #ZeroMQ REQ bağlantısı (istemci) burdan istekler oluşacak çünkü
        self.context = zmq.Context() #self nesneler oluşturmamızı saglıyor. aslında self.context bir değişkendir ama sınıfın nesnesi konumundadır.
        self.socket = self.context.socket(zmq.REQ)
        self.socket.connect("tcp://127.0.0.1:5556")

        #Arayuz elemanları
        duzen = QVBoxLayout() #ARAYUZ ELEMANLARINI YUKARDAN ASAGI DİZER flutterdaki column görevini görür
        self.listele_butonu = QPushButton("Kitapları Listele")
        self.listele_butonu.clicked.connect(self.kitaplari_getir) # connect bir olayı fonksiyonla iliştirir. bu fonksiyonu da def ile sınıfa ait olacak şekilde yazacagım
        duzen.addWidget(self.listele_butonu) # butonu duzen layoutuna ekledi
        self.liste_kutusu = QListWidget() # liste şeklinde info verecek kutu
        duzen.addWidget(self.liste_kutusu) # kutuyu da yine duzene ekledik.


        #ARAMA KUTUSU
        arama_duzeni = QHBoxLayout()
        self.arama_kutusu = QLineEdit()
        self.arama_kutusu.setPlaceholderText("Kitap adı veya yazar girin...")

        self.ara_butonu = QPushButton("Ara")
        self.ara_butonu.clicked.connect(self.kitap_ara) #fonksiyon baglandı

        arama_duzeni.addWidget(self.arama_kutusu)
        arama_duzeni.addWidget(self.ara_butonu)
        duzen.addLayout(arama_duzeni) #Rowu Column ile sarmalamak gibi




        #ODUNC BUTONU 
        odunc_duzeni = QHBoxLayout()
        self.odunc_kitap_ad = QLineEdit() #eger burdaki parantezin içine plceholderin içindekini yazsaydık bu ilk başlangıç degeri olurdu
        self.odunc_kitap_ad.setPlaceholderText("Ödünç alınacak kitap adı..")
        self.odunc_alan_kisi = QLineEdit()
        self.odunc_alan_kisi.setPlaceholderText("Ödünç alacak kişi")
        
        self.odunc_al_butonu = QPushButton("Ödünç al")
        self.odunc_al_butonu.clicked.connect(self.odunc_al)

        odunc_duzeni.addWidget(self.odunc_kitap_ad)
        odunc_duzeni.addWidget(self.odunc_alan_kisi)
        odunc_duzeni.addWidget(self.odunc_al_butonu)
        duzen.addLayout(odunc_duzeni)




        #İADE ETME
        iade_duzeni = QHBoxLayout()
        self.iade_kitap_adi = QLineEdit()
        self.iade_kisi_adi = QLineEdit()
        self.iade_kitap_adi.setPlaceholderText("İade edilecek kitap adı girin")
        self.iade_kisi_adi.setPlaceholderText("İade edecek kişininn adı")

        self.iade_butonu = QPushButton("İade Et")
        self.iade_butonu.clicked.connect(self.iade_et)

        iade_duzeni.addWidget(self.iade_kitap_adi)
        iade_duzeni.addWidget(self.iade_kisi_adi)
        iade_duzeni.addWidget(self.iade_butonu)
        duzen.addLayout(iade_duzeni)



    #EKLE BUTONU
        ekle_duzeni = QHBoxLayout()
        self.kitap_adi = QLineEdit()
        self.kitap_adi.setPlaceholderText("Kitap adını girin")
        self.kitap_isbn = QLineEdit()
        self.kitap_isbn.setPlaceholderText("Kitap isbn girin")
        self.kitap_yazar = QLineEdit()
        self.kitap_yazar.setPlaceholderText("Kitap yazarını girin")
        self.kitap_mevcut = QLineEdit()
        self.kitap_mevcut.setPlaceholderText("Mevcut kitap sayısını girin")
        self.ekle_butonu = QPushButton("Ekle")
        self.ekle_butonu.clicked.connect(self.kitap_ekle)

        ekle_duzeni.addWidget(self.kitap_adi)
        ekle_duzeni.addWidget(self.kitap_yazar)
        ekle_duzeni.addWidget(self.kitap_isbn)
        ekle_duzeni.addWidget(self.kitap_mevcut)
        ekle_duzeni.addWidget(self.ekle_butonu)
        duzen.addLayout(ekle_duzeni)


    #ODUNC KAYITLARI BUTONU 
        self.odunc_liste_butonu = QPushButton("Ödünç Listesini Görüntüle")
        self.odunc_liste_butonu.clicked.connect(self.odunc_listele)
        duzen.addWidget(self.odunc_liste_butonu)

        self.setLayout(duzen) #DİKEY DUZENİ PENCEREYE UYGULAR




    #ODUNC LİSTELE
    def odunc_listele(self):
        istek = {"islem": "odunc_listele", }
        self.socket.send_json(istek)
        yanit = self.socket.recv_json()

        self.liste_kutusu.clear()
        if not yanit.get("basarili",False):
            self.liste_kutusu.addItem("Kayıtlar Alınamadı.")
            return

        kayitlar = yanit.get("kayitlar", [])
        if not kayitlar:
            self.liste_kutusu.addItem("Ödünç kaydı bulunamadı.")
            return
        for k in kayitlar:
            ad = k.get("ad","")
            yazar = k.get("yazar","")
            isbn = k.get("isbn","")
            kisi = k.get("kisi","")
            durum = "İade edildi" if k.get("iade_edildi_mi",False) else "Ödünçte"
            self.liste_kutusu.addItem(f"{ad} (ISBN: {isbn})- Kişi: {kisi} [{durum}]")
            





    #EKLE METODU
    def kitap_ekle(self):
        ad = self.kitap_adi.text()
        yazar = self.kitap_yazar.text()
        isbn = self.kitap_isbn.text()
        mevcut = self.kitap_mevcut.text()

        if not ad or not yazar or not isbn or not mevcut:
            self.liste_kutusu.addItem("ISBN, kitap adı, yazar ve sayı girilmesi zorunludur.")
            return
        istek = {
            "islem": "kitap_ekle",
            "ad" : ad,
            "yazar": yazar,
            "isbn": isbn,
            "adet": mevcut        
        }
        self.socket.send_json(istek)
        yanit = self.socket.recv_json()

        mesaj = yanit.get("mesaj", "İşlem tamamlandı.")
        self.liste_kutusu.clear()
        self.liste_kutusu.addItem(mesaj)

    #İADE ETME METODU
    def iade_et(self):
        kitap_adi = self.iade_kitap_adi.text().strip()
        kisi = self.iade_kisi_adi.text().strip()

        if not kitap_adi or not kisi:
            self.liste_kutusu.addItem("İade için kişi ve kitap adı zorunludur.")
            return

        istek = {"islem": "iade_et", "kisi": kisi, "ad": kitap_adi}
        self.socket.send_json(istek)
        yanit = self.socket.recv_json()

        mesaj = yanit.get("mesaj", "İşlem tamamlandı.")
        self.liste_kutusu.addItem(mesaj)

        if yanit.get("basarili", False):
            self.iade_kisi_adi.clear()
            self.iade_kitap_adi.clear()








    #ODUNC ALMA METODU 
    def odunc_al(self):
        ad = self.odunc_kitap_ad.text().strip()
        kisi = self.odunc_alan_kisi.text().strip()

        if not ad or not kisi: # sonuçlar liste kutusunda göründüğü için orayı temziliyoruz yeni bir şey degil.
            self.liste_kutusu.clear()
            self.liste_kutusu.addItem("Kitap adı ve kişi adı zorunlu")
            return
        istek = {"islem": "odunc_al", "ad": ad, "kisi": kisi}
        self.socket.send_json(istek)
        yanit = json.loads(self.socket.recv_string()) #recv_json da olabilirdi.
        self.liste_kutusu.addItem(
            f"[Ödünç] {yanit.get('mesaj', 'İşlem tamamlandı.')}"
        )

        if yanit.get("basarili", False):
            self.odunc_alan_kisi.clear()
            self.odunc_kitap_ad.clear()





    #ARAMA METODU 
    def kitap_ara(self): #self fonksiyon dışındaki metotlarda da bu değşkenleri kullnamamızı saglıyor.
        metin = self.arama_kutusu.text().strip()
        if not metin :
            self.liste_kutusu.clear() 
            self.liste_kutusu.addItem("Lütfen bir arama ifadesi giriniz.")
            return
        istek = {"islem": "kitap_ara", "aranan": metin}
        self.socket.send_json(istek)
        yanit = self.socket.recv_json() #dumps işlemi arka pplanda otomatik yapılır. elle de jsona dönüştürebilirdik.

        self.liste_kutusu.clear()
        if not yanit.get("basarili", False):
            self.liste_kutusu.addItem(yanit.get("mesaj", "Arama başarısız."))
            return
            #return sonuçların tekrar işlenmesini yada basarısız sonuçlarla devam edlmesini engelliyor.

        kitaplar = yanit.get("kitaplar",[])
        if not kitaplar:
            self.liste_kutusu.addItem("Eşleşen kitap bulunamadı.")
            return

        for k in kitaplar:
            satir = f"{k.get('ad','')} - {k.get('yazar', '')} (ISBN : {k.get('isbn','')} , Mevcut : {k.get('mevcut', 0)})"
            self.liste_kutusu.addItem(satir)






    #LİSTELEME FONKSİYONU
    #sunucuya istek gondermek için bu sınıfın altında bir fonksiyon tanımlayacağız 
    def kitaplari_getir(self):
        #suncuya istek atalım
        istek = {"islem": "kitaplari_listele"}
        self.socket.send_string(json.dumps(istek, ensure_ascii=False))

    #sunucunun cevabını alalım 
    #yanıtı alırken zaten adresteyiz direkt loads edelim 

        yanit = json.loads(self.socket.recv_string())

        if yanit.get("basarili"):
            self.liste_kutusu.clear() # onceki listeyi temizler
            for kitap in yanit.get("kitaplar",[]):
                satir = (
                    f"{kitap.get('ad', 'İsimsiz')} | Yazar:"
                    f"{kitap.get('yazar', '-')} | Mevcut:"
                    f"{kitap.get('mevcut', '0')}"
                )
                self.liste_kutusu.addItem(satir)
        else:
            QMessageBox.warning(self, "Hata", yanit.get("mesaj", "Bir sorun oluştu"),)

if __name__ == "__main__": #****
    app = QApplication(sys.argv)
    pencere = KutuphanePenceresi()
    pencere.show()
    sys.exit(app.exec_())




    #NOT METOT bir sınıfa aittir ve nesne üzerinden çagrılır. fonksiyon ise bagımsız şekilde cagrılabılır.
    # kullanıcıya hata mesajı donmek için de kutuyu temzilemek lazım