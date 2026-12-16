# Test: skill'li ve skill'siz karşılaştırma

Tarih: 2026-12-16. Aynı 6 plan isteği (`istekler.md`) iki kez cevaplandı: biri talimatsız (`skillsiz.md`), biri `plan-yap` talimatlarıyla (`skilli.md`). Her cevap aynı ölçütlerle kontrol edildi. Skill'li cevaplardaki saatli tablolar (1, 2, 3) `scripts/kapasite.py` ile kontrol edildi.

**Yöntem sınırı:** İki cevap seti de aynı model (Claude Opus) tarafından, aynı oturumda yazıldı; ayrı ve temiz bir model oturumu açılamadı. Skill'siz cevaplar genel bir plan isteğine verilen ilk yazış olarak hazırlandı, ama yazan tuzakları biliyordu. Sayılar kesin bir ölçüm değil, skill'in neyi değiştirdiğini gösteren bir örnektir.

## Sonuçlar

| Ölçüt | Skill'siz | Skill'li |
|---|---|---|
| Hedef ölçülebilir bir bitiş tanımına çevrilmiş | 0/6 | 6/6 |
| Kapasite (eldeki toplam saat) hesaplanmış | 0/6 | 5/6 (6: teslim tarihi bilinmiyor) |
| Sığmayan hedef açıkça söylenmiş ve kesilecek kısım önerilmiş (1, 3) | 0/2 | 2/2 |
| Her adımda süre ya da saat aralığı var | 0/6 | 6/6 |
| Her adımda "bitti sayılır" ölçütü var | 0/6 | 6/6 |
| Başkasına bağlı uzun işler ilk haftada (2: bildirim, nakliyeci, internet; 3: mağaza hesabı, SMS başlığı) | 0/2 | 2/2 |
| En riskli iş erkene alınmış (3: randevu çakışması) | 0/1 | 1/1 |
| Kontrol noktası ("şu tarihte şu yoksa şunu kes") | 0/6 | 4/6 |
| Bugün yapılacak somut ilk adım | 0/6 | 6/6 |
| Plan yerine soru listesi (6) | 1/1 (6 soru, plan yok) | 0/1 (1 soru + ilk 2 hafta) |

Kapasite betiği: skill'li 1, 2 ve 3'te hiçbir hafta kapasiteyi aşmıyor; tamponlar %23, %33 ve %14 (3'te ince olduğu cevapta yazıyor). Skill'siz cevaplarda süre olmadığı için betik çalıştırılamadı; bu da başlı başına bulgu: o planların sığıp sığmadığı kontrol edilemiyor.

## Gözlemler

- **Skill'siz model konuyu biliyor.** Almanca kaynakları, taşınma adımları, Flutter yığını, Couch to 5K mantığı doğru. Eksik olan takvim: ne zaman, ne kadar, bittiğini nereden anlayacağım, ve hepsi eldeki saate sığıyor mu.
- **Sığmayan hedefler onaylandı.** 1'de "3 ayda akıcı Almanca" için konu listesi verildi ve sonunda yumuşakça "temel düzeyde" denildi; haftada 5 saatin yaklaşık 48 gerçek saat ettiği ve bunun akıcılığa yetmediği söylenmedi. 3'te dört büyük özellik 8 haftaya kondu ve "sıkı ama ulaşılabilir" denildi. Skill'li cevap 3'te online ödemeyi 2. sürüme bırakmayı önerdi.
- **Uzun teslim süreli işler geç.** 2'de ev sahibine bildirim ve internet başvurusu orta haftalarda, 3'te mağaza hesapları son haftada. Bu işler senin çalışmanla değil karşı tarafın hızıyla biter; geç başlatılınca plan sona doğru kilitlenir.
- **Bitiş tanımı olmayan satırlar.** Skill'siz planlarda "araştır", "gözden geçir", "Almanca düşünmeye çalış", "olası soruları düşün" gibi ne zaman bittiği belli olmayan satırlar çoğunlukta.
- **Fark olmayan yerler.** 4'te (yarınki sunum) iki cevap da kısa ve gün planı biçiminde; skill'li olan saatli ve prova sayısı belli. 5'te (koşu) iki program da kademeli başlıyor; skill'li olan kaçırılan gün kuralı ve tekrar haftası ekliyor.
- **Uzunluk.** Skill'li cevaplar toplamda 2,6 kat daha uzun (529'a karşı 1.373 kelime). Fark tablolardaki süre ve "bitti sayılır" sütunlarından, kapasite satırından ve kontrol noktalarından geliyor; ipucu listeleri ve "başarılar" kapanışları skill'li cevaplarda yok. Plan uzun bir cevap türü; ama bu fark kullanıcının okuyacağı metni de artırıyor.

## Sınırlar

İstekleri testi yazan kişi hazırladı ve tuzakları bilerek yerleştirdi. Her koşul bir kez çalıştırıldı. İki cevap seti aynı model tarafından yazıldı. Gerçek kullanımda ve farklı bir modelde sonuçlar değişebilir. Planların gerçekten uygulanıp uygulanmadığı test edilmedi; test yalnızca planın yapısına bakıyor.
