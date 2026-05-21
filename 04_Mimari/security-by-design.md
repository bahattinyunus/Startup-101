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
