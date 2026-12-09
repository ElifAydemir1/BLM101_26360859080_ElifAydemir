# ==========================================
# PROJE: 4-BIT FULL ADDER SIMULATOR
# KONU: Sayisal Mantik ve Aritmetik Devreler
# ==========================================


# 1. TEMEL MANTIK KAPILARI

# AND kapisi: Her iki giris 1 ise cikis 1 olur.
def AND(a, b):
    return 1 if (a == 1 and b == 1) else 0


# OR kapisi: Girislerden en az biri 1 ise cikis 1 olur.
def OR(a, b):
    return 1 if (a == 1 or b == 1) else 0


# XOR kapisi: Girisler birbirinden farkliysa cikis 1 olur.
def XOR(a, b):
    return 1 if a != b else 0


# 2. HALF ADDER (YARIM TOPLAYICI)

# Iki biti toplar.
# Sum (toplam) ve Carry (elde) degerlerini dondurur.
def half_adder(a, b):

    toplam = XOR(a, b)
    elde = AND(a, b)

    return toplam, elde


# 3. FULL ADDER (TAM TOPLAYICI)

# Iki bit ve onceki basamaktan gelen eldeyi toplar.
def full_adder(a, b, cin):

    # Ilk olarak A ve B bitleri toplanir.
    s1, c1 = half_adder(a, b)

    # Ilk toplamin sonucu, gelen elde bitiyle toplanir.
    toplam, c2 = half_adder(s1, cin)

    # Iki elde cikisi OR kapisindan gecirilir.
    cout = OR(c1, c2)

    return toplam, cout


# 4. 4-BIT RIPPLE-CARRY TOPLAYICI

def four_bit_adder(sayi1, sayi2):

    # Baslangicta elde biti sifirdir.
    elde = 0

    # Sonucu saklamak icin 4 elemanli liste olusturulur.
    sonuc = ["0", "0", "0", "0"]

    print("\n--- BASAMAK ISLEMLERI ---")

    # En sagdaki bitten baslayarak sola dogru ilerlenir.
    for i in range(3, -1, -1):

        # Ikilik sayilarin ilgili bitleri alinir.
        a = int(sayi1[i])
        b = int(sayi2[i])

        # Full Adder fonksiyonu calistirilir.
        toplam, yeni_elde = full_adder(a, b, elde)

        # Bulunan toplam sonucu ilgili basamaga yazilir.
        sonuc[i] = str(toplam)

        # Her basamaktaki islemler ekrana yazdirilir.
        print(
            f"\n{4-i}. Basamak:"
            f"\nA = {a}"
            f"\nB = {b}"
            f"\nGelen elde (Cin) = {elde}"
            f"\nToplam (Sum) = {toplam}"
            f"\nGiden elde (Cout) = {yeni_elde}"
        )

        # Olusan elde bir sonraki basamaga aktarilir.
        elde = yeni_elde

    # 5. SONUCLARIN EKRANA YAZDIRILMASI

    print("\n--- TOPLAMA SONUCU ---")
    print("Birinci sayi:", sayi1)
    print("Ikinci sayi:", sayi2)
    print("4-bitlik sonuc:", "".join(sonuc))
    print("Nihai elde / Tas ma biti:", elde)

    # Nihai elde ve 4 bitlik sonuc birlikte gosterilir.
    print("5-bitlik toplam:", str(elde) + "".join(sonuc))


# 6. ANA PROGRAM

def main():

    print("================================")
    print(" 4-BIT FULL ADDER SIMULATOR")
    print("================================")

    # Kullanici iki adet 4 bitlik ikilik sayi girer.
    while True:

        sayi1 = input("\nBirinci 4-bitlik sayiyi giriniz: ")
        sayi2 = input("Ikinci 4-bitlik sayiyi giriniz: ")

        # Girislerin 4 basamakli ve sadece 0-1 icermesi kontrol edilir.
        if (len(sayi1) == 4 and len(sayi2) == 4
                and all(bit in "01" for bit in sayi1)
                and all(bit in "01" for bit in sayi2)):

            break

        print("\nHatali giris! Lutfen 4 basamakli ikilik sayilar giriniz.")

    # Girilen sayilar 4-bit toplayiciya gonderilir.
    four_bit_adder(sayi1, sayi2)


# Program dogrudan calistirildiginda main fonksiyonu baslatilir.
if __name__ == "__main__":
    main()
