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
