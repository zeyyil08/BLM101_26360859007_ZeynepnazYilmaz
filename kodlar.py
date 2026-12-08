import os      #os, işletim sistemiyle iletişimi sağlar.Ekranı temizlemek için kullanıyoruz.
OZELLIKLER = {
    0:"Güç(Power)",    #00000001
    1:"Wi-Fi",         #00000010
    2:"Bluetooth",     #00000100
    3:"Kamera",        #00001000
    4:"Mikrofon",      #00010000
    5:"GPS",           #00100000
    6:"NFC",           #01000000
    7:"Tasarruf Modu", #10000000
}

def ekrani_temizle():
    os.system("cls" if os.name == "nt" else "clear")  
#os.name == 'nt' ise işletim sistem, Windows'tur.'cls' komutu çalışır.

def durum_paneli_ciz(durum_bayti: int):
    ikilik_str=f"{durum_bayti:08b}"
#'b': Sayıyı ikilik (binary) tabana çevirir.
#'08': Sonuç 8 haneden kısa ise sol tarafıını sıfırlarla doldurur.
    print("\n" +"="*62)
    print(
        f" GÜNCEL DONANIM KAYITÇISI ( REGISTER)|ONLUK: {durum_bayti:<3} | İKİLİK: {ikilik_str}"
    )
    print("="*62)

    #Üst Çizgi (Kutucuklar İçin)
    print(" Bit İndeksi : "+" ".join([f"B{i}" for i in range(7,-1,-1)]))
    print("  " + "="*58)

    #Bit değerlerini (1 ve 0) kutucuk içinde göster ( MSB'den LSB2ye : 7->0)
    bit_kutulari = []
    for i in range(7,-1,-1):
        #İlgili bitin 1 mi 0 mı olduğunu Bitwise AND ile kontrol et.
        bit_degeri = (durum_bayti>>i)&1
        durum_ikonu ="🟢1" if bit_degeri == 1 else "⚫0"
        bit_kutulari.append(f"[{durum_ikonu}]")
    print(" Durum       :" + " " .join(bit_kutulari))
    print("  " + "-" *58)

def detayli_durum_listele(durum_bayti: int):
    durum_paneli_ciz(durum_bayti)
    # Menüdeki 'Durumları gör ' seçeneği için tüm donanımları tablo halinde listeler.
    print("\n DONANIIM DETAY LİSTESİ:")
    print("  " + "-"*45)
    print(f"{'Bit':<5} | {'Donanım Adı': <20} | {'Durum':<10}")
    print("  " + "-"*45)

#Sözlükteki her bir donanım için döngü başlatıcak.
    for bit_idx, isim in OZELLIKLER.items():
        acik_mi = bool(durum_bayti & (1<< bit_idx))
        durum_metni = "✅AÇIK" if acik_mi else "❌ KAPALI"
        print(f"{bit_idx:<5} | {isim:<20} | {durum_metni:<10}")

    #{xxx:<10} belirlenen xxx için 10 karakterlik boşluk ayırır ve harf gelmeyen yerlerin sağına boşluk koyar. Böylece yazılar hizalanır. 
    print("  " + "-"*45)

def ozellik_sec() ->int:
    #Kullanıcıdan işlem yapmak istediği donanımın bit numarasını güvenle alıcak.
    print("\n Kullanılabilir Donanımlar: ")
    #Kullanıcıya hangi sayının hangi donanıma ait oladuğunu hatılatmak için llisteler.
    for bit_idx, isim in OZELLIKLER.items():
        print(f" [{bit_idx}] {isim}")

    #Kullanıcıdan metin olarak alınan değeri int() ile tam sayıya çevirir.
    while True:
        try:
            secim = int(input("\n İşlem yapmak istediğiniz bit numarası (0-7): "))
            #Girilen sayının 0 ile 7 arasında olup olmadığını kontrol eder.
            if 0<= secim <=7:
                return secim
            else:
                print("⚠️ Lütden 0 ile 7 arasına bir sayı girin!")
        except ValueError:
            #Kullanıcı harf veya sembol girerse diyeh hata yakalama.
            print("⚠️ Geçersiz Giriş! Lütfen sadece rakam giriniz.")

def main():
    #Başlangıç durumu: '0b' ön eki ikilik ( binary ) olduğunu göster.r
    #Tüm bitlerin 0 olması başlangıçta tüm donanımların kapalı olduğunu gösterir.
    donanim_durumu = 0b00000000
    while True:
    #Kullanıcı '0-Çıkış' seçeneğini seçmediği sürece program sürekli çalışır.
        durum_paneli_ciz(donanim_durumu)
        print("\n --- KONTROL MENÜSÜ ---")
        print(" 1-Durumları Gör (Detaylı Tablo)")
        print(" 2-Bir Özelliği Aç (Bitwise OR |)")
        print(" 3-Bir Özelliği Kapat ( Bitwise AND & ve NOT)")
        print(" 4-Bir Özelliği Tersine Çevir (Bitwise XOR)")
        print(" 5- Tümünü Sıfırla (Reset)")
        print(" 0-Çıkış")

#.strip() metodu kullanıcının yanlışlıkla bıraktığı baş/son boşlukları siler.
        secim = input("\n Seçiminiz: ").strip()
        if secim == "1":
            ekrani_temizle()
            detayli_durum_listele(donanim_durumu)
            input("\n Devam etmek için Enter'a basın...")
            ekrani_temizle()

        elif secim == "2":
        #Kullanıcıdan açılacak bit numarasını al
            bit = ozellik_sec()
            donanim_durumu = donanim_durumu | (1<<bit)
         # " | " = Bitwise OR
        #(1<<bit): Sadece seçilen bitin 1 diğer bitlerin 0 olmasını sağlar.
            ekrani_temizle()
            print(
               f"\n ✨ [İŞLEM]: {OZELLIKLER[bit]} AÇILDI! (Kullanılan Maske: {1<<bit:08b})"
            )

        elif secim == "3":
        #Kullanıcıdadn kapatılacak bit numarasını al
            bit = ozellik_sec()
            #Kapatma için Bitwise AND(&) ve NOT(~)
            #~(1<<bit): Önce seçilen biti 1 yapar ve sonra '~' ile terine çevirir.
            #AND (&) işlemi: 0 ile karşılaşılan seçili biti sıfırlar ( kapatır ) ; 1 ile karşılaşılan bitlere dokunmaz.
            donanim_durumu = donanim_durumu & ~(1<<bit)
            ekrani_temizle()
            # & 0xFF ifadesi, Python'daki negatif işaret bitlerini gizleyip sadece son 8 biti ekrana basmak içindir.
            print(
                f"\n 🛑[İŞLEM]: {OZELLIKLER[bit]} KAPATILDI! (Kullanılan Maske:{~(1<<bit)& 0xFF:08b})"
                )
        elif secim == "4":
            #Kullanıcıdan durumu tersine çevrilecek bit numarasını al
            bit = ozellik_sec()
            #Maskeleme(Tersine çevirme / toggle): Bitwise XOR(^) (İki bit aynıysa 0, farklıysa 1 üretir.)
            #Seçili bit 1 ise 1^1=0(Kapanır), 0ise: 0^1=1 (Açılır)
            donanim_durumu = donanim_durumu ^ (1<<bit)
            yeni_durum = "AÇILDI" if(donanim_durumu & (1<<bit)) else "KAPATILDI"
            ekrani_temizle()
            print(
                f"\n 🔄 [İŞLEM]: {OZELLIKLER[bit]} TERSİNE ÇEVRİLDİ ({yeni_durum})! (Maske:{1<<bit:08b})"
                )
        elif secim == "5":
             #Değişkeni tekrar 0'a eşitleyerek tüm bitleri kapatır.
            donanim_durumu = 0b00000000
            ekrani_temizle()
            print("\n ♻️ Tüm donanımlar sıfırlandı(00000000).")

        elif secim == "0":
            print("\n Similüsyondan çıkılıyor. İyi Çalışmalar!")
            return #while döngüsüsnü sonlandırır ve programı bitirir.

        else: 
            ekrani_temizle()
            print("\n ⚠️ Geçersiz  menü seçimi! Lütfen tekrar deneyin."
            )
if __name__ == "__main__":
    ekrani_temizle()
    main()

