---
name: rotary-marka
description: Rotary kulüpleri için marka kurallarına uygun iş üretir ve denetler. Rotary, Rotaract, Interact, kulüp, bölge/komite görevi için sosyal medya gönderisi, duyuru, flyer, afiş, basın bülteni, sunum, etkinlik adı, ortak logosu (lockup), ürün/flama, web sayfası ya da uygulama ekranı istendiğinde; "markaya uygun mu", "marka kılavuzu", "Brand Center" ya da DESIGN.md güncellemesi geçtiğinde kullan.
---

# Rotary marka

Kuralların tamamı: [references/DESIGN.md](references/DESIGN.md). Bir şey üretmeden önce ilgili bölümünü oku.

| İş | Bölüm |
|---|---|
| Logo, lockup, isim | 1, 2 |
| Renk, yazı tipi | 3, 4 |
| Metin dili, dönem mesajı | 5 |
| Fotoğraf, izin | 6 |
| Web, sosyal medya | 7, 8 |
| Etkinlik, basın, konuşma, ortaklık, ürün | 9–13 |
| Teslimden önce | 14 |

## Üretirken
1. Teslimden önce bölüm 14'teki kontrol listesini uygula; geçmeyen maddeyi açıkça söyle.
2. Logoyu ve çarkı **çizme, yeniden üretme, yapay zekâyla görsel olarak oluşturma**. Resmi ya da kulübün kendi logo dosyasını kullan; yoksa yer tutucu bırak ve iste.
3. Etkinlik/proje adında "Rotary" geçiyorsa kulüp adı da geçsin.
4. Gold `#F7A81B` beyaz zeminde yazı olmaz.
5. Dönem teması uydurma, resmi mesajın Türkçesini kendin çevirme.
6. Görselde çocuk varsa yüzü blur'la ve izni sor.
7. Türkçe yaz; halka açık metinde Rotary jargonu kullanma.
8. **[Brand Center]** etiketli olan resmi kuraldır, **[Öneri]** tavsiyedir. İkisini karıştırma; dosyada olmayan konuda "resmi kural" deme.

## Güncellik
- Dosya 03.12.2026'da, 2026-27 dönemi için okundu. 1 Temmuz 2027'den sonra başkanlık mesajını yeniden doğrula.
- Okunmayanlar: indirilebilir logo dosyaları, şablonlar, PDF'ler (Logos at a Glance, Media Crisis Guide), People of Action sayfasının görsel örnekleri.

## Brand Center'ı yeniden okumak
- Adres: `https://brandcenter.rotary.org/en-us/our-brand` — Claude in Chrome ile aç. Marka sayfaları `/our-brand/brand-elements/...` ve `/our-brand/promote-rotary/...` altında.
- Sayfaları tek tek gezme: bir sayfa açıkken `javascript_tool` ile alt bağlantıları `fetch` edip `DOMParser` ile metne çevir, birleştirip `get_page_text` ile al. Menü metni her sayfada "CLOSE" sözcüğüne kadar tekrar eder; oradan öncesini at.
- Sonuç tek seferde kırpılabilir: parça parça oku ve kırpılan kısmı atladığını varsayma.
- Dosya indirmek için kullanıcıdan ayrıca onay al.
- Güncellerken `references/DESIGN.md` içindeki okunma tarihini ve dönemi de değiştir.
