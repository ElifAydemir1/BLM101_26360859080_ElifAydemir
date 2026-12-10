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

Bu projede, Python programlama dili kullanılarak iki adet 4-bit ikilik sayının mantık kapıları yardımıyla toplanması simüle edilmiştir.

Toplama işlemi hazır + operatörü kullanılmadan AND, OR ve XOR kapıları ile gerçekleştirilmiştir.

Kullanılan Yapılar:

AND: İki giriş de 1 olduğunda 1 üretir.
OR: Girişlerden en az biri 1 olduğunda 1 üretir.
XOR: Girişler farklı olduğunda 1 üretir.

Half Adder: İki biti toplayarak Sum ve Carry değerlerini üretir.
Full Adder: İki bit ve önceki basamaktan gelen elde değerini toplar.

Algoritmanın Çalışma Mantığı:

Kullanıcıdan iki adet 4-bit ikilik sayı alınır.
Girilen değerlerin doğruluğu kontrol edilir.
Toplama işlemi en sağdaki bitten başlanarak gerçekleştirilir.
Her basamakta Full Adder kullanılarak toplam ve elde değerleri hesaplanır.
Oluşan elde bir sonraki basamağa aktarılır.
İşlem sonunda 5-bitlik toplam ekrana yazdırılır.
Dört Full Adder devresinin ardışık bağlanmasıyla Ripple-Carry Adder yapısı oluşturulmuştur.

## Örnek İşlem
```text
     1011
   + 0110
   -------
    10001
```

**Sonuç:** `10001`
## Test Sonuçları

| 1. Sayı | 2. Sayı | Beklenen Sonuç |
|---------|---------|----------------|
| 0000    | 0000    | 00000          |
| 0001    | 0010    | 00011          |
| 0111    | 0001    | 01000          |
| 1011    | 0110    | 10001          |
| 1111    | 1111    | 11110          |

Testlerde farklı giriş kombinasyonları denenerek toplama ve elde aktarımı kontrol edilmiştir.
