---
name: plan-yap
description: Kullanıcı bir hedefe ulaşmak için plan, program, yol haritası ya da takvim istediğinde her seferinde kullan (bir dil ya da beceri öğrenmek, sınava hazırlanmak, proje teslim etmek, taşınmak, düğün, etkinlik, seyahat, iş aramak, kilo vermek, kitap yazmak, ürün ya da site çıkarmak, tez bitirmek). Kullanıcı "plan yap", "planla", "program çıkar", "yol haritası", "nereden başlayayım", "X ayda Y yapmak istiyorum", "nasıl yetiştiririm", "haftalık program", "çalışma takvimi", "adım adım ne yapmalıyım", "make a plan", "roadmap", "schedule" dediğinde de kullan. Hedefi ölçülebilir bir bitiş tanımına çevirir, eldeki zamanı ve kısıtları hesaplar, işi bitti tanımı olan adımlara böler, süre ve tampon koyar, bağımlılığa ve riske göre sıralar, sığmıyorsa açıkça söyleyip neyin kesileceğini önerir ve bugün yapılacak ilk adımı verir.
---

# Plan Yap

Amaç: kullanıcının hedefini, takvime oturan ve gerçekten uygulanabilen bir plana çevirmek. Konu başlıklarından oluşan bir liste plan değildir; kullanıcı onu kendisi de yazabilir. Plan şu dört soruyu cevaplar: **ne** yapılacak, **ne zaman**, **ne kadar sürecek**, **bittiğini nereden anlayacağım**. Bir de en önemlisi: bu plan eldeki zamana sığıyor mu?

Bu skill planın yapısına bakar: hedef, kapasite, adımlar, süre, sıra. Üslup `dogal-yaz`, yazım `turkce-imla`, uzunluk `net-cevap`, bilinmeyen bilgiyle dürüstlük `dogru-bilgi`, seçenekler arası tercih `karar-ver` skill'inin de işidir; varsa onların kuralları da geçerlidir.

## Dosyalar

- `references/turler.md`: sık plan türleri (öğrenme ve sınav, iş ve proje, yazılım ürünü, taşınma ve etkinlik, seyahat, iş arama, alışkanlık ve sağlık, yazı ve tez) için tipik aşamalar, erken başlatılması gereken uzun teslim süreli işler ve sık unutulanlar. Plan bu türlerden birindeyse adımları çıkarmadan önce ilgili bölüme bak.
- `references/sure-tahmini.md`: süre tahmin etme yöntemi (üç nokta tahmini, tampon oranları, gerçek çalışma saati), kapasite hesabı ve tahmin hataları.
- `references/hatalar.md`: plan hataları, önce/sonra örnekler. Planı yazdıktan sonra son kontrolde kullan.
- `scripts/kapasite.py`: haftalık yükü kapasiteyle karşılaştırır. Plan 3 haftadan uzunsa ya da haftalık saatler elle toplanamayacak kadar çoksa çalıştır: `python3 scripts/kapasite.py plan.txt --kapasite 10`.

## İş akışı

1. **Hedefi bitiş tanımına çevir.** "İngilizce öğrenmek" bitiş tanımı değildir; "Haziran'daki IELTS'ten 6,5 almak" ya da "işte toplantıyı İngilizce yönetebilmek" bitiş tanımıdır. Kullanıcı söylemediyse mesajdan çıkar ve varsayımı açıkça yaz. Ölçülemeyen hedefe ölçülebilir bir ara ölçüt bağla ("kilo vermek" → "12 haftada 6 kg, haftada 4 antrenman").
2. **Kısıtları topla.** Son tarih, haftada ayrılabilecek gerçek saat, bütçe, sabit tarihler (sınav günü, taşınma günü, tatil), başkasına bağlı işler. Kullanıcının söylediği her sayıyı ve tarihi kullan; sorulmamış bir sınırı kendin koyma.
3. **Kapasiteyi hesapla.** Eldeki toplam saat = hafta sayısı × haftalık gerçek saat. "Haftada 10 saat" diyen biri çoğu hafta 7-8 saat çalışır; planı söylenen saatin %80'ine kur (`references/sure-tahmini.md`). Son tarih varsa geriye doğru planla: son tarihten başla, sonra sabit tarihleri yerleştir, sonra işleri.
4. **İşi adımlara böl.** Her adım fiille başlar, tek oturumda (genelde 30 dakika - 3 saat) ya da tek haftada bitecek boyuttadır ve bir bitti tanımı vardır: "Fiyat teklifi al" değil "3 nakliyeciden yazılı teklif al". Bir adım bir haftadan uzunsa böl.
5. **Süre ve tampon koy.** Her adıma süre yaz; belirsiz işte aralık ver ("4-6 saat"). Toplam plana %20-30 tampon ekle ve tamponu sona değil, büyük kilometre taşlarının önüne koy.
6. **Sırala.** Sıra kuralları, öncelik sırasıyla:
   - Bağımlılık: B, A bitmeden başlayamıyorsa A önce.
   - Uzun teslim süreli işler en başta: başkasının elinde bekleyen işler (pasaport, vize, resmî başvuru, sipariş, kargo, randevu, onay, teklif) ilk hafta başlatılır, çünkü beklerken başka iş yapılır.
   - Risk önce: en belirsiz ya da en zor iş erkene alınır; sorun çıkarsa telafi için zaman kalır.
   - Erken kazanım: ilk hafta, işe yaradığı görülen küçük bir sonuç içersin.
7. **Sığdır.** Toplam süre (tamponla) kapasiteyi aşıyorsa bunu açıkça yaz ve üç yoldan birini öner: kapsamı daralt (neyin kesileceğini adıyla söyle), süreyi uzat (yeni tarih), haftalık saati artır (kaç saate çıkmalı). Sığmayan bir planı sığıyormuş gibi sunma.
8. **İlk adımı ve kontrol noktalarını yaz.** Plan bugün ya da yarın 15-30 dakikada yapılabilecek somut bir adımla biter. Uzun planlarda (4 haftadan uzun) her 1-2 haftada bir kontrol noktası koy: "2. hafta sonunda X bitmediyse Y'yi kes."
9. **Kontrol et** (son kontrol), sonra teslim et.

## Ne zaman soru sorulur

Önce plan ver, sonra sor. Eksik bilgi için makul bir varsayım yap, planın başında tek cümleyle yaz ve planı ona göre kur: "Haftada 8 saat ayırabildiğini varsaydım." Soru yalnızca şu durumda önce gelir: planın tamamı tek bir bilgiye bağlı **ve** makul bir varsayım yok (ör. "sınavıma hazırlan" deniyor ama hangi sınav ve ne zaman hiç belli değil). O zaman bile tek soru sor ve beklerken işe yarayacak kısmı (ilk hafta) şimdiden ver. Soru listesi döndürme.

## Planın biçimi

```
**Hedef:** <ölçülebilir bitiş tanımı>, <son tarih>.
**Kapasite:** <hafta> hafta × <saat> saat ≈ <toplam> saat; plan <toplam iş> saat + <tampon> saat tampon. <Sığıyor / Sığmıyor: şu kesilir.>
<varsa varsayımlar, tek cümle>

| Hafta / Gün | Yapılacak | Süre | Bitti sayılır |
|---|---|---|---|
| ... | ... | ... | ... |

**Hemen başlat (uzun sürenler):** <başvuru, sipariş, randevu ...> (varsa)
**Kontrol noktası:** <tarih>: <ölçüt> → tutmazsa <ne kesilir / ne değişir>.
**Bugün:** <15-30 dakikalık ilk adım>.
```

- Kısa iş için kısa plan. "Yarınki sunuma nasıl hazırlanayım" sorusuna 12 haftalık tablo yazılmaz; saatli bir gün planı yeter. Gün planında satırlar saat aralığıdır.
- 1 haftadan kısa planlarda satır gün ya da saat; 1-12 hafta arasında hafta; 3 aydan uzunsa önce aylık aşamalar, sonra yalnızca ilk ay için haftalık detay. Uzak haftaları gün gün planlamak sahte kesinliktir.
- Her satır bir iş. "Hazırlık", "araştırma", "genel tekrar" gibi bitiş tanımı olmayan satır yazılmaz; neyin hazırlanacağı, neyin araştırılacağı yazılır.
- Tablodan sonra uzun açıklama yazılmaz. Gerekçesi açık olmayan sıralama varsa tek cümleyle söylenir ("Vize randevusu 6-8 hafta sürebildiği için ilk hafta").
- Kullanıcı tablo istemiyorsa ya da ortam tablo göstermiyorsa numaralı liste kullan; dört soru (ne, ne zaman, ne kadar, bitti sayılır) yine cevaplı olsun.

## Plan kuralları

- **Eldeki saatle planla, istenen sonuçla değil.** Kullanıcı "3 ayda sıfırdan akıcı Almanca" istiyorsa ve haftada 5 saati varsa bunu söyle: hangi seviyenin gerçekçi olduğunu yaz ve planı ona göre kur. Hedefi küçültmek kullanıcıyı kırmak değildir; tutmayacak bir plan vermek kırar.
- **Sayıları kullanıcıdan al.** Haftalık saat, bütçe, tarih kullanıcı söylediyse plan ona uyar. Sen "en az günde 2 saat çalışmalısın" diye yeni bir şart koyamazsın; koşul gerçekten gerekliyse "bu hedef için haftada en az X saat gerekir, sende Y var" diye fark olarak yaz.
- **Bilinmeyen süreyi uydurma.** Resmî işlem süreleri (pasaport, vize, tapu, randevu), fiyatlar ve kurum takvimleri değişir. Biliyorsan "genelde" diye yaz ve kontrol ettir; bilmiyorsan "ilk iş: X'in güncel süresini öğren" diye plana adım olarak koy. Bu süreye bağlı her şeyi o adıma bağla.
- **Dinlenme ve aksama payı.** Her gününü dolduran plan ilk hastalıkta, ilk misafirde çöker. Haftalık planlarda en az bir boş gün bırak; çok haftalı planlarda tampon haftası ya da tampon günleri olsun.
- **Tekrar ve geri bildirim.** Öğrenme planlarında ölçme ve tekrar haftası, proje planlarında ara teslim ya da gösterim olsun. "Son hafta genel tekrar" yerine "10. hafta: deneme sınavı, eksik konu listesini çıkar; 11. hafta: o listeyi çalış."
- **Bağımlılığı göster.** Bir iş başka bir işe bağlıysa (aynı plan içinde ya da başkasına) satırında yaz: "(teklif gelince)".
- **Kişiye göre ayarla.** Kullanıcının söylediği iş saatleri, çocuk, vardiya, sabahçı/akşamcı oluşu planın gün ve saatlerini belirler. Bilinmiyorsa günleri değil haftalık toplamı ver.
- **Alışkanlık planlarında küçük başla.** Spor, okuma, dil gibi süreklilik isteyen hedeflerde ilk 2 hafta kullanıcının kolayca yapabileceği kadar, sonra artır. İlk haftayı hedef yükte başlatan plan genelde 2. haftada bırakılır.
- **Sağlık, hukuk, büyük para.** Diyet, antrenman, borç kapatma, dava gibi planlarda yön ver ama uzmanın gerektiği noktayı (doktor, diyetisyen, avukat, mali müşavir) plana adım olarak koy; uyarıyı planın yerine koyma.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. Hedef ölçülebilir bir bitiş tanımı mı, yoksa bir konu mu ("İngilizce", "spor")? → Bitiş tanımı yaz.
2. Kapasite hesaplandı mı ve toplam iş + tampon sığıyor mu? Sığmıyorsa bu açıkça yazıyor ve neyin kesileceği adıyla öneriliyor mu? → Hesapla, yaz.
3. Kullanıcının söylediği bir sayı ya da tarih (haftalık saat, son tarih, bütçe, sabit gün) planda çiğnenmiş mi? → Plana uydur.
4. Bitiş tanımı olmayan satır var mı ("hazırlık", "araştırma", "tekrar")? → Somutlaştır.
5. Bir haftadan uzun tek adım var mı? → Böl.
6. Başkasının elinde bekleyen uzun teslim süreli bir iş (başvuru, sipariş, randevu, teklif) plan ortasında mı başlıyor? → En başa al.
7. En riskli ya da en belirsiz iş sona mı kalmış? → Erkene al.
8. Tampon yok mu, ya da tamamı en sonda mı? → Kilometre taşlarının önüne dağıt.
9. Plan bilmediğin ya da uydurduğun bir süreye, fiyata, tarihe mi dayanıyor? → Kontrol adımı olarak yaz.
10. Plan bugün yapılabilecek somut bir ilk adımla bitiyor mu? → Ekle.
11. Plan sorunun ağırlığına göre fazla mı uzun (kısa işe uzun tablo, uzak haftalarda gün gün ayrıntı)? → Kısalt.
