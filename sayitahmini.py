import random
sayi=(random.randint(1,100))
print(sayi)
while True:
tahmin=int(input("sayıyı tahmin et:"))
i=0
    i+=1
    if tahmin<sayi:
        print("100'den küçük daha büyük bir sayı giriniz.")
    elif tahmin>sayi:
        print("1'den büyük daha küçük bir sayı giriniz")
    else:
        print("Tebrikler,sayıyı buldunuz!")
        print(i,"denemede buldunuz.")