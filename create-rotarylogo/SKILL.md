---
name: create-rotarylogo
description: Rotary, Rotaract veya Interact kulübü için resmi Brand Center şablonundan kulüp logosunu PDF, PNG ve JPG olarak üretir. Kullanıcı /create-rotarylogo yazdığında ya da kulüp logosu oluşturmak istediğinde kullan.
argument-hint: "Kulüp adı"
---

# /create-rotarylogo

İstenen kulüp: $ARGUMENTS
Boşsa kulübün tüzükteki ya da toplumda bilinen adını sor.

## Değişmez kurallar
- Logo yalnız resmi Brand Center şablonundan üretilir. Çarkı ya da "Rotary" yazısını **çizme, kopyalama, yapay zekâyla üretme**; şablona ulaşılamıyorsa dur ve söyle.
- "Create" düğmesi Rotary kullanım şartlarını kabul etmek demektir (malzemeler ticari olmayan, Rotary ile ilgili kullanım içindir). Basmadan önce kullanıcıdan açık onay al.
- Dosya indirmeden önce de onay al.
- Giriş ekranı çıkarsa şifreyi kullanıcı girer.

## 1. Yazıyı hazırla
- "Rotary" (Rotaract, Interact) logoda zaten var; kulüp adında tekrarlama.
- "Rotary" başka dile çevrilmez; kulüp adı kendi dilinde yazılır, Türkçe karakterleri koru.
- Slogan, tema, kuruluş yılı, ek görsel eklenmez.
- Yerleşim:
  - `Above and below logo`: üstte ad, altta "Kulübü" (ör. üst: İstanbul-Bebek, alt: Kulübü)
  - `Below logo`: yalnız altta (ör. Ankara Kulübü)
  - `Above logo`: yalnız üstte
- Kullanıcıya yerleşimi ve yazıları tek cümleyle gösterip onaylat.

## 2. Şablonu aç (Claude in Chrome)
1. `https://brandcenter.rotary.org/en-us/templates` → "Logo systems" altında "Rotary clubs, districts, and zones" (ya da Rotaract / Interact).
2. İlgili "... Logo Template" → onaydan sonra **Create**. Açılan bilgi kutusunu kapat.

## 3. Doldur
- `Logo`: `Simplified` ekran, küçük kullanım (1,25 cm altı) ve nakış için; `Regular` (çarkta yazılı) büyük kullanım için. Belirtilmediyse sor.
- `Color`: `Full Color (recommended)`.
- `Alignment`: 1. adımdaki seçim.
- `Text above` / `Text below`: alana üç kez tıkla, tümünü seç, yaz.
- Önizlemeyi ekran görüntüsüyle kontrol et: yazım, Türkçe harfler, taşma. Kullanıcıya göster.

## 4. İndir
Soldaki "Download file" bölümünde `PDF` (baskı, vektör), `PNG` (şeffaf zemin), `JPG` (dijital). Onaydan sonra üçünü indir; dosyaların indirilenler klasörüne geldiğini doğrula ve yollarını söyle.

## Tarayıcı bağlantısı yoksa
Yukarıdaki adımları kullanıcıya elle yapması için sırayla ver.

## Teslimde hatırlat
Eski logolar kullanımdan kaldırılır; logonun çevresinde "Rotary" yazısındaki R yüksekliği kadar boşluk bırakılır; oran, renk ve yerleşim değiştirilmez. Kurallar: `rotary-marka` skill'i.
