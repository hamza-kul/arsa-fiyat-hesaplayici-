# Arsa Fiyat ve Masraf Hesaplayıcı

Birden fazla arsanın metrekare ve birim fiyat bilgilerini alarak hizmet/masraf oranlarını otomatik hesaplayan, kayıtları listeleyen ve portföy özeti çıkaran terminal tabanlı bir Python uygulamasıdır.

## Özellikler

* **Çoklu Kayıt Girişi:** Kullanıcı çıkış yapana (`q` veya `Q`) kadar sınırsız sayıda arsa kaydı alabilir.
* **Dinamik Masraf Hesaplama:** Ham arsa tutarına göre kademeli oran uygular:
  * **3.000.000 TL ve üzeri:** `%2` masraf/komisyon payı
  * **3.000.000 TL altı:** `%4` masraf/komisyon payı
* **Detaylı Portföy Özeti:** Girilen tüm arsaları numaralandırarak listeler; toplam arsa sayısını, genel toplam tutarı, ortalama arsa fiyatını ve en yüksek fiyatlı arsayı ekrana yazdırır.

## Kullanılan Python Yapıları

Bu proje, temel Python veri yapıları ve kontrol akışları kullanılarak geliştirilmiştir:
* Paralel listeler (`list`)
* Koşullu döngüler (`while`) ve sayaçlı döngüler (`for`)
* Karar yapıları (`if / else`) ve formatlı metin çıktıları (`f-string`)

## Kurulum ve Çalıştırma

1. Projeyi bilgisayarınıza indirin:
   ```bash
   git clone [https://github.com/hamza-kul/arsa-fiyat-hesaplayici-.git](https://github.com/hamza-kul/arsa-fiyat-hesaplayici-.git)
   cd arsa-fiyat-hesaplayici-
   ```
2. Uygulamayı terminal üzerinden çalıştırın:
   ```bash
   python3 main.py
   ```

## Örnek Kullanım

```text
---------------- Arsa Fiyat ve Masraf Hesaplayıcı ----------------

Arsanın konumunu ve adını giriniz (Çıkmak için 'q' yazınız): Arnavutköy Merkez
Arsanın metrekaresini giriniz: 400
Arsanın metrekare fiyatını giriniz (TL): 8500
-> Arnavutköy Merkez listeye eklendi. Masraf dahil son fiyat: 3,468,000.00 TL

Arsanın konumunu ve adını giriniz (Çıkmak için 'q' yazınız): q

---- Kaydedilen Arsalar Özeti ----
1. Arnavutköy Merkez - 400.0 m² - 3,468,000.00 TL

Toplam Arsa Sayısı: 1
Genel Toplam: 3,468,000.00 TL | Ortalama Fiyat: 3,468,000.00 TL
En Yüksek Fiyatlı Arsa: Arnavutköy Merkez (3,468,000.00 TL)
```
