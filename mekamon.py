# kaybolduğumda yolumu bulmamı sağlayan sessizliğe...


import sys
import random
import time
import os
import json
import hashlib

gizli_anahtar = "7 hafta 6 gün"

def temizle():
    os.system("cls")

aktif_1 = True
aktif_2 = True
aktif_3 = True
meka_para = 100
weakness_katlayıcı = 0
dodge_ihtimali = 0

KIRMIZI = "\033[91m"
YESIL = "\033[92m"
SARI = "\033[93m"
MAVI = "\033[94m"
KAHVERENGI = "\033[38;5;130m"
KOYU_BEYAZ = "\033[37m"
GUMUS = "\033[38;5;250m"
SIFIRLA = "\033[0m"

pokemon_veritabani = {
    "Charizard": {
        "aciklama": "Ağzından her şeyi eritebilecek güçte alevler püskürten, gökyüzünün ateşli hakimi.",
        "art": r"""
       _//^\_
      '  O O  '
       \  V  /
        |   |
       /_____\ 🔥
        """
    },
    "Blastoise": {
        "aciklama": "Sırtındaki devasa toplardan çelik delgici tazyiğinde su fışkırtan zırhlı tank.",
        "art": r"""
        _/\_
      / o o \
     |  ___  |
     | [___] |
      \_____/ 💧
        """
    },
    "Venusaur": {
        "aciklama": "Sırtındaki dev çiçekten güneş enerjisi toplayarak doğanın gücünü yönlendiren dinozor.",
        "art": r"""
       \\||//
      /      \
     |  o  o  |
      \  __  / 🌿
        """
    },
    "Pikachu": {
        "aciklama": "Yanaklarındaki keseciklerde elektrik biriktiren, küçük ama inanılmaz hızlı elektrik faresi.",
        "art": r"""
       /\_/\
      ( o.o )
      ( > < )⚡
        """
    },
    "Garchomp": {
        "aciklama": "Jet uçaklarıyla yarışacak hızda uçabilen, karaların ve gökyüzünün acımasız avcısı.",
        "art": r"""
       /\_/\
      ( @ @ )
       \ ^ /
       /|_|\ 🐉
        """
    },
    "Onix": {
        "aciklama": "Yeraltında tüneller kazarak ilerleyen, devasa ve sert kayalardan oluşan dev yılan.",
        "art": r"""
       ( )
      (   )
     (     )
      (   )
       ( ) 🪨
        """
    },
    "Zapdos": {
        "aciklama": "Kanatlarını çırptığında devasa yıldırımlar ve fırtınalar koparan efsanevi elektrik kuşu.",
        "art": r"""
       \ | /
      - ^_^ -
       / | \
      // | \\ ⚡🦅
        """
    },
    "Persian": {
        "aciklama": "Alnındaki mücevherle parlayan, inanılmaz esnek kaslara sahip asil ve kibirli kedi.",
        "art": r"""
       /\_/\
      ( -.- )
      >  ^  <
       / | \ 💎
        """
    },
    "Mew": {
        "aciklama": "Tüm Pokémon'ların genetik kodunu taşıdığı söylenen, her yeteneği öğrenebilen gizemli efsane.",
        "art": r"""
       .-.
      (o.o)
     (  _  )~
      | | | 🔮
        """
    },
    "Articuno": {
        "aciklama": "Uçarken havadaki nemi dondurarak kar yağdıran, muazzam güzellikteki efsanevi buz kuşu.",
        "art": r"""
       _/_\\_
      ( o.o )
       \ ^ /
      // | \\ ❄️
        """
    }
}

charizard_veri = pokemon_veritabani["Charizard"]
resim1 = charizard_veri["art"]

blastoise_veri = pokemon_veritabani["Blastoise"]
resim2 = blastoise_veri["art"]

garchomp_veri = pokemon_veritabani["Garchomp"]
resim3 = garchomp_veri["art"]

venusaur_veri = pokemon_veritabani["Venusaur"]
resim4 = venusaur_veri["art"]

pikachu_veri = pokemon_veritabani["Pikachu"]
resim5 = pikachu_veri["art"]

onix_veri = pokemon_veritabani["Onix"]
resim6 = pikachu_veri["art"]

zapdos_veri = pokemon_veritabani["Zapdos"]
resim7 = zapdos_veri["art"]

persian_veri = pokemon_veritabani["Persian"]
resim8 = persian_veri["art"]

mew_veri = pokemon_veritabani["Mew"]
resim9 = mew_veri["art"]

articuno_veri = pokemon_veritabani["Articuno"]
resim10 = articuno_veri["art"]


class canlı:
    def __init__(self,ad,tür,seviye,exp,can,güç,bilgi,art,hız,yetenek):
        self.ad = ad
        self.tür = tür
        self.seviye = seviye
        self.exp = exp
        self.can = can
        self.güç = güç
        self.bilgi = bilgi
        self.art = art
        self.hız = hız
        self.yetenek = yetenek
    def saldır_yoldaş(self,saldırılan):
       aktif_5 = True
       saldırı = list(self.yetenek.values())
       saldırı[0]["Hasar"] = (self.güç * 5) / 100
       saldırı[1]["Hasar"] = (self.güç * 10) / 100
       saldırı_adı = list(self.yetenek.keys())
       saldırı_tür = saldırı[0]["Tür"]
       saldırı_hasar = int(saldırı[0]["Hasar"])
       saldırı_tür_1 = saldırı[1]["Tür"]
       saldırı_hasar_1 = int(saldırı[1]["Hasar"])
       saldırıppleri = [saldırı_pp,saldırı_pp_1]

       while aktif_5:
          index_değeri_3 = 0
          saldırı_numarası = 1
          print("Bir Yetenek Seç !!")
          for i in self.yetenek.keys():
             print(saldırı_numarası,"-",i," Kullanım hakkı: ",saldırıppleri[index_değeri_3])
             index_değeri_3 += 1
             saldırı_numarası += 1 
          print("3-Mekamonumun Hiç Bir Yeteneği İçin Enerjisi Kalmadı")
          seçim_6 = input("")
          if seçim_6 == "1" and saldırı_pp > 0:
            kullanılan_yetenek = saldırı_adı[0]
            if saldırı_tür == "Toprak" and saldırılan.tür == "elektrik":
                vuruş = saldırı_hasar * (2 + weakness_katlayıcı)
                print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif (saldırı_tür == "Su" or saldırı_tür == "Toprak") and saldırılan.tür == "ateş":
                vuruş = saldırı_hasar * (2 + weakness_katlayıcı)
                if saldırı_tür == "Su":
                   print(f"{MAVI}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}")  
            elif saldırı_tür == ("Çimen" or saldırı_tür == "Elektrik") and saldırılan.tür == "su":
                vuruş = saldırı_hasar * (2 + weakness_katlayıcı)
                if saldırı_tür == "Çimen":
                   print(f"{YESIL}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{SARI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif saldırı_tür == "Ateş" and saldırılan.tür == "çimen":
                vuruş = saldırı_hasar * (2 + weakness_katlayıcı)
                print(f"{KIRMIZI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            else:
                vuruş = saldırı_hasar
            saldırılan.can -= int(vuruş)
            if saldırılan.can < 0:
               saldırılan.can = 0
            print(f"{self.ad} {kullanılan_yetenek} kullandı!! {vuruş} hasar vurdu ve rakibinin canını {saldırılan.can} değerine düşürdü !")
            aktif_5 = False
            return 1
        

          elif seçim_6 == "2" and saldırı_pp_1 > 0:
            kullanılan_yetenek = saldırı_adı[1]
            if saldırı_tür_1 == "Toprak" and saldırılan.tür == "elektrik":
                vuruş = saldırı_hasar_1 * (2 + weakness_katlayıcı)
                print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif (saldırı_tür_1 == "Su" or saldırı_tür == "Toprak") and saldırılan.tür == "ateş":
                vuruş = saldırı_hasar_1 * (2 + weakness_katlayıcı)
                if saldırı_tür_1 == "Su":
                   print(f"{MAVI}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}") 
            elif (saldırı_tür_1 == "Çimen" or saldırı_tür_1 == "Elektrik") and saldırılan.tür == "su":
                vuruş = saldırı_hasar_1 * (2 + weakness_katlayıcı)
                if saldırı_tür_1 == "Çimen":
                   print(f"{YESIL}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{SARI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif saldırı_tür_1 == "Ateş" and saldırılan.tür == "çimen":
                vuruş = saldırı_hasar_1 * (2 + weakness_katlayıcı)
                print(f"{KIRMIZI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            else:
                vuruş = saldırı_hasar_1
            saldırılan.can -= int(vuruş)
            if saldırılan.can < 0:
               saldırılan.can = 0
            print(f"{self.ad} {kullanılan_yetenek} kullandı!! {vuruş} hasar vurdu ve rakibinin canını {saldırılan.can} değerine düşürdü !")
            aktif_5 = False
            return 2
          elif seçim_6 == "3" and (saldırı_pp == 0 and saldırı_pp_1 == 0):
             print("Turunu Pas Geçiyorsun")
             aktif_5 = False
          elif (seçim_6 == "1" and saldırı_pp == 0) or (seçim_6 == "2" and saldırı_pp_1 == 0):
            print("Mekamonunuzun Bu Saldırı İçin Enerjisi Kalmadı !")
          else:
            print("HATA")
    def saldır_düşman(self,saldırılan):

       yetenekler_ad = list(self.yetenek.keys())
       yetenekler_bilgiler = list(self.yetenek.values())
       saldırı_hasar = int(yetenekler_bilgiler[0]["Hasar"])
       saldırı_hasar_1 = int(yetenekler_bilgiler[1]["Hasar"])
       saldırı_tür = yetenekler_bilgiler[0]["Tür"]
       saldırı_tür_1 = yetenekler_bilgiler[1]["Tür"]
       saldırı_isim = yetenekler_ad[0]
       saldırı_isim_1 = yetenekler_ad[1]

       seçilen_yetenek = random.randint(1,2)
       if seçilen_yetenek == 1:
            kullanılan_yetenek = saldırı_isim
            if saldırı_tür == "Toprak" and saldırılan.tür == "elektrik":
                vuruş = saldırı_hasar * 2
                print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}")
                
            elif (saldırı_tür == "Su" or saldırı_tür == "Toprak") and saldırılan.tür == "ateş":
                vuruş = saldırı_hasar * 2
                if saldırı_tür == "Su":
                   print(f"{MAVI}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}")  
            elif saldırı_tür == ("Çimen" or saldırı_tür == "Elektrik") and saldırılan.tür == "su":
                vuruş = saldırı_hasar * 2
                if saldırı_tür == "Çimen":
                   print(f"{YESIL}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{SARI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif saldırı_tür == "Ateş" and saldırılan.tür == "çimen":
                vuruş = saldırı_hasar * 2
                print(f"{KIRMIZI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            else:
                vuruş = (saldırı_hasar)
            saldırılan.can -= int(vuruş)
            if saldırılan.can < 0:
               saldırılan.can = 0
            print(f"{self.ad} {kullanılan_yetenek} kullandı!! {vuruş} hasar vurdu ve rakibin canını {saldırılan.can} değerine düşürdü !")
       else:
            kullanılan_yetenek = saldırı_isim_1
            if saldırı_tür_1 == "Toprak" and saldırılan.tür == "elektrik":
                vuruş = saldırı_hasar_1 * 2
                print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif (saldırı_tür_1 == "Su" or saldırı_tür == "Toprak") and saldırılan.tür == "ateş":
                vuruş = saldırı_hasar_1 * 2
                if saldırı_tür_1 == "Su":
                   print(f"{MAVI}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{KAHVERENGI}💥SÜPER ETKİLİ💥{SIFIRLA}") 
            elif (saldırı_tür_1 == "Çimen" or saldırı_tür_1 == "Elektrik") and saldırılan.tür == "su":
                vuruş = saldırı_hasar_1 * 2
                if saldırı_tür_1 == "Çimen":
                   print(f"{YESIL}💥SÜPER ETKİLİ💥{SIFIRLA}")
                else:
                   print(f"{SARI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            elif saldırı_tür_1 == "Ateş" and saldırılan.tür == "çimen":
                vuruş = saldırı_hasar_1 * 2
                print(f"{KIRMIZI}💥SÜPER ETKİLİ💥{SIFIRLA}")
            else:
                vuruş = (saldırı_hasar_1)
            saldırılan.can -= int(vuruş)
            if saldırılan.can < 0:
               saldırılan.can = 0
            print(f"{self.ad} {kullanılan_yetenek} kullandı!! {vuruş} hasar vurdu ve rakibin canını {saldırılan.can} değerine düşürdü !")
    def exp_kazan(self):
        if self.seviye == 20:
            print("Mekamonunuz MAX seviyede")
            time.sleep(3)
        else:
            self.exp = round(100 + 10*(self.seviye**(3/2)))
            sürekli_zafer = round(1 + (self.seviye / 5))
            sürekli_mağlubiyet = round(1 + (self.seviye / 10))
            zafer_exp = round(self.exp / sürekli_zafer)
            mağlubiyet_exp = round(self.exp / sürekli_mağlubiyet)


            if kazanma_hali == "win":
                kazanılcak_exp = zafer_exp
            else:
                kazanılcak_exp = mağlubiyet_exp

            
            if kazanılcak_exp > self.exp:
                artan = kazanılcak_exp - self.exp
                print(f"{kazanılcak_exp} kadar exp kazandınız !!")
                time.sleep(1.5)
                self.seviye += 1
                print(f"Tebrikler mekamonununuz seviye atlayarak {self.seviye} seviye oldu !!")
                if self.seviye == 20:
                    print("Tebrikler Mekamonun 20. seviyeye Buraya kadar oynayacağını düşünmüyordum !!")
                stat_boost = "yap"
                self.exp = round(100 + 10*(self.seviye**(3/2)))
                self.exp -= artan
                time.sleep(1.5)
                print(f"Sonraki seviyeye {self.exp}exp kaldı")
            elif kazanılcak_exp == self.exp:
                print(f"{kazanılcak_exp} kadar exp kazandınız !!")
                time.sleep(1.5)
                self.seviye += 1
                print(f"Tebrikler mekamonununuz seviye atlayarak {self.seviye} seviye oldu !!")
                if self.seviye == 20:
                    print("Tebrikler Mekamonun 20. seviyeye Buraya kadar oynayacağını düşünmüyordum !!")
                stat_boost = "yap"
                time.sleep(1.5)
                self.exp = round(100 + 10*(self.seviye**(3/2)))
                print(f"Sonraki seviyeye {self.exp}exp kaldı")
            else:
                print(f"{kazanılcak_exp} kadar exp kazandınız !!")
                time.sleep(1.5)
                self.exp -= kazanılcak_exp
                print(f"Sonraki seviyeye {self.exp}exp kaldı")
                stat_boost = "yapma"

            if stat_boost == "yap":
                self.güç += 25
                self.can += 50
                print(f"Mekamonunuzun gücü 25 artarak {self.güç} oldu !!")
                time.sleep(2)
                print(f"Mekamonunuzun canı 50 artarak {self.can} oldu !!")
                stat_boost = "yapma"
            saldırı = list(self.yetenek.values())
            saldırı[0]["Hasar"] = (self.güç * 5) / 100
            saldırı[1]["Hasar"] = (self.güç * 10) / 100
            time.sleep(4)

    def pp_arttır(self):
        time.sleep(1.5)
        saldırı_feyk = list(yoldaş.yetenek.values())
        max_pp = saldırı_feyk[0]["Kullanım Hakkı"]
        max_pp_1 = saldırı_feyk[1]["Kullanım Hakkı"]
        yetenekler_ad = list(self.yetenek.keys())
        saldırı_isim = yetenekler_ad[0]
        saldırı_isim_1 = yetenekler_ad[1]
        seçim_12 = int(input("PPsini arttırmak istediğiniz saldırının numarasını girin "))
        if seçim_12 == 1 and (saldırı_pp != max_pp):
            print(f"{saldırı_isim} kullanım hakkı 1 arttı !!")
            time.sleep(1.5)
            temizle()
            return 1
        elif seçim_12 == 2 and (saldırı_pp_1 != max_pp_1):
            print(f"{saldırı_isim_1} kullanım hakkı 1 arttı !!")
            time.sleep(1.5)
            temizle()
            return 2
        else:
            print("Hata yanlış değer ve ya max ppnin üzerine çıkma ")
            time.sleep(3)
            temizle()
            return 61
        



            






class consumable:
    def __init__(self,isim,açıklama,adet,fiyat,tür,kademe):
        self.isim = isim
        self.açıklama = açıklama
        self.adet = adet
        self.fiyat = fiyat
        self.tür = tür
        self.kademe = kademe


şarj_kapsülü_kademe1 = consumable("şarj kapsülü 1.kademe","Bu enerji barındıran kapsül Üzerinde Kullanılan mekamonun canını 10 puan yeniler",0,10,"can","1")
şarj_kapsülü_kademe2 = consumable("şarj kapsülü 2.kademe","Bu orta düzeyde enerji barındıran kapsül Üzerinde Kullanılan mekamonun canını 20 puan yeniler",0,20,"can","2")
şarj_kapsülü_kademe3 = consumable("şarj kapsülü 3.kademe","Bu yüksek enerji barındıran kapsül Üzerinde Kullanılan mekamonun canını 30 puan yeniler",0,30,"can","3")
weakness_booster_kademe1 = consumable("weakness booster 1.kademe","Bu meka modül zayıflık var ise bir turluk vurulan hasarı 0.5x daha arttırır",0,15,"debuff",1)
weakness_booster_kademe2 = consumable("weakness booster 2.kademe","Bu meka modül zayıflık var ise bir turluk vurulan hasarı 1.0x daha arttırır",0,25,"debuff",2)
weakness_booster_kademe3 = consumable("weakness booster 3.kademe","Bu meka modül zayıflık var ise bir turluk vurulan hasarı 1.5x daha arttırır",0,35,"debuff",3)
dodge_booster_kademe1 = consumable("dodge booster 1.kademe","İçinde hızla dolaşan tuhaf partiküllerin olduğu bu kapsül mekamonunun saldırıları düşük bir ihtimalle dodgelayabilmesini sağlar",0,20,"dodge",1)
dodge_booster_kademe2 = consumable("dodge booster 2.kademe","İçinde hızla dolaşan tuhaf partiküllerin olduğu bu kapsül mekamonunun saldırıları ortalama bir ihtimalle dodgelayabilmesini sağlar",0,30,"dodge",2)
dodge_booster_kademe3 = consumable("dodge booster 3.kademe","İçinde hızla dolaşan tuhaf partiküllerin olduğu bu kapsül mekamonunun saldırıları yüksek bir ihtimalle dodgelayabilmesini sağlar",0,40,"dodge",3)
speed_booster_kademe1 = consumable("speed booster 1. kademe","Mekamonuzunun hız statını yüzdelik olarak (10) arttırır",0,25,"speed",1)
speed_booster_kademe2 = consumable("speed booster 2. kademe","Mekamonuzunun hız statını yüzdelik olarak (20) arttırır",0,45,"speed",2)
speed_booster_kademe3 = consumable("speed booster 3. kademe","Mekamonuzunun hız statını yüzdelik olarak (30) arttırır",0,65,"speed",3)
pp_up_kademe_1 = consumable("pp up 1. kademe","-Favori Trainerım olan N'in kartının anısına- mekamonunuzun herhangi bir yeteneğinin kullanım hakkını bir savaşlığına arttırır",0,50,"pp up",1)
meka_ball = consumable("meka ball","Vahşi mekamonları yakalamak için kullanılır",0,50,"ball",1)











ürün_listesi = [şarj_kapsülü_kademe1,şarj_kapsülü_kademe2,şarj_kapsülü_kademe3,weakness_booster_kademe1,weakness_booster_kademe2,weakness_booster_kademe3,dodge_booster_kademe1,dodge_booster_kademe2,dodge_booster_kademe3,speed_booster_kademe1,speed_booster_kademe2,speed_booster_kademe3,pp_up_kademe_1,meka_ball]










def kaçış(x,y):
    if y-x >=0:
        fark = y-x
        if 40 >= fark >= 30:
            kaçış_bükme = 80
        elif 30 > fark >= 20:
            kaçış_bükme = 60
        elif 20 > fark >= 10:
            kaçış_bükme = 40
        else:
            kaçış_bükme = 20
        return kaçış_bükme
    else:
        fark = y-x
        mutlak_fark = abs(fark)
        if 40 >= mutlak_fark >= 30:
            kaçış_bükme = 4
        elif 30 > mutlak_fark >= 20:
            kaçış_bükme = 8
        elif 20 > mutlak_fark >= 10:
            kaçış_bükme = 12
        else:
            kaçış_bükme = 16
        return kaçış_bükme

          



mekamon_1 = canlı("dikaçu","elektrik",1,0,100,300,"Yanaklarındaki keseciklerde elektrik biriktiren, küçük ama inanılmaz hızlı elektrik faresi.",resim5,10,"")
mekamon_2 = canlı("çizard","ateş",1,0,150,220,"Ağzından her şeyi eritebilecek güçte alevler püskürten, gökyüzünün ateşli hakimi",resim1,20,"")
mekamon_3 = canlı("tosbağa","su",1,0,250,175,"Sırtındaki devasa toplardan çelik delgici tazyiğinde su fışkırtan zırhlı tank.",resim2,1,"")
mekamon_4 = canlı("obesaur","çimen",1,0,200,200,"Sırtındaki dev çiçekten güneş enerjisi toplayarak doğanın gücünü yönlendiren dinozor.",resim4,99,"")
mekamon_5 = canlı("karchomp","toprak",1,0,180,250,"Jet uçaklarıyla yarışacak hızda uçabilen, karaların ve gökyüzünün acımasız avcısı.",resim3,3,"")


yetenek_mekamon_1 = {"VoltTackle":{"Hasar" :mekamon_1.güç * (5/100), "Kullanım Hakkı" :5,"Tür" :"Elektrik"},"ThunderBolt":{"Hasar" : mekamon_1.güç * (10/100),"Kullanım Hakkı" :3,"Tür" :"Elektrik"}}
yetenek_mekamon_2 = {"Flame Thrower":{"Hasar" :mekamon_2.güç * (5/100), "Kullanım Hakkı" :5,"Tür" :"Ateş"},"Fire Blitz":{"Hasar" :mekamon_2.güç * (10/100),"Kullanım Hakkı" :3,"Tür" :"Ateş"}}
yetenek_mekamon_3 = {"Hydro Pump":{"Hasar" :mekamon_3.güç * (5/100), "Kullanım Hakkı" :5,"Tür" :"Su"},"Water Gun":{"Hasar" :mekamon_3.güç * (10/100),"Kullanım Hakkı" :3,"Tür" :"Su"}}
yetenek_mekamon_4 = {"Razor Leaf":{"Hasar" :mekamon_4.güç * (5/100), "Kullanım Hakkı" :5,"Tür" :"Çimen"},"Solar Beam":{"Hasar" :mekamon_4.güç * (10/100), "Kullanım Hakkı" :3,"Tür" :"Çimen"}}
yetenek_mekamon_5 = {"DragonClaw":{"Hasar" :mekamon_5.güç * (5/100), "Kullanım Hakkı" :5,"Tür" :"Toprak"},"Earthquake":{"Hasar" :mekamon_5.güç * (10/100),"Kullanım Hakkı" :3,"Tür":"Toprak"}}

mekamon_1 = canlı("dikaçu","elektrik",1,0,150,350,"Yanaklarındaki keseciklerde elektrik biriktiren, küçük ama inanılmaz hızlı elektrik faresi.",resim5,100,yetenek_mekamon_1)
mekamon_2 = canlı("çizard","ateş",1,0,150,350,"Ağzından her şeyi eritebilecek güçte alevler püskürten, gökyüzünün ateşli hakimi",resim1,100,yetenek_mekamon_2)
mekamon_3 = canlı("tosbağa","su",1,0,150,350,"Sırtındaki devasa toplardan çelik delgici tazyiğinde su fışkırtan zırhlı tank.",resim2,100,yetenek_mekamon_3)
mekamon_4 = canlı("obesaur","çimen",1,0,150,350,"Sırtındaki dev çiçekten güneş enerjisi toplayarak doğanın gücünü yönlendiren dinozor.",resim4,100,yetenek_mekamon_4)
mekamon_5 = canlı("karchomp","toprak",1,0,150,350,"Jet uçaklarıyla yarışacak hızda uçabilen, karaların ve gökyüzünün acımasız avcısı.",resim3,100,yetenek_mekamon_5)






kasa = {mekamon_5:15,
        mekamon_1:5,
        mekamon_3:15,
        mekamon_4:15,
        "Eyvah mekamon kaçtı":50}

cep = []
eşya_cebi = []
eşya_cebi_isim = []
yoldaş = mekamon_4

saldırı_feyk = list(yoldaş.yetenek.values())
max_pp = saldırı_feyk[0]["Kullanım Hakkı"]
max_pp_1 = saldırı_feyk[1]["Kullanım Hakkı"]

def kaydet():
        veri = {"meka_para":meka_para,
            "meka_ball_adet":meka_ball.adet,
            "yoldaş":vars(yoldaş),
            "cep":[vars(m) for m in cep],
            "eşya_cebi" :[vars(e)for e in eşya_cebi]}
        metin = json.dumps(veri, sort_keys=True)
        kayıt_mühürü = hashlib.sha256((metin + gizli_anahtar).encode()).hexdigest()
        with open("kayıt.json", "w", encoding="utf-8") as f:
            json.dump({"veri": veri, "kayıt_mühürü": kayıt_mühürü}, f, ensure_ascii=False, indent=4)

def yükle():
    global meka_para
    global meka_ball
    global yoldaş
    global cep
    global eşya_cebi
    with open("kayıt.json", "r", encoding="utf-8") as f:
        dosya = json.load(f)
    veri = dosya["veri"]
    mühür = dosya["kayıt_mühürü"]

    metin = json.dumps(veri, sort_keys=True)
    doğrulama_mühürü = hashlib.sha256((metin + gizli_anahtar).encode()).hexdigest()
    if doğrulama_mühürü != mühür:
        time.sleep(3)
        print("Naughty naughty geldiğin yere geri dön")
        time.sleep(10)
        os.remove("kayıt.json")
        sys.exit()
    meka_para = veri["meka_para"]
    meka_ball.adet = veri["meka_ball_adet"]
    yoldaş = canlı(**veri["yoldaş"])
    cep = [canlı(**m) for m in veri["cep"]]
    eşya_cebi = [consumable(**e) for e in veri["eşya_cebi"]]

if os.path.exists("kayıt.json"):
    if input("Kayıt BULUNDU  1-Devam Et 2-Yeni oyun ") == "1":
        yükle()

while aktif_1:
    mekamon_bilgi = f"İsim : {yoldaş.ad}\nSınıf : {yoldaş.tür}\nSeviye : {yoldaş.seviye}\nCan : {yoldaş.can}\nGüç : {yoldaş.güç}\nHız : {yoldaş.hız}\nHakkında : {yoldaş.bilgi}\nGörsel : {yoldaş.art}\nYetenekler : {yoldaş.yetenek} "
    dodge_ihtimali = 0
    yoldaş_max_can = yoldaş.can
    print("Merhaba Trainer Hoş Geldin !!!")
    seçim = input("1-SAVAŞ\n2-MAĞAZA\n3-YAKALA\n4-YOLDAŞ&ENVANTER\n5-EMEĞİ GEÇENLER\n6-KAYDET&ÇIK\n")
    if seçim == "1":
        yoldaş_base_hız = yoldaş.hız


        canı = round(100 + (10*(yoldaş.seviye**(9/5))))

        hasarı = round(300 + (10*(yoldaş.seviye**(8/5))))

        hızı = round(80 + (10*(yoldaş.seviye*(6/5))))


        düşman_1 = canlı("monix","toprak",1,0,canı,hasarı,"","",2,"")

        düşman_2 = canlı("mersian","normal",1,0,canı,hasarı,"","",2,"")

        düşman_3 = canlı("zapdoş","elektrik",1,0,canı,hasarı,"","",3,"")

        düşman_4 = canlı("meww???","psişik",1,0,canı,hasarı,"","",4,"")

        düşman_5 = canlı("articduo","su",1,0,canı,hasarı,"","",5,"")

        yetenek_mekamon_6 = {"Rock Throw":{"Hasar" :düşman_1.güç * (5/100), "Kullanım Hakkı" :999,"Tür" :"Toprak"},"StoneEdge":{"Hasar" :düşman_1.güç * (10/100),"Kullanım Hakkı" :999,"Tür" :"Toprak"}}
        yetenek_mekamon_7 = {"Slash":{"Hasar" :düşman_2.güç * (5/100), "Kullanım Hakkı" :999,"Tür" :"Normal"},"Hyper Beam":{"Hasar" :düşman_2.güç * (10/100),"Kullanım Hakkı" :999,"Tür" :"Normal"}}
        yetenek_mekamon_8 = {"Discharge":{"Hasar" :düşman_3.güç * (5/100), "Kullanım Hakkı" :999,"Tür" :"Elektrik"},"Thunder":{"Hasar" :düşman_3.güç * (10/100),"Kullanım Hakkı" :999,"Tür" :"Elektrik"}}
        yetenek_mekamon_9 = {"Confusion":{"Hasar" :düşman_4.güç * (5/100), "Kullanım Hakkı" :999,"Tür" :"Psişik"},"Aura Sphere":{"Hasar" :düşman_4.güç * (10/100),"Kullanım Hakkı" :999,"Tür" :"Psişik"}}
        yetenek_mekamon_10 = {"Ice Beam":{"Hasar" :düşman_5.güç * (5/100), "Kullanım Hakkı" :999,"Tür" :"Su"},"Blizzard":{"Hasar" :düşman_5.güç * (10/100),"Kullanım Hakkı" :999,"Tür" :"Su"}}



        düşman_1 = canlı("mon1ix","toprak",1,100,canı,hasarı,"Kaya ve Yer tipi kaya yılanı Pokémon'dur. Dev kayalardan oluşan gövdesiyle yeraltında büyük tüneller açarak yüksek hızda hareket eder.",resim6,hızı,yetenek_mekamon_6)

        düşman_2 = canlı("mersian","normal",1,100,canı,hasarı,"Elektrik ve Uçuş tipi efsanevi kuş Pokémon'dur. Yıldırımları ve fırtınaları kontrol etme gücüne sahiptir, kanat çırptığında yoğun elektrik akımları üretir.",resim7,hızı,yetenek_mekamon_7)

        düşman_3 = canlı("zapdoş","elektrik",1,100,canı,hasarı,"Normal tip kedi Pokémon'dur ve Meowth'un evrimidir. Zarif duruşu, alnındaki kırmızı mücevheri ve oldukça hırçın, gururlu doğasıyla bilinir.",resim8,hızı,yetenek_mekamon_8)

        düşman_4 = canlı("meww???","psişik",1,100,canı,hasarı,"Psişik tip mistik Pokémon'dur. Tüm Pokémonların genetik kodunu DNA'sında taşıdığına inanılır, bu yüzden neredeyse dünyadaki tüm saldırı yeteneklerini öğrenebilir.",resim9,hızı,yetenek_mekamon_9)

        düşman_5 = canlı("articduo","su",1,100,canı,hasarı,"Buz ve Uçuş tipi efsanevi kuş Pokémon'dur. Havadaki nemi dondurarak kar yağdırabilir ve kanatlarını çırptığında şiddetli kar fırtınaları yaratır.",resim10,hızı,yetenek_mekamon_10)



        düşmanlar = {düşman_1:20,düşman_2:20,düşman_3:20,düşman_4:1,düşman_5:20}

        düşman = random.choices(population=list(düşmanlar.keys()),weights=list(düşmanlar.values()),k=1)[0]

        düşman_bilgi = f"İsim : {düşman.ad}\nSınıf : {düşman.tür}\nSeviye : {düşman.seviye}\nCan : {düşman.can}\nGüç : {düşman.güç}\nHız : {düşman.hız}\nHakkında : {düşman.bilgi}\nGörsel : {düşman.art}\nYetenekler : {düşman.yetenek} "

        temizle()
        print("Eşleştiriliyor")
        time.sleep(1)
        temizle()
        print("Eşleştiriliyor.")
        time.sleep(1)
        temizle()
        print("Eşleştiriliyor..")
        time.sleep(1)
        temizle()
        print("Eşleştiriliyor...")
        time.sleep(2)
        print(f"Rakip Bulundu !!")
        time.sleep(3)
        temizle()
        print(f"Rakip : {düşman.ad}")
        time.sleep(4)
        temizle()
        saldırı_feyk = list(yoldaş.yetenek.values())
        saldırı_adı = list(yoldaş.yetenek.keys())
        saldırı_pp = saldırı_feyk[0]["Kullanım Hakkı"]
        saldırı_pp_1 = saldırı_feyk[1]["Kullanım Hakkı"]
        saldırı_isim = saldırı_adı[0]
        saldırı_isim_1 = saldırı_adı[1]
        aktif_4 = True
        while aktif_4:
            print(f"            Mevcut Canlar\nYoldaş : {yoldaş.can}            Düşman:{düşman.can}\n")
            if yoldaş.hız > düşman.hız:
                öncelik = "yoldaşın"
            elif düşman.hız > yoldaş.hız:
                öncelik = "düşmanın"
            else:
                zar = random.randint(1,2)
                if zar == 1:
                    öncelik = "yoldaşın"
                else:
                    öncelik = "düşmanın"
            if öncelik == "yoldaşın" and (yoldaş.can > 0 and düşman.can > 0):                          
                            seçim_4 = input("1-SALDIR      3-BİLGİ\n2-EŞYA        4-KAÇ\n")
                            if seçim_4 == "1":
                                time.sleep(0.5)
                                değer = yoldaş.saldır_yoldaş(düşman)
                                weakness_katlayıcı = 0
                                if değer == 1:
                                    saldırı_pp -= 1
                                    time.sleep(0.5)
                                    print(f"Bu saldırı için kalan hakkınız {saldırı_pp}")
                                elif değer == 2:
                                    saldırı_pp_1 -= 1
                                    time.sleep(0.5)
                                    print(f"Bu saldırı için kalan hakkınız {saldırı_pp_1}")
                                time.sleep(3)
                                temizle()
                                if düşman.can > 0:
                                    dodgelama_ihtimali = random.randint(1,100)
                                    if dodgelama_ihtimali <= dodge_ihtimali:
                                        print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                                    else:
                                        düşman.saldır_düşman(yoldaş)
                                    time.sleep(3)
                                    temizle()
                                    if yoldaş.can == 0:
                                        aktif_4 = False
                                        time.sleep(0.5)
                                        print(f"Tebrikler Kazanan {düşman.ad}")
                                        time.sleep(1)
                                        kazanma_hali = "lose"
                                        yoldaş.can = yoldaş_max_can
                                        yoldaş.exp_kazan()
                                        time.sleep(3)
                                        temizle()
                                        mağlubiyet_harcı = random.randint(20,25)
                                        meka_para -= mağlubiyet_harcı
                                        print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                        time.sleep(1)
                                        print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                        time.sleep(1)
                                        if meka_para < 0:
                                            print("Evinize İcra Talebi Gönderildi ;)")
                                        weakness_katlayıcı = 0
                                        yoldaş.hız = yoldaş_base_hız
                                        time.sleep(4)
                                        temizle()
                                else:
                                    aktif_4 = False
                                    time.sleep(0.5)
                                    print(f"Tebrikler Kazanan {yoldaş.ad}")
                                    time.sleep(1)
                                    kazanma_hali = "win"
                                    yoldaş.can = yoldaş_max_can
                                    yoldaş.exp_kazan()
                                    time.sleep(3)
                                    temizle()
                                    weakness_katlayıcı = 0
                                    ödül_parası = random.randint(20,30)
                                    meka_para += ödül_parası
                                    time.sleep(0.5)
                                    print(f"Tebrikler ödül olarak {ödül_parası} mekapara kazandınız")
                                    time.sleep(1)
                                    print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                    weakness_katlayıcı = 0
                                    yoldaş.hız = yoldaş_base_hız
                                    time.sleep(4)
                                    temizle()                    
                            elif seçim_4 == "2":
                                time.sleep(0.5)
                                aktif_6 = True
                                while aktif_6:
                                    if len(eşya_cebi) > 0:                                            
                                        b = 1
                                        print("Cepteki Eşyaların")
                                        for eşya in eşya_cebi:
                                            print(str(b),"-",eşya.isim," Adet->",eşya.adet)
                                            b += 1
                                        seçim_11 = input("Kullanmak İstediğiniz Eşya Numarasını Girin(iptal etmek için '0' girin) ")
                                        if seçim_11.isdigit():
                                            if seçim_11 == "0":
                                                time.sleep(1.5)
                                                temizle()
                                                break
                                            elif int(seçim_11) > len(eşya_cebi):
                                                print("Böyle Bir Eşya Bulunamadı")
                                                time.sleep(2.5)
                                                temizle()
                                            elif int(seçim_11) <= len(eşya_cebi):
                                                time.sleep(1.5)
                                                temizle()
                                                index_değeri_2 = int(seçim_11) - 1
                                                kullanılacak_eşya = eşya_cebi[index_değeri_2]
                                                if kullanılacak_eşya.tür == "debuff" and kullanılacak_eşya.adet > 0:
                                                        print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                        time.sleep(2.5)
                                                        temizle()
                                                        weakness_katlayıcı = 0.5 * int(kullanılacak_eşya.kademe)
                                                        kullanılacak_eşya.adet -= 1
                                                        aktif_6 = False
                                                        
                                                elif kullanılacak_eşya.tür == "dodge" and kullanılacak_eşya.adet > 0:
                                                    print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                    time.sleep(2.5)
                                                    temizle()
                                                    dodge_ihtimali = 10 * int(kullanılacak_eşya.kademe)
                                                    kullanılacak_eşya.adet -=1
                                                    aktif_6 = False
                                                    
                                                elif kullanılacak_eşya.tür == "can" and kullanılacak_eşya.adet > 0:
                                                    print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                    time.sleep(2.5)
                                                    temizle()
                                                    arttırılacak_can = 25 * int(kullanılacak_eşya.kademe)
                                                    aradaki_fark = yoldaş_max_can - yoldaş.can
                                                    if aradaki_fark <= arttırılacak_can:
                                                        yoldaş.can += aradaki_fark
                                                    else:
                                                        yoldaş.can += arttırılacak_can
                                                    kullanılacak_eşya.adet -=1
                                                    if kullanılacak_eşya.adet == 0:
                                                            eşya_cebi.remove(kullanılacak_eşya)
                                                    time.sleep(3)
                                                    temizle()
                                                    dodgelama_ihtimali = random.randint(1,100)
                                                    if dodgelama_ihtimali <= dodge_ihtimali:
                                                        print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                                                    else:
                                                            düşman.saldır_düşman(yoldaş)
                                                            if yoldaş.can == 0:
                                                                aktif_4 = False
                                                                time.sleep(0.5)
                                                                print(f"Tebrikler Kazanan {düşman.ad}")
                                                                kazanma_hali = "lose"
                                                                yoldaş.can = yoldaş_max_can
                                                                mağlubiyet_harcı = random.randint(20,25)
                                                                meka_para -= mağlubiyet_harcı
                                                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                                                time.sleep(1)
                                                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                                                time.sleep(1)
                                                                weakness_katlayıcı = 0
                                                                yoldaş.hız = yoldaş_base_hız
                                                                if meka_para < 0:
                                                                    print("Evinize İcra Talebi Gönderildi ;)")
                                                    if kullanılacak_eşya.adet == 0:
                                                        eşya_cebi.remove(kullanılacak_eşya)
                                                    time.sleep(3)
                                                    temizle()
                                                    aktif_6 = False
                                                    

                                                elif kullanılacak_eşya.tür == "speed" and kullanılacak_eşya.adet > 0:
                                                    print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                    time.sleep(2.5)
                                                    temizle()
                                                    arttırılacak_hız = (yoldaş.hız * (10 * kullanılacak_eşya.kademe)) / 100
                                                    yoldaş.hız += arttırılacak_hız
                                                    print(f"Mekamonunuzun hızı {arttırılacak_hız} artarak {yoldaş.hız} oldu !!")
                                                    kullanılacak_eşya.adet -= 1
                                                    time.sleep(3)
                                                    temizle()
                                                    aktif_6 = False

                                                elif kullanılacak_eşya.tür == "pp up" and kullanılacak_eşya.adet > 0 and((saldırı_pp < max_pp) or(saldırı_pp_1 < max_pp_1)):
                                                        print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                        print("")
                                                        time.sleep(2.5)
                                                        temizle()
                                                        print(f"1-{saldırı_isim} Kullanım hakkı : {saldırı_pp}  2-{saldırı_isim_1} Kullanım hakkı : {saldırı_pp_1}")
                                                        değer_1 = yoldaş.pp_arttır()
                                                        if değer_1 == 1:
                                                            saldırı_pp += 1
                                                        elif değer_1 == 2:
                                                            saldırı_pp_1 += 1
                                                        kullanılacak_eşya.adet -= 1
                                                        time.sleep(3)
                                                        temizle()
                                                        dodgelama_ihtimali = random.randint(1,100)

                                                        if dodgelama_ihtimali <= dodge_ihtimali:
                                                            print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                                                        else:
                                                            düşman.saldır_düşman(yoldaş)
                                                            time.sleep(3)
                                                            temizle()
                                                            if yoldaş.can == 0:
                                                                aktif_4 = False
                                                                time.sleep(0.5)
                                                                print(f"Tebrikler Kazanan {düşman.ad}")
                                                                time.sleep(1)
                                                                kazanma_hali = "lose"
                                                                yoldaş.can = yoldaş_max_can
                                                                yoldaş.exp_kazan()
                                                                time.sleep(3)
                                                                temizle()
                                                                mağlubiyet_harcı = random.randint(20,25)
                                                                meka_para -= mağlubiyet_harcı
                                                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                                                time.sleep(1)
                                                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                                                time.sleep(1)
                                                                weakness_katlayıcı = 0
                                                                yoldaş.hız = yoldaş_base_hız
                                                                if meka_para < 0:
                                                                    print("Evinize İcra Talebi Gönderildi ;)")
                                                                time.sleep(4)
                                                                temizle()
                                                        aktif_6 = False
                                                elif kullanılacak_eşya.tür == "ball":
                                                    print("Hata : Sadece vahşi mekamonları yakalayabilirsiniz")
                                                    time.sleep(3)
                                                    temizle()

                                                else:
                                                    print("Hata : Bir değer max sınırının üzerine çıkamaz ")
                                                    time.sleep(3)
                                                    temizle()
                                        else:
                                            print("Hata : Sayı harici değer")
                                            time.sleep(3)
                                            temizle()
                                                    

                                                
                                    else:
                                        print("Şuan cebinizde hiç eşya yok")
                                        time.sleep(2.5)
                                        temizle()
                                        aktif_6 = False
                                        break
                                    if kullanılacak_eşya.adet == 0:
                                                        eşya_cebi.remove(kullanılacak_eşya)
                                        

                            elif seçim_4 == "3":
                                seçim_5 = input("1-Yoldaşını Görüntüle 2-Rakibini Görüntüle 3-Geri")
                                if seçim_5 == "1":
                                        time.sleep(1)
                                        print(mekamon_bilgi)
                                        print("")
                                        time.sleep(1.5)
                                        continue
                                elif seçim_5 == "2":
                                        time.sleep(1)
                                        print(düşman_bilgi)
                                        print("")
                                        time.sleep(1.5)
                                        continue
                                elif seçim_5 == "3":
                                        time.sleep(1.5)
                                        temizle()
                                        continue
                                else:
                                        print("Hata")
                                        time.sleep(2)
                                        continue
                            elif seçim_4 == "4":
                                ihtimal = random.randint(1,100)
                                olaslık_bükme = kaçış(düşman.hız,yoldaş.hız)
                                if ihtimal <= olaslık_bükme:
                                    aktif_4 = False
                                    time.sleep(3)
                                    print("Kaçmayı Başardın")
                                    weakness_katlayıcı = 0
                                    time.sleep(3)
                                    temizle()
                                else:
                                    print(f"Kaçmadın Yolun {düşman.ad} tarafından kesildi")
                                    time.sleep(3)
                                    temizle()
                                    if düşman.can > 0:
                                        print("")
                                        dodgelama_ihtimali = random.randint(1,100)

                                        if dodgelama_ihtimali <= dodge_ihtimali:
                                            print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                                            time.sleep(3)
                                            temizle()
                                        else:
                                            düşman.saldır_düşman(yoldaş)
                                            time.sleep(3)
                                            temizle()
                                            if yoldaş.can == 0:
                                                aktif_4 = False
                                                time.sleep(0.5)
                                                print(f"Tebrikler Kazanan {düşman.ad}")
                                                time.sleep(1)
                                                kazanma_hali = "lose"
                                                yoldaş.can = yoldaş_max_can
                                                yoldaş.exp_kazan()
                                                time.sleep(3)
                                                temizle()
                                                mağlubiyet_harcı = random.randint(20,25)
                                                meka_para -= mağlubiyet_harcı
                                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                                time.sleep(1)
                                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                                time.sleep(1)
                                                weakness_katlayıcı = 0
                                                yoldaş.hız = yoldaş_base_hız
                                                if meka_para < 0:
                                                    print("Evinize İcra Talebi Gönderildi ;)")
                                                time.sleep(4)
                                                temizle()
                            else:
                                print("Hata")
                                time.sleep(2)
                                continue 
            elif öncelik == "düşmanın" and (yoldaş.can > 0 and düşman.can > 0):
                seçim_4 = input("1-SALDIR      3-BİLGİ\n2-EŞYA        4-KAÇ\n")
                time.sleep(1.5)
                if yoldaş.can == 0:
                    aktif_4 = False
                    time.sleep(0.5)
                    print(f"Tebrikler Kazanan {düşman.ad}")
                    time.sleep(1)
                    kazanma_hali = "lose"
                    yoldaş.can = yoldaş_max_can
                    yoldaş.exp_kazan()
                    time.sleep(3)
                    temizle()
                    mağlubiyet_harcı = random.randint(20,25)
                    meka_para -= mağlubiyet_harcı
                    print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                    time.sleep(1)
                    print(f"Güncel Meka Para Miktarınız : {meka_para}")
                    time.sleep(1)
                    weakness_katlayıcı = 0
                    yoldaş.hız = yoldaş_base_hız
                    if meka_para < 0:
                        print("Evinize İcra Talebi Gönderildi ;)")
                if seçim_4 == "4":
                    ihtimal = random.randint(1,100)
                    olaslık_bükme = kaçış(düşman.hız,yoldaş.hız)
                    if ihtimal <= olaslık_bükme:
                        aktif_4 = False
                        aktif_5 = False
                        time.sleep(1)
                        print("Kaçmayı Başardın")
                        weakness_katlayıcı = 0
                        time.sleep(3)
                        temizle()
                    else:
                        print(f"Kaçmadın Yolun {düşman.ad} tarafından kesildi")
                        time.sleep(3)
                        temizle()
                        dodgelama_ihtimali = random.randint(1,100)

                        if dodgelama_ihtimali <= dodge_ihtimali:
                            print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                            time.sleep(3)
                            temizle()
                        else:
                            düşman.saldır_düşman(yoldaş)
                            time.sleep(3)
                            temizle()
                            if yoldaş.can == 0:
                                aktif_4 = False
                                time.sleep(0.5)
                                print(f"Tebrikler Kazanan {düşman.ad}")
                                time.sleep(1)
                                kazanma_hali = "lose"
                                yoldaş.can = yoldaş_max_can
                                yoldaş.exp_kazan()
                                time.sleep(3)
                                temizle()
                                mağlubiyet_harcı = random.randint(20,25)
                                meka_para -= mağlubiyet_harcı
                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                time.sleep(1)
                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                time.sleep(1)
                                weakness_katlayıcı = 0
                                yoldaş.hız = yoldaş_base_hız
                                if meka_para < 0:
                                    print("Evinize İcra Talebi Gönderildi ;)")
                            time.sleep(3)
                            temizle()
                elif seçim_4 == "1":
                    dodgelama_ihtimali = random.randint(1,100)

                    if dodgelama_ihtimali <= dodge_ihtimali:
                        print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                        time.sleep(3)
                        temizle()
                    else:
                        düşman.saldır_düşman(yoldaş)
                        time.sleep(3)
                        if yoldaş.can == 0:
                            aktif_4 = False
                            time.sleep(0.5)
                            print(f"Tebrikler Kazanan {düşman.ad}")
                            time.sleep(3)
                            temizle()
                            kazanma_hali = "lose"
                            yoldaş.can = yoldaş_max_can
                            yoldaş.exp_kazan()
                            mağlubiyet_harcı = random.randint(20,25)
                            meka_para -= mağlubiyet_harcı
                            print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                            time.sleep(1)
                            print(f"Güncel Meka Para Miktarınız : {meka_para}")
                            time.sleep(1)
                            weakness_katlayıcı = 0
                            yoldaş.hız = yoldaş_base_hız
                            if meka_para < 0:
                                print("Evinize İcra Talebi Gönderildi ;)")
                            time.sleep(3)
                            temizle()
                        else:
                            time.sleep(1.5)
                            değer = yoldaş.saldır_yoldaş(düşman)
                            weakness_katlayıcı = 0
                            time.sleep(1.5)
                            if değer == 1:
                                saldırı_pp -= 1
                                time.sleep(0.5)
                                print(f"Bu saldırı için kalan hakkınız {saldırı_pp}")
                                time.sleep(3)
                                aktif_5 = False
                            elif değer == 2:
                                saldırı_pp_1 -= 1
                                time.sleep(0.5)
                                print(f"Bu saldırı için kalan hakkınız {saldırı_pp_1}")
                                time.sleep(3)
                                aktif_5 = False
                            temizle()
                            if düşman.can == 0:
                                aktif_4 = False
                                aktif_5 = False
                                time.sleep(0.5)
                                print(f"Tebrikler Kazanan {yoldaş.ad}")
                                time.sleep(3)
                                kazanma_hali = "win"
                                yoldaş.can = yoldaş_max_can
                                yoldaş.exp_kazan()
                                time.sleep(3)
                                temizle()
                                ödül_parası = random.randint(20,30)
                                meka_para += ödül_parası
                                time.sleep(0.5)
                                print(f"Tebrikler ödül olarak {ödül_parası} mekapara kazandınız")
                                time.sleep(1)
                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                weakness_katlayıcı = 0
                                yoldaş.hız = yoldaş_base_hız
                                time.sleep(4)
                                temizle()
                elif seçim_4 == "2":
                            aktif_6 = True
                            while aktif_6:     
                                    sayı = len(eşya_cebi)                                      
                                    if len(eşya_cebi) > 0:                                            
                                        b = 1
                                        print("Cepteki Eşyaların")
                                        for eşya in eşya_cebi:
                                            print(str(b),"-",eşya.isim," Adet->",eşya.adet)
                                            b += 1
                                        seçim_11 = input("Kullanmak İstediğiniz Eşya Numarasını Girin(iptal etmek içim '0' girin) ")
                                        if seçim_11.isdigit():
                                            if seçim_11 == "0":
                                                time.sleep(1.5)
                                                temizle()
                                                break
                                            elif int(seçim_11) > len(eşya_cebi):
                                                print("Böyle Bir Eşya Bulunamadı")
                                                time.sleep(2.5)
                                                temizle()
                                            elif int(seçim_11) <= len(eşya_cebi):
                                                time.sleep(1.5)
                                                temizle()
                                                index_değeri_2 = int(seçim_11) - 1
                                                kullanılacak_eşya = eşya_cebi[index_değeri_2]
                                                if kullanılacak_eşya.tür == "debuff" and kullanılacak_eşya.adet > 0:
                                                        print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                        time.sleep(2.5)
                                                        temizle()
                                                        weakness_katlayıcı = 0.5 * int(kullanılacak_eşya.kademe)
                                                        kullanılacak_eşya.adet -= 1
                                                        aktif_6 = False
                                                        
                                                elif kullanılacak_eşya.tür == "dodge" and kullanılacak_eşya.adet > 0:
                                                    print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                    time.sleep(2.5)
                                                    temizle()
                                                    dodge_ihtimali = 10 * int(kullanılacak_eşya.kademe)
                                                    kullanılacak_eşya.adet -=1
                                                    aktif_6 = False
                                                    
                                                elif kullanılacak_eşya.tür == "can" and kullanılacak_eşya.adet > 0:
                                                    print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                    time.sleep(2.5)
                                                    temizle()
                                                    arttırılacak_can = 25 * int(kullanılacak_eşya.kademe)
                                                    aradaki_fark = yoldaş_max_can - yoldaş.can
                                                    if aradaki_fark <= arttırılacak_can:
                                                        yoldaş.can += aradaki_fark
                                                    else:
                                                        yoldaş.can += arttırılacak_can
                                                    kullanılacak_eşya.adet -=1
                                                    if kullanılacak_eşya.adet == 0:
                                                            eşya_cebi.remove(kullanılacak_eşya)
                                                    time.sleep(3)
                                                    temizle()
                                                    dodgelama_ihtimali = random.randint(1,100)

                                                    if dodgelama_ihtimali <= dodge_ihtimali:
                                                        print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                                                    else:
                                                            düşman.saldır_düşman(yoldaş)
                                                            if yoldaş.can == 0:
                                                                aktif_4 = False
                                                                time.sleep(0.5)
                                                                print(f"Tebrikler Kazanan {düşman.ad}")
                                                                time.sleep(3)
                                                                kazanma_hali = "lose"
                                                                yoldaş.can = yoldaş_max_can
                                                                yoldaş.exp_kazan()
                                                                time.sleep(3)
                                                                temizle()
                                                                mağlubiyet_harcı = random.randint(20,25)
                                                                meka_para -= mağlubiyet_harcı
                                                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                                                time.sleep(1)
                                                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                                                time.sleep(1)
                                                                weakness_katlayıcı = 0
                                                                yoldaş.hız = yoldaş_base_hız
                                                                if meka_para < 0:
                                                                    print("Evinize İcra Talebi Gönderildi ;)")
                                                    time.sleep(3)
                                                    temizle()
                                                    aktif_6 = False
                                                    
                                                elif kullanılacak_eşya.tür == "speed" and kullanılacak_eşya.adet > 0:
                                                    print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                    time.sleep(1)
                                                    arttırılacak_hız = (yoldaş.hız * (10 * kullanılacak_eşya.kademe)) / 100
                                                    yoldaş.hız += arttırılacak_hız
                                                    print(f"Mekamonunuzun hızı {arttırılacak_hız} artarak {yoldaş.hız} oldu !!")
                                                    kullanılacak_eşya.adet -= 1
                                                    time.sleep(2.5)
                                                    temizle()
                                                    aktif_6 = False

                                                elif kullanılacak_eşya.tür == "pp up" and kullanılacak_eşya.adet > 0 and ((saldırı_pp < max_pp) or(saldırı_pp_1 < max_pp_1)):
                                                        print(f"{kullanılacak_eşya.isim} kullanıldı")
                                                        print("")
                                                        time.sleep(1)
                                                        print(f"1-{saldırı_isim} Kullanım hakkı : {saldırı_pp}  2-{saldırı_isim_1} Kullanım hakkı : {saldırı_pp_1}")
                                                        değer_2 = yoldaş.pp_arttır()
                                                        if değer_2 == 1:
                                                            saldırı_pp += 1
                                                        elif değer_2 == 2:
                                                            saldırı_pp_1 += 1
                                                        kullanılacak_eşya.adet -= 1
                                                        time.sleep(3)
                                                        temizle()
                                                        dodgelama_ihtimali = random.randint(1,100)

                                                        if dodgelama_ihtimali <= dodge_ihtimali:
                                                            print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                                                        else:
                                                            düşman.saldır_düşman(yoldaş)
                                                            time.sleep(3)
                                                            temizle()
                                                            if yoldaş.can == 0:
                                                                aktif_4 = False
                                                                time.sleep(0.5)
                                                                print(f"Tebrikler Kazanan {düşman.ad}")
                                                                time.sleep(3)
                                                                temizle()
                                                                kazanma_hali = "lose"
                                                                yoldaş.can = yoldaş_max_can
                                                                yoldaş.exp_kazan()
                                                                time.sleep(3)
                                                                temizle()
                                                                mağlubiyet_harcı = random.randint(20,25)
                                                                meka_para -= mağlubiyet_harcı
                                                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                                                time.sleep(1)
                                                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                                                time.sleep(1)
                                                                weakness_katlayıcı = 0
                                                                yoldaş.hız = yoldaş_base_hız
                                                                if meka_para < 0:
                                                                    print("Evinize İcra Talebi Gönderildi ;)")
                                                                time.sleep(4)
                                                                temizle()
                                                        aktif_6 = False
                                                else:
                                                    print("Hata : Bir değer max sınırının üzerine çıkamaz ")
                                        else:
                                            print("Hata : Sayı harici değer")
                                            time.sleep(3)
                                            temizle()
                                                
                                    else:
                                        print("Şuan cebinizde hiç eşya yok")
                                        time.sleep(2.5)
                                        temizle()
                                        aktif_6 = False
                                        break
                                    if kullanılacak_eşya.adet == 0:
                                                        eşya_cebi.remove(kullanılacak_eşya)
                elif seçim_4 == "3":
                    seçim_5 = input("1-Yoldaşını Görüntüle 2-Rakibini Görüntüle 3-Geri")
                    if seçim_5 == "1":
                        time.sleep(1)
                        print(mekamon_bilgi)
                        print("")
                        time.sleep(1.5)
                        continue
                    elif seçim_5 == "2":
                        time.sleep(1)
                        print(düşman_bilgi)
                        print("")
                        time.sleep(1.5)
                    elif seçim_5 == "3":
                        time.sleep(1.5)
                        temizle()
                    else:                                        
                        print("Hata")
                        time.sleep(2)
                elif seçim_4 == "4":
                    ihtimal = random.randint(1,100)
                    olaslık_bükme = kaçış(düşman.hız,yoldaş.hız)
                    if ihtimal <= olaslık_bükme:
                        aktif_4 = False
                        aktif_5 = False
                        time.sleep(3)
                        print("Kaçmayı Başardın")
                        time.sleep(3)
                        temizle()
                    else:
                        print(f"Kaçmadın Yolun {düşman.ad} tarafından kesildi")
                        time.sleep(2)
                        temizle()
                        dodgelama_ihtimali = random.randint(1,100)

                        if dodgelama_ihtimali <= dodge_ihtimali:
                            print(f"{yoldaş.ad} bu saldırıdan kaçındı !!")
                        else:
                            düşman.saldır_düşman(yoldaş)
                            time.sleep(3)
                            temizle()
                            if yoldaş.can == 0:
                                aktif_4 = False
                                time.sleep(0.5)
                                print(f"Tebrikler Kazanan {düşman.ad}")
                                kazanma_hali = "lose"
                                yoldaş.can = yoldaş_max_can
                                yoldaş.exp_kazan()
                                mağlubiyet_harcı = random.randint(20,25)
                                meka_para -= mağlubiyet_harcı
                                print(f"Mağlubiyet Bedeli Olarak {mağlubiyet_harcı} meka para kaybettiniz")
                                time.sleep(1)
                                print(f"Güncel Meka Para Miktarınız : {meka_para}")
                                time.sleep(1)
                                weakness_katlayıcı = 0
                                yoldaş.hız = yoldaş_base_hız
                                if meka_para < 0:
                                    print("Evinize İcra Talebi Gönderildi ;)")
                                time.sleep(4)
                                temizle()
                else:
                    print("Hata")
                    time.sleep(2)
      
 
    elif seçim == "2":
        aktif_zıkkımınkökü = True
        while aktif_zıkkımınkökü:
            aktif_zıkkımınkökü_2 = True
            temizle()
            time.sleep(1)
            print("Merhaba Dükkana Hoş Geldin!!")
            time.sleep(0.5)
            while aktif_zıkkımınkökü_2:
                seçim_6 = input("1-Ürün Listesi 2-Geri ")
                if seçim_6 == "1":
                    while True:
                        time.sleep(1)
                        temizle()
                        a = 1
                        for i in ürün_listesi:
                            print(str(a),"-",i.isim," ","Fiyat",i.fiyat)
                            a += 1
                        time.sleep(1)
                        print("")
                        print(f"Mevcut Meka Para : {meka_para}")
                        print("")
                        seçim_7 = input("1-Eşya Bilgisi görüntüle 2-Satın al 3-Geri ")
                        if seçim_7 == "1":
                            seçim_10 = input("Eşya Numarasını Giriniz ")
                            if seçim_10.isdigit() and seçim_10 <= len(ürün_listesi):
                                index_değeri_1 = int(seçim_10) - 1
                                print(ürün_listesi[index_değeri_1].açıklama)
                                time.sleep(3.5)
                                temizle()
                            else:
                                print("Hata : Sayı harici değer")
                                time.sleep(3)
                                temizle()
                                break
                        elif seçim_7 == "2":
                            sonuç = 2
                            seçim_8 = (input("Satın Almak İstediğiniz Eşyanın Numarasını yazın "))
                            if seçim_8.isdigit() and int(seçim_8) <= len(ürün_listesi):
                                time.sleep(1)
                                seçim_9 = (input("Satın Almak İstediğiniz Adet sayısını girin (eğer eşya numarasını yanlış girdiyseniz iptal etmek için '0' girin) "))
                                if seçim_9.isdigit():
                                    if int(seçim_9) == 0:
                                        break
                                    index_değeri = int(seçim_8) - 1
                                    if  meka_para >= int(seçim_9) * ürün_listesi[index_değeri].fiyat:
                                        print(f"Satın alma başarılı {int(seçim_9)} adet {ürün_listesi[index_değeri].isim} cebinize eklendi")
                                        time.sleep(2.5)
                                        for eşya in eşya_cebi:
                                            if eşya.isim == ürün_listesi[index_değeri].isim and eşya.adet > 0:
                                                eşya.adet += int(seçim_9)
                                                meka_para -= eşya.fiyat * int(seçim_9)
                                                sonuç = 1
                                                break
                                        if sonuç == 1:
                                            continue
                                        else:
                                            yeni_eşya = consumable(ürün_listesi[index_değeri].isim,ürün_listesi[index_değeri].açıklama,int(seçim_9),ürün_listesi[index_değeri].fiyat,ürün_listesi[index_değeri].tür,ürün_listesi[index_değeri].kademe)
                                            eşya_cebi.append(yeni_eşya)
                                            eşya_cebi_isim.append(yeni_eşya.isim)
                                            meka_para -= ürün_listesi[index_değeri].fiyat * int(seçim_9)
                                            ürün_listesi[index_değeri].adet += int(seçim_9)
                                    else:
                                        print("Maalesef Yeteri Kadar Paranız Yok")
                                else:
                                    print("Hata: Sayı harici değer")
                                    time.sleep(3)
                                    temizle()
                            else:
                                print("Hata: Sayı harici değer")
                                time.sleep(3)
                                temizle()
                        elif seçim_7 == "3":
                            aktif_zıkkımınkökü = False
                            aktif_zıkkımınkökü_2 = False
                            time.sleep(1.5)
                            temizle()
                            break
                        else:
                            print("Hata")
                elif seçim_6 == "2":
                    aktif_zıkkımınkökü = False
                    break
                else:
                    print("Hata")





    elif seçim == "3":
        temizle()
        time.sleep(0.5)
        aktif_2 = True
        while aktif_2:
            print(f"Vahşi Doğaya Atıldın O da ne Çalı hareket etdi !!\nmokeball Sayın : {meka_ball.adet}")
            seçim_1 = input("1-Mokeball at\n2-Çıkış\n")
            if seçim_1 == "1" and meka_ball.adet > 0:
              yakalamak = random.choices(population=list(kasa.keys()),weights=list(kasa.values()),k=1)[0]
              kasa.pop(yakalamak)
              meka_ball.adet -= 1
              print(f"Topu Fırlattın vee...")
              time.sleep(1.5)
              temizle()
              print("...")
              time.sleep(1.5)
              temizle()
              print("....")
              time.sleep(1.5)
              temizle()
              print(".....")
              time.sleep(2)
              temizle()
              if yakalamak  != "Eyvah mekamon kaçtı":
                 temizle()
                 time.sleep(2)
                 print("✨")
                 time.sleep(1.5)
                 temizle()
                 yeni_pokemon = canlı(yakalamak.ad,yakalamak.tür,yakalamak.seviye,yakalamak.exp,yakalamak.can,yakalamak.güç,yakalamak.bilgi,yakalamak.art,yakalamak.hız,yakalamak.yetenek)
                 print(f"{yeni_pokemon.ad} yakalandı ve cebine eklendi !!")
                 time.sleep(5)
                 temizle()
                 cep.append(yeni_pokemon)
              else:
                 print("Eyvah mekamon kaçtı")

            elif seçim_1 == "2":
              print("Geri Dönüyorsun")
              time.sleep(2)
              temizle()
              aktif_2 =False
            elif seçim_1 == "1" and meka_ball.adet == 0:
                time.sleep(1)
                temizle()
                print("Maalesef hiç mekaball kalmadı dükkandan daha fazla mekaball edinebilirsin")
                time.sleep(3)
                temizle()
                aktif_2 =False
            else:
                print("Hata Tekrar Dene")
                time.sleep(2)
                temizle()

    elif seçim == "4":
        time.sleep(1)
        temizle()
        aktif_8 =True
        while aktif_8:
            seçim_12 = input("1-YOLDAŞ\n2-ENVANTER\n3-Çıkış\n")
            if seçim_12 == "1":
                temizle()
                aktif_3 = True
                while aktif_3:
                    print(f"Aktif Yoldaşın : {yoldaş.ad}")
                    print("Cebindekiler")
                    time.sleep(0.5)
                    for meka in cep:
                        print(f"{meka.ad}")
                    print("")
                    seçim_2 = input("1-Yoldaşı Görüntüle\n2-Aktif Yoldaşı Değiştir\n3-Çıkış\n")
                    if seçim_2 == "1":
                        temizle()
                        time.sleep(1)
                        print(mekamon_bilgi)
                        print("")
                    elif seçim_2 == "2" and len(cep)>0:
                        time.sleep(0.5)
                        temizle()
                        time.sleep(0.5)
                        seçim_3 = input("Yoldaşınız İle Değiştirmek İstediğiniz Mekamonun Adını Girin ")
                        time.sleep(0.5)
                        for meka in cep:
                            if meka.ad.strip().lower() == seçim_3.strip().lower():
                                cep.remove(meka)
                                cep.append(yoldaş)
                                yoldaş = meka
                                yoldaş_max_can = yoldaş.can
                                print(f"Yeni Aktif Yoldaşın {yoldaş.ad}")
                                mekamon_bilgi = f"İsim : {yoldaş.ad}\nSınıf : {yoldaş.tür}\nSeviye : {yoldaş.seviye}\nCan : {yoldaş.can}\nGüç : {yoldaş.güç}\nHız : {yoldaş.hız}\nHakkında : {yoldaş.bilgi}\nGörsel : {yoldaş.art}\nYetenekler : {yoldaş.yetenek} "
                                time.sleep(2)
                                temizle()
                    elif seçim_2 == "2" and len(cep) == 0:
                        print("Cebinde Hiç Mekamon Yok")
                        time.sleep(2)
                        temizle()
                    elif seçim_2 == "3":
                        aktif_3 = False
                        aktif_8 = False
                        time.sleep(0.3)
                        temizle()
                    else:
                        print("HATA")   
            elif seçim_12 == "2":
                temizle()
                time.sleep(1)
                aktif_7 = True
                while aktif_7:
                    if len(eşya_cebi) == 0:
                        print("Cebinizde Hiç Eşya Yok")
                    else:
                        print("Envanteriniz :\n")
                        for eşya in eşya_cebi:
                            print(eşya.isim," Adet -> ",eşya.adet)

                    print(f"Mekaball Adet -> {meka_ball}")
                    print("")
                    seçim_13 = input("1-Çıkış ")
                    if seçim_13 == "1":
                        aktif_7 = False
                        time.sleep(1.5)
                        temizle()
                    else:
                        print("Hata")
                        time.sleep(2)
                        temizle()
            elif seçim_12 == "3":
                temizle()
                time.sleep(2)
                aktif_3 = False
                aktif_8 = False

            else:
                print("Hata")
                time.sleep(2)
                temizle()
    elif seçim == "5":
        time.sleep(1)
        temizle()
        print("---------EMEĞi GEÇENLER---------")
        time.sleep(2.5)
        print("Programcı : yusufomeryub Lvl.999")
        time.sleep(2)
        print("dotart : gemini")
        time.sleep(2)
        print("Mental Destek : ailem")
        time.sleep(2)
        print("Yemek & İçecek : annem")
        time.sleep(5)
        temizle()

        

    elif seçim == "6":
        print("Kayıt alınıp çıkılıyor...")
        time.sleep(3)
        kaydet()
        sys.exit()

    elif seçim == "7":
        #burayı geliştir ;)
        temizle()
        şifre = input("Kodu Girin ? ")
        if şifre == "d81f5eb6dba6f4a54163d4cf21f25c5d34b427ce82b5cd1dc1d299cdedf10d9a":
            print("Admin Modu Açıldı Hoş geldiniz Efendim")
            meka_para = 999999999999999999999999999
            time.sleep(5)
            temizle()
        else:
            print("Yanlış Şifre")
            time.sleep(3)
            sys.exit()

    else:
        print("HATA")

# boşluğu kucakla...