import sqlite3
#veri tabanı bağlantı
baglantı = sqlite3.connect('baglant.db')
#cursor.
kalem = baglantı.cursor()

def ogrencibilgi(ogrenciadı):
    bilgi =kalem.execute("SELECT * FROM ogrenciler WHERE ogrenci_ad=? ", (ogrenciadı,))
    print(bilgi.fetchall())

def ögrenci_bilgileri(): #1
    isim=input("ögrencinin adını giriniz:")
    ogrencibilgi(isim)





def yeniogrenci(ogrenciadı):
    kalem.execute("INSERT INTO ogrenciler  (ogrenci_ad) VALUES (?)", (ogrenciadı,))

def yeniogrencigiriş():
    isim =input("yeni kişi girmek için adı giriniz:")
    yeniogrenci(isim)
    print("yeni ögrenci girişi kaydedilmiştir")




def ogrencinotu(ogrenciNo,ders,dersNotu):
    # 1. Öğrencinin tabloda kaydı var mı kontrol et
    kalem.execute("SELECT * FROM dersnotu WHERE ogrenci_no = ?", (ogrenciNo,))
    ogrenci = kalem.fetchone()

    # 2. Eğer öğrenci yoksa önce boş/başlangıç satırını oluştur
    if not ogrenci:
        kalem.execute("INSERT INTO dersnotu (ogrenci_no) VALUES (?)", (ogrenciNo,))

    # 3. İlgili ders sütununu güncelle
    if ders == "M":
        kalem.execute("UPDATE dersnotu SET matematik = ? WHERE ogrenci_no = ?", (dersNotu, ogrenciNo))
    elif ders == "F":
        kalem.execute("UPDATE dersnotu SET fizik = ? WHERE ogrenci_no = ?", (dersNotu, ogrenciNo))
    elif ders == "B":
        kalem.execute("UPDATE dersnotu SET biyoloji = ? WHERE ogrenci_no = ?", (dersNotu, ogrenciNo))

def ogrencinotu_gorme(mat):
    bilgi2 = kalem.execute("SELECT * FROM dersnotu WHERE ogrenci_no=?",(mat,))
    print(bilgi2.fetchall())



def notgirme():
    print("""
    not girmek için = 1'e
    ögrenci not kontrolu icin = 2'ye
    """)
    secim2=input("gireceginiz pencere için tuşlayın: ")
    if secim2 == "1":
        numara = input("notunu gireceginiz ogrencinin numarasını giriniz:")
        print(""" 
            "matematik için=M"
            "fizik için=F"
            "biyoloji için=B 
            """)
        secim = input()

        KK = input("kac aldıgını giriniz:")
        ogrencinotu(numara, secim, KK)

    if secim2 == "2":


        gormek = input("ogrencinin nosunu giriniz:")
        ogrencinotu_gorme(gormek)

def devamsılıklar(ogrenciNo,tarih):
    kalem.execute("INSERT INTO devamsılık VALUES (?,?)",(ogrenciNo,tarih))

def devamsılıkson():
    numara =input("Devamsızlıgını girmek istediginiz kişinin okul numarasını giriniz: ")
    tarih= input("Devamsızlık yaprıgı tarihi giriniz: ")
    devamsılıklar(numara,tarih)
    print("Başarıyla kaydedilmiştir")

















print("""       
    ****** ögrenci bilgi sistem ******
         1- ögrenci bilgileri
         2- yeni ögrenci eklemek
         3- ders notu işlemleri
         4- devamsılıgı gormek 
             """)
sec =input("Devam etmek icin seciminizi yapınız:")

if sec =="1":
    ögrenci_bilgileri()
elif sec =="2":
    yeniogrencigiriş()
elif sec =="3":
    notgirme()
elif sec =="4":
    devamsılıkson()



baglantı.commit()

baglantı.close()

#imrenirim gerceği goremeyenlere ve
#kim olduklarından habersizlere