"""olc URL...  -> renk/yazı tipi/mobil/alt metin ölçümü
puan DOSYA.json -> ağırlıklı uyum yüzdesi"""
import sys, re, json, subprocess, collections
from html.parser import HTMLParser
from urllib.parse import urljoin

PALET = set("17458f f7a81b 0067c8 00a2e0 d41367 e02927 00adbb ff7600 901f93 009739 b9d9eb a7aca2 c6bcd0 d9c89e 9ba4b4 657f99 54565a 898a8d b1b1b1 d0cfcd ffffff 000000 7a6e66 968b83 bfb7b0 d6d1ca".split())
TIPLER = ("frutiger", "open sans", "arial", "sentinel", "georgia")
GENEL = ("inherit", "initial", "unset", "serif", "sans-serif", "monospace", "system-ui", "var(")
AGIRLIK = dict(L1=10, L2=5, L3=8, L4=4, L5=3, L6=3, R1=12, R2=4, T1=8, I1=5, W1=4, W2=3, W3=3, W4=3, W5=2, W6=5, F1=6, F2=4, S1=4, S2=4)
ALAN = dict(L="Logo", R="Renk", T="Yazı tipi", I="İsim", W="Web içeriği", F="Fotoğraf", S="Ses ve mesaj")
DEGER = dict(gecti=1, kismen=0.5, kaldi=0)

def cek(url):
    if not re.match(r"https?://", url):
        return ""
    r = subprocess.run(["curl", "-sSLf", "--max-time", "20", "--max-filesize", "3000000", "--proto", "=http,https", "--", url], capture_output=True)
    if r.returncode:
        print("ALINAMADI:", url, file=sys.stderr)
        return ""
    return r.stdout.decode("utf-8", "replace")

class Sayfa(HTMLParser):
    def __init__(s):
        super().__init__(); s.css = []; s.ic = []; s.img = 0; s.altsiz = 0; s.viewport = False; s._st = False
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "link" and "stylesheet" in (a.get("rel") or "") and a.get("href"): s.css.append(a["href"])
        if t == "style": s._st = True
        if t == "img": s.img += 1; s.altsiz += "alt" not in a
        if t == "meta" and a.get("name") == "viewport": s.viewport = True
        if a.get("style"): s.ic.append("x{%s}" % a["style"])
    def handle_endtag(s, t):
        if t == "style": s._st = False
    def handle_data(s, d):
        if s._st: s.ic.append(d)

def renkler(css):
    for h in re.findall(r":[^;{}]*?#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b", css):
        h = h.lower()
        yield "".join(c * 2 for c in h[:3]) if len(h) < 6 else h[:6]
    for m in re.findall(r"rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)", css):
        yield "".join("%02x" % min(int(x), 255) for x in m)

def olc(urls):
    css, gorulen, img, altsiz, vp, tamam = [], set(), 0, 0, [], 0
    for u in urls:
        html = cek(u)
        if not html: continue
        tamam += 1
        p = Sayfa(); p.feed(html)
        css += p.ic; img += p.img; altsiz += p.altsiz; vp.append(p.viewport)
        for h in p.css:
            f = urljoin(u, h)
            if f in gorulen or "fonts.googleapis" in f: continue
            gorulen.add(f); css.append(cek(f))
    if not tamam: sys.exit("Hiçbir sayfa alınamadı; ölçüm yok.")
    css = re.sub(r"/\*.*?\*/", "", "\n".join(css), flags=re.S)
    # var(--x) kullanımları gerçek değeriyle sayılır; tanım satırları ayrıca sayılmaz
    tanim = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;}]+)", css))
    if tanim:
        css = re.sub(r"--[\w-]+\s*:\s*[^;}]+;?", "", css)
        for _ in range(3):
            css = re.sub(r"var\(\s*(--[\w-]+)[^()]*\)", lambda m: tanim.get(m[1], m[0]), css)
    # gri tonları marka rengi sayılmaz, orana katılmaz
    c = collections.Counter(h for h in renkler(css) if max(b := bytes.fromhex(h)) - min(b) > 12)
    top = sum(c.values()); uyan = sum(n for h, n in c.items() if h in PALET)
    f = collections.Counter()
    for d in re.findall(r"font-family\s*:\s*([^;}!]+)", css):
        ilk = d.split(",")[0].strip().strip("\"'").lower()
        if ilk and not ilk.startswith(GENEL) and not re.search(r"icon|awesome", ilk): f[ilk] += 1
    ft = sum(f.values()); fu = sum(n for k, n in f.items() if k.startswith(TIPLER))
    yuzde = lambda a, b: round(100 * a / b) if b else None
    print(json.dumps({
        "alinan_sayfa": tamam, "css_dosyasi": len(gorulen),
        "renk_palet_yuzdesi": yuzde(uyan, top),
        "palet_disi_renkler": [["#" + h, n] for h, n in c.most_common() if h not in PALET][:15],
        "palet_renkleri": [["#" + h, n] for h, n in c.most_common() if h in PALET],
        "yazi_tipi_uyum_yuzdesi": yuzde(fu, ft), "yazi_tipleri": f.most_common(10),
        "viewport_etiketi": all(vp), "gorsel": img, "alt_ozelligi_olmayan": altsiz,
        "oneri_eslesme": "R1/T1: %90+ gecti, %50-89 kismen, altı kaldi. Sosyal medya ikon renkleri ve hata/başarı renklerini elle ayıkla.",
        "sinir": "Yalnız ham HTML ve bağlı CSS okundu; @import ve JavaScript ile eklenenler yok."}, ensure_ascii=False, indent=2))

def puan(yol):
    s = json.load(open(yol, encoding="utf-8"))
    hata = [k for k in s if k not in AGIRLIK] + [k for k, v in s.items() if v.get("durum") not in (*DEGER, "bilinmiyor", "yok")]
    if hata: sys.exit("Geçersiz kod ya da durum: %s" % hata)
    t = collections.defaultdict(lambda: [0, 0])
    uygulanan = olculen = alinan = 0
    for k, w in AGIRLIK.items():
        d = s.get(k, {}).get("durum", "bilinmiyor")
        if d == "yok": continue
        uygulanan += w
        if d in DEGER:
            olculen += w; alinan += w * DEGER[d]
            t[ALAN[k[0]]][0] += w * DEGER[d]; t[ALAN[k[0]]][1] += w
    if not olculen: sys.exit("Ölçülen ölçüt yok.")
    print("Genel uyum: %%%d  (ölçülebilen kapsam: %%%d)" % (round(100 * alinan / olculen), round(100 * olculen / uygulanan)))
    for a, (x, y) in t.items(): print("  %s: %%%d" % (a, round(100 * x / y)))
    kayip = sorted(((AGIRLIK[k] * (1 - DEGER[v["durum"]]), k) for k, v in s.items() if v["durum"] in DEGER), reverse=True)
    print("Kazanılabilecek (puan, ölçüt):", [(round(100 * p / olculen, 1), k) for p, k in kayip if p])

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "olc": olc(sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "puan": puan(sys.argv[2])
    else: sys.exit(__doc__)
