#!/usr/bin/env python3
"""Bir planın haftalık iş yükünü kapasiteyle karşılaştırır.

Kullanım:
    python3 kapasite.py plan.txt --kapasite 10
    python3 kapasite.py plan.txt --kapasite 10 --oran 0.8 --hafta 12

Girdi: her satırda bir iş. Alanlar "|", ";" ya da sekmeyle ayrılır; markdown
tablo satırları da olur (başlık ve ayırıcı satırlar atlanır).
    1   | Sınav kaydını yap            | 1 sa
    2-5 | Zayıf bölüm çalışması        | 3 sa/hafta
    6   | Ara deneme                   | 3 saat
    7-8 | Writing, toplamda            | 8 sa
    3   | Teklif karşılaştırma         | 90 dk

Kurallar:
  - İlk alan hafta: "3", "2-5", "Hafta 3", "3. hafta".
  - Süre alanı birim içerir (sa, saat, s, h, dk) ya da yalnızca sayıdır.
    "4-6 sa" gibi aralıkta üst sınır alınır (--orta ile orta değer).
  - "/hafta" varsa süre aralıktaki her haftaya ayrı ayrı yazılır;
    yoksa aralığa eşit bölünür.
  - Haftalık gerçek kapasite = --kapasite × --oran (varsayılan 0,8).

Çıktı: hafta hafta yük, kapasite ve aşım; toplam iş ve kalan tampon.
Çıkış kodu: hiçbir hafta ve toplam aşmıyorsa 0, aşan varsa 1, girdi
okunamazsa 2.
"""
import argparse
import re
import sys

HAFTA = re.compile(r"^\s*(?:hafta\s*)?(\d+)(?:\s*[-–]\s*(\d+))?(?:\s*\.?\s*hafta)?\s*$",
                   re.IGNORECASE)
SURE = re.compile(
    r"^\s*~?(\d+(?:[.,]\d+)?)(?:\s*[-–]\s*(\d+(?:[.,]\d+)?))?\s*"
    r"(saat|sa|s|h|dakika|dk|min)?\.?\s*(/\s*hafta|/\s*hf|/\s*wk|/\s*week)?\s*$",
    re.IGNORECASE)


def sayi(t):
    return float(t.replace(",", "."))


def ayir(satir):
    satir = satir.strip()
    if satir.startswith("|"):
        satir = satir[1:]
    if satir.endswith("|"):
        satir = satir[:-1]
    for ayrac in ("|", ";", "\t"):
        if ayrac in satir:
            return [a.strip() for a in satir.split(ayrac)]
    return [satir]


def sure_oku(alan, orta):
    m = SURE.match(alan)
    if not m:
        return None
    alt = sayi(m.group(1))
    ust = sayi(m.group(2)) if m.group(2) else alt
    deger = (alt + ust) / 2 if orta else ust
    birim = (m.group(3) or "").lower()
    if birim in ("dakika", "dk", "min"):
        deger /= 60
    return deger, bool(m.group(4))


def satir_coz(satir, orta):
    alanlar = ayir(satir)
    if len(alanlar) < 2:
        return None
    hm = HAFTA.match(alanlar[0])
    if not hm:
        return None
    bas = int(hm.group(1))
    son = int(hm.group(2)) if hm.group(2) else bas
    if son < bas:
        bas, son = son, bas
    for alan in alanlar[1:]:
        s = sure_oku(alan, orta)
        if s:
            saat, haftalik = s
            haftalar = list(range(bas, son + 1))
            pay = saat if haftalik else saat / len(haftalar)
            is_adi = next((a for a in alanlar[1:] if a and a != alan), "")
            return haftalar, pay, is_adi
    return None


def main():
    p = argparse.ArgumentParser(description="Plan yükünü kapasiteyle karşılaştırır.")
    p.add_argument("dosya", help="plan dosyası ('-' ile standart girdi)")
    p.add_argument("--kapasite", type=float, required=True,
                   help="kullanıcının söylediği haftalık saat")
    p.add_argument("--oran", type=float, default=0.8,
                   help="gerçek çalışma oranı (varsayılan 0.8)")
    p.add_argument("--hafta", type=int, default=0,
                   help="planın toplam hafta sayısı (boş haftaları da saymak için)")
    p.add_argument("--orta", action="store_true",
                   help="aralıklı sürelerde üst sınır yerine orta değeri al")
    a = p.parse_args()

    metin = sys.stdin.read() if a.dosya == "-" else open(a.dosya, encoding="utf-8").read()
    yuk, isler, okunmayan = {}, {}, []
    for satir in metin.splitlines():
        if not satir.strip() or set(satir.strip()) <= set("|-: "):
            continue
        c = satir_coz(satir, a.orta)
        if c is None:
            if re.search(r"\d", ayir(satir)[0]):
                okunmayan.append(satir.strip())
            continue
        haftalar, pay, is_adi = c
        for h in haftalar:
            yuk[h] = yuk.get(h, 0) + pay
            isler.setdefault(h, []).append(is_adi)

    if not yuk:
        print("Hiç satır okunamadı. Biçim: '<hafta> | <iş> | <süre>'", file=sys.stderr)
        return 2

    gercek = a.kapasite * a.oran
    son_hafta = max(max(yuk), a.hafta)
    asim = False
    print(f"Haftalık gerçek kapasite: {a.kapasite:g} × {a.oran:g} = {gercek:.1f} saat\n")
    print(f"{'Hafta':>5}  {'Yük':>6}  {'Kalan':>6}  Durum")
    for h in range(1, son_hafta + 1):
        y = yuk.get(h, 0)
        kalan = gercek - y
        durum = "AŞIYOR" if kalan < -0.05 else ("boş" if y == 0 else "")
        asim |= kalan < -0.05
        print(f"{h:>5}  {y:>6.1f}  {kalan:>6.1f}  {durum}")

    toplam = sum(yuk.values())
    kap_toplam = gercek * son_hafta
    tampon = kap_toplam - toplam
    oran = (tampon / toplam * 100) if toplam else 0
    print(f"\nToplam iş: {toplam:.1f} saat. Toplam gerçek kapasite: {kap_toplam:.1f} saat.")
    if tampon < 0:
        print(f"SIĞMIYOR: {-tampon:.1f} saat fazla. Kapsamı daralt, süreyi uzat ya da haftalık saati artır.")
        asim = True
        gereken = toplam / son_hafta / a.oran
        print(f"Bu iş {son_hafta} haftaya, söylenen saatle ~{gereken:.1f} saat/hafta ister.")
    else:
        print(f"Kalan tampon: {tampon:.1f} saat (işin %{oran:.0f}'i).")
        if oran < 20:
            print("Tampon %20'nin altında; yeni ya da belirsiz işlerde az kalabilir.")
    if okunmayan:
        print("\nOkunamayan satırlar (süre alanı bulunamadı):")
        for s in okunmayan:
            print("  " + s)
    return 1 if asim else 0


if __name__ == "__main__":
    sys.exit(main())
