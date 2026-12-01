"""Refresh guide pages in place: rebuild window + full list + more ideas sections from new product lists."""
import re, json, html, sys
ROOT = "/home/claude/thecozyedit.github.io/"
pool = json.load(open("/home/claude/pd/pool.json"))
P = {a: tuple(v) for a, v in pool.items()}
NEW = {
 'B00NA83RQI': ("Sherpa plaid throw", "A classic plaid sherpa throw for the recliner or the couch.", 'photo-1672975506913-156aa3fee594'),
 'B0BF7N3QXN': ("Men's fleece pajama set", "Soft micro fleece loungewear in gift-ready packaging.", 'photo-1611312449412-6cefac5dc3e4'),
 'B07KQVW6RR': ("Pour-over coffee maker", "A glass pour-over with a reusable filter, no paper needed.", 'photo-1592417766326-088bf3da80c5'),
 'B0FDQJFRYS': ("Glass french press", "A sturdy press for a slow, rich cup at home.", 'photo-1595879810894-d0156ae8009c'),
 'B07F3FFTMK': ("Merino wool socks", "Warm wool crew socks for cold floors and slow mornings.", 'photo-1613151848917-80e67f421fff'),
 'B0CQXMXJC5': ("Noise cancelling headphones", "Comfortable over-ears for movies and quiet on the couch.", 'photo-1491024579037-7484729a4420'),
 'B09ZVLYVFC': ("World coffee gift set", "Seven coffees from around the world to try at home.", 'photo-1762902070741-c837a832ee7b'),
 'B07Y5Z628B': ("Men's fuzzy slipper socks", "Fleece-lined, with a non-slip sole.", 'photo-1730449322472-2b63d1107357'),
 'B0BJXRWWHX': ("Shower steamers for men", "Eucalyptus-mint steam for a calmer morning.", 'photo-1621218095395-c492e6dde021'),
 'B09GZV5CJR': ("Coffee tasting gift set", "Four single-origin coffees for weekend mornings.", 'photo-1514066558159-fc8c737ef259'),
 'B07FDNZM29': ("12 days of cocoa set", "Twelve hot cocoa flavors to count down the days.", 'photo-1641149644265-1d303833b51c'),
 'B09BRF4M7Z': ("Twinings tea gift box", "48 classic teas: black, green, herbal and chai.", 'photo-1576092768241-dec231879fc3'),
 'B0C68YFPSG': ("Wood mug warmer", "Keeps coffee or tea warm on the desk or nightstand.", 'photo-1623088274683-7e3a02048e4c'),
 'B0BFDDYZCW': ("National parks puzzle", "1,000 pieces of travel-poster art for long nights in.", 'photo-1595110045856-a6addbdbcd8b'),
 'B0DGZ7L567': ("Mountain cabin puzzle", "A snowy cabin scene in 1,000 pieces.", 'photo-1595110045856-a6addbdbcd8b'),
 'B07L5QGF38': ("Aromatherapy shower steamers", "Turns any shower into a mini spa.", 'photo-1621218095395-c492e6dde021'),
 'B0CB6VD9Y2': ("Book lover socks", "For the one who's always curled up with a book.", 'photo-1613151848917-80e67f421fff'),
 'B07YNXLWJ9': ("Funny sloth mug", "A slow-morning mug that wins every gift swap.", 'photo-1606394784750-28e68c1e6c7e'),
 'B08T1XYNG9': ("Mini candle tins", "Twelve scented tins, easy to split or share.", 'photo-1612293905607-b003de9e54fb'),
 'B07TYM4LMX': ("Soy candle gift set", "Four scented soy candles, ready to give.", 'photo-1601479604588-68d9e6d386b5'),
 'B0BCVLYTHN': ("Clip-on reading light", "Warm, rechargeable light for reading in bed.", 'photo-1718176870429-653c7ee684cc'),
 'B0D9NTQG9R': ("Plush slipper socks", "Ultra-plush socks for cold floors.", 'photo-1613151848917-80e67f421fff'),
 'B0BJYCRS51': ("Floral shower steamers", "An at-home spa moment, one shower at a time.", 'photo-1690583368332-c1931e70e53e'),
 'B0D5QHDQBH': ("Heated mattress pad", "Warms the bed before you get in, with a control for each side.", 'photo-1545239351-7c17b9b9e33d'),
 'B08JCNZX25': ("Hot water bottle", "A classic hot water bottle in a soft knit cover.", 'photo-1485527691629-8e370684924c'),
}
P.update(NEW)
# per-page photo overrides to avoid the same photo twice on one page
OVR = {
 'stocking-stuffers-for-women': {'B0D9NTQG9R': 'photo-1730449322472-2b63d1107357'},
 'secret-santa-white-elephant-gifts': {},
 'homebody-gifts': {'B0DGZ7L567': 'photo-1735380675901-4867fad9d670'},
}
LISTS = {
 'gifts-for-him': (['B072L78FT4', 'B07X7WRB9S', 'B0BX92ZT75', 'B00NA83RQI', 'B0BF7N3QXN', 'B07KQVW6RR', 'B09ZVLYVFC', 'B07F3FFTMK'],
                   ['B07Y5Z628B', 'B0FDQJFRYS', 'B0CQXMXJC5', 'B0BJXRWWHX', 'B09GZV5CJR', 'B0CG65PYBV']),
 'secret-santa-white-elephant-gifts': (['B07FDNZM29', 'B0CCP46DK9', 'B08GHNRG5Q', 'B0CG65PYBV', 'B08T1XYNG9', 'B09BRF4M7Z', 'B0DGZ7L567', 'B07YNXLWJ9'],
                   ['B07QWBH37R', 'B0CB6VD9Y2', 'B0BCVLYTHN', 'B07L5QGF38', 'B00VK5SG46', 'B0BNKL2816', 'B0FCM3FQTD']),
 'gifts-for-someone-always-cold': (['B0BZR6YBHK', 'B07XGZLWRD', 'B0CG65PYBV', 'B0BYNYWKC7', 'B0D5QHDQBH', 'B084P26Q3R', 'B0BX92ZT75', 'B08JCNZX25'],
                   ['B0CGM2SWK2', 'B08GHNRG5Q', 'B06WGP2CVL', 'B07X3BX7WM', 'B0D9NTQG9R']),
 'stocking-stuffers-for-women': (['B0CCP46DK9', 'B07XXPHQZK', 'B0D9NTQG9R', 'B08T1XYNG9', 'B0BCVLYTHN', 'B07QWBH37R', 'B0062JSYEW', 'B08817H6HS'],
                   ['B0009F3R7E', 'B0BJYCRS51', 'B0FDKNLX3S', 'B00VK5SG46', 'B0C98KXSZV', 'B0FPPV8V5Q']),
 'homebody-gifts': (['B07X3BX7WM', 'B0CFPJYX7P', 'B073429DV2', 'B08GG42WXY', 'B07G142F9Z', 'B081CHLF46', 'B0DLGGGYMN', 'B0062JSYEW'],
                   ['B08GHNRG5Q', 'B0BFDDYZCW', 'B0DGZ7L567', 'B0F9SY9K29', 'B06WGP2CVL', 'B0B17YZQ72']),
}
REL = 'target="_blank" rel="sponsored nofollow noopener"'
E = lambda t: html.escape(t, quote=True)
def L(a): return f"https://www.amazon.com/dp/{a}?tag=cozeyditweb-20"
def U(ph, w, h): return f"https://images.unsplash.com/{ph}?auto=format&amp;fit=crop&amp;w={w}&amp;h={h}&amp;q=72"

def build(slug, s):
    main, more = LISTS[slug]
    ov = OVR.get(slug, {})
    def ph(a): return ov.get(a, P[a][2])
    photos = [ph(a) for a in main + more]
    dup = {p for p in photos if photos.count(p) > 1}
    if dup: print(slug, 'DUP PHOTOS', [a for a in main + more if ph(a) in dup])
    img = lambda a, w, h, cls='': f'<img{cls} src="{U(ph(a), w, h)}" alt="" loading="lazy" data-pin-nopin="true">'
    f, s1, s2 = main[0], main[1], main[2]
    side = "".join(f'<a href="{L(a)}" {REL}>{img(a,700,580)}<div class="cap"><h3>{E(P[a][0])}</h3><p>{E(P[a][1])}</p><span class="pill">See today\'s price</span></div></a>' for a in (s1, s2))
    window = (f'<section class="window"><a class="feat" href="{L(f)}" {REL}>{img(f,1100,1000)}<div class="cap"><small>Our top pick</small>'
              f'<h2>{E(P[f][0])}</h2><p>{E(P[f][1])}</p><span class="pill solid">Check today\'s price on Amazon</span></div></a><div class="side">{side}</div></section>')
    grid = "".join(f'<a class="card" href="{L(a)}" {REL}><div class="ph">{img(a,500,625)}</div><h3>{E(P[a][0])}</h3><p>{E(P[a][1])}</p><span class="pill">Check today\'s price on Amazon</span></a>' for a in main)
    comp = "".join(f'<a class="compact" href="{L(a)}" {REL}><div class="cph">{img(a,160,160)}</div><div class="ct"><h3>{E(P[a][0])}</h3><p>{E(P[a][1])}</p></div><span class="pill">See today\'s price</span></a>' for a in more)
    # replace window
    s = re.sub(r'<section class="window">.*?</div></section>', window.replace('\\', r'\\'), s, count=1, flags=re.S)
    # replace grid contents
    s = re.sub(r'(<div class="grid">).*?(</div></section>)', lambda m: m.group(1) + grid + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'(<div class="compacts">).*?(</div></section>)', lambda m: m.group(1) + comp + m.group(2), s, count=1, flags=re.S)
    return s

if __name__ == "__main__":
    for slug in LISTS:
        p = ROOT + slug + ".html"
        s = open(p).read()
        # existing markup escapes & as &amp; in unsplash URLs? keep consistent with file
        amp = '&amp;fit' in s
        out = build(slug, s)
        if not amp: out = out.replace('&amp;fit', '&fit').replace('&amp;w=', '&w=').replace('&amp;h=', '&h=').replace('&amp;q=', '&q=')
        open(p, "w").write(out)
        print(slug, 'ok', len(re.findall(r'dp/\w+\?tag=cozeyditweb', out)))
