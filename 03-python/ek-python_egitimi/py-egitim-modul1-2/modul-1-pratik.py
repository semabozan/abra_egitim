"""
Ogrenci sınıfı olusturup ad ve not girecegiz daha sonra da sınıfın içindeki metot ile 
bilgileri girilen ogrenci kalmıs mı gecmiş mi buna bakacagız. 
farklı iki ogrenci adı girerek nesneler olusturacagız.

"""

class Ogrenci:
    def __init__(self, ad, not_ortalamasi): #baslangıc fonksiyonunu tanımlarken def yazıp sonra olustur. 
        self.ad = ad
        self.not_ort = not_ortalamasi

    def durum_analizi(self):
        if self.not_ort >= 50:
            return (f"{self.ad} : Geçti :)")
        return (f"{self.ad} : Kaldı :(")   #f metni oluşturur ama print demezsen bu ekrana yazdırılmaz oylece kalır. 

    # return degeri metottan dondurur boylece bu cıktıyı baska yerlerde de kullanabiliriz.
    #eger return donmeseydik bu cıktı baska yerde kullanılamazdı. ve NONE DONERDİ



ogrenci_1 = Ogrenci("Sema", 90) #ismi tırnakla yazmlaısın string cunku
ogrenci_2 = Ogrenci("Ece", 85)
ogrenci_3 = Ogrenci("Ada", 40)

#toplu durması için bunları bir listeye alalım

ogrenciler = [ogrenci_1, ogrenci_2, ogrenci_3]


#sadece ogrenciler listesini cagirirsak bize orenci 1,2 diye bu degiskenleri sıralar oysa bizim metotları yazmamız gerekiyordu.
#bunun için direkt metotları listelemek lazım. onların metodunu da cagırmak gerekiyordu yani.
#obur turlu sadece temsilini yazdırır.

#onun yerine listedeki tum elemanları sırayla tarayan ve metodu calıstıran bir degisken yazalım for dongusuyle.

for ogrenci in  ogrenciler:
   print(ogrenci.durum_analizi())


   #KISACA
   #return hesaplama ve veri tasıma gibi durumlarda kullanılır. print ise o an kullanıcıya göstermek için kullanılır. ikisi beraber de kullanılabilir.

   #ONEMLİ 
   # return kendinden sonra gelenin ne dondurdugunu de yazdırıyor. print ekrana durumu yazar fakat 
   # ama print deger olarak none dondurur. returnun onunde none kalmıs olur ve en alttaki print calıstıgında
   # returnun onundeki bu none degerini yazdırmıs olur. *** return kendinde none degegrini tutmus oldu aslında

