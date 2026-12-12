# BLM101_26360859007_ZeynepnazYilmaz
Zeynepnaz YILMAZ 26360859007
Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler
(Bit Maskeleme Paneli)

•Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu):

8 farklı donanım bileşeninin (Güç, Wi-Fi, Bluetooth, Kamera vb.) açık/kapalı durumlarını **tek bir 8-bitlik tamsayı (1 Byte)** içerisinde saklayan ve **Bitwise (Bitsel) Operatörler** kullanarak yöneten Python tabanlı terminal simülatörüdür.

_________________________________________________________________________________________________

•Projenin Amacı:

Gömülü sistemlerde (embedded systems), mikro denetleyicilerde ve sürücü (driver) geliştirmede bellek (RAM) kullanımı kritiktir. 8 farklı donanım durumunu ayrı ayrı `boolean` değişkenlerde tutmak yerine tek bir 8-bitlik kayıtçı (register) içinde saklamak **%87,5 oranında bellek tasarrufu** sağlar. Bu proje, donanım seviyesindeki bu bit manipülasyonu mantığını görsel ve etkileşimli bir konsol arayüzüyle simüle eder.

_________________________________________________________________________________________________

•Özellikler ve Donanım Haritası:

Program başlangıçta tüm donanımları kapalı (`00000000` - Onluk: `0`) olarak başlatır. Her bir bit indeksi aşağıdaki donanıma karşılık gelir:

| Bit İndeksi | İkilik Değer (Maske) | Onluk Değer | Temsil Ettiği Donanım |
| Bit 0 | `00000001` | `1` | Güç (Power) |
| Bit 1 | `00000010` | `2` | Wi-Fi |
| Bit 2 | `00000100` | `4` | Bluetooth |
| Bit 3 | `00001000` | `8` | Kamera |
| Bit 4 | `00010000` | `16` | Mikrofon |
| Bit 5 | `00100000` | `32` | GPS |
| Bit 6 | `01000000` | `64` | NFC |
| Bit 7 | `10000000` | `128` | Tasarruf Modu |
_________________________________________________________________________________________________

•Kurulum ve Çalıştırma:

Proje yalnızca Python'ın standart kütüphanelerini (`os`) kullanır; herhangi bir harici paket kurulumu gerektirmez.
Projenin sorunsuz çalışabilmesi için sisteminizde Python 3.10 veya üzeri bir sürümün yüklü olması gerekmektedir.
_________________________________________________________________________________________________
•Algoritmik Mantık (Bitwise İşlemler)
Simülatör, menüdeki her işlem için standart aritmetik işlemler yerine doğrudan işlemci seviyesindeki bitsel (bitwise) operatörleri kullanır:

1. Maske Üretimi (<< Sola Kaydırma)
İşlem yapılacak bit indeksine (n) ulaşmak için 1 sayısı n birim sola kaydırılır:

maske = 1 << n  

2. Bir Özelliği Açma ("|" Bitwise OR)
Hedef biti 1 yapmak ve diğer bitlerin mevcut durumunu korumak için OR (|) operatörü kullanılır:

donanim_durumu = donanim_durumu | (1 << n)
Mantık: 0 | 1 = 1 ve 1 | 1 = 1 olduğu için seçili bit kesinlikle 1 olur. Diğer bitler 0 ile işleme girdiğinden değişmez.

3. Bir Özelliği Kapatma (& Bitwise AND ve ~ NOT)
Hedef biti 0 yapmak ve diğer bitlere dokunmamak için maskenin tersi (~) alınır ve AND (&) operatörü uygulanır:

donanim_durumu = donanim_durumu & ~(1 << n)
Mantık: ~(1 << 3) işlemi 11110111 maskesini üretir. AND işleminde 0 ile çarpılan hedef bit sıfırlanırken, 1 ile işleme giren diğer bitler korunur.

4. Bir Özelliği Tersine Çevirme / Toggle (^ Bitwise XOR)
Özellik açıksa kapatmak, kapalıysa açmak için XOR (^) operatörü kullanılır:

donanim_durumu = donanim_durumu ^ (1 << n)
Mantık: Aynı bitler 0, farklı bitler 1 üretir. Bit 1 ise 1 ^ 1 = 0 (kapanır), bit 0 ise 0 ^ 1 = 1 (açılır).

5. Bit Durumunu Okuma (>> Sağa Kaydırma ve & 1)
Tablo ve kutucuk çiziminde ilgili bitin 1 mi 0 mı olduğunu anlamak için hedef bit en sağa (LSB) kaydırılır ve 1 ile maskelenir:

bit_degeri = (donanim_durumu >> n) & 1
