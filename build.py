# Builds the static site. Business details live in one place (BIZ) so every page matches
# the Google Business Profile exactly. Run: python3 build.py  (writes into this folder)
import json, os, html
from urllib.parse import quote

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://curtainsofaksa.vercel.app"   # change here if the site moves to another domain
TODAY = "2026-12-28"

BIZ = {
    "name": "تفصيل ستائر كنب مجالس",
    "name_en": "Tafseel Satair Kanab Majalis",
    "category": "Curtain Maker and Retailer",
    "phone_disp": "059 257 8202",
    "phone_e164": "+966592578202",
    "wa": "https://wa.me/966592578202",
    "district": "حي المونسية",
    "city": "الرياض",
    "postcode": "13253",
    "address": "حي المونسية، الرياض 13253",
    "hours_short": "مفتوح 24 ساعة",
    "hours_long": "مفتوح 24 ساعة طوال أيام الأسبوع",
    "desc_ar": "متخصصون في تفصيل وتنجيد الكنب والمجالس العربية والستائر بأحدث التصاميم وأجود أنواع الأقمشة في حي المونسية بالرياض. نقدم خدمات القياس والتفصيل والتركيب بدقة عالية وأسعار مناسبة للمنازل والمجالس.",
    "desc_en": "Specializing in custom tailoring and upholstery for sofas, traditional Arabic majlis, and curtains in Al Munisiyah, Riyadh. We offer precise measurement, custom design, and installation with high-quality fabrics.",
}
# Service areas exactly as listed on the Google Business Profile
AREAS = [("الرياض", "Riyadh"), ("الندوة", "Al Nadwa"), ("الرمال", "Ar Rimal"), ("قرطبة", "Qurtubah"),
         ("اليرموك", "Al Yarmuk"), ("المونسية", "Al Munsiyah"), ("الفيصلية", "Al Faisaliyyah")]
AREA_LIST_AR = "الندوة والرمال وقرطبة واليرموك والمونسية والفيصلية"
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=" + quote(BIZ["name"] + " المونسية الرياض")
MAP_EMBED = "https://maps.google.com/maps?q=" + quote("حي المونسية، الرياض 13253") + "&z=14&hl=ar&output=embed"
G = "assets/images/gallery/"

# ---------------------------------------------------------------- icons
def ic(name, cls="i"):
    P = {
        "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
        "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
        "check": '<path d="M20 6 9 17l-5-5"/>',
        "arrow": '<path d="M19 12H5M12 19l-7-7 7-7"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "ruler": '<path d="M21.3 15.3 8.7 2.7a1 1 0 0 0-1.4 0L2.7 7.3a1 1 0 0 0 0 1.4l12.6 12.6a1 1 0 0 0 1.4 0l4.6-4.6a1 1 0 0 0 0-1.4zM7.5 10.5l2-2M10.5 13.5l2-2M13.5 16.5l2-2"/>',
        "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
        "tool": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
        "fabric": '<path d="M4 4h16v16H4z"/><path d="M4 9h16M4 14h16M9 4v16M14 4v16"/>',
    }
    if name == "wa":
        return ('<svg class="%s f" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.47-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41"/></svg>' % cls)
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, P[name])

EMBLEM = ('<svg viewBox="0 0 46 52" aria-hidden="true"><path d="M3 50V21a20 20 0 0 1 40 0v29z" fill="#21504A"/>'
          '<path d="M3 50V21a20 20 0 0 1 40 0v29" fill="none" stroke="#C7A266" stroke-width="2"/>'
          '<path d="M11 46c2-8-2-14 0-24M18 46c2-9-2-16 0-28M25 46c2-9-2-16 0-28M32 46c2-8-2-14 0-24" fill="none" stroke="#F5EFE5" stroke-width="2.2" stroke-linecap="round"/>'
          '<path d="M1 50h44" stroke="#B5602F" stroke-width="3" stroke-linecap="round"/></svg>')

def esc(s): return html.escape(s, quote=True)
def tel(): return '<a href="tel:%s"><bdi dir="ltr">%s</bdi></a>' % (BIZ["phone_e164"], BIZ["phone_disp"])

NAV = [("index.html", "الرئيسية"), ("curtains.html", "الستائر"), ("sofas.html", "الكنب والتنجيد"),
       ("majalis.html", "المجالس"), ("installation.html", "القياس والتركيب"), ("blog.html", "نصائح"),
       ("contact.html", "تواصل معنا")]

def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "HomeGoodsStore",
        "@id": SITE + "/#business",
        "name": BIZ["name"],
        "alternateName": BIZ["name_en"],
        "description": BIZ["desc_ar"],
        "url": SITE + "/",
        "logo": SITE + "/assets/images/brand/logo-512.png",
        "image": SITE + "/" + G + "curtains-and-majlis-riyadh.webp",
        "telephone": BIZ["phone_e164"],
        "address": {"@type": "PostalAddress", "streetAddress": "حي المونسية", "addressLocality": "الرياض",
                    "addressRegion": "منطقة الرياض", "postalCode": BIZ["postcode"], "addressCountry": "SA"},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "00:00", "closes": "23:59"}],
        "areaServed": [{"@type": "Place", "name": a[1] + ", Riyadh, Saudi Arabia"} if a[0] != "الرياض"
                       else {"@type": "City", "name": "Riyadh"} for a in AREAS],
        "contactPoint": {"@type": "ContactPoint", "telephone": BIZ["phone_e164"], "contactType": "customer service",
                         "availableLanguage": ["Arabic", "English"], "hoursAvailable": {"@type": "OpeningHoursSpecification",
                         "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                         "opens": "00:00", "closes": "23:59"}},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "الخدمات", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
            ["تفصيل ستائر", "تفصيل كنب", "تنجيد كنب", "تفصيل مجالس عربية", "قياس وتركيب الستائر والمجالس"]]},
    }

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + '</script>'

def crumbs_schema(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + ("" if u == "index.html" else u)}
        for i, (u, n) in enumerate(trail)]}

def page(file, title, desc, body, extra_ld=(), og_img="curtains-and-majlis-riyadh.webp", noindex=False, active=None):
    url = SITE + "/" + ("" if file == "index.html" else file)
    nav = "".join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if (active or file) == u else "", n) for u, n in NAV)
    schemas = ld(business_schema()) + "".join(ld(x) for x in extra_ld)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    return f'''<!DOCTYPE html>
<html lang="ar-SA" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<!-- Google Search Console verification: paste the meta tag here if you verify with the HTML tag method -->
<meta name="geo.region" content="SA-01">
<meta name="geo.placename" content="الرياض – حي المونسية">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_SA">
<meta property="og:site_name" content="{esc(BIZ['name'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{G}{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="assets/images/brand/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/images/brand/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#21504A">
<link rel="preload" href="assets/fonts/noto-kufi-arabic-arabic-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/ibm-plex-sans-arabic-arabic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
{schemas}
</head>
<body>
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
<div class="topbar"><div class="wrap">
  <span><i class="dot" aria-hidden="true"></i>{BIZ['hours_long']}</span>
  <span class="hide-sm">{ic('pin')} {BIZ['address']}</span>
  <span>{ic('phone')} {tel()}</span>
</div></div>
<header class="site-head"><div class="wrap">
  <a class="brand" href="index.html" aria-label="{esc(BIZ['name'])} – الصفحة الرئيسية">{EMBLEM}<span><b>{BIZ['name']}</b><small>المونسية · الرياض</small></span></a>
  <nav class="nav" id="nav" aria-label="القائمة الرئيسية">{nav}</nav>
  <a class="btn btn-clay btn-sm head-call" href="tel:{BIZ['phone_e164']}">{ic('phone')} اتصل الآن</a>
  <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="فتح القائمة">{ic('menu')}</button>
</div></header>
<main id="main">
{body}
</main>
{footer()}
<a class="wa-float" href="{BIZ['wa']}" target="_blank" rel="noopener" aria-label="تواصل عبر واتساب">{ic('wa')}</a>
<div class="actionbar"><a class="btn btn-clay" href="tel:{BIZ['phone_e164']}">{ic('phone')} اتصال</a><a class="btn btn-wa" href="{BIZ['wa']}" target="_blank" rel="noopener">{ic('wa')} واتساب</a></div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''

def footer():
    links = "".join('<li><a href="%s">%s</a></li>' % (u, n) for u, n in NAV) + '<li><a href="privacy.html">سياسة الخصوصية</a></li>'
    areas = "".join('<li>%s</li>' % (a[0] if a[0] == "الرياض" else "حي " + a[0]) for a in AREAS)
    return f'''<div class="sadu" aria-hidden="true"></div>
<footer class="site-foot"><div class="wrap">
  <div class="foot-grid">
    <div>
      <a class="brand" href="index.html">{EMBLEM}<span><b>{BIZ['name']}</b><small>المونسية · الرياض</small></span></a>
      <p>تفصيل وتنجيد الكنب والمجالس العربية والستائر، مع القياس والتفصيل والتركيب للمنازل والمجالس.</p>
    </div>
    <div>
      <h3>التواصل والموقع</h3>
      <address>
        <strong>{BIZ['name']}</strong><br>
        {BIZ['address']}<br>
        الهاتف: {tel()}<br>
        <a href="{BIZ['wa']}" target="_blank" rel="noopener">واتساب: <bdi dir="ltr">{BIZ['phone_disp']}</bdi></a><br>
        {BIZ['hours_long']}
      </address>
    </div>
    <div><h3>مناطق الخدمة</h3><ul>{areas}</ul></div>
    <div><h3>الصفحات</h3><ul>{links}</ul></div>
  </div>
  <div class="foot-bottom"><span>© <span data-year>2026</span> {BIZ['name']} – الرياض</span><a href="{MAPS_LINK}" target="_blank" rel="noopener">الموقع على خرائط Google</a></div>
</div></footer>'''

# ---------------------------------------------------------------- shared blocks
def banner(title, lead, trail):
    c = "".join(('<a href="%s">%s</a><span>‹</span>' % (u, n)) for u, n in trail[:-1]) + "<b>%s</b>" % trail[-1][1]
    return f'<section class="banner"><div class="wrap"><nav class="crumbs" aria-label="مسار التنقل">{c}</nav><h1>{title}</h1><p>{lead}</p></div></section>'

def cta(title="احجز موعد القياس", text=None):
    text = text or f"نخدم {AREA_LIST_AR} وأحياء الرياض. اتصل أو راسلنا على واتساب في أي وقت."
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="cta reveal">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="btns"><a class="btn btn-light" href="tel:{BIZ['phone_e164']}">{ic('phone')} <bdi dir="ltr">{BIZ['phone_disp']}</bdi></a><a class="btn btn-wa" href="{BIZ['wa']}" target="_blank" rel="noopener">{ic('wa')} واتساب</a></div>
</div></div></section>'''

def gallery(items, head=True):
    b = "".join('<button type="button" class="%s"><img src="%s%s" alt="%s" loading="lazy" decoding="async" width="800" height="600"></button>'
                % (cls, G, f, esc(alt)) for f, alt, cls in items)
    h = ('<div class="sec-head center"><span class="eyebrow">من الأعمال</span><h2>صور ستائر وكنب ومجالس</h2>'
         '<p>اضغط على أي صورة لعرضها بحجم أكبر.</p></div>') if head else ""
    return f'''<section class="sec"><div class="wrap">{h}<div class="gallery reveal">{b}</div></div></section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="عرض الصورة"><button type="button" aria-label="إغلاق">×</button><img alt=""><p></p></div>'''

def faq_block(qas, title="الأسئلة الشائعة"):
    d = "".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in qas)
    return f'<section class="sec sec-alt"><div class="wrap"><div class="sec-head center"><span class="eyebrow">أسئلة وأجوبة</span><h2>{title}</h2></div><div class="faq">{d}</div></div></section>'

def faq_schema(qas):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qas]}

SERVICE_OPTIONS = ["تفصيل ستائر", "تفصيل كنب", "تنجيد وتجديد كنب", "تفصيل مجلس عربي", "قياس وتركيب", "أخرى"]

def contact_block(head=True):
    opts = "".join("<option>%s</option>" % o for o in SERVICE_OPTIONS)
    area_opts = "".join("<option>%s</option>" % (a[0] if a[0] == "الرياض" else "حي " + a[0]) for a in AREAS[1:]) + "<option>حي آخر في الرياض</option>"
    h = ('<div class="sec-head"><span class="eyebrow">تواصل معنا</span><h2>اطلب عرض سعر أو موعد قياس</h2>'
         '<p>اكتب بياناتك وسيفتح واتساب برسالة جاهزة لإرسالها إلينا، أو اتصل مباشرة.</p></div>') if head else ""
    return f'''<section class="sec sec-alt" id="contact"><div class="wrap">{h}<div class="contact">
  <div class="info reveal">
    <h3>{BIZ['name']}</h3>
    <dl>
      <div><dt>{ic('pin')} العنوان</dt><dd>{BIZ['address']}<br><a href="{MAPS_LINK}" target="_blank" rel="noopener">فتح الموقع في خرائط Google ←</a></dd></div>
      <div><dt>{ic('phone')} الهاتف</dt><dd>{tel()}</dd></div>
      <div><dt>{ic('wa')} واتساب</dt><dd><a href="{BIZ['wa']}" target="_blank" rel="noopener"><bdi dir="ltr">{BIZ['phone_disp']}</bdi></a></dd></div>
      <div><dt>{ic('clock')} ساعات العمل</dt><dd>{BIZ['hours_long']}</dd></div>
    </dl>
    <div class="btns"><a class="btn btn-clay" href="tel:{BIZ['phone_e164']}">{ic('phone')} اتصل الآن</a><a class="btn btn-wa" href="{BIZ['wa']}" target="_blank" rel="noopener">{ic('wa')} واتساب</a></div>
  </div>
  <form class="form reveal" data-wa novalidate>
    <div class="row">
      <label>الاسم<input name="name" autocomplete="name" required></label>
      <label>رقم الجوال<input name="phone" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" placeholder="05x xxx xxxx" required></label>
    </div>
    <div class="row">
      <label>الخدمة<select name="service" required>{opts}</select></label>
      <label>الحي<select name="area">{area_opts}</select></label>
    </div>
    <label>تفاصيل الطلب (اختياري)<textarea name="details" placeholder="مثال: 3 نوافذ في الصالة، ستارة بلاك أوت مع شيفون"></textarea></label>
    <button class="btn btn-wa" type="submit">{ic('wa')} إرسال الطلب عبر واتساب</button>
    <p class="note">لا يحفظ الموقع بياناتك؛ تُرسل الرسالة من جهازك عبر واتساب فقط.</p>
  </form>
</div></div></section>'''

def areas_block():
    chips = "".join('<li class="%s">%s %s</li>' % ("home" if a[0] == "المونسية" else "", ic("pin"), a[0] if a[0] == "الرياض" else "حي " + a[0]) for a in AREAS)
    return f'''<section class="sec"><div class="wrap areas">
  <div class="reveal">
    <span class="eyebrow">الموقع ومناطق الخدمة</span>
    <h2>من حي المونسية إلى أحياء الرياض القريبة</h2>
    <p>محلنا في {BIZ['address']}. ونصل إليك للقياس والتركيب في الأحياء التالية:</p>
    <ul class="chips">{chips}</ul>
    <div class="btns"><a class="btn btn-line" href="{MAPS_LINK}" target="_blank" rel="noopener">{ic('pin')} الاتجاهات في خرائط Google</a></div>
  </div>
  <div class="map reveal"><iframe src="{MAP_EMBED}" title="خريطة حي المونسية في الرياض" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''

def tick_list(items): return '<ul class="ticks">' + "".join("<li>%s<span>%s</span></li>" % (ic("check"), t) for t in items) + "</ul>"

def split(img, alt, eyebrow, title, paras, ticks=None, rev=False, btns=True):
    p = "".join("<p>%s</p>" % x for x in paras)
    t = tick_list(ticks) if ticks else ""
    b = (f'<div class="btns"><a class="btn btn-clay" href="tel:{BIZ["phone_e164"]}">{ic("phone")} اتصل بنا</a>'
         f'<a class="btn btn-wa" href="{BIZ["wa"]}" target="_blank" rel="noopener">{ic("wa")} واتساب</a></div>') if btns else ""
    return f'''<div class="split{' rev' if rev else ''}">
  <div class="split-media reveal"><div class="arch"><img src="{G}{img}" alt="{esc(alt)}" loading="lazy" decoding="async" width="900" height="900"></div></div>
  <div class="reveal"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{p}{t}{b}</div>
</div>'''

def cards(items):
    return '<div class="cards">' + "".join(
        '<article class="card reveal"><img src="%s%s" alt="%s" loading="lazy" decoding="async" width="600" height="440"><div><h3>%s</h3><p>%s</p></div></article>'
        % (G, img, esc(t), t, d) for img, t, d in items) + "</div>"

# ---------------------------------------------------------------- pages
pages = {}

HOME_FAQ = [
    ("ما الخدمات التي تقدمونها؟", "نفصّل الستائر بأنواعها، ونفصّل وننجّد الكنب، ونفصّل المجالس العربية، مع خدمات القياس والتصميم والتركيب للمنازل والمجالس."),
    ("أين يقع المحل وما ساعات العمل؟", f"المحل في {BIZ['address']}، و{BIZ['hours_long']}. يمكنك الاتصال أو مراسلتنا على واتساب على الرقم {BIZ['phone_disp']}."),
    ("هل تأتون لأخذ المقاسات في المنزل؟", f"نعم، نصل إليك لأخذ المقاسات وعرض الأقمشة والتركيب في {AREA_LIST_AR} وأحياء الرياض. تواصل معنا لتحديد الموعد المناسب."),
    ("هل يمكن تجديد الكنب القديم بدل شراء جديد؟", "نعم، ننجّد الكنب والمجالس القديمة بتغيير القماش والإسفنج حسب حالة القطعة. أرسل صورة الكنب على واتساب لنقترح عليك الأنسب."),
    ("كيف أعرف السعر؟", "السعر يعتمد على المقاسات ونوع القماش والتصميم. أرسل المقاسات أو صور المكان على واتساب، أو احجز موعد قياس لنعطيك عرض سعر واضح قبل البدء."),
]

home_body = f'''<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow">تفصيل · تنجيد · تركيب</span>
    <h1>{BIZ['name']} <span>في حي المونسية بالرياض</span></h1>
    <p class="lead">متخصصون في تفصيل وتنجيد الكنب والمجالس العربية والستائر بأحدث التصاميم وأجود أنواع الأقمشة. نقدم القياس والتفصيل والتركيب بدقة عالية وأسعار مناسبة للمنازل والمجالس.</p>
    <div class="btns"><a class="btn btn-clay" href="tel:{BIZ['phone_e164']}">{ic('phone')} اتصل: <bdi dir="ltr">{BIZ['phone_disp']}</bdi></a><a class="btn btn-wa" href="{BIZ['wa']}" target="_blank" rel="noopener">{ic('wa')} راسلنا على واتساب</a></div>
    <ul class="facts"><li>{ic('ruler')} قياس في موقعك</li><li>{ic('scissors')} تفصيل حسب المقاس</li><li>{ic('tool')} تركيب</li><li>{ic('clock')} {BIZ['hours_short']}</li></ul>
  </div>
  <div class="hero-art" aria-hidden="false">
    <div class="arch a1"><img src="{G}curtains-and-majlis-riyadh.webp" alt="ستائر وكنب في مجلس بإضاءة دافئة" width="900" height="1100" fetchpriority="high"></div>
    <div class="arch a2"><img src="{G}majlis-corner-sofa-riyadh.webp" alt="كنب زاوية مفصل حسب مقاس الغرفة" width="500" height="600" loading="lazy"></div>
    <div class="hero-badge"><b>24 ساعة</b>طوال أيام الأسبوع</div>
  </div>
</div></section>
<div class="sadu" aria-hidden="true"></div>

<section class="sec"><div class="wrap">
  <div class="sec-head center"><span class="eyebrow">خدماتنا</span><h2>ستائر وكنب ومجالس تُفصَّل على مقاس بيتك</h2><p>من اختيار القماش حتى التركيب، نعتني بالتفاصيل لتتناسق الستائر مع الكنب والمجلس.</p></div>
  <div class="svc-grid">
    <a class="svc reveal" href="curtains.html"><div class="arch"><img src="{G}wave-curtains-living-room-riyadh.webp" alt="تفصيل ستائر للصالة" loading="lazy" width="600" height="600"></div><h3>تفصيل الستائر</h3><p>ستائر مودرن وكلاسيك وشيفون وبلاك أوت، مع السكك والإكسسوارات.</p><span class="more">التفاصيل {ic('arrow')}</span></a>
    <a class="svc reveal" href="sofas.html"><div class="arch"><img src="{G}modern-living-room-sofas-riyadh.webp" alt="تفصيل كنب مودرن" loading="lazy" width="600" height="600"></div><h3>تفصيل وتنجيد الكنب</h3><p>كنب جديد حسب المقاس، وتجديد الكنب القديم بقماش وإسفنج جديد.</p><span class="more">التفاصيل {ic('arrow')}</span></a>
    <a class="svc reveal" href="majalis.html"><div class="arch"><img src="{G}arabic-majlis-riyadh.webp" alt="تفصيل مجلس عربي" loading="lazy" width="600" height="600"></div><h3>المجالس العربية</h3><p>مجالس رجال ونساء، أرضية ومرتفعة، بتصاميم تراثية وعصرية.</p><span class="more">التفاصيل {ic('arrow')}</span></a>
    <a class="svc reveal" href="installation.html"><div class="arch"><img src="{G}curtain-installation-riyadh.webp" alt="تركيب ستائر بعد التفصيل" loading="lazy" width="600" height="600"></div><h3>القياس والتركيب</h3><p>نأخذ المقاسات بدقة ونركّب الستائر والسكك والمجالس في موقعك.</p><span class="more">التفاصيل {ic('arrow')}</span></a>
  </div>
</div></section>

<section class="sec sec-dark"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">طريقة العمل</span><h2>أربع خطوات من القياس إلى التركيب</h2><p>خطوات واضحة تعرف فيها ما سيتم قبل البدء.</p></div>
  <ol class="steps">
    <li class="reveal"><h3>التواصل</h3><p>اتصل أو أرسل صور المكان على واتساب، ونحدد معك موعداً مناسباً.</p></li>
    <li class="reveal"><h3>القياس واختيار القماش</h3><p>نأخذ المقاسات بدقة ونعرض عليك عينات الأقمشة والألوان.</p></li>
    <li class="reveal"><h3>التفصيل</h3><p>نفصّل الستائر أو الكنب أو المجلس حسب المقاس والتصميم المتفق عليه.</p></li>
    <li class="reveal"><h3>التركيب</h3><p>نركّب القطع في موقعك ونتأكد من أن كل شيء مضبوط ومرتب.</p></li>
  </ol>
</div></section>

<section class="sec"><div class="wrap">
{split("white-sofa-grey-curtains-riyadh.webp", "ستائر رمادية مع كنب أبيض", "تنسيق متكامل", "ستائر وكنب ومجلس بتصميم واحد متناسق",
       ["عندما تُفصَّل الستائر والكنب والمجلس في مكان واحد، يسهل تنسيق الألوان والأقمشة بين القطع. نساعدك في اختيار التركيبة المناسبة لمساحة الغرفة وإضاءتها وطريقة استخدامها."],
       ["أقمشة ستائر خفيفة وثقيلة وبلاك أوت", "أقمشة كنب ومجالس متينة وسهلة التنظيف", "إسفنج بكثافات مختلفة حسب الاستخدام", "مخدات ومساند بألوان تربط بين القطع"])}
</div></section>

{gallery([("cream-wave-curtains-riyadh.webp", "ستائر ويف بلون كريمي", "tall"),
          ("men-majlis-riyadh.webp", "مجلس رجال مفصل حسب المقاس", "tall"),
          ("curtains-hidden-lighting-riyadh.webp", "ستائر مع إضاءة مخفية فوق الكنب", "wide"),
          ("classic-curtains-sheer-riyadh.webp", "ستارة كلاسيك مع طبقة شيفون", ""),
          ("sofa-upholstery-workshop-riyadh.webp", "كنب زاوية بعد التفصيل", ""),
          ("majlis-sofa-roman-blind-riyadh.webp", "مجلس عربي مع ستارة رومانية", "wide"),
          ("sheer-and-blackout-curtains-riyadh.webp", "ستائر شيفون وبلاك أوت", ""),
          ("grey-wave-curtains-riyadh.webp", "ستائر رمادية من السقف إلى الأرض", "")])}

{areas_block()}
{faq_block(HOME_FAQ)}
{contact_block()}'''
pages["index.html"] = page("index.html", BIZ["name"] + " | تفصيل ستائر وكنب ومجالس في المونسية – الرياض",
    "تفصيل ستائر كنب مجالس في حي المونسية بالرياض: تفصيل وتنجيد الكنب والمجالس العربية والستائر مع القياس والتركيب. مفتوح 24 ساعة. اتصل 059 257 8202.",
    home_body, extra_ld=[faq_schema(HOME_FAQ)])

# ---- curtains
CUR_FAQ = [("ما أنواع الستائر التي تفصّلونها؟", "نفصّل الستائر المودرن (ويف) والكلاسيك والشفافة (شيفون) والبلاك أوت، ويمكن الجمع بين طبقة شفافة وطبقة ثقيلة في نفس النافذة."),
           ("هل توفرون السكك والتركيب؟", "نعم، نوفر السكك والإكسسوارات المناسبة لنوع الستارة ونركّبها مع الستائر في موقعك."),
           ("كم يستغرق تفصيل الستائر؟", "تختلف المدة حسب عدد النوافذ ونوع القماش. نخبرك بالموعد المتوقع عند تأكيد الطلب.")]
cur_body = banner("تفصيل ستائر في الرياض", "ستائر تُفصَّل على مقاس نوافذك بأقمشة مختارة، مع القياس والسكك والتركيب في المونسية وأحياء الرياض القريبة.",
                  [("index.html", "الرئيسية"), ("curtains.html", "تفصيل الستائر")]) + f'''
<section class="sec"><div class="wrap">
{split("wave-curtains-living-room-riyadh.webp", "ستائر ويف في صالة", "الستائر", "ستارة لكل غرفة حسب الضوء والخصوصية",
       ["نبدأ بقياس النافذة وتحديد ارتفاع التعليق، ثم نساعدك في اختيار القماش واللون ونوع الطيات. بعد التفصيل نركّب الستائر والسكك في موقعك."],
       ["ستائر للصالات والمجالس وغرف النوم والمكاتب", "طبقة شفافة مع طبقة ثقيلة أو بلاك أوت", "ستائر من السقف إلى الأرض لإبراز ارتفاع الغرفة", "سكك وإكسسوارات حسب نوع الستارة"])}
</div></section>
<section class="sec sec-alt"><div class="wrap">
<div class="sec-head center"><span class="eyebrow">الأنواع</span><h2>أنواع الستائر التي نفصّلها</h2></div>
{cards([("modern-wave-curtains-riyadh.webp", "ستائر مودرن (ويف)", "طيات منتظمة متموجة وخطوط بسيطة تناسب الديكور الحديث."),
        ("classic-curtains-sheer-riyadh.webp", "ستائر كلاسيك", "أقمشة ثقيلة مع مسكات وتفاصيل تمنح الصالة والمجلس طابعاً فخماً."),
        ("sheer-and-blackout-curtains-riyadh.webp", "ستائر شيفون", "طبقة خفيفة تُدخل الضوء الطبيعي وتحافظ على الخصوصية نهاراً."),
        ("floor-to-ceiling-curtains-riyadh.webp", "ستائر بلاك أوت", "تحجب معظم الضوء وتخفف حرارة الشمس، مناسبة لغرف النوم."),
        ("curtains-ambient-lighting-riyadh.webp", "ستائر مع إضاءة مخفية", "تفصيل يتناسب مع الإضاءة المخفية في السقف لإطلالة دافئة."),
        ("beige-curtains-sofa-riyadh.webp", "ستائر متناسقة مع الكنب", "اختيار لون القماش ليتناسب مع الكنب والجدران والأرضية.")])}
</div></section>
{gallery([("cream-wave-curtains-riyadh.webp", "ستائر ويف كريمية", "tall"), ("led-lit-curtains-riyadh.webp", "ستائر مع إضاءة سقف", "wide"),
          ("beige-wave-curtains-riyadh.webp", "ستائر بيج من السقف للأرض", ""), ("grey-wave-curtains-riyadh.webp", "ستائر رمادية", ""),
          ("curtains-hidden-lighting-riyadh.webp", "ستائر وإضاءة مخفية", "wide"), ("classic-curtains-sheer-riyadh.webp", "ستارة كلاسيك وشيفون", "")])}
{faq_block(CUR_FAQ, "أسئلة عن تفصيل الستائر")}
{cta("احجز موعد قياس الستائر")}'''
pages["curtains.html"] = page("curtains.html", "تفصيل ستائر في الرياض – مودرن وكلاسيك وبلاك أوت | " + BIZ["name"],
    "تفصيل ستائر مودرن وكلاسيك وشيفون وبلاك أوت في حي المونسية بالرياض مع القياس والسكك والتركيب. اتصل 059 257 8202.",
    cur_body, extra_ld=[crumbs_schema([("index.html", "الرئيسية"), ("curtains.html", "تفصيل الستائر")]), faq_schema(CUR_FAQ)],
    og_img="wave-curtains-living-room-riyadh.webp")

# ---- sofas
SOF_FAQ = [("هل تفصّلون كنب حسب مقاس الغرفة؟", "نعم، نفصّل الكنب بالمقاس والشكل المناسبين للمساحة، مثل الكنب الزاوية (حرف L) والكنب المستقيم."),
           ("ماذا يشمل تنجيد الكنب؟", "يشمل التنجيد تغيير القماش، وتغيير الإسفنج عند الحاجة، وإصلاح ما يلزم في القطعة حسب حالتها."),
           ("هل يمكن إرسال صور الكنب لمعرفة المطلوب؟", "نعم، أرسل صور الكنب ومقاساته التقريبية على واتساب، ونخبرك بالخيارات المناسبة.")]
sof_body = banner("تفصيل وتنجيد كنب في الرياض", "كنب جديد يُفصَّل على مقاس غرفتك، وتنجيد الكنب القديم بقماش وإسفنج جديد ليعود بمظهر مرتب ومريح.",
                  [("index.html", "الرئيسية"), ("sofas.html", "تفصيل وتنجيد الكنب")]) + f'''
<section class="sec"><div class="wrap">
{split("modern-living-room-sofas-riyadh.webp", "كنب مودرن في صالة", "الكنب", "كنب بالمقاس الذي تحتاجه",
       ["نقيس المساحة ونحدد معك شكل الكنب وعدد المقاعد وارتفاع الجلسة، ثم نختار القماش واللون. النتيجة كنب يناسب غرفتك تماماً بدل مقاسات جاهزة لا تناسبها."],
       ["كنب زاوية (حرف L) وكنب مستقيم", "اختيار القماش واللون وكثافة الإسفنج", "مخدات بألوان متناسقة مع الستائر", "توصيل وتركيب في موقعك"])}
</div></section>
<section class="sec sec-alt"><div class="wrap">
{split("sofa-upholstery-workshop-riyadh.webp", "كنب زاوية بعد التنجيد", "التنجيد", "تجديد الكنب القديم",
       ["إذا كان هيكل الكنب سليماً، فالتنجيد يعيده بمظهر جديد. نغيّر القماش، ونغيّر الإسفنج إذا هبط، ونصلح ما يلزم حسب حالة القطعة."],
       ["تغيير قماش الكنب والكراسي", "تغيير الإسفنج الهابط", "تنجيد جلسات المجالس", "استشارة على واتساب من خلال الصور"], rev=True)}
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head center"><span class="eyebrow">أعمال الكنب</span><h2>أنماط الكنب التي نفصّلها</h2></div>
{cards([("majlis-corner-sofa-riyadh.webp", "كنب زاوية", "يستغل زوايا الغرفة ويوفّر جلسات أكثر في مساحة أقل."),
        ("white-sofa-grey-curtains-riyadh.webp", "كنب مودرن", "خطوط بسيطة وألوان هادئة تناسب الشقق والفلل الحديثة."),
        ("curtains-and-majlis-riyadh.webp", "كنب كلاسيك", "مساند عالية وتفاصيل أنيقة مع أقمشة فاخرة.")])}
</div></section>
{faq_block(SOF_FAQ, "أسئلة عن الكنب والتنجيد")}
{cta("أرسل صور الكنب على واتساب", "أرسل صورة الكنب أو مقاسات المكان، ونرد عليك بالخيارات المناسبة.")}'''
pages["sofas.html"] = page("sofas.html", "تفصيل كنب وتنجيد كنب في الرياض | " + BIZ["name"],
    "تفصيل كنب حسب المقاس وتنجيد وتجديد الكنب القديم في حي المونسية بالرياض. كنب زاوية ومودرن وكلاسيك. اتصل 059 257 8202.",
    sof_body, extra_ld=[crumbs_schema([("index.html", "الرئيسية"), ("sofas.html", "تفصيل وتنجيد الكنب")]), faq_schema(SOF_FAQ)],
    og_img="modern-living-room-sofas-riyadh.webp")

# ---- majalis
MAJ_FAQ = [("هل تفصّلون مجالس أرضية ومرتفعة؟", "نعم، نفصّل المجالس الأرضية والمرتفعة، ويمكن الجمع بينهما حسب مساحة المجلس."),
           ("هل تنسقون المجلس مع الستائر؟", "نعم، نفصّل المجلس والستائر معاً لتتناسق الألوان والأقمشة والمخدات."),
           ("كيف تحددون توزيع الجلسات؟", "نقيس المجلس ونحدد أماكن الأبواب والنوافذ والمكيفات، ثم نقترح توزيعاً على شكل حرف U أو L أو على الجوانب.")]
maj_body = banner("تفصيل مجالس عربية في الرياض", "مجالس رجال ونساء بتصاميم تراثية وعصرية، تُفصَّل على مقاس المجلس وتُنسَّق مع الستائر.",
                  [("index.html", "الرئيسية"), ("majalis.html", "المجالس العربية")]) + f'''
<section class="sec"><div class="wrap">
{split("arabic-majlis-riyadh.webp", "مجلس عربي مع سجادة", "المجالس", "مجلس يليق بضيوفك",
       ["المجلس هو مكان الضيافة في البيت، لذلك نهتم بالراحة والمتانة والمظهر معاً. نقيس المساحة، ونقترح توزيع الجلسات، ونساعدك في اختيار القماش والإسفنج والمساند."],
       ["مجالس رجال ومجالس نساء", "مجالس أرضية ومرتفعة", "إسفنج عالي الكثافة يحافظ على شكله", "مساند ومخدات متناسقة مع الستائر"])}
</div></section>
<section class="sec sec-alt"><div class="wrap">
<div class="sec-head center"><span class="eyebrow">التصاميم</span><h2>أنواع المجالس</h2></div>
{cards([("men-majlis-riyadh.webp", "مجالس رجال", "جلسات واسعة ومريحة تستوعب الضيوف، بأقمشة متينة للاستخدام اليومي."),
        ("majlis-sofa-roman-blind-riyadh.webp", "مجالس مع ستائر متناسقة", "تصميم متكامل يجمع المجلس والستارة بألوان واحدة."),
        ("majlis-corner-sofa-riyadh.webp", "مجالس مودرن", "خطوط بسيطة وألوان محايدة تناسب البيوت الحديثة.")])}
</div></section>
{gallery([("arabic-majlis-riyadh.webp", "مجلس عربي", "wide"), ("men-majlis-riyadh.webp", "مجلس رجال", "tall"),
          ("majlis-sofa-roman-blind-riyadh.webp", "مجلس مع ستارة رومانية", ""), ("curtains-and-majlis-riyadh.webp", "مجلس وستائر بإضاءة دافئة", "")])}
{faq_block(MAJ_FAQ, "أسئلة عن تفصيل المجالس")}
{cta("احجز موعد قياس المجلس")}'''
pages["majalis.html"] = page("majalis.html", "تفصيل مجالس عربية في الرياض – رجال ونساء | " + BIZ["name"],
    "تفصيل مجالس عربية أرضية ومرتفعة لمجالس الرجال والنساء في حي المونسية بالرياض، مع تنسيق الستائر. اتصل 059 257 8202.",
    maj_body, extra_ld=[crumbs_schema([("index.html", "الرئيسية"), ("majalis.html", "المجالس العربية")]), faq_schema(MAJ_FAQ)],
    og_img="arabic-majlis-riyadh.webp")

# ---- installation
ins_body = banner("القياس والتصميم والتركيب", "نأخذ المقاسات في موقعك بدقة، ونساعدك في التصميم، ثم نركّب الستائر والسكك والكنب والمجالس بعد التفصيل.",
                  [("index.html", "الرئيسية"), ("installation.html", "القياس والتركيب")]) + f'''
<section class="sec"><div class="wrap">
{split("curtain-installation-riyadh.webp", "ستائر بعد التركيب", "الدقة أولاً", "قياس دقيق = تفصيل مضبوط",
       ["أغلب مشاكل الستائر والمجالس تبدأ من مقاس غير دقيق. لذلك نأخذ المقاسات بأنفسنا في موقعك، ونراجع ارتفاع السقف ومكان السكة والأبواب والمكيفات قبل التفصيل."],
       ["قياس عرض وارتفاع كل نافذة", "تحديد مكان السكة وطريقة التعليق", "قياس المجلس وتحديد توزيع الجلسات", "تركيب الستائر والسكك بعد التفصيل"])}
</div></section>
<section class="sec sec-dark"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">قبل الموعد</span><h2>كيف تستعد لزيارة القياس؟</h2></div>
  <ol class="steps">
    <li><h3>حدد الغرف</h3><p>اكتب الغرف والنوافذ التي تريد تفصيل ستائرها أو المجلس المطلوب.</p></li>
    <li><h3>صور المكان</h3><p>أرسل صوراً للغرف على واتساب لنفهم الطلب قبل الزيارة.</p></li>
    <li><h3>فكّر في الألوان</h3><p>لاحظ ألوان الجدران والأرضية والأثاث لتسهيل اختيار القماش.</p></li>
    <li><h3>اتفق على الموعد</h3><p>نحدد معك وقتاً مناسباً، فنحن نستقبل الاتصالات 24 ساعة.</p></li>
  </ol>
</div></section>
<section class="sec"><div class="wrap">
{split("floor-to-ceiling-curtains-riyadh.webp", "ستائر من السقف إلى الأرض", "التركيب", "تركيب مرتب في موقعك",
       ["بعد التفصيل نصل إليك لتركيب الستائر والسكك، وتوصيل الكنب وترتيب جلسات المجلس، ونتأكد من أن كل قطعة في مكانها الصحيح."],
       ["تركيب في المونسية والندوة والرمال وقرطبة واليرموك والفيصلية", "تثبيت السكك وضبط مستوى الستائر", "ترتيب الجلسات والمساند"], rev=True)}
</div></section>
{cta()}'''
pages["installation.html"] = page("installation.html", "قياس وتركيب الستائر والمجالس في الرياض | " + BIZ["name"],
    "خدمة القياس والتصميم والتركيب للستائر والكنب والمجالس في حي المونسية والأحياء القريبة بالرياض. اتصل 059 257 8202.",
    ins_body, extra_ld=[crumbs_schema([("index.html", "الرئيسية"), ("installation.html", "القياس والتركيب")])],
    og_img="curtain-installation-riyadh.webp")

# ---- blog
POSTS = [
 ("blog-details-1.html", "أنواع الستائر وكيف تختار الأنسب لكل غرفة", "ستائر", "wave-curtains-living-room-riyadh.webp",
  "دليل مبسط للفرق بين الستائر المودرن والكلاسيك والشيفون والبلاك أوت، وكيف تختار القماش واللون والسكة المناسبة لكل غرفة.",
  """<p>اختيار الستارة المناسبة يغيّر شكل الغرفة بالكامل؛ فهي تتحكم في كمية الضوء ودرجة الخصوصية وتكمل ألوان الأثاث والجدران. وفي مدينة مشمسة مثل الرياض يصبح نوع القماش وطريقة التفصيل مهماً للراحة اليومية.</p>
<h2>أشهر أنواع الستائر</h2>
<ul>
<li><strong>الستائر المودرن (ويف):</strong> طيات متموجة منتظمة وألوان هادئة، تناسب الشقق والفلل ذات الديكور الحديث.</li>
<li><strong>الستائر الكلاسيك:</strong> أقمشة ثقيلة وتفاصيل مع مسكات، مناسبة للمجالس والصالات الواسعة.</li>
<li><strong>الستائر الشفافة (الشيفون):</strong> تسمح بدخول الضوء الطبيعي مع خصوصية جيدة نهاراً، وغالباً تُركّب مع طبقة ثقيلة.</li>
<li><strong>ستائر البلاك أوت:</strong> تحجب معظم الضوء وتقلل حرارة الشمس، وهي خيار شائع لغرف النوم.</li>
</ul>
<h2>كيف تختار حسب الغرفة؟</h2>
<p>في <strong>الصالة والمجلس</strong> تناسب طبقتان: شيفون خفيف مع قماش ثقيل بلون متناسق مع الكنب. وفي <strong>غرف النوم</strong> يكون البلاك أوت مفيداً للنوم الهادئ. أما <strong>المكاتب</strong> فتناسبها ستائر بسيطة سهلة التنظيف.</p>
<h2>نصائح قبل التفصيل</h2>
<ul>
<li><strong>المقاسات:</strong> اترك زيادة مناسبة في العرض لتكون الطيات ممتلئة، وحدد هل تريد الستارة حتى الأرض أو حتى حافة النافذة.</li>
<li><strong>السكة:</strong> اختر نوع السكة قبل التفصيل لأنها تؤثر على شكل التعليق.</li>
<li><strong>الألوان:</strong> الألوان الفاتحة توسّع المكان، والداكنة تمنح دفئاً وتحجب الضوء أكثر.</li>
</ul>"""),
 ("blog-details-2.html", "تفصيل المجالس العربية: الخامات والتصاميم والمقاسات", "مجالس", "majlis-sofa-roman-blind-riyadh.webp",
  "ما تحتاج معرفته قبل تفصيل مجلس عربي أرضي أو مرتفع: الإسفنج والأقمشة، وتوزيع الجلسات حسب مساحة الغرفة، وتنسيق المجلس مع الستائر.",
  """<p>المجلس العربي هو قلب الضيافة في البيت السعودي، ولذلك يحتاج تفصيله إلى عناية بالراحة والمتانة والمظهر معاً. إليك أهم ما يجب معرفته قبل تفصيل مجلسك.</p>
<h2>أرضي أم مرتفع؟</h2>
<p><strong>المجلس الأرضي</strong> يعطي طابعاً تراثياً ويستوعب عدداً أكبر من الضيوف، بينما <strong>المجلس المرتفع</strong> أريح لكبار السن ويناسب الديكورات العصرية. ويمكن الجمع بينهما في المجالس الكبيرة.</p>
<h2>الخامات المهمة</h2>
<ul>
<li><strong>الإسفنج:</strong> الإسفنج عالي الكثافة يحافظ على شكله مدة أطول ولا يهبط بسرعة مع كثرة الاستخدام.</li>
<li><strong>القماش:</strong> اختر أقمشة متينة سهلة التنظيف، خاصة في مجالس الرجال التي تُستخدم يومياً.</li>
<li><strong>المساند والمخدات:</strong> تضيف الراحة وتمنحك فرصة لإدخال ألوان ونقوش تتناسق مع الستائر.</li>
</ul>
<h2>توزيع الجلسات حسب المساحة</h2>
<p>قِس المجلس بدقة وحدد أماكن الأبواب والنوافذ والمكيفات قبل التصميم، ثم وزّع الجلسات على شكل حرف U أو L أو على الجوانب كاملة بحسب المساحة وعدد الضيوف المتوقع.</p>
<h2>تنسيق المجلس مع الستائر</h2>
<p>تفصيل المجلس والستائر معاً يمنحك تصميماً متكاملاً: ألوان متناسقة، ونقوش مدروسة، ومخدات تربط بين القطع.</p>"""),
 ("blog-details-3.html", "تنجيد الكنب أم شراء كنب جديد؟ دليل سريع للقرار", "كنب وتنجيد", "sofa-upholstery-workshop-riyadh.webp",
  "متى يكون تنجيد الكنب القديم خياراً مناسباً، ومتى يكون تفصيل كنب جديد أفضل؟ نقاط عملية تساعدك على القرار واختيار القماش والإسفنج.",
  """<p>عندما يبهت قماش الكنب أو يهبط الإسفنج، يتردد كثيرون بين تجديده أو استبداله. الجواب يعتمد على حالة القطعة وما تريده من التغيير.</p>
<h2>متى يكون التنجيد مناسباً؟</h2>
<ul>
<li><strong>الهيكل سليم:</strong> إذا كان الخشب متماسكاً ولا يصدر أصواتاً، فالتنجيد يعيد الكنب بمظهر جديد.</li>
<li><strong>المقاس مناسب:</strong> إذا كان الكنب يناسب الغرفة وتريد تغيير اللون أو القماش فقط.</li>
<li><strong>قطعة لها قيمة:</strong> كنب أو جلسات مجلس تحبها وتريد الاحتفاظ بشكلها.</li>
</ul>
<h2>متى يكون الكنب الجديد أفضل؟</h2>
<ul>
<li>عندما يكون الهيكل مكسوراً أو ضعيفاً.</li>
<li>عندما تغيّر توزيع الغرفة وتحتاج شكلاً أو مقاساً مختلفاً، مثل كنب زاوية بدل كنب مستقيم.</li>
</ul>
<h2>اختيار القماش والإسفنج</h2>
<p>للاستخدام اليومي اختر قماشاً متيناً سهل التنظيف، وإسفنجاً بكثافة مناسبة لا يهبط بسرعة. وإذا كان في البيت أطفال، فالألوان المتوسطة تخفي آثار الاستخدام أكثر من الألوان الفاتحة جداً.</p>
<h2>نصيحة قبل التواصل</h2>
<p>صوّر الكنب من الأمام والجانب، واكتب مقاساته التقريبية، وأرسلها على واتساب لتحصل على رأي أوضح قبل الزيارة.</p>"""),
]
post_cards = "".join(f'''<article class="post reveal"><img src="{G}{img}" alt="{esc(t)}" loading="lazy" decoding="async" width="600" height="400"><div><span class="tag">{tag}</span><h3><a href="{f}">{t}</a></h3><p>{d}</p><a class="more" href="{f}">اقرأ المقال ←</a></div></article>''' for f, t, tag, img, d, _ in POSTS)
pages["blog.html"] = page("blog.html", "نصائح الستائر والكنب والمجالس | " + BIZ["name"],
    "نصائح عملية لاختيار الستائر وتفصيل المجالس العربية وتنجيد الكنب، من " + BIZ["name"] + " في المونسية بالرياض.",
    banner("نصائح الستائر والكنب والمجالس", "مقالات قصيرة تساعدك على الاختيار قبل التفصيل.", [("index.html", "الرئيسية"), ("blog.html", "نصائح")]) +
    f'<section class="sec"><div class="wrap"><div class="posts">{post_cards}</div></div></section>' + cta(),
    extra_ld=[crumbs_schema([("index.html", "الرئيسية"), ("blog.html", "نصائح")])])

for f, t, tag, img, d, content in POSTS:
    others = "".join('<li><a href="%s">%s</a></li>' % (pf, pt) for pf, pt, *_ in POSTS if pf != f)
    body = banner(t, d, [("index.html", "الرئيسية"), ("blog.html", "نصائح"), (f, tag)]) + f'''
<section class="sec"><div class="wrap"><article class="article">
<img class="cover" src="{G}{img}" alt="{esc(t)}" width="1200" height="800">
<div class="meta"><span>{BIZ['name']}</span><span>·</span><span>{tag}</span></div>
{content}
<h2>للقياس أو عرض السعر</h2>
<p>{BIZ['name']} في {BIZ['address']}، {BIZ['hours_long']}. نخدم {AREA_LIST_AR}. اتصل على {tel()} أو <a href="{BIZ['wa']}" target="_blank" rel="noopener">راسلنا على واتساب</a>.</p>
<p>اطلع أيضاً على: <a href="curtains.html">تفصيل الستائر</a>، <a href="sofas.html">تفصيل وتنجيد الكنب</a>، <a href="majalis.html">المجالس العربية</a>.</p>
<h2>مقالات أخرى</h2><ul>{others}</ul>
</article></div></section>{cta()}'''
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": t, "description": d, "inLanguage": "ar",
           "image": SITE + "/" + G + img, "mainEntityOfPage": SITE + "/" + f, "datePublished": TODAY, "dateModified": TODAY,
           "author": {"@type": "Organization", "name": BIZ["name"], "url": SITE + "/"},
           "publisher": {"@id": SITE + "/#business"}}
    pages[f] = page(f, t + " | " + BIZ["name"], d, body, og_img=img, active="blog.html",
                    extra_ld=[art, crumbs_schema([("index.html", "الرئيسية"), ("blog.html", "نصائح"), (f, t)])])

# ---- contact
con_body = banner("تواصل معنا", f"اتصل أو راسلنا على واتساب في أي وقت – {BIZ['hours_long']}.", [("index.html", "الرئيسية"), ("contact.html", "تواصل معنا")]) + \
    contact_block(head=False) + areas_block() + f'''
<section class="sec sec-alt"><div class="wrap"><div class="prose">
<span class="eyebrow">من نحن</span><h2>عن {BIZ['name']}</h2>
<p>{BIZ['desc_ar']}</p>
<p lang="en" dir="ltr" style="text-align:left">{BIZ['desc_en']}</p>
</div></div></section>'''
pages["contact.html"] = page("contact.html", "تواصل معنا – العنوان والهاتف وساعات العمل | " + BIZ["name"],
    f"{BIZ['name']}: {BIZ['address']}. الهاتف وواتساب 059 257 8202. {BIZ['hours_long']}.", con_body,
    extra_ld=[crumbs_schema([("index.html", "الرئيسية"), ("contact.html", "تواصل معنا")])])

# ---- privacy
priv = banner("سياسة الخصوصية", "كيف نتعامل مع بياناتك عند استخدام هذا الموقع.", [("index.html", "الرئيسية"), ("privacy.html", "سياسة الخصوصية")]) + f'''
<section class="sec"><div class="wrap"><div class="prose">
<p>آخر تحديث: 28 ديسمبر 2026</p>
<h2>البيانات التي نجمعها</h2>
<p>لا يحتوي هذا الموقع على حسابات مستخدمين ولا يحفظ بيانات النماذج. عند استخدام نموذج طلب عرض السعر، تُجهَّز رسالة على جهازك وتُفتح في واتساب، ولا تصلنا إلا إذا ضغطت إرسال داخل واتساب.</p>
<h2>الاتصال وواتساب</h2>
<p>عند الاتصال بنا أو مراسلتنا على واتساب، نستخدم اسمك ورقمك وتفاصيل طلبك فقط للرد عليك وتنفيذ الخدمة، ولا نبيعها أو نشاركها مع جهات تسويقية.</p>
<h2>خدمات خارجية</h2>
<p>يعرض الموقع خريطة من خرائط Google، وقد تجمع Google بيانات استخدام وفق سياسة الخصوصية الخاصة بها. كما تنطبق سياسة واتساب على المحادثات التي تتم من خلاله.</p>
<h2>التواصل بخصوص الخصوصية</h2>
<p>لأي استفسار عن بياناتك أو لطلب حذفها، تواصل مع {BIZ['name']} على {tel()}.</p>
</div></div></section>'''
pages["privacy.html"] = page("privacy.html", "سياسة الخصوصية | " + BIZ["name"], "سياسة الخصوصية لموقع " + BIZ["name"] + " في الرياض.", priv)

# ---- 404
pages["404.html"] = page("404.html", "الصفحة غير موجودة | " + BIZ["name"], "الصفحة المطلوبة غير موجودة.",
    f'''<section class="banner"><div class="wrap"><h1>الصفحة غير موجودة</h1><p>ربما تغيّر رابط الصفحة. يمكنك العودة إلى الرئيسية أو التواصل معنا مباشرة.</p>
<div class="btns"><a class="btn btn-line" href="index.html">الصفحة الرئيسية</a><a class="btn btn-clay" href="tel:{BIZ['phone_e164']}">{ic('phone')} اتصل بنا</a></div></div></section>''', noindex=True)

for name, content in pages.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(content)

# ---- sitemap / robots / manifest
order = ["index.html", "curtains.html", "sofas.html", "majalis.html", "installation.html", "contact.html", "blog.html",
         "blog-details-1.html", "blog-details-2.html", "blog-details-3.html", "privacy.html"]
pri = {"index.html": "1.0", "curtains.html": "0.9", "sofas.html": "0.9", "majalis.html": "0.9", "installation.html": "0.8", "contact.html": "0.8"}
urls = "".join("  <url><loc>%s/%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n" % (SITE, "" if p == "index.html" else p, TODAY, pri.get(p, "0.5")) for p in order)
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
json.dump({"name": BIZ["name"], "short_name": "ستائر كنب مجالس", "lang": "ar", "dir": "rtl", "start_url": "/", "display": "standalone",
           "background_color": "#FBF8F2", "theme_color": "#21504A",
           "icons": [{"src": "assets/images/brand/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "assets/images/brand/logo-512.png", "sizes": "512x512", "type": "image/png"}]},
          open(os.path.join(OUT, "site.webmanifest"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(os.path.join(OUT, "assets/images/brand/favicon.svg"), "w").write(EMBLEM.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
print("built", len(pages), "pages")
