"""Builds the demo site into ./docs (served by GitHub Pages).

Usage: python build.py https://USER.github.io/REPO
A fictional business used to test SEO Command Centre. A few problems are planted on purpose
(see PLANTED in README.md) so the audit has something to find.
"""

import json
import struct
import sys
import zlib
from pathlib import Path

BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://localhost:8000"
OUT = Path(__file__).parent / "docs"
NAME = "Breeze Aircon (Demo)"
DISCLAIMER = ("This is a demo website used to test SEO software. Breeze Aircon is a fictional "
              "business: no services are offered and no enquiries are answered.")

NAV = [("", "Home"), ("aircon-servicing.html", "Aircon Servicing"),
       ("chemical-wash.html", "Chemical Wash"), ("installation.html", "Installation"),
       ("pricing.html", "Pricing"), ("blog/", "Tips"), ("about.html", "About"),
       ("contact.html", "Contact")]

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;
color:#1e293b;line-height:1.65;background:#f8fafc}a{color:#0369a1}
.banner{background:#fef3c7;color:#78350f;font-size:13px;text-align:center;padding:6px 12px}
header{background:#0c4a6e;color:#fff}header .in,main,footer .in{max-width:960px;margin:auto;padding:0 20px}
header .in{display:flex;flex-wrap:wrap;align-items:center;gap:8px 20px;padding:14px 20px}
header a{color:#e0f2fe;text-decoration:none;font-size:14px}.brand{font-weight:800;font-size:18px;color:#fff;margin-right:auto}
main{padding:32px 20px 48px;background:#fff;min-height:60vh}h1{font-size:32px;line-height:1.2;margin-top:0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.card{border:1px solid #e2e8f0;border-radius:12px;padding:16px}table{border-collapse:collapse;width:100%}
td,th{border-bottom:1px solid #e2e8f0;padding:8px;text-align:left}
footer{background:#0f172a;color:#cbd5e1;font-size:13px;padding:24px 0}
"""


GA_ID = "G-38XMXZGRYR"  # Google Analytics 4 property "Breeze Aircon (Demo)"
GA = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());gtag('config','{GA_ID}');</script>
"""


def page(path, title, desc, h1, body, schema=None, head_extra="", canonical=True, depth=0):
    up = "../" * depth
    nav = "".join(f'<a href="{(up + href) or "./"}">{label}</a>' for href, label in NAV)
    url = f"{BASE}/{path}".replace("/index.html", "/")
    meta_desc = f'<meta name="description" content="{desc}">' if desc else ""
    canon = f'<link rel="canonical" href="{url}">' if canonical else ""
    ld = (f'<script type="application/ld+json">{json.dumps(schema)}</script>'
          if schema else "")
    html = f"""<!doctype html>
<html lang="en-SG">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{meta_desc}
{canon}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc or h1}">
<meta property="og:image" content="{BASE}/img/og.png">
<link rel="stylesheet" href="{up}style.css">
{GA}{ld}{head_extra}
</head>
<body>
<div class="banner">Demo site for testing SEO software. Breeze Aircon is fictional.</div>
<header><div class="in"><a class="brand" href="{up or './'}">{NAME}</a>{nav}</div></header>
<main>
<h1>{h1}</h1>
{body}
</main>
<footer><div class="in"><p>{DISCLAIMER}</p><p>&copy; 2026 {NAME}</p></div></footer>
</body>
</html>
"""
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    return url


def solid_png(w, h, rgb) -> bytes:
    """A plain-colour PNG for the social preview image (no image library needed)."""
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(
            ">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def para(*texts):
    return "".join(f"<p>{t}</p>" for t in texts)


BUSINESS = {
    "@context": "https://schema.org", "@type": "LocalBusiness", "name": NAME,
    "description": "Fictional aircon servicing business used as an SEO test site.",
    "url": f"{BASE}/", "areaServed": "Singapore",
    "address": {"@type": "PostalAddress", "streetAddress": "1 Demo Road",
                "addressLocality": "Singapore", "postalCode": "000000", "addressCountry": "SG"},
}


def build():
    urls = []
    urls.append(page(
        "index.html", "Aircon Servicing Singapore | Breeze Aircon (Demo)",
        "Demo site: aircon servicing, chemical wash and installation tips for Singapore homes. "
        "A fictional business used to test SEO software.",
        "Aircon servicing for Singapore homes",
        para("Singapore's heat and humidity make air-conditioners work hard all year. Dust, "
             "mould and clogged drain pipes reduce cooling and raise electricity bills, which is "
             "why most technicians recommend a general service every three to four months.",
             "This demo site explains the main types of aircon maintenance, what each one "
             "involves, and how to tell which your unit needs. It belongs to a fictional business "
             "and exists to test SEO software, so treat it as general information only.")
        + '<div class="cards">'
        + "".join(f'<div class="card"><h2><a href="{h}">{t}</a></h2><p>{d}</p></div>'
                  for h, t, d in [
                      ("aircon-servicing.html", "Aircon servicing",
                       "Routine cleaning of filters, coils and drainage."),
                      ("chemical-wash.html", "Chemical wash",
                       "Deep cleaning when a unit is noisy, leaking or not cold."),
                      ("installation.html", "Installation",
                       "What to check before installing a new system.")])
        + "</div>", schema=BUSINESS))

    services = [
        ("aircon-servicing.html", "General Aircon Servicing in Singapore | Breeze Aircon (Demo)",
         "What a general aircon service covers, how often Singapore homes need one, and signs "
         "your unit is overdue.", "General aircon servicing",
         ["A general service cleans the air filters, wipes the evaporator coil and fan, and "
          "flushes the drainage pipe so condensed water can escape. It usually takes 30 to 45 "
          "minutes per fan coil.",
          "In Singapore's climate most households benefit from a service every three to four "
          "months. Homes near construction sites or main roads collect dust faster and may need "
          "it more often.",
          "Signs you are overdue include weaker airflow, a musty smell when the unit starts, "
          "water dripping from the indoor unit and rising electricity bills."]),
        ("chemical-wash.html", "Aircon Chemical Wash Explained | Breeze Aircon (Demo)",
         "When an aircon chemical wash is worth it, what happens during one and how it differs "
         "from a general service.", "Aircon chemical wash",
         ["A chemical wash dismantles the fan coil and cleans it with a coil-cleaning solution to "
          "remove stubborn grime, mould and bacteria that a general service cannot reach.",
          "It is worth considering when a unit is still not cold after a general service, makes "
          "rattling noises or leaks water repeatedly. Most homes only need one every one to two "
          "years.",
          "Because the unit is taken apart, a chemical wash takes longer, typically one to two "
          "hours per fan coil."]),
        ("installation.html", "Aircon Installation Checklist | Breeze Aircon (Demo)",
         "A checklist for planning an aircon installation in a Singapore flat or condo: sizing, "
         "placement, piping and energy labels.", "Aircon installation checklist",
         ["Before installing a new system, match the cooling capacity (BTU) to the room size. An "
          "undersized unit runs constantly, while an oversized one cycles on and off and leaves "
          "the room clammy.",
          "Place the indoor unit away from direct sunlight and the outdoor condenser where it has "
          "space to release heat. Keep pipe runs short to improve efficiency.",
          "Check the energy label: more ticks mean lower running costs over the system's "
          "lifetime."]),
    ]
    for path, title, desc, h1, texts in services:
        urls.append(page(path, title, desc, h1, para(*texts)
                         + '<p><a href="pricing.html">See typical price ranges</a> or '
                           '<a href="contact.html">read how to contact us</a>.</p>'))

    urls.append(page(
        "pricing.html", "Aircon Servicing Prices | Breeze Aircon (Demo)",
        "Illustrative price ranges for aircon servicing, chemical wash and installation in "
        "Singapore. Demo figures only.", "Typical price ranges",
        para("The figures below are illustrative examples for this demo site, not real quotes.")
        + "<table><tr><th>Service</th><th>Example range</th></tr>"
          "<tr><td>General service (per fan coil)</td><td>S$30 to S$50</td></tr>"
          "<tr><td>Chemical wash (per fan coil)</td><td>S$80 to S$120</td></tr>"
          "<tr><td>Installation (system 2)</td><td>Varies by model</td></tr></table>"
        + para("Prices in real life depend on the unit type, access and how dirty the unit is. "
               "Always ask for a written quote before work starts, and check whether the "
               "technician offers a warranty on the job.")))

    # PLANTED: thin page, no meta description, title duplicated by the contact page
    urls.append(page("about.html", "About Breeze Aircon (Demo)", None, "About us",
                     para("A fictional company for testing.")))
    # PLANTED: duplicate title, two H1s, broken internal link, "click here" anchor
    urls.append(page(
        "contact.html", "About Breeze Aircon (Demo)",
        "How to contact Breeze Aircon (Demo). This fictional business does not answer "
        "enquiries.", "Contact",
        "<h1>Get in touch</h1>"
        + para("This is a demo site, so there is no phone number or email address. For our "
               "service area, <a href=\"service-areas.html\">click here</a>.",
               "Read our <a href=\"faq.html\">frequently asked questions</a> instead.")))

    faq = [("How often should I service my aircon in Singapore?",
            "Every three to four months for most homes, more often in dusty areas."),
           ("Is a chemical wash better than a general service?",
            "It cleans more deeply but is only needed when a general service is not enough."),
           ("Why is my aircon leaking water?",
            "Usually a clogged drain pipe or a dirty coil; a service normally fixes it.")]
    urls.append(page(
        "faq.html", "Aircon FAQ for Singapore Homes | Breeze Aircon (Demo)",
        "Answers to common aircon questions from Singapore households: servicing frequency, "
        "chemical washes and leaks.", "Frequently asked questions",
        "".join(f"<h2>{q}</h2><p>{a}</p>" for q, a in faq),
        schema={"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}}
                               for q, a in faq]}))

    posts = [
        ("blog/save-electricity.html", "5 Ways to Cut Aircon Electricity Bills | Breeze Aircon",
         "Simple habits that lower aircon running costs in a Singapore home.",
         "5 ways to cut your aircon electricity bill",
         ["Set the thermostat to 25 degrees: each degree cooler adds noticeably to energy use.",
          "Clean the filters monthly so the unit does not have to work harder to move air.",
          "Close curtains during the afternoon to keep the sun's heat out.",
          "Use a fan alongside the aircon to spread cool air and allow a higher setting.",
          "Service the unit regularly so coils transfer heat efficiently."]),
        # PLANTED: no viewport handled site-wide; this post has Article schema without headline
        ("blog/aircon-smell.html", "Why Does My Aircon Smell? | Breeze Aircon (Demo)",
         "Common causes of a musty or burning smell from an air-conditioner and what to do.",
         "Why does my aircon smell?",
         ["A musty smell usually means mould on the coil or in the drain tray, which a chemical "
          "wash removes.",
          "A burning smell can point to an electrical fault: switch the unit off and ask a "
          "qualified technician to inspect it.",
          "A smell like rotten eggs can come from a refrigerant leak or a dead pest inside the "
          "unit, both of which need professional attention."]),
    ]
    for i, (path, title, desc, h1, texts) in enumerate(posts):
        schema = {"@context": "https://schema.org", "@type": "Article", "headline": h1,
                  "datePublished": "2026-12-01"}
        if i == 1:
            schema.pop("headline")
        urls.append(page(path, title, desc, h1, para(*texts), schema=schema, depth=1))
    urls.append(page(
        "blog/index.html", "Aircon Tips Blog | Breeze Aircon (Demo)",
        "Practical aircon maintenance tips for Singapore homes.", "Aircon tips",
        "".join(f'<h2><a href="{p.split("/")[1]}">{h}</a></h2><p>{d}</p>'
                for p, _, d, h, _ in posts), depth=1))

    # PLANTED: orphan page (in sitemap, no links to it) with very little text
    urls.append(page("old-promotion.html", "Promotion | Breeze Aircon (Demo)",
                     "An expired demo promotion.", "Old promotion",
                     para("This promotion has ended.")))

    (OUT / "style.css").write_text(CSS.strip(), encoding="utf-8")
    (OUT / "img").mkdir(exist_ok=True)
    (OUT / "img" / "og.png").write_bytes(solid_png(1200, 630, (12, 74, 110)))
    sitemap = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sitemap}</urlset>',
        encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n",
                                    encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    # Search Console ownership check for https://qy-99.github.io/seo-test-site/
    (OUT / "googlea81372c00d504de6.html").write_text(
        "google-site-verification: googlea81372c00d504de6.html", encoding="utf-8")
    print(f"Built {len(urls)} pages for {BASE}")


if __name__ == "__main__":
    build()
