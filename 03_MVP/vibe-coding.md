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
