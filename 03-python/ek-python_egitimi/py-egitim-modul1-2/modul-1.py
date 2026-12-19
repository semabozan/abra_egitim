"""
1-class bribirine ait verileri ve o verilerle calisan metotlari tek cati altinda toplar
__init__ siniftan yeni bir nesne uretildiginde otomatik olarak calisan kurucu metottur.

2-self uretilen nesneyi temsil eder. bunun icindeki br degisknei baska bir fonksiyonda kullanmak
istiyorsan self. koyarsin. koymazsan o degisken o fonksiyondan cikmaz.

3-Inheritance: baska sınıfın özelliklerini devralmaktır. mesela pyqt5 ta hazir pencereler olacak 
bunların ozelliklerini kullanacagız. super().__init__() ile ust sınıfın kurulumunu calistiracagiz.


"""

class KitapYonetici:
    def __init__(self, port): #burda fonksiyon tanımladık.
        #bu nesneye ait veriler self ile saklanir.
        self.port = port
        self.kitap_sayisi = 0

    def kitap_ekle_sayaci(self, adet): #giris yoksa sadece self yazarız. 
        self.kitap_sayisi += adet
        return f"Port {self.port} üzerinden {self.kitap_sayisi} kitap işlendi."

yonetici = KitapYonetici(5555)
print(yonetici.kitap_ekle_sayaci(3))

# neden yonetici degiskenine atadık da direkt kitapYonetici sınıfını kullanmadık???
# Cunku yonetici degiskeni aslında tum verileri elinde tutup duzgunce calıstırmak icin gerekli.
#sadece KitapYonetici kullansaydık init fonksiyonu calismadan direkt  asagıdaki fonksiyona gecerdi 
#bu da TypeError a neden olurdu. cunku self.port olusmazdı onu atlamıs oluyor.

#5555 verdigimizde bu aslında direkt port degiskenine ataniyor.

#Kavram ayrımına dikkat
"""
KitapYonetici = sınıf (bu bir kalıptır)

KitapYOnetici(5555) = çağrısıyla olusan yapı bir nesnedir (yani instance)

yonetici ise aslında burada o nesneye ulasmanı saglayan degiskendir. 

sunucu_1 = sunucu_2 dersen aslında ikisi de aynı nesneyi gosteren degiskenler olur.

sunucu_1 = KİtapYonetici(6666)
sunucu_2 = KitapYonetici(7777)
dersen iki ayrı nesne olusur ve bunlara farklı iki değişken aracılığıyla ulaşırsın.

"""
