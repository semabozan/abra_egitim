# Dosya açanak ve oluşturmak için open() fonksiyonu kullanılır.
#default olarak okuma modu açıktır


""" 
Kullanımı           : open()dosya_adı, dosya_erişimi_modu
dosya_erişimi_modu  :  dosyaya hangi amaçla eriştiğimizi belirtir
"r" okuma modu      : okuma modu. bu konumda dosya olamlı
seek                : cursor konumu
"""

f = open("log.txt", encoding="utf-8") # dosya açılır ve f değişkenine atanır. 
#encoding utf-8 yaz ki türkçe karakterler de okunabilsin. yoksa türkçe karakterler bozuk çıkar.


print(f.read())#okuduğu şeyleri yazdırır.
print(f.read()) # 2. kez okuduğunda boş döner çünkü cursor en sona gitmiştir. 
                #ve dosyada okunacak başka bir şey kalmamıştır

#terminalden de doya açıp okuma işlemi yapabiliriz.
#Bunun için python3 yazıp sonra open fonksiyonu ile başlar ve bunun kaybolmaması için bir
#f referansına baglarız. daha sonra f.read() ile dosyayı okuruz.

#dosya okundu ve cursor belli bir yere geldiyse ve 
#biz yeni bir şeyler eklersek dosyaya ve tekrar read yaparsak o zaman
#cursor kaldıgı yerden okumaya devam eder buraya kadar ilk 2 satır okunmussa ve biz 3. yü eklersek read diyince 3. satır okunur.

# f.seek(0) #cursoru başa alır ve tekrar read yaparsak baştan okur.
# f.readline() dersen sadece bir satır okur ve her okuttugunda sırayla diğer satırlara geçer

#f.readlines() #dosyadaki tüm satırları bir listeye atar ve döndürür. ama cursorun devamından gidiyor yani hepsini almasını istiyorsan başa dönmen lazım
#*** üstteki komut zaten tüm satırları bir listeye atamış oldu yani biz de bu listeye bir isim verebiliriz.

#f.closed dersen bunun bool degerini döndürür.
#f.close() dersen dosyayı kapatır ve artık dosya ile ilgili işlem yapamazsın.


###### Tekrar açmadan devam edemesin.
# f = open demen gerekir


#######################################################################
# tüm bu yukarıdakilerle dosay okuma işlemi yapılabilir ama close işlemini vb kendin her seferinde yazmak zorunda olursn
# bunun yerine with open() as f: şeklinde yazarsak dosya ile işimiz bittiğinde otomatik olarak close() işlemi yapılır.

