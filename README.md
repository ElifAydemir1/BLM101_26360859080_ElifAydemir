BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi

---

## 📌 Öğrenci Bilgileri

- **Adı Soyadı:** Elif Aydemir
- **Öğrenci Numarası:** 26360859080
- **Üniversite:** Bursa Teknik Üniversitesi
- **Bölüm:** Bilgisayar Mühendisliği
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş
- **Repo Formatı:** BLM101_26360859080_ElifAydemir
---

## 🎯 Proje Konusu

### Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü) 



---
## 📂 Proje Dizin Yapısı

```text
BLM101_26360859080_ElifAydemir/
│
├── src/
│   └── main.py      # Ana CPU simülatörü programı
│
├── sunum.pdf        # 30 sayfalık teorik sunum (PDF)
├── README.md        # Proje dokümantasyonu (Bu dosya)
```
---

## ⚙️ Kurulum ve Çalıştırma

- Gereksinimler

- Projeyi çalıştırmak için aşağıdaki yazılımlara ihtiyaç duyulmaktadır:

- Python 3.x

- Visual Studio Code veya Python destekleyen başka bir kod editörü.

- Kurulum Adımları

- Proje GitHub üzerinden bilgisayara indirilir.

- İndirilen proje klasörü açılır.

- Python kodunun bulunduğu main.py dosyası kontrol edilir.

- Terminal açılarak proje klasörüne gidilir.

- Programın Çalıştırılması

- Terminal üzerinden aşağıdaki komut kullanılarak program çalıştırılır:

- python src/main.py

- Windows sistemlerinde alternatif olarak:

- py src/main.py
---

## 🧠 Proje ve Algoritma Açıklaması

Bu proje, sayısal mantık ve aritmetik devreler kapsamında, iki adet 4-bit ikilik sayının mantık kapıları kullanılarak toplanmasını simüle eder.

Program, Python programlama dili ile geliştirilmiştir. Hazır toplama (+) operatörü kullanılmadan AND, OR ve XOR mantık kapıları modellenerek Half Adder ve Full Adder devreleri oluşturulmuştur.

Dört adet Full Adder yapısının ardışık bağlanmasıyla 4-Bit Ripple-Carry Adder sistemi gerçekleştirilmiştir.

1. Temel Mantık Kapılarının Yazılımsal Temsili

Projede kullanılan temel mantık kapıları Python fonksiyonları ile modellenmiştir.

Mantık Kapısı

Python Fonksiyonu

Görevi

AND

AND(a, b)

Her iki giriş 1 ise 1 üretir.

OR

OR(a, b)

Girişlerden en az biri 1 ise 1 üretir.

XOR

XOR(a, b)

Girişler farklıysa 1 üretir.

NOT kapısı sunumda teorik olarak incelenmiştir ancak simülatörün toplama algoritmasında kullanılmamıştır.

2. Toplayıcı Devrelerinin Yazılımsal Temsili

Projenin temelini Half Adder ve Full Adder devreleri oluşturur.

Devre

Python Fonksiyonu

Görevi

Half Adder

half_adder(a, b)

İki biti toplar ve toplam ile elde değerlerini üretir.

Full Adder

full_adder(a, b, cin)

İki bit ve önceki basamaktan gelen eldeyi toplar.

4-Bit Adder

four_bit_adder(sayi1, sayi2)

Dört basamaklı ikilik sayıların toplamını gerçekleştirir.

3. Half Adder (Yarım Toplayıcı)

Half Adder, iki adet 1-bit girişin toplama işlemini gerçekleştirir.

Sum (Toplam): A XOR B

Carry (Elde): A AND B

Python kodunda half_adder() fonksiyonu kullanılarak toplam ve elde değerleri hesaplanır.

4. Full Adder (Tam Toplayıcı)

Full Adder, A ve B girişlerine ek olarak önceki basamaktan gelen Cin (Carry Input) değerini de hesaba katar.

Mantık denklemleri:

Sum = A XOR B XOR Cin

Cout = (A AND B) OR (Cin AND (A XOR B))

Python kodunda Full Adder, iki Half Adder ve bir OR kapısının birleştirilmesiyle oluşturulmuştur.

İlk Half Adder A ve B bitlerini toplar. İkinci Half Adder ise oluşan ara toplam ile Cin değerini işler. İki elde çıkışı OR kapısı aracılığıyla birleştirilir.

5. Ripple-Carry Adder (Dalgalı Taşımalı Toplayıcı)

Dört bitlik toplama işlemini gerçekleştirmek için dört Full Adder aşaması ardışık olarak çalıştırılır.

İşlem en sağdaki bitten (LSB) başlar.

İlk basamağın başlangıç elde değeri 0 olarak belirlenir.

Her basamakta oluşan elde, bir sonraki basamağın girişine aktarılır.

Dördüncü basamaktan çıkan elde, sonucun beşinci bitini oluşturur.

Bu yapı sayesinde iki adet 4-bit ikilik sayı toplanarak 5-bitlik sonuç elde edilir.

6. Algoritmanın Çalışma Aşamaları

Programın çalışma sırası aşağıdaki gibidir:

Aşama

İşlem

Açıklama

1

Giriş Alma

Kullanıcıdan iki adet 4-bit ikilik sayı istenir.

2

Giriş Kontrolü

Sayıların uzunluğu ve yalnızca 0-1 karakterlerinden oluşması kontrol edilir.

3

Başlangıç Eldesi

İlk elde değeri 0 olarak belirlenir.

4

Bitleri Okuma

Sayılar sağdan sola doğru işlenir.

5

Full Adder

Her basamakta toplam ve yeni elde hesaplanır.

6

Sonuç Oluşturma

Toplam bitleri ilgili konumlara yerleştirilir.

7

Sonucu Yazdırma

Dört bitlik sonuç ve nihai elde ekrana yazdırılır.

7. Örnek İşlem ve Algoritmanın İzlenmesi

Programın çalışma mantığını göstermek için 1011 ve 0110 sayıları örnek olarak kullanılmıştır.

Giriş değerleri:

Birinci sayı: 1011

İkinci sayı: 0110

Basamak

A

B

Cin

Sum

Cout

1 (LSB)

1

0

0

1

0

2

1

1

0

0

1

3

0

1

1

0

1

4 (MSB)

1

0

1

0

1

Toplama işlemi:

       1011
     + 0110
     -------
      10001

4-bitlik sonuç: 0001

Nihai elde: 1

5-bitlik toplam: 10001

Onluk sistemde kontrol: 11 + 6 = 17.

8. Giriş Kontrolü ve Hata Yönetimi

Programın doğru çalışması için kullanıcı girişleri kontrol edilmektedir.

Girilen sayıların uzunluğu tam olarak 4 olmalıdır.

Girişler yalnızca 0 ve 1 karakterlerinden oluşmalıdır.

Hatalı giriş yapıldığında kullanıcı uyarılır ve yeniden giriş yapması istenir.

Bu kontroller Python'daki len() ve all() fonksiyonları kullanılarak gerçekleştirilmiştir.

9. Test Senaryoları ve Beklenen Sonuçlar

Programın doğruluğunu kontrol etmek amacıyla farklı ikilik sayı kombinasyonları test edilmiştir.

Birinci Sayı

İkinci Sayı

Beklenen Sonuç

0000

0000

00000

0001

0010

00011

0111

0001

01000

1011

0110

10001

1111

1111

11110

Test senaryoları, hem elde oluşmayan hem de birden fazla basamak boyunca elde aktarımı gerçekleşen durumları kapsamaktadır.
