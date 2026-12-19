"""Write modu 
        *Dosya yoksa bile o konumda oluşturulur.
        *Dosya varsa içeriği silinir ve yeni içerik yazılır.

        *Dosya boş bir şekilde tekrar oluşturuluyor. ekleme yapılmıyor yani.

"""
file = open("log3.txt", "w", encoding="utf-8") # dosya açılır ve f değişkenine atanır.

file.write("Sema Bozan\n") 

file.close() # dosya kapatılır ve artık dosya ile ilgili işlem yapamazsın.

with open("log3.txt", "w", encoding="utf-8") as file: # dosya açılır ve f değişkenine atanır.
    file.write("Sema Bozan\n") 
    file.write("Python Eğitimi\n") 
    file.write("Dosya Yönetimi\n") 
    # hepsini alt alta yazdırır.

with open("log3.txt", "r", encoding="utf-8") as file:
    file.read()

    ## hem print hem de read r modunda çalışır. ama print dosya moduna bağlı değildir. print ile dosya açıp okuma işlemi yapabiliriz. ama read ile dosya açıp okuma işlemi yapamayız. çünkü read dosya moduna bağlıdır. r modunda çalışır. w modunda çalışmaz.


with open("log3.txt", "r", encoding="utf-8") as file:
    for i in file:
        print(i, end="") #dosyadaki tüm satırları sırayla yazdırır. her satırın sonunda \n olduğu için alt alta yazdırır.

