#!/usr/bin/env python3
"""Generate Startup-101 documentation tree."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FILES: dict[str, str] = {}

def add(path: str, content: str) -> None:
    FILES[path] = content.strip() + "\n"

# --- 01 Mentalite ---
add("01_Mentalite/README.md", """
# 01 — Mentalite ve Felsefe

Bu bölüm, teknik becerilerden önce gelen **girişimci zihniyetini** tanımlar.

## İçindekiler

| Dosya | Konu |
|-------|------|
| [high-agency.md](./high-agency.md) | Yüksek irade |
| [monk-mode.md](./monk-mode.md) | Derin çalışma |
| [sistem-dusuncesi.md](./sistem-dusuncesi.md) | Sistem tasarımı |
| [checklist.md](./checklist.md) | Haftalık kontrol |

Sonraki → [02_Validasyon](../02_Validasyon/README.md)
""")

add("01_Mentalite/high-agency.md", """
# High Agency (Yüksek İrade)

**High Agency**, sonucu üretmek için aktif müdahale etme kapasitesidir.

| Düşük Agency | Yüksek Agency |
|--------------|---------------|
| "Piyasada yer yok." | "İlk 10 müşteriyi hangi nişte bulurum?" |
| "Yatırımcı yok." | "90 günde bootstrap ile ne kanıtlarım?" |

## Alışkanlıklar

1. "Neden olmaz?" → "Hangi varsayımla test ederim?"
2. **48 saat kuralı:** Blokajı taşıma; çöz veya varsayımı öldür.
3. **DRI:** Her kritik kararın tek sahibi olsun.
4. **Default action:** En ucuz deneyi başlat.

## Skor (1–5)

- [ ] "İmkansız" bir şeyi küçük deneyle test ettim
- [ ] İzin beklemeden kullanıcıya ulaştım
- [ ] Başarısız deneyi veri olarak kaydettim
- [ ] Hedefim kanıtlanacak varsayım listesi

**12+** yüksek agency · **7 altı** → validasyona dön
""")

add("01_Mentalite/monk-mode.md", """
# Monk Mode (Derin Çalışma)

Gürültüyü kapatıp tek çıktıya (MVP, validasyon, satış) odaklanma disiplini.

## Sprint Kuralları (30 gün örnek)

| Kural | Uygulama |
|-------|----------|
| North Star | Haftalık ölçülebilir sonuç |
| Bildirim | Sadece müşteri/ortak kanalları |
| Toplantı | Haftada ≤ 3 saat |
| Derin iş | 2×90 dk/gün |
| Günlük çıktı | Commit, görüşme notu veya landing |

## Tuzaklar

- Kod yazıp kullanıcı konuşmamak
- 6+ hafta kesintisiz sprint (tükenme)
""")

add("01_Mentalite/sistem-dusuncesi.md", """
# Sistem Düşüncesi

Startup = girdileri değere çeviren **mekanizma**.

```
[Kullanıcı] → [Keşif] → [Aktivasyon] → [Çekirdek değer] → [Tutma] → [Gelir]
                    ↑                          ↓
              [Geri bildirim] ← [Destek / veri]
```

## Katmanlar

Donanım · Yazılım · Operasyon · İnsan — hangisi kırılırsa sistem durur?

## Manifesto (1 sayfa)

1. Amaç (tek cümle)  2. 3 kritik metrik  3. Yapılmayacaklar  4. Failover planı
""")

add("01_Mentalite/checklist.md", """
# Haftalık Mentalite Kontrol Listesi

## Agency
- [ ] Doğrulanan/öldürülen varsayım:
- [ ] Kullanıcı teması (kaç kişi):

## Odak
- [ ] North Star ilerledi mi?
- [ ] Derin iş blokları korundu mu?

## Sistem
- [ ] Darboğaz katmanı:
- [ ] Manifesto güncel mi?
""")

# --- 02 Validasyon ---
add("02_Validasyon/README.md", """
# 02 — Fikir Doğrulama (Validation)

Kod yazmadan önce **problem ve pazar** doğrulanır.

| Dosya | Konu |
|-------|------|
| [vitamin-vs-agri-kesici.md](./vitamin-vs-agri-kesici.md) | Problem tipi |
| [problem-dogrulama.md](./problem-dogrulama.md) | Varsayım testleri |
| [musteri-gorusmeleri.md](./musteri-gorusmeleri.md) | Görüşme rehberi |
| [checklist.md](./checklist.md) | Validasyon checklist |

Şablonlar → [templates/](../templates/)

Sonraki → [03_MVP](../03_MVP/README.md)
""")

add("02_Validasyon/vitamin-vs-agri-kesici.md", """
# Vitamin vs Ağrı Kesici

| | Vitamin | Ağrı Kesici |
|---|---------|-------------|
| Aciliyet | "Olursa iyi" | "Bugün çözmem lazım" |
| Ödeme | Erteleme | Bütçe ayrılır |
| Arama | Pasif | Aktif çözüm arar |

## Test

1. Son 30 günde bu problem için harcadıkları **zaman/para**?
2. Mevcut çözümler neler, neden yetersiz?
3. "Yarın kullanır mısın?" → somut taahhüt (ön sipariş, pilot)

**Kural:** İlk 10 müşterin ağrı kesici segmentten gelsin.
""")

add("02_Validasyon/problem-dogrulama.md", """
# Problem Doğrulama

## Varsayım Kartı

| Varsayım | Risk | Test | Başarı kriteri | Sonuç |
|----------|------|------|----------------|-------|
| X segmenti öder | Yüksek | 10 görüşme | 3 LOI | |

## Deney Türleri (ucuzdan pahalıya)

1. **Mum müşteri görüşmesi** — problem anlatımı
2. **Landing + waitlist** — ilgi sinyali
3. **Concierge MVP** — elle hizmet, kod yok
4. **Wizard of Oz** — arka planda manuel
5. **Smoke test** — sahte checkout / ön sipariş

## Öldürme Kriteri

2 hafta, 15+ görüşme, sıfır ödeme niyeti → pivot veya segment değişimi.
""")

add("02_Validasyon/musteri-gorusmeleri.md", """
# Müşteri Görüşmeleri

## Hazırlık

- Hedef: öğrenmek, satmak değil (ilk 5 görüşme)
- 30 dk, kayıt izni, 2 kişi (biri not alır)

## Soru Akışı

1. Bağlam: rol, tipik gün
2. Problem: son yaşanan örnek, sıklık, maliyet
3. Mevcut çözüm: ne kullanıyor, ne eksik
4. Değer: ideal çözüm, ödeme eşiği
5. Kapanış: tanıdık başka biri? pilot olur mu?

## Kaçınılacaklar

- "Böyle bir ürün kullanır mısın?" (evet derler)
- Özellik listesi sunmak
- Savunmaya geçmek

## Not Şablonu

```
Tarih | Segment | Acı (1-10) | Mevcut harcama | Pilot? | Alıntı
```
""")

add("02_Validasyon/checklist.md", """
# Validasyon Checklist (Pre-MVP)

- [ ] Problem ağrı kesici mi? (kanıt: harcama/aktif arama)
- [ ] Hedef segment dar ve ulaşılabilir mi?
- [ ] 10+ görüşme tamamlandı mı?
- [ ] En az 1 somut taahhüt (pilot/ön ödeme/LOI)?
- [ ] Rakip/alternatif haritası çıkarıldı mı?
- [ ] [Varsayım kanvası](../templates/varsayim-kanvasi.md) dolduruldu mu?

Hepsi evet → [03_MVP](../03_MVP/README.md)
""")

# --- 03 MVP ---
add("03_MVP/README.md", """
# 03 — MVP ve İnşa Süreci

> İlk versiyonunda utanmıyorsan, çok geç çıkmışsındır. — Reid Hoffman

| Dosya | Konu |
|-------|------|
| [lean-mvp.md](./lean-mvp.md) | Kapsam ve yalınlık |
| [vibe-coding.md](./vibe-coding.md) | AI destekli geliştirme |
| [hizli-iterasyon.md](./hizli-iterasyon.md) | Build-measure-learn |
| [checklist.md](./checklist.md) | MVP çıkış checklist |

Sonraki → [04_Mimari](../04_Mimari/README.md)
""")

add("03_MVP/lean-mvp.md", """
# Lean MVP

## Çekirdek Değer Önerisi (tek cümle)

Kim · hangi problem · nasıl fark · neden şimdi

## Kapsam

| Dahil | Hariç (v1) |
|-------|------------|
| Tek iş akışı, uçtan uca | Çoklu rol/tenant |
| Manuel admin kabul | Otomasyon |
| Tek platform | Tüm platformlar |

## Zaman Kutusu

- Hafta 1–2: Concierge veya prototip
- Hafta 3–4: İlk ödeme yapan kullanıcı
- Hafta 5–6: Metrik + iterasyon

## Definition of Done (MVP)

- [ ] 1 kullanıcı uçtan uca değer aldı
- [ ] Hata loglama var
- [ ] Geri bildirim kanalı açık
""")

add("03_MVP/vibe-coding.md", """
# Vibe Coding (AI Destekli İnşa)

LLM ve ajanları **orkestra şefi** gibi yöneterek hızı artırma — kalite kontrol sende.

## İş Akışı

1. **Spec:** Kullanıcı hikayesi + kabul kriterleri (markdown)
2. **Plan:** Modelden plan iste, sen onayla
3. **Parça parça:** Tek PR = tek özellik
4. **Review:** Güvenlik, edge case, test
5. **Commit:** Anlamlı mesaj, küçük diff

## Cursor / Ajan İpuçları

- Repo bağlamı: `README`, ADR, checklist referans ver
- "Şunu yapma" listesi ekle (scope creep önler)
- Üretilen kodu kör kopyalama — çalıştır, test et

## Riskler

| Risk | Önlem |
|------|--------|
| Güvenlik açığı | Security checklist, dependency audit |
| Teknik borç | Refactor sprinti planla |
| Yanlış problem | Validasyon önce |

Araçlar: Cursor, GitHub Copilot, Claude, CI otomasyonu
""")

add("03_MVP/hizli-iterasyon.md", """
# Hızlı İterasyon

```
BUILD → MEASURE → LEARN → (pivot veya devam)
```

## Metrikler (erken dönem)

| Metrik | Tanım |
|--------|--------|
| Aktivasyon | İlk "aha" anına ulaşan % |
| Tutma (D7) | 7 gün sonra geri dönen |
| NPS / görüşme | Nitel geri bildirim |

## Pivot Sinyalleri

- Düşük aktivasyon + yüksek ilgi → onboarding sorunu
- Düşük ilgi + yüksek acı → yanlış çözüm
- Yüksek churn → değer önerisi zayıf

## Ritim

- Günlük: deploy, 1 kullanıcı teması
- Haftalık: metrik review, 1 varsayım testi
""")

add("03_MVP/checklist.md", """
# MVP Launch Checklist

## Ürün
- [ ] Tek çekirdek akış çalışıyor
- [ ] Bilinen kritik bug yok
- [ ] Privacy / KVKK metni (gerekirse)

## Operasyon
- [ ] Destek kanalı (e-posta/Slack)
- [ ] Incident iletişim planı

## Büyüme
- [ ] İlk 10 kullanıcı listesi
- [ ] Geri bildirim formu veya görüşme slotu

## Teknik
- [ ] Yedekleme / rollback
- [ ] Temel gözlemlenebilirlik (log, uptime)
""")

# --- 04 Mimari ---
add("04_Mimari/README.md", """
# 04 — Mimari ve Güvenlik

Ölçeklenirken temel çökmemeli.

| Dosya | Konu |
|-------|------|
| [security-by-design.md](./security-by-design.md) | Güvenlik ilkeleri |
| [tech-stack.md](./tech-stack.md) | Yığın seçimi |
| [modulerlik.md](./modulerlik.md) | Monolit vs servis |
| [checklist.md](./checklist.md) | Pre-launch güvenlik |

ADR şablonu → [templates/adr-sablonu.md](../templates/adr-sablonu.md)

Sonraki → [05_Olcekleme](../05_Olcekleme/README.md)
""")

add("04_Mimari/security-by-design.md", """
# Security by Design

Güvenlik sonradan yama değil; **mimari gereksinim**.

## İlkeler

1. **En az ayrıcalık** — servis ve kullanıcı rolleri
2. **Varsayılan red** — açık izin listesi
3. **Girdi doğrulama** — tüm sınırlarda
4. **Sırlar yönetimi** — `.env` asla repoda değil; secret manager
5. **Denetim izi** — kim, ne zaman, ne yaptı

## OWASP Öncelikleri (MVP+)

- Injection, broken auth, XSS, IDOR
- Dependency güncelliği (`npm audit`, `pip audit`)
- HTTPS zorunlu, HSTS, güvenli cookie

## AI Üretimi Kod

- Auth/ödeme/şifreleme için ekstra review
- Prompt injection yüzeylerini sınırla
""")

add("04_Mimari/tech-stack.md", """
# Teknoloji Yığını Seçimi

## Karar Matrisi

| Kriter | Ağırlık |
|--------|---------|
| Ekip bilgisi | Yüksek |
| Time-to-market | Yüksek |
| Ölçek ihtiyacı (12 ay) | Orta |
| Regülasyon | Değişken |

## Önerilen Başlangıç (genel SaaS)

| Katman | Seçenekler |
|--------|------------|
| Frontend | Next.js, React |
| Backend | Node, Python (FastAPI), Go |
| DB | PostgreSQL |
| Auth | Clerk, Auth0, Supabase Auth |
| Hosting | Vercel, Railway, Fly.io, AWS |
| AI | OpenAI API, Anthropic, yerel model |

## Kural

Erken aşamada **bildiğin yığını** seç; moda için değiştirme.
Her büyük değişiklik için ADR yaz.
""")

add("04_Mimari/modulerlik.md", """
# Modülerlik

## Monolit (önerilen başlangıç)

- Tek deploy, basit debug
- Modül sınırları kodda net (domain klasörleri)
- 10k+ kullanıcı veya ekip > 5 → parçalamayı değerlendir

## Mikroservis (sonra)

- Bağımsız ölçeklenen bileşenler
- Operasyon maliyeti yüksek
- Erken aşamada kaçın

## Entegrasyon Hazırlığı

- API-first tasarım
- Event/webhook arayüzleri
- Donanım için: MQTT, REST, batch sync
""")

add("04_Mimari/checklist.md", """
# Mimari & Güvenlik Checklist

- [ ] Auth: güvenli oturum, şifre politikası veya SSO
- [ ] HTTPS, güvenli headers
- [ ] Rate limiting (auth endpoint)
- [ ] Input validation + parameterized queries
- [ ] Secrets environment'ta
- [ ] Backup ve restore test edildi
- [ ] Logging (PII maskeleme)
- [ ] Dependency audit
""")

# --- 05 Olcekleme ---
add("05_Olcekleme/README.md", """
# 05 — Ölçekleme ve Product-Market Fit

| Dosya | Konu |
|-------|------|
| [product-market-fit.md](./product-market-fit.md) | PMF sinyalleri |
| [buyume-metrikleri.md](./buyume-metrikleri.md) | North Star, unit economics |
| [olcekleme-kararlari.md](./olcekleme-kararlari.md) | Ne zaman ölçeklenir |
| [checklist.md](./checklist.md) | PMF değerlendirme |

Başa dön → [README](../README.md)
""")

add("05_Olcekleme/product-market-fit.md", """
# Product-Market Fit (PMF)

## Sean Ellis Testi

"Ürünü artık kullanamayacak olsanız ne kadar üzülürsünüz?"

- **%40+** "çok üzülürüm" → PMF bölgesi sinyali

## Diğer Sinyaller

- Organik tavsiye / word of mouth
- Satış döngüsü kısalıyor
- Churn düşüyor, expansion revenue artıyor
- Destek talepleri "özellik yok" değil "nasıl daha çok kullanırım"

## PMF Öncesi vs Sonrası

| Öncesi | Sonrası |
|--------|---------|
| Problem arama | Kanal ölçekleme |
| El yapımı süreçler | Otomasyon |
| Geniş deneyler | Derinleşme |
""")

add("05_Olcekleme/buyume-metrikleri.md", """
# Büyüme Metrikleri

## North Star Metric

Kullanıcıya değer teslim eden **tek ana metrik** (örn. haftalık tamamlanan iş).

## Unit Economics

| Metrik | Formül |
|--------|--------|
| CAC | Satış+pazarlama / yeni müşteri |
| LTV | ARPU × gross margin × ömür |
| Payback | CAC / aylık brüt kâr |

**LTV > 3× CAC** sağlıklı hedef (model değişir).

## AARRR (isteğe bağlı)

Acquisition · Activation · Retention · Revenue · Referral
""")

add("05_Olcekleme/olcekleme-kararlari.md", """
# Ölçekleme Kararları

## Ne Zaman Ölçeklenir?

- PMF sinyali var
- Unit economics pozitif veya net yol haritası
- Operasyon kırılmıyor (NPS, SLA)

## Ne Zaman Ölçeklenmez?

- Churn yüksek → önce ürün
- CAC > LTV → önce kanal/model
- Teknik borç kritik → önce stabilite

## Büyüme Kaldıraçları

1. Ürün (viral loop, self-serve)
2. Satış (enterprise)
3. Pazarlama (içerik, paid)
4. Ortaklık / kanal
""")

add("05_Olcekleme/checklist.md", """
# PMF Değerlendirme Checklist

- [ ] Ellis anketi ≥ %40 "çok üzülürüm"
- [ ] Haftalık organik büyüme var mı?
- [ ] Retention eğrisi düzleşiyor mu?
- [ ] LTV/CAC hesaplandı mı?
- [ ] Darboğaz: ürün mü, dağıtım mı, operasyon mu?
""")

# --- Templates ---
add("templates/README.md", """
# Şablonlar

| Dosya | Kullanım |
|-------|----------|
| [varsayim-kanvasi.md](./varsayim-kanvasi.md) | Validasyon öncesi |
| [adr-sablonu.md](./adr-sablonu.md) | Mimari kararlar |
| [startup-yol-haritasi.md](./startup-yol-haritasi.md) | 90 günlük plan |
""")

add("templates/varsayim-kanvasi.md", """
# Varsayım Kanvası

**Proje:** _______________  **Tarih:** _______________

## Problem
- [ ] Varsayım: Hedef kitle bu problemi yaşıyor
- Kanıt / test:
- Sonuç:

## Çözüm
- [ ] Varsayım: Önerilen çözüm yeterince iyi
- Kanıt / test:
- Sonuç:

## Kanal
- [ ] Varsayım: Müşteriye ulaşabiliriz
- Kanıt / test:
- Sonuç:

## Gelir
- [ ] Varsayım: Ödeme yaparlar (fiyat: ___)
- Kanıt / test:
- Sonuç:

## Risk sıralaması
1.
2.
3.
""")

add("templates/adr-sablonu.md", """
# ADR-XXX: [Karar Başlığı]

**Durum:** Önerildi | Kabul | Red | Deprecated  
**Tarih:** YYYY-MM-DD

## Bağlam
Ne problemi çözüyoruz?

## Karar
Ne yaptık / yapacağız?

## Alternatifler
| Seçenek | Artı | Eksi |
|---------|------|------|
| A | | |
| B | | |

## Sonuçlar
Pozitif ve negatif etkiler.

## Güvenlik / Uyumluluk
Varsa notlar.
""")

add("templates/startup-yol-haritasi.md", """
# 90 Günlük Startup Yol Haritası

## Gün 1–30: Validasyon
- [ ] 15 müşteri görüşmesi
- [ ] Varsayım kanvası
- [ ] Concierge / landing testi

## Gün 31–60: MVP
- [ ] Çekirdek akış canlı
- [ ] İlk 3 ödeme yapan müşteri
- [ ] Monk mode sprint

## Gün 61–90: Öğrenme & PMF sinyali
- [ ] Retention ölçümü
- [ ] Ellis anketi
- [ ] Mimari checklist
- [ ] Pivot veya ölçekleme kararı

## North Star (90 gün)
Metrik: _______________  Hedef: _______________
""")

add("CONTRIBUTING.md", """
# Katkıda Bulunma

Bu depo yaşayan bir playbook'dur.

1. Fork / branch (`feat/konu-adi`)
2. İlgili klasöre ekleme veya güncelleme (Türkçe, net başlıklar)
3. Checklist ve şablonları senkron tut
4. PR açıklamasında: ne öğrendin, hangi aşama (01–05)

## Stil

- Kısa paragraflar, tablolar ve checklist tercih
- Jargon varsa bir cümle açıklama
- Kod örneği zorunlu değil; süreç ve karar odaklı
""")

add("README.md", """
# 🚀 Startup 101: Fikirden Ekosisteme

> "Mazeret yok, sadece inşa edilecek sistemler var."

Teknoloji girişimi kurmanın, sıfırdan ürün inşa etmenin ve pazara sunmanın pratik playbook'u. Klasik teorinin ötesinde: hızlı prototipleme, sistem mimarisi ve otonom problem çözme.

## 🗺 Hızlı Başlangıç

1. [01_Mentalite](./01_Mentalite/README.md) — zihniyet ve odak
2. [02_Validasyon](./02_Validasyon/README.md) — problem doğrulama
3. [03_MVP](./03_MVP/README.md) — inşa ve vibe coding
4. [04_Mimari](./04_Mimari/README.md) — güvenlik ve yığın
5. [05_Olcekleme](./05_Olcekleme/README.md) — PMF ve büyüme

**90 günlük plan:** [templates/startup-yol-haritasi.md](./templates/startup-yol-haritasi.md)

## 📂 Depo Yapısı

| Klasör | İçerik |
|--------|--------|
| `01_Mentalite/` | High Agency, Monk Mode, sistem düşüncesi |
| `02_Validasyon/` | Vitamin vs ağrı kesici, görüşmeler, varsayımlar |
| `03_MVP/` | Lean MVP, vibe coding, iterasyon |
| `04_Mimari/` | Security by Design, tech stack, modülerlik |
| `05_Olcekleme/` | PMF, metrikler, ölçekleme kararları |
| `templates/` | Kanvas, ADR, yol haritası |

## 🧠 Özet Felsefe

- **High Agency:** "Nasıl çözerim?" sorusu
- **Monk Mode:** İnşa döneminde derin odak
- **Sistem:** Uçtan uca mekanizma tasarımı
- **Validasyon önce:** Yanlış problem için mükemmel kod israftır
- **MVP:** Utanmadan erken çık, hızlı öğren
- **Security by Design:** Güvenlik temel taş
- **PMF:** Ölçeklemeden önce uyum sinyali

## 📚 Kaynaklar ve Araçlar

### AI & Geliştirme
- [Cursor](https://cursor.com) — AI destekli IDE
- [GitHub Copilot](https://github.com/features/copilot)
- Claude / GPT — spec, review, dokümantasyon

### Validasyon & Ürün
- [Lean Startup](http://theleanstartup.com/) — Eric Ries
- [Mom Test](https://momtestbook.com/) — Rob Fitzpatrick
- Figma, Tally, Typeform — prototip ve form

### Mimari & Güvenlik
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [12 Factor App](https://12factor.net/)
- Excalidraw, Mermaid — diyagram

### Metrik & Büyüme
- [Sean Ellis PMF survey](https://pmfsurvey.com/)
- Mixpanel, PostHog, Plausible — analitik

## 🤝 Katkı

[CONTRIBUTING.md](./CONTRIBUTING.md)

---
*Yaşayan doküman — deneyimlerle güncellenir.*
""")


def main() -> None:
    for rel, content in FILES.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {rel}")
    print(f"\nDone: {len(FILES)} files")


if __name__ == "__main__":
    main()
