# Plan Yap

Claude'un bir hedefi, eldeki zamana sığan, süreli ve sıralı adımlara bölen gerçekçi bir plana çevirmesi için bir skill. / A Claude skill that turns a goal into a realistic plan with steps, durations and an order that actually fits the time you have.

[Türkçe](#türkçe) · [English](#english)

---

## Türkçe

Plan Yap, kullanıcı bir hedef için plan, program, yol haritası ya da takvim istediğinde devreye girer: dil ya da beceri öğrenmek, sınava hazırlanmak, proje teslim etmek, uygulama çıkarmak, taşınmak, etkinlik ya da seyahat düzenlemek, iş aramak, spora başlamak, tez bitirmek. "Plan yap", "program çıkar", "nereden başlayayım", "3 ayda X yapmak istiyorum", "nasıl yetiştiririm" gibi isteklerde de çalışır.

Önce hedefi ölçülebilir bir bitiş tanımına çevirir ("İngilizce öğrenmek" değil, "15 Mart'taki IELTS'ten 6,5"). Sonra eldeki zamanı hesaplar: hafta sayısı × kullanıcının söylediği saatin %80'i, çünkü "haftada 10 saat" diyen biri çoğu hafta 7-8 saat çalışır. İşi, her biri fiille başlayan, süresi ve "bitti sayılır" ölçütü olan adımlara böler; %20-30 tampon koyar ve tamponu sona değil kilometre taşlarının önüne dağıtır. Sıralarken başkasının elinde bekleyen işleri (başvuru, randevu, teklif, mağaza incelemesi) ilk haftaya, en riskli işi erkene alır. Plan eldeki saate sığmıyorsa bunu açıkça söyler ve üç yoldan birini önerir: neyin kesileceğini adıyla yazar, gereken yeni süreyi ya da haftalık saati hesaplar. Uzun planlara "şu tarihte şu yoksa şunu kes" diye kontrol noktaları koyar ve her plan bugün 15-30 dakikada yapılabilecek bir ilk adımla biter. Bilgi eksikse soru listesi döndürmez: varsayımla plan kurar, gerekirse tek soru sorar.

Sekiz plan türü (öğrenme ve sınav, iş ve proje, yazılım ürünü, taşınma ve etkinlik, seyahat, iş arama, alışkanlık ve sağlık, yazı ve tez) için aşamalar, erken başlatılması gereken işler ve sık unutulanlar; süre tahmini ve tampon rehberi; plan hataları ve önce/sonra örnek içerir. Bir planın haftalık yükünü kapasiteyle karşılaştıran küçük bir betik de var.

[Net Cevap](https://github.com/grafideir/net-cevap), [Doğru Bilgi](https://github.com/grafideir/dogru-bilgi), [Karar Ver](https://github.com/grafideir/karar-ver) ve [Doğal Yaz](https://github.com/grafideir/dogal-yaz) ile birlikte kullanmak için tasarlandı: Plan Yap planın yapısına bakar, diğerleri cevabın biçimine, bilgi dürüstlüğüne, seçenekler arası karara ve üsluba.

### İçerik

```
plan-yap/
├── SKILL.md                 iş akışı, ne zaman soru sorulur, planın biçimi, plan kuralları, son kontrol
├── references/
│   ├── turler.md            8 plan türü: aşamalar, hemen başlatılacaklar, sık unutulanlar
│   ├── sure-tahmini.md      kapasite hesabı, üç nokta tahmini, tampon oranları, tahmin hataları
│   └── hatalar.md           plan gibi görünen ama plan olmayanlar, 11 plan hatası, önce/sonra örnek
└── scripts/
    └── kapasite.py          haftalık yükü kapasiteyle karşılaştırır, aşan haftaları ve tamponu gösterir
tests/                       skill'li ve skill'siz karşılaştırma (bkz. tests/SONUC.md)
```

### claude.ai'ye kurulum
1. [Son sürüm sayfasından](https://github.com/grafideir/plan-yap/releases/latest) `plan-yap.zip` dosyasını indir. Açmana gerek yok.
2. claude.ai'de **Ayarlar → Yetenekler (Capabilities) → Skills** bölümünü aç.
3. **Skill yükle** ile zip dosyasını seç.

Sürüm sayfasında zip yoksa: repoyu indir, içindeki `plan-yap` klasörünü zip'le ve onu yükle.

### Claude Code'a kurulum
Tüm projelerde kullanmak için:
```bash
git clone https://github.com/grafideir/plan-yap.git
mkdir -p ~/.claude/skills
cp -r plan-yap/plan-yap ~/.claude/skills/
```
Sadece bir projede kullanmak için `plan-yap` klasörünü o projedeki `.claude/skills/` içine kopyala.

Betiği tek başına da kullanabilirsin. Her satır `<hafta> | <iş> | <süre>` biçiminde olsun (markdown tablo da olur):
```bash
python3 plan-yap/scripts/kapasite.py plan.txt --kapasite 10
```

### Test
Altı plan isteği (3 ayda sıfırdan akıcı Almanca, 6 haftada şehirler arası taşınma, 8 haftada randevu uygulaması, yarınki sunum, sıfırdan 5 km koşu, ayrıntısız tez planı) skill'li ve skill'siz cevaplandı. Skill'siz cevapların hiçbiri eldeki saati hesaplamadı, adımlara süre ya da "bitti sayılır" ölçütü koymadı ve bugün yapılacak bir ilk adım vermedi; skill'li cevapların altısı da süre, bitiş ölçütü ve ilk adım içeriyor. Skill'siz model haftada 5 saatle "3 ayda akıcı Almanca" hedefine ve dört büyük özelliği 8 haftaya koyan uygulama planına itiraz etmedi; skill'li cevaplar ikisinde de sığmadığını söyleyip neyin kesileceğini önerdi. Skill'siz planlarda ev sahibine bildirim, internet başvurusu ve mağaza hesapları gibi başkasına bağlı işler orta ya da son haftalardaydı; skill'li planlarda ilk haftada. Ayrıntısız tez isteğinde skill'siz cevap altı soru sorup plan vermedi; skill'li cevap tek soru sordu ve her durumda geçerli ilk iki haftayı verdi. Skill'li cevaplar 2,6 kat daha uzun. İki cevap seti aynı model tarafından yazıldığı için test kör değil. Ayrıntı: [tests/SONUC.md](tests/SONUC.md).

### Lisans
MIT, bkz. [LICENSE](LICENSE).

---

## English

Plan Yap ("make a plan") loads whenever you ask for a plan, schedule, roadmap or timeline toward a goal: learning a language or skill, preparing for an exam, delivering a project, shipping an app, moving house, organizing an event or trip, job hunting, starting to exercise, finishing a thesis. It also triggers on "make a plan", "where do I start", "I want to do X in 3 months", "how do I get this done in time".

It first turns the goal into a measurable finish line ("a 6.5 on the IELTS on March 15", not "learn English"). Then it works out the time you actually have: weeks × 80% of the hours you said, because someone who says "10 hours a week" usually manages 7-8. It splits the work into steps that each start with a verb and have a duration and a "done when" check, adds a 20-30% buffer and spreads it before milestones rather than leaving it all at the end. When ordering, it starts anything that waits on someone else (applications, appointments, quotes, app store review) in week one and pulls the riskiest work forward. If the plan doesn't fit the time you have, it says so and offers one of three fixes: it names what to cut, or works out the new deadline or weekly hours needed. Longer plans get checkpoints ("if X isn't done by week 3, drop Y"), and every plan ends with a first step you can do today in 15-30 minutes. If information is missing it doesn't hand back a list of questions: it plans on an assumption and asks at most one question.

It includes stages, things to start early and commonly forgotten steps for eight plan types (learning and exams, work projects, software products, moving and events, travel, job hunting, habits and health, writing and theses), a guide to estimating durations and buffers, and common planning mistakes with a before/after example. A small script compares a plan's weekly load against your capacity. The skill's instructions are in Turkish.

It's designed to work alongside [Net Cevap](https://github.com/grafideir/net-cevap), [Doğru Bilgi](https://github.com/grafideir/dogru-bilgi), [Karar Ver](https://github.com/grafideir/karar-ver) and [Doğal Yaz](https://github.com/grafideir/dogal-yaz): Plan Yap handles the structure of a plan; the others handle answer shape, honesty about knowledge, choosing between options and style.

### Install on claude.ai
1. Download `plan-yap.zip` from the [latest release](https://github.com/grafideir/plan-yap/releases/latest). No need to unzip it.
2. On claude.ai, open **Settings → Capabilities → Skills**.
3. Choose **Upload skill** and pick the zip.

If the release has no zip, download the repo, zip the inner `plan-yap` folder and upload that.

### Install in Claude Code
```bash
git clone https://github.com/grafideir/plan-yap.git
mkdir -p ~/.claude/skills
cp -r plan-yap/plan-yap ~/.claude/skills/
```

The script also works on its own. Put one task per line as `<week> | <task> | <duration>` (a markdown table works too):
```bash
python3 plan-yap/scripts/kapasite.py plan.txt --kapasite 10
```

### Test
Six planning requests (fluent German from scratch in 3 months, an intercity move in 6 weeks, a booking app in 8 weeks, tomorrow's presentation, running 5 km from zero, a thesis plan with no details) were answered with and without the skill. None of the answers without the skill worked out the available hours, gave steps a duration or a "done when" check, or ended with a first step for today; all six with the skill did. Without the skill the model went along with "fluent German in 3 months" on 5 hours a week and with an app plan that put four major features into 8 weeks; with the skill both answers said the plan didn't fit and proposed what to cut. Without the skill, tasks that wait on other people (notice to the landlord, the internet application, app store accounts) sat in the middle or final weeks; with the skill they were in week one. For the thesis request without details, the answer without the skill asked six questions and gave no plan; the answer with the skill asked one question and gave the first two weeks, which apply either way. Answers with the skill were 2.6 times longer. Both sets were written by the same model, so the test isn't blind. Details: [tests/SONUC.md](tests/SONUC.md).

### License
MIT, see [LICENSE](LICENSE).
