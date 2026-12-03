# rotary-marka

Rotary, Rotaract ve Interact işlerinde marka kurallarına uygun üretim için Claude skill'i (Türkçe).

> **Gayriresmidir.** Rotary International'ın yayını değildir, onaylanmamıştır. Rotary Brand Center'ın 03.12.2026 (2026-27 dönemi) tarihli özetidir; bağlayıcı kaynak https://brandcenter.rotary.org adresidir. "Rotary" ve ilgili işaretler Rotary International'ın tescilli markalarıdır. Depoda logo dosyası yoktur.

## Kurulum (Claude Code)
```bash
git clone https://github.com/alidesidero90/rotary-marka.git rotary-marka
mkdir -p ~/.claude/skills
cp -R rotary-marka/rotary-marka rotary-marka/rotary-denetim rotary-marka/audit rotary-marka/create-rotarylogo ~/.claude/skills/
```
Yeni oturumda `/rotary-marka` yazın ya da doğrudan bir Rotary gönderisi isteyin.

Skill kullanmayanlar [rehberi](rotary-marka/references/DESIGN.md) doğrudan okuyabilir.

## Site denetimi (rotary-denetim)
Bir kulüp sitesinin marka uyumunu yüzde olarak raporlar ve değişiklik önerir: `/audit https://kulubunuz.org`
(uzun adı: `/rotary-denetim`)
`rotary-marka` ve `audit` ile birlikte kurulmalıdır; ölçüm için `python3` ve `curl` gerekir. Puan ve ağırlıklar gayriresmidir.

Daha önce kurduysanız indirdiğiniz klasörde `git pull` yapıp `cp` komutunu yeniden çalıştırın.

## Kulüp logosu (create-rotarylogo)
`/create-rotarylogo İstanbul-Bebek` yazın. Claude resmi Brand Center şablonunu tarayıcınızda açar, kulüp adını yerleştirir ve onayınızla PDF, PNG, JPG indirir. [Claude in Chrome](https://claude.com/chrome) gerekir; yoksa adımları elle yapmanız için sıralar. Rotary kullanım şartlarını siz kabul edersiniz. Logo bu depoda üretilmez ya da saklanmaz.

## Katkı
Eksik ya da eskimiş bilgi için issue açın.
