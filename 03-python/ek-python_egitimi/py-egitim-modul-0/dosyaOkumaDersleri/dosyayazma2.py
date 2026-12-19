""" 
a modu dosyaya ekleme yapmayı sağlar yoksa oluşturur. (append modu) 

r+ modu hem okuma hem de yazma yapmayı sağlar. (read and write modu) dosya konumda yoksa hata verir. (r modu da böyle)

"""

with open("dosya.txt", "a", encoding="utf-8") as file:
    file.write("1. satir\n")