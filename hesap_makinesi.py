sayi1 = float(input("Birinci Sayıyı Girin:"))
sayi2 = float(input("İkinci Sayıyı Girin:"))
toplam = sayi1 + sayi2
fark = sayi1 - sayi2
carpi = sayi1 * sayi2
if sayi2 == 0:
    print("Hata! 2. Sayı 0 Olamaz")
    bolme = "Tanımsız"
else:
    bolme = sayi1 / sayi2
print("\nSonuçlar:")
print("Toplam:", toplam)
print("Fark:", fark)
print("Çarpım:", carpi)
print("Bölüm:", bolme) 