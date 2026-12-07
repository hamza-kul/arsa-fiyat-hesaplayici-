arsa_isimleri = []
metrekareler = []
son_fiyatlar = []

print("---------------- Arsa Fiyat ve Masraf Hesaplayıcı ----------------")

while True:
    isim = input("\nArsanın konumunu ve adını giriniz (Çıkmak için 'q' yazınız): ")
    if isim == "q" or isim == "Q":
        break

    m2 = float(input("Arsanın metrekaresini giriniz: "))
    birim_fiyat = float(input("Arsanın metrekare fiyatını giriniz (TL): "))

    ham_fiyat = m2 * birim_fiyat

    if ham_fiyat >= 3000000:
        toplam = ham_fiyat + (ham_fiyat * 0.02)
    else:
        toplam = ham_fiyat + (ham_fiyat * 0.04)

    arsa_isimleri.append(isim)
    metrekareler.append(m2)
    son_fiyatlar.append(toplam)
    print(f"-> {isim} listeye eklendi. Masraf dahil son fiyat: {toplam:,.2f} TL")

print("\n---- Kaydedilen Arsalar Özeti ----")
genel_toplam = 0
en_yuksek_fiyat = 0
en_pahali_arsa = ""

for i in range(len(arsa_isimleri)):
    print(f"{i + 1}. {arsa_isimleri[i]} - {metrekareler[i]} m² - {son_fiyatlar[i]:,.2f} TL")
    genel_toplam = genel_toplam + son_fiyatlar[i]

    if son_fiyatlar[i] > en_yuksek_fiyat:
        en_yuksek_fiyat = son_fiyatlar[i]
        en_pahali_arsa = arsa_isimleri[i]

if len(arsa_isimleri) > 0:
    ortalama = genel_toplam / len(arsa_isimleri)
    print(f"\nToplam Arsa Sayısı: {len(arsa_isimleri)}")
    print(f"Genel Toplam: {genel_toplam:,.2f} TL | Ortalama Fiyat: {ortalama:,.2f} TL")
    print(f"En Yüksek Fiyatlı Arsa: {en_pahali_arsa} ({en_yuksek_fiyat:,.2f} TL)")
else:
    print("Hiç arsa eklenmedi.")





