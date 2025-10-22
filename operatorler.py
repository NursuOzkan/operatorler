#MANTIK OPERATÖRLERİ
print(3==3 and 6==6)           #her iki işlemi sağlıyorsa true,herhangi birini sağlamıyorsa false verir.
print(3==7 or 6==6)            #şartlardan en az birini sağlıyorsa true verir.
print(not 8==3)                #verilen ifadeyi tersine çevirir.(true ise false,false ise true verir)

#ATAMA OPERATÖRLERİ
sayi=8
sayi+=5
print(sayi)
print(sayi**2)
#KARŞILAŞTIRMA OPERATÖRLERİ
#==:eşit
#!=:eşit değil
#<:kucuktur
#>:büyüktür
#=<:küçük veya eşit
#>=:büyük veya eşit
print(4!=5)


#İŞLEM ÖNCELİĞİ
#öncelik sırası:parantez-üs-işaret(+/-)-çarpma,bölme-toplama,çıkarma
print(3+5*2)
print((3+5)**2)
print(3+5/1+2)

#işem önceliğine göre önce üs sonra sonra işaret
print(-3**2)
print((-3)**2)