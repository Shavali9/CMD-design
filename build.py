#!/usr/bin/env python3
"""Static site generator for CMD Designers & Printers.  Run: python3 build.py
Edit DOMAIN once you have the real one: it feeds canonical URLs and sitemap.xml."""
import math, os, html

DOMAIN = "https://pixel-perfect-peek-384.lovable.app"
ADDR_LINES = "#6, First Floor, 30th Cross, Swagath Rd, 4th T Block East, Jayanagar, Bengaluru, Karnataka 560011"
MAP = "https://www.google.com/maps/search/?api=1&query=" + "CMD+Designers+%26+Printers+%236+First+Floor+30th+Cross+Swagath+Rd+4th+T+Block+East+Jayanagar+Bengaluru+560011"
PHONE, PHONE_TEL, WA = "+91 74118 65586", "+917411865586", "https://wa.me/917411865586?text=" + "Hello%20CMD%20Designers%20%26%20Printers%2C%20I%20would%20like%20to%20enquire%20about%20your%20services."
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
import datetime
FOUNDED = 2014
YEARS = datetime.date.today().year - FOUNDED

ARROW = '<svg class="arrow" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M3 10h13M11 4l6 6-6 6"/></svg>'

SERVICES = {
 "graphic-design": dict(
  name="Graphic design", color="var(--m)", img="stickers", short="Logos, artwork and creatives that print clean.",
  title="Graphic Design in Bengaluru | CMD Designers & Printers",
  desc="Logo and identity design, print-ready artwork, brochures, social creatives and packaging art from CMD in Bengaluru.",
  h=["Make it", "look like", "you."], lead="Identity and artwork, built to survive the press.",
  items=[("Logo & identity","A mark and the rules around it."),("3D design work","Dimensional mock-ups before anything is made."),("Print-ready artwork","Bleed, trim and colour set up for production."),("Brochures & flyers","Folded, stapled or single-sheet layouts."),("Social creatives","Posts and ads cut to each platform."),("Packaging & label art","Dielines to shelf-ready design."),("Digital invitation cards","Shareable cards for weddings and events.")],
  uses=["Start-ups","Shops","Weddings","Product labels","Campaigns"],
  why=[("Design that knows print","The people laying out your artwork also run the press."),("One file, many outputs","The same identity flows to signage, gifts and screens."),("You stay in the loop","Share a rough idea or a full brief. We start from either.")],
  faqs=[("Can you work from my existing logo?","Yes. Send the file you have and we will check it for print."),("Do I get the source files?","Ask when you brief us and we will confirm what is included."),("Can design and printing be one job?","Yes. It is the same team, so artwork goes straight to production.")],
  gallery=["design","stationery","wall"], rel=["printing","web-development"]),
 "printing": dict(
  name="Printing & publishing", color="var(--c)", img="flex", short="Flex to diaries, wide-format to pocket-size.",
  title="Printing Services in Bengaluru | Flex, Digital, T-shirt | CMD",
  desc="Flex printing, digital printing, T-shirt and mug printing, diaries, bill books, letterheads and packing tapes from CMD in Bengaluru.",
  h=["Big print.", "Small print.", "Clean print."], lead="From a flex banner to a visiting card.",
  items=[("Flex banners","Wide-format outdoor and display print."),("Digital printing","Short runs of sharp colour on paper."),("T-shirt printing","Your artwork on apparel."),("Mug & sipper printing","Drinkware with a custom print."),("Diaries & notebooks","Branded, bound, ready to gift or sell."),("Bill books, letterheads & envelopes","The paperwork your business runs on."),("Printed packing tapes","Branding on every parcel."),("Brochures, flyers & posters","Paper that gets handed over."),("Visiting cards","Standard, die-cut and round-cut."),("Stickers & wall calendars","Cut to shape, printed to hang or stick."),("Photo printing","Your pictures on paper, sharp and true.")],
  uses=["Shops & showrooms","Offices","Events","Teams & uniforms","Parcels"],
  why=[("Wide and small, one shop","Large-format and stationery under the same roof."),("Artwork checked first","Files are reviewed before anything goes on the machine."),("Say what it is for","Tell us the use and we suggest the stock and finish.")],
  faqs=[("Can I print from my own design?","Yes. Send the artwork and we will confirm it is ready for press."),("Do you print small quantities?","Share the quantity in your enquiry and we will confirm what is possible."),("Can you match my brand colours?","Send a reference or swatch with your brief.")],
  gallery=["heatpress","mugs","merch","tape","stationery","standees"], rel=["signage-branding","gifts-merchandise"]),
 "signage-branding": dict(
  name="Branding, signage & events", color="var(--y)", img="signage", short="Boards, letters, canopies and event kits.",
  title="Signage & Event Branding in Bengaluru | LED, 3D Acrylic | CMD",
  desc="3D acrylic and LED sign boards, notice boards, canopies, promotional tables, umbrellas and event branding by CMD in Bengaluru.",
  h=["Be seen.", "Be found.", "Be known."], lead="Signs that work at noon and at night.",
  items=[("3D acrylic signboards","Raised letters with a dimensional finish."),("LED sign boards","Illuminated boards that carry after dark."),("Glow & non-lit boards","Front-lit or plain, to suit the site."),("Notice boards","Pin, write or display in an office or school."),("Canopy tents","Pop-up stalls in your colours."),("Promotional tables","Branded counters for activations."),("Umbrella printing","Shade with your name on it."),("Standees, roll-ups & A-stands","Portable display, quick to set."),("Event & exhibition branding","Backdrops, stalls and counters that match."),("Vinyl & frosted glass","Cut lettering and privacy film for glass.")],
  uses=["Storefronts","Offices","Exhibitions","Launches","Campuses"],
  why=[("Design to install thinking","We plan how it is made and where it will be seen."),("A set, not scraps","Canopy, counter and standee share one look."),("Light and material matter","We discuss illumination and finish before cutting.")],
  faqs=[("Can you brand an entire event stall?","Yes: canopy, table, standees and printed pieces as one set."),("Do you make LED boards?","Yes. Tell us the size and location in your enquiry."),("Can you cut vinyl for glass?","Yes. Lettering and frosted film are both cut to your design.")],
  gallery=["glass","wall","event","umbrellas","plotter","standees"], rel=["printing","video-production"]),
 "gifts-merchandise": dict(
  name="Personalised gifts & merchandise", color="var(--lime)", img="gifts", short="Engraved, etched and printed keepsakes.",
  title="Personalised Gifts & Corporate Merchandise in Bengaluru | CMD",
  desc="Wood and crystal engraving, photo gifts, keychains, corporate gifts and promotional merchandise from CMD in Bengaluru.",
  h=["Make it", "mean", "more."], lead="Gifts with a face, a name or a logo on them.",
  items=[("Wooden engraving","Plaques and keepsakes burned with your artwork."),("Crystal engraving","Photos and designs held inside glass."),("Crystal keychains","Pocket-size, lit from within."),("Acrylic photo prints","Photographs with depth and shine."),("Stone printing","Images fired onto slate-style tiles."),("Personalised photo frames","Frames made around the picture."),("Corporate gifts","Presentable sets for clients and staff."),("Promotional merchandise","Branded items for teams and campaigns."),("Rubber stamps","Name, seal or logo, ready to press.")],
  uses=["Weddings","Anniversaries","Client gifting","Awards","Team kits"],
  why=[("One of one","Each piece starts from your photo, name or artwork."),("Brand-ready","Corporate sets carry your identity consistently."),("Print and craft together","Engraving and printing handled in one place.")],
  faqs=[("Can I engrave from a photo?","Yes. Send the highest-quality image you have."),("Do you do bulk corporate gifts?","Yes. Share quantity and occasion in your enquiry."),("Can you suggest a gift?","Tell us the budget and recipient and we will propose options.")],
  gallery=["photogifts","hamper","mugs"], rel=["printing","graphic-design"]),
 "web-development": dict(
  name="Web design & development", color="var(--lime)", img="web", short="Websites, web apps and SaaS products.",
  title="Website, Web App & SaaS Development in Bengaluru | CMD",
  desc="Website design and development, web applications and SaaS platform design and development from CMD in Bengaluru.",
  h=["Build it.", "Ship it.", "Scale it."], lead="The team that prints your sign also builds your site.",
  items=[("Website design","Layouts shaped around what visitors came to do."),("Website development","Fast, responsive pages built to be maintained."),("Web applications","Browser-based tools for the work your team repeats."),("SaaS platforms","Product design and development, from first screen up.")],
  uses=["Business sites","Internal tools","Customer portals","Booking & ordering","Subscription products"],
  why=[("Design and code together","The person drawing the screen talks to the person building it."),("Matches your brand everywhere","Site, signage and stationery share one identity."),("Plain-language process","You see progress at each stage, without the jargon.")],
  faqs=[("Can you build a custom web application?","Yes. Describe the task it should handle and we will scope it."),("Do you design SaaS products?","Yes, from the first wireframe through to development."),("Can you redesign my current website?","Yes. Share the address and what you want to change.")],
  gallery=["responsive","design","motion"], rel=["video-production","graphic-design"]),
 "video-production": dict(
  name="Video production", color="var(--m)", img="video", short="Invitations, explainers and motion graphics.",
  title="Wedding Invitation & Product Explainer Videos in Bengaluru | CMD",
  desc="Customised wedding invitation videos, product explainer videos, motion graphics and creative videos from CMD in Bengaluru.",
  h=["Roll", "the", "story."], lead="Short films for the things worth sharing.",
  items=[("Wedding invitation videos","A personal, shareable invitation in motion."),("Product explainer videos","A product made clear in under a minute."),("Motion graphics","Animated type, logos and graphics."),("Creative videos","Promos and campaign pieces for screens.")],
  uses=["Weddings","Product launches","Social channels","Presentations","Shop screens"],
  why=[("Story first","We start with what it must say, then pick the visuals."),("Branded to match","Colour and type follow your identity."),("Made for sharing","Formats ready for WhatsApp, social and screens.")],
  faqs=[("Can the wedding video use our names and photos?","Yes. Share names, dates, photos and any music preference."),("How long are explainers?","We scope length with you based on what the product needs to show."),("Can you animate my logo?","Yes. Send the logo and we will propose a style.")],
  gallery=["wedding","motion","stickers"], rel=["web-development","graphic-design"]),
}
ORDER = ["printing","signage-branding","gifts-merchandise","graphic-design","web-development","video-production"]

def _mark():
    t=open("logo-mark.svg").read()
    t=t[t.index('<g id="Layer_1-2"'):t.rindex('</svg>')]
    t=t.replace('class="cls-1"','fill="#ef7f1a" fill-rule="evenodd"').replace('class="cls-2"','fill="#b0cb1f" fill-rule="evenodd"')
    return t
MARK=_mark()

def scallop():
    r = 124
    return f"M300,{220-r} A{r},{r} 0 1 1 300,{220+r} A{r},{r} 0 1 1 300,{220-r}Z"
def head(title, desc, path, d, extra=""):
    p = "../" * d
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{DOMAIN}/{path}"><meta name="theme-color" content="#151513">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{DOMAIN}/{path}"><meta property="og:image" content="{DOMAIN}/img/flex.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{p}favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Hanken+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css">{extra}</head>'''

def header(d, active=""):
    p = "../" * d
    dots = ["var(--c)","var(--y)","var(--lime)","var(--m)","var(--ink)","var(--orange)"]
    mega = "".join(f'<a href="{p}services/{s}.html"><b><i style="background:{SERVICES[s]["color"] if s!="web-development" else "var(--lime)"};outline:2px solid var(--ink)"></i>{E(SERVICES[s]["name"])}</b><small>{E(SERVICES[s]["short"])}</small></a>' for s in ORDER)
    dmega = "".join(f'<div class="sub"><a href="{p}services/{s}.html">{E(SERVICES[s]["name"])}</a></div>' for s in ORDER)
    cur = lambda k: ' aria-current="page"' if active == k else ""
    return f'''<body><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="logo" href="{p}index.html" aria-label="CMD Designers &amp; Printers home"><img src="{p}logo.svg" alt="CMD Designers &amp; Printers" width="150" height="52"></a>
<nav class="main" aria-label="Main"><a href="{p}index.html"{cur("home")}>Home</a><a href="{p}about.html"{cur("about")}>About</a>
<div class="has"><button type="button" aria-expanded="false" aria-haspopup="true">Services <svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="mega">{mega}</div></div>
<a href="{p}portfolio.html"{cur("work")}>Work</a><a href="{p}contact.html"{cur("contact")}>Contact</a>
<a class="btn cta" href="{p}contact.html">Get a quote</a></nav>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span></button></div></header>
<div class="drawer" aria-label="Menu"><a href="{p}index.html">Home</a><a href="{p}about.html">About</a><a href="{p}services.html">Services</a>{dmega}<a href="{p}portfolio.html">Work</a><a href="{p}contact.html">Contact</a><a class="btn" href="{p}contact.html">Get a quote</a></div>'''

def footer(d):
    p = "../" * d
    sv = "".join(f'<li><a href="{p}services/{s}.html">{E(SERVICES[s]["name"])}</a></li>' for s in ORDER)
    ld = f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"LocalBusiness","name":"CMD Designers & Printers","url":"{DOMAIN}","telephone":"{PHONE_TEL}","address":{{"@type":"PostalAddress","streetAddress":"#6, First Floor, 30th Cross, Swagath Rd, 4th T Block East, Jayanagar","addressLocality":"Bengaluru","addressRegion":"Karnataka","postalCode":"560011","addressCountry":"IN"}},"foundingDate":"{FOUNDED}"}}</script>'''
    return f'''<footer class="foot"><div class="wrap"><div class="fgrid">
<div><a href="{p}index.html"><img class="logo" src="{p}logo.svg" alt="CMD Designers &amp; Printers" width="160" height="56"></a><p style="max-width:30ch">Print, signage, gifts, web and video. One studio in Bengaluru.</p></div>
<div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Studio</h4><ul><li><a href="{p}about.html">About</a></li><li><a href="{p}portfolio.html">Work</a></li><li><a href="{p}contact.html">Get a quote</a></li><li><a href="{p}sitemap.xml">Sitemap</a></li></ul></div>
<div><h4>Talk to us</h4><ul><li><a href="tel:{PHONE_TEL}">{PHONE}</a></li><li><a href="{WA}" rel="noopener">WhatsApp</a></li><li><a href="{MAP}" target="_blank" rel="noopener" style="align-items:flex-start;line-height:1.4;padding:6px 0">#6, First Floor, 30th Cross, Swagath Rd, 4th T Block East, Jayanagar, Bengaluru 560011</a></li></ul></div></div>
<div class="fbase"><span>© 2026 CMD Designers &amp; Printers · Since {FOUNDED}</span><span>Everything creative · printed · digital</span></div></div></footer>
<div class="fab"><button class="up" type="button" aria-label="Back to top"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M10 17V4M4 10l6-6 6 6"/></svg></button>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.200zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.100l-.8 1c-.1.200-.3.200-.5.100-.7-.3-1.500-.8-2.100-1.400-.6-.6-1-1.200-1.300-1.800 0-.2 0-.3.100-.4l.4-.5.200-.4v-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.100-.6.300-.6.600-.9 1.300-.9 2.100.1 1 .5 1.900 1.100 2.700 1.300 1.700 2.900 3 4.900 3.700.600.200 1.200.300 1.800.200.800-.100 1.700-.700 1.900-1.400.100-.300.100-.700.100-.800-.100-.1-.300-.2-.5-.3z"/></svg></a></div>
{ld}<script src="{p}assets/app.js" defer></script></body></html>'''

def cta_band(d, h1="Got a job?", h2="Send it."):
    p = "../" * d
    return f'''<section class="cta-band sec dark"><div class="wrap"><span class="eyebrow">Start here</span>
<h2 class="d d-xl reg" style="margin-top:18px"><span style="display:block">{h1}</span><span class="o" style="display:block">{h2}</span></h2>
<p class="lead" style="margin-top:24px">Call or message. Tell us what it is and where it goes.</p>
<div class="row"><a class="btn" href="{p}contact.html">Start your project {ARROW}</a><a class="btn btn--ghost" href="tel:{PHONE_TEL}">Call {PHONE}</a></div></div></section>'''

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def img(name, alt, cls="", lazy=True, w=1600, h=1200):
    return f'<img src="IMGP{name}.webp" alt="{E(alt)}" width="{w}" height="{h}" {"loading=lazy " if lazy else ""}{("class="+chr(34)+cls+chr(34)) if cls else ""}>'

def fix(s, d):
    return s.replace("IMGP", "../" * d + "img/")

# ---------------- HOME ----------------
REVIEWS = [
 ("Prompt service, neat design, and good print quality at a reasonable price. Would be happy to work with them again.", "Pratima Rao", "Google"),
 ("I came here with small keychains and wanted a QR code sticker to be pasted on them. It was done instantly in just 5 minutes! The quality of the sticker was excellent, and even at such a tiny size, the QR code scanned perfectly.", "Zufishan Esan", "Google"),
 ("Reliable store, I got over 500 stickers printed from here and got it within two hours. Highly recommend.", "Masooda Muskan", "Google"),
 ("Very nice service with excellent designs. The team was professional, helpful, and showed great behavior throughout the process.", "Suresh S", "Google"),
 ("Awesome place, they get the work done really professionally, very reasonable prices and creative designers, and can do the task on urgent basis if need.", "Justdial reviewer", "Justdial, January 2020"),
]
STAR = '<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.6 6 .7-4.5 4.1 1.2 6L10 14.9 4.7 17.900l1.2-6L1.400 7.800l6-.7z" fill="currentColor"/></svg>'
rev = "".join(f'<li class="slide"><figure><span class="stars" role="img" aria-label="5 out of 5 stars">{STAR*5}</span><blockquote>{E(q)}</blockquote><figcaption><b>{E(n)}</b><span>{E(src)}</span></figcaption></figure></li>' for q,n,src in REVIEWS)
nrev = len(REVIEWS)

def home():
    d = 0
    jobs = [("printing","Printing","Flex · T-shirts · Mugs · Stationery","stationery","Printed stationery"),
            ("signage-branding","Signage","LED · 3D acrylic · Canopies · Events","signage","Illuminated signage"),
            ("gifts-merchandise","Gifts","Engraving · Crystal · Photo prints","gifts","Engraved gifts"),
            ("web-development","Digital","Design · Web apps · SaaS · Video","web","Web application")]
    jrows = "".join(f'<a class="job" href="services/{s}.html"><div class="t"><span class="n">{n}</span><span class="s">{sub}</span></div>{img(im,alt,"pv",True,800,600)}<span class="go">{ARROW}</span></a>' for s,n,sub,im,alt in jobs)
    marq = "".join(f"<span>{w}</span>" for w in ["Flex","Vinyl","Signage","Engraving","T-shirts","Websites","Web apps","SaaS","Wedding films","Explainers","Mugs","Canopies"])
    body = f'''{header(d,"home")}
<main id="main">
<section class="hero"><div class="wrap">
<span class="eyebrow">Bengaluru · Print, sign &amp; screen</span>
<h1 class="d d-xl reg" style="margin-top:18px"><span><b class="w">Print<i class="o">.</i></b> <b class="w">Cut<i class="o">.</i></b></span><span class="l2"><b class="w">Code<i class="o">.</i></b> <b class="w">Film<i class="o">.</i></b></span></h1>
<div class="hero-grid"><div class="hero-copy"><p class="lead">One studio for everything you print, build and film.</p>
<div class="row"><a class="btn" href="contact.html">Get a quote {ARROW}</a><a class="btn btn--ghost" href="services.html">See services</a></div></div>
<div class="banner"><span class="grom a"></span><span class="grom b"></span><span class="grom c"></span><span class="grom d"></span>
<video autoplay muted loop playsinline preload="metadata" poster="img/flex.webp" aria-label="CMD showreel"><source src="hero.mp4" type="video/mp4"></video>
<span class="tag mono">Showreel</span><button class="vbtn" type="button" aria-label="Pause video"></button></div></div></div>
<div class="marq" aria-hidden="true"><div>{marq}{marq}</div></div><div class="cmykbar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div></section>

<section class="since"><div class="wrap"><span class="yr d" aria-hidden="true">{FOUNDED}</span><div><span class="eyebrow">Established {FOUNDED}</span><p class="d d-m">{YEARS} years<br>on the press<i class="o">.</i></p><p class="sub">Printing, signage and design from Jayanagar, Bengaluru since {FOUNDED}.</p></div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">What we do</span><h2 class="d d-l">Four ways in.</h2></div><div class="jobs">{jrows}</div></div></section>

<section class="plot dark" aria-label="Vinyl cutting"><div class="stick"><div class="copy"><span class="eyebrow">Vinyl &amp; stickers</span>
<h2 class="d d-l reg">Cut to<br>the line<i class="o">.</i></h2><p class="lead">Plotted, weeded, peeled. Stickers, glass film and wall lettering.</p>
<div class="chips"><span class="chip">Die-cut stickers</span><span class="chip">Frosted glass</span><span class="chip">Wall lettering</span></div>
<div class="readout" aria-hidden="true"><span>Cut <b id="pc">000</b>%</span><span>Peel <b id="pl">000</b>%</span></div></div>
<svg viewBox="0 0 600 440" role="img" aria-label="A cutting plotter traces a badge into orange vinyl, then the badge peels away"><rect x="10" y="10" width="580" height="420" rx="8" fill="#ECECE6"/>
<g stroke="#bdbdb4" stroke-width="1" opacity=".8"><path d="M30 10v20M570 10v20M30 410v20M570 410v20M10 30h20M570 30h20M10 410h20M570 410h20" /></g>
<rect x="40" y="40" width="520" height="360" rx="6" fill="#EF7F1B"/>
<path id="hole" d="{scallop()}" fill="#ECECE6" style="opacity:0"/>
<path d="{scallop()}" fill="none" stroke="rgba(21,21,19,.22)" stroke-width="2" stroke-dasharray="4 5"/>
<g id="badge"><path d="{scallop()}" fill="#F7F7F4"/><g transform="translate(300 220) scale(.6) translate(-195.29 -195.29)">{MARK}</g></g>
<path id="cut" d="{scallop()}" fill="none" stroke="#151513" stroke-width="3.5" stroke-linecap="round" stroke-dashoffset="0"/>
<g id="rail"><rect x="0" y="-5" width="600" height="10" fill="#151513" opacity=".9"/></g>
<g id="head"><rect x="-13" y="-30" width="26" height="30" rx="3" fill="#151513" stroke="#fff" stroke-width="2"/><path d="M-3 0h6l-3 9z" fill="#00AEEF"/></g></svg></div></section>

<section class="sec"><div class="wrap flexp"><div><span class="eyebrow">Large format</span><h2 class="d d-l" style="margin:18px 0 22px">Wide.<br>Wall to<br>wall<i class="o">.</i></h2>
<ul class="list"><li>Flex banners <span>Outdoor</span></li><li>Roll-ups &amp; A-stands <span>Portable</span></li><li>Posters <span>Indoor</span></li></ul></div>
<div class="press"><div class="raw"></div>{img("flex","A wide-format printer feeding a vivid printed banner","",True)}<div class="head" aria-hidden="true"><i></i><i></i><i></i><i></i></div><span class="scale"></span><span class="lab mono">Printing…</span></div></div></section>

<section class="sec dev dark"><div class="wrap grid"><div><span class="eyebrow" style="color:var(--lime)">Web development</span>
<h2 class="d d-l reg" style="margin:18px 0 22px">Web dev<br>that <em>ships</em><i class="o">.</i></h2>
<p class="lead" style="margin-bottom:26px">Sites, web apps and SaaS products. Designed and built in-house.</p>
<ul class="list"><li>Websites <span>Design + build</span></li><li>Web applications <span>Browser tools</span></li><li>SaaS platforms <span>Product + dev</span></li></ul>
<div class="ship" style="margin-top:26px"><div><b>✓</b>Wireframe</div><div><b>✓</b>Design</div><div><b>✓</b>Build</div><div><b>✓</b>Go live</div></div>
<a class="btn" style="margin-top:20px" href="services/web-development.html">Start a build {ARROW}</a></div>
<div class="win"><div class="bar"><i></i><i></i><i></i><span class="url">yourbrand.in/dashboard</span></div>{img("web","A web application dashboard on a laptop and phone","",True,1600,1067)}</div></div></section>

<section class="sec film"><div class="wrap grid"><div class="reel"><span class="tc mono">00:00:00</span>{img("video","A cinema camera beside a video editing timeline","",True,1600,1067)}<div class="tl" aria-hidden="true">{"".join(f'<i style="height:{20+(i*37)%70}%"></i>' for i in range(46))}<span class="ph"></span></div></div>
<div class="copy"><span class="eyebrow" style="color:var(--m)">Video production</span><h2 class="d d-l reg">Films<br>that move<i class="o">.</i></h2><p class="lead">Wedding invitations, product explainers and motion graphics.</p>
<div class="chips"><span class="chip">Wedding invites</span><span class="chip">Explainers</span><span class="chip">Motion graphics</span></div><div><a class="btn" href="services/video-production.html">Plan a video {ARROW}</a></div></div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="tiles">
<a class="tile rv" href="services/gifts-merchandise.html">{img("gifts","Engraved wood and crystal gifts","",True)}<div class="in"><span class="mono">Gifts</span><span class="d d-m">Make it personal</span></div></a>
<a class="tile rv" href="services/signage-branding.html">{img("event","A branded event canopy and counter","",True,1600,1067)}<div class="in"><span class="mono">Events</span><span class="d d-m">Own the venue</span></div></a></div></div></section>

<section class="sec" style="background:#fff;border-block:3px solid var(--ink)"><div class="wrap"><div class="sec-head"><span class="eyebrow">How a job runs</span><h2 class="d d-l">Brief to box.</h2></div>
<div class="steps"><div class="step"><h3>Brief</h3><p>Tell us the idea, the use, the deadline.</p></div><div class="step"><h3>Design</h3><p>Concepts and proofs you can mark up.</p></div><div class="step"><h3>Produce</h3><p>Press, plotter, laser or code.</p></div><div class="step"><h3>Deliver</h3><p>Checked, packed or launched.</p></div></div></div></section>

<section class="sec proof"><div class="wrap"><div class="sec-head"><span class="eyebrow">Customers</span><h2 class="d d-l">4.8 stars<i class="o">.</i></h2></div>
<div class="proof-grid"><div class="score"><b>4.8</b><span>159 of 178 Google reviews are five stars. 179 ratings on Justdial.</span><div class="srcs"><a class="btn" href="https://www.google.com/maps/place/CMD+Designers+and+Printers/@12.9284145,77.5919705,17z" target="_blank" rel="noopener">Google reviews</a><a class="btn" href="https://www.justdial.com/Bangalore/Cmd-Designers-And-Printers-Opposite-Swagath-Garuda-Mall-Jayanagar-4th-T-Block/080PXX80-XX80-151019182622-Y1Z5_BZDET" target="_blank" rel="noopener">Justdial</a></div></div>
<div class="car" role="region" aria-roledescription="carousel" aria-label="Customer reviews"><ul class="track" tabindex="0">{rev}</ul>
<div class="ctrl"><button type="button" class="prev" aria-label="Previous review"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M17 10H4M9 4l-6 6 6 6"/></svg></button><span class="cnt mono" aria-live="polite">1 / {nrev}</span><button type="button" class="next" aria-label="Next review">{ARROW}</button></div></div></div></div></section>

<section class="sec"><div class="wrap faq-grid"><div><span class="eyebrow">Questions</span><h2 class="d d-l" style="margin-top:18px">Ask<br>first<i class="o">.</i></h2></div>
<div class="faq">{faq([("How do I get a quote?","Use the form or message us on WhatsApp. Say what you need and where it will be used."),("Can you work from my artwork?","Yes. Send your files and we check them before they go to production."),("Do you design as well as print?","Yes. Design, print, signage and digital work are all handled by one team."),("Do you deliver or work on site?","Yes. Delivery and onsite service are both available, and you can place an order on WhatsApp."),("Can I send reference photos or files?","Yes. Share them on WhatsApp with your enquiry."),("Can print and web be one project?","Yes. Your brand can run across signage, stationery, site and video."),("Can you make a custom wedding invitation video?","Yes. Share names, dates, photos and style ideas.")])}</div></div></section>
{cta_band(d)}
</main>{footer(d)}'''
    write("index.html", head("CMD Designers & Printers | Print, Signage, Web & Video in Bengaluru","Printing, signage, personalised gifts, web development and video production from one studio in Bengaluru.","index.html",0)+fix(body,0))

def faq(qs):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in qs)

# ---------------- SERVICE PAGES ----------------
def service(slug):
    s = SERVICES[slug]; d = 1
    items = "".join(f"<li>{E(a)} <span>{E(b)}</span></li>" for a, b in s["items"])
    why = "".join(f'<div class="card rv"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in s["why"])
    gal = "".join(img(g, f"{s['name']} reference image") for g in s["gallery"])
    rel = "".join(f'<a class="btn btn--ghost" href="{r}.html">{E(SERVICES[r]["name"])} {ARROW}</a>' for r in s["rel"])
    uses = "".join(f'<span class="chip">{E(u)}</span>' for u in s["uses"])
    hh = "<br>".join(E(x) for x in s["h"])
    body = f'''{header(d)}<main id="main">
<section class="ph-hero"><div class="wrap grid"><div><p class="crumbs"><a href="../index.html">Home</a> / <a href="../services.html">Services</a> / {E(s["name"])}</p>
<span class="eyebrow">{E(s["name"])}</span><h1 class="d d-xl reg" style="margin:18px 0 22px;font-size:clamp(3.4rem,10.5vw,9.5rem)">{hh}</h1><p class="lead">{E(s["lead"])}</p>
<div style="margin-top:26px"><a class="btn" href="../contact.html">Get a quote {ARROW}</a></div></div>{img(s["img"], s["name"]+" example","pic",False)}</div></section>
<div class="cmykbar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
<section class="sec"><div class="wrap cols2"><div><span class="eyebrow">What we make</span><h2 class="d d-m" style="margin-top:16px">The range</h2><div class="chips" style="margin-top:22px">{uses}</div></div><ul class="list">{items}</ul></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="gal">{gal}</div></div></section>
<section class="sec" style="background:#fff;border-block:3px solid var(--ink)"><div class="wrap"><div class="sec-head"><span class="eyebrow">Why CMD</span><h2 class="d d-l">Why here.</h2></div><div class="cards3">{why}</div></div></section>
<section class="sec"><div class="wrap faq-grid"><div><span class="eyebrow">Questions</span><h2 class="d d-m" style="margin-top:16px">Quick answers</h2></div><div class="faq">{faq(s["faqs"])}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><span class="eyebrow">Related</span><div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:20px">{rel}</div></div></section>
{cta_band(d,"Ready","when you are.")}</main>{footer(d)}'''
    write(f"services/{slug}.html", head(s["title"], s["desc"], f"services/{slug}.html", 1)+fix(body, 1))

# ---------------- SERVICES INDEX ----------------
def services():
    d = 0
    rows = ""
    for slug in ORDER:
        s = SERVICES[slug]
        li = "".join(f"<li>{E(a)}</li>" for a, _ in s["items"][:6])
        rows += f'<article class="svc-big" id="{slug}">{img(s["img"], s["name"],"",True)}<div><h2 class="d d-m">{E(s["name"])}</h2><p class="lead" style="margin-top:12px">{E(s["short"])}</p><ul>{li}</ul><a class="btn" href="services/{slug}.html">Explore {ARROW}</a></div></article>'
    body = f'''{header(d)}<main id="main"><section class="ph-hero"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / Services</p><span class="eyebrow">Services</span><h1 class="d d-xl reg" style="margin-top:18px">Everything<br>we make<i class="o">.</i></h1></div></section>
<div class="cmykbar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div><section class="sec" style="padding-top:20px"><div class="wrap">{rows}</div></section>{cta_band(d,"Not listed?","Ask us.")}</main>{footer(d)}'''
    write("services.html", head("Services | Printing, Signage, Gifts, Web & Video | CMD Bengaluru","All CMD services: printing, signage and event branding, personalised gifts, graphic design, web development and video production.","services.html",0)+fix(body,0))

# ---------------- ABOUT ----------------
def about():
    d = 0
    body = f'''{header(d,"about")}<main id="main"><section class="ph-hero"><div class="wrap grid"><div><p class="crumbs"><a href="index.html">Home</a> / About</p><span class="eyebrow">About CMD</span>
<h1 class="d d-xl reg" style="margin:18px 0 22px;font-size:clamp(3.4rem,10.5vw,9.5rem)">Ink.<br>Steel.<br>Pixels<i class="o">.</i></h1><p class="lead">A Bengaluru studio that makes things you can hold and things you can click.</p></div>{img("plotter","A cutting plotter working on orange vinyl","pic",False)}</div></section>
<div class="cmykbar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
<section class="sec"><div class="wrap cols2"><div><span class="eyebrow">Who we are</span><h2 class="d d-m" style="margin-top:16px">One roof,<br>two crafts.</h2></div>
<div><p class="lead" style="max-width:46ch">CMD Designers &amp; Printers combines a print and signage workshop with a design and digital team. The same studio that cuts your vinyl can build your website and cut your launch film.</p><p class="lead" style="max-width:46ch;margin-top:18px"><b>Established {FOUNDED}.</b> {YEARS} years of print, signage and design for Jayanagar and the rest of Bengaluru.</p></div></div></section>
<section class="sec" style="background:#fff;border-block:3px solid var(--ink)"><div class="wrap"><div class="sec-head"><span class="eyebrow">How we work</span><h2 class="d d-l">Three habits.</h2></div><div class="cards3">
<div class="card rv"><h3>Press-room care</h3><p>Check the file, check the proof, check the finish.</p></div>
<div class="card rv"><h3>Studio taste</h3><p>Type, colour and spacing decided on purpose.</p></div>
<div class="card rv"><h3>Builder's logic</h3><p>Every screen and sign made to be used, not just seen.</p></div></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">Divisions</span><h2 class="d d-l">Four desks.</h2></div><div class="faq" style="border-top:3px solid var(--ink)">
{''.join(f'<a class="job" href="services/{s}.html"><div class="t"><span class="n" style="font-size:clamp(2rem,5vw,4rem)">{E(SERVICES[s]["name"])}</span><span class="s">{E(SERVICES[s]["short"])}</span></div><span class="go">{ARROW}</span></a>' for s in ["printing","signage-branding","gifts-merchandise","web-development"])}</div></div></section>
{cta_band(d,"Let's talk","shop.")}</main>{footer(d)}'''
    write("about.html", head("About CMD | Print, Signage & Digital Studio in Bengaluru","CMD combines a print and signage workshop with a design and digital team in Bengaluru.","about.html",0)+fix(body,0))

# ---------------- PORTFOLIO ----------------
def portfolio():
    d = 0
    tiles = [("flex","print","Large-format print","Printing"),("wall","signage","Wall graphics","Vinyl"),("merch","print","Apparel & drinkware","Printing"),("design","design","Identity & artwork","Graphic design"),("signage","signage","Illuminated letters","Signage"),("photogifts","gifts","Photo gifts","Personalised gifts"),("web","web","Web application UI","Web development"),("heatpress","print","Heat-press apparel","Printing"),("video","video","Video production","Video"),("glass","signage","Frosted glass film","Vinyl"),("gifts","gifts","Engraved keepsakes","Personalised gifts"),("responsive","web","Responsive websites","Web development"),("mugs","print","Printed mugs","Printing"),("event","signage","Event branding","Events"),("wedding","video","Wedding invitation video","Video"),("plotter","signage","Vinyl cutting","Signage & vinyl"),("stationery","print","Branded stationery","Printing"),("motion","video","Motion graphics","Video"),("hamper","gifts","Corporate hampers","Personalised gifts"),("stickers","design","Die-cut stickers","Graphic design"),("tape","print","Printed packing tape","Printing"),("standees","signage","Roll-ups & stands","Events"),("umbrellas","signage","Printed umbrellas","Promotional")]
    tall=("flex","wall","merch","design","signage","photogifts","web","heatpress","glass","gifts","plotter","stationery","hamper","stickers")
    heights={n:((1600,1200) if n in tall and n not in ("web",) else (1600,1067)) for n,_,_,_ in tiles}
    items = "".join(f'<figure class="pi rv" data-c="{c}">{img(n,t+" service reference","",True,*heights.get(n,(1600,1200)))}<figcaption><b>{t}</b><span class="mono">{cat}</span></figcaption></figure>' for n,c,t,cat in tiles)
    fl = [("all","All"),("print","Print"),("design","Design"),("signage","Signage & events"),("gifts","Gifts"),("web","Web"),("video","Video")]
    fb = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v}</button>' for k, v in fl)
    body = f'''{header(d,"work")}<main id="main"><section class="ph-hero"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / Work</p><span class="eyebrow">Portfolio</span><h1 class="d d-xl reg" style="margin:18px 0 18px">The<br>range<i class="o">.</i></h1><p class="lead">Illustrative service references. Real project work will be added as it is approved for sharing.</p></div></section>
<div class="cmykbar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
<section class="sec" style="padding-top:44px"><div class="wrap"><div class="filters" role="group" aria-label="Filter by category">{fb}</div><div class="pgrid">{items}</div></div></section>{cta_band(d,"Your job","next.")}</main>{footer(d)}'''
    write("portfolio.html", head("Portfolio | Service References | CMD Designers & Printers","A look at the range of print, signage, gift, web and video work CMD can produce. Illustrative service references.","portfolio.html",0)+fix(body,0))

# ---------------- CONTACT ----------------
def contact():
    d = 0
    opts = "".join(f"<option>{o}</option>" for o in ["Graphic Design","Printing & Publishing","Branding & Signage","Gifts & Merchandise","Event Branding","Wedding Invitation Videos","Product Explainer Videos","Website Design & Development","Web Applications & SaaS","Other"])
    body = f'''{header(d,"contact")}<main id="main"><section class="ph-hero"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / Contact</p><span class="eyebrow">Contact</span><h1 class="d d-xl reg" style="margin-top:18px">Say<br>hello<i class="o">.</i></h1></div></section>
<div class="cmykbar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
<section class="sec"><div class="wrap contact"><div><a class="big-link" href="tel:{PHONE_TEL}"><span><small>Phone</small>{PHONE}</span></a><a class="big-link" href="{WA}" target="_blank" rel="noopener"><span><small>WhatsApp</small>Message us</span></a><a class="big-link" style="font-size:1.35rem;line-height:1.15;padding:14px 0" href="{MAP}" target="_blank" rel="noopener"><span><small>Visit us · open in Maps</small>#6, First Floor, 30th Cross, Swagath Rd, 4th T Block East, Jayanagar, Bengaluru, Karnataka 560011</span></a>
<p class="note" style="margin-top:22px;max-width:36ch">Reference files and photos are easiest to share on WhatsApp after you send the form.</p></div>
<form class="enq" novalidate><div class="hp" aria-hidden="true"><label>Leave empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="f2"><label>Full name<input name="name" autocomplete="name" required><span class="err" aria-live="polite"></span></label><label>Phone<input name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+91" required><span class="err" aria-live="polite"></span></label></div>
<div class="f2"><label><span>Email <em>(optional)</em></span><input name="email" type="email" autocomplete="email"><span class="err" aria-live="polite"></span></label><label>Service<select name="service" required><option value="">Choose one</option>{opts}</select><span class="err" aria-live="polite"></span></label></div>
<div class="f2"><label><span>Project title <em>(optional)</em></span><input name="title"></label><label>Reply by<select name="reply"><option>WhatsApp</option><option>Phone call</option><option>Email</option></select></label></div>
<label>The job<textarea name="brief" required placeholder="What is it, how many, where will it go, by when?"></textarea><span class="err" aria-live="polite"></span></label>
<button class="btn" type="submit">Send on WhatsApp {ARROW}</button><p class="status" role="status"></p><p class="note">This form opens WhatsApp with your details filled in. Nothing is sent until you press send there.</p></form></div></section></main>{footer(d)}'''
    write("contact.html", head("Contact CMD | Get a Quote in Bengaluru","Call, WhatsApp or send an enquiry to CMD Designers & Printers in Bengaluru.","contact.html",0)+fix(body,0))

# ---------------- 404 ----------------
def notfound():
    d = 0
    body = f'''{header(d)}<main id="main" class="nf"><svg class="trim" viewBox="0 0 260 120" aria-hidden="true"><path d="M10 60h240" stroke="#151513" stroke-width="2" stroke-dasharray="6 7"/><g id="s"><circle cx="40" cy="60" r="18" fill="none" stroke="#151513" stroke-width="3"/><circle cx="40" cy="60" r="7" fill="#EF7F1B"/><path d="M40 30v60M10 60h60" stroke="#151513" stroke-width="2"/></g></svg>
<div class="wrap"><span class="eyebrow">Error 404 · Misprint</span><div class="code d reg" aria-hidden="true"><span class="k1">4</span><span class="o">0</span><span>4</span></div>
<h1 class="d d-m" style="margin:18px 0 14px">This page slipped off the press.</h1><p class="lead">The link is wrong or the page has moved. Go back to a page that exists.</p>
<div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:28px"><a class="btn" href="index.html">Back home {ARROW}</a><a class="btn btn--ghost" href="services.html">Browse services</a><a class="btn btn--ghost" href="contact.html">Contact us</a></div></div></main>{footer(d)}'''
    page = head("Page not found | CMD Designers & Printers","This page could not be found.","404.html",0,'<meta name="robots" content="noindex">')+fix(body,0)
    # a 404 can be served from any depth (e.g. /foo/bar), so use root-absolute links
    import re
    page = re.sub(r'(href|src)="(?!https?:|/|#|tel:|mailto:|data:)', r'\1="/', page)
    write("404.html", page)

def seo():
    urls = ["index.html","about.html","services.html","portfolio.html","contact.html"] + [f"services/{s}.html" for s in ORDER]
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", x)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

if __name__ == "__main__":
    home(); services(); about(); portfolio(); contact(); notfound(); seo()
    for s in SERVICES: service(s)
    print("built", 5 + 1 + len(SERVICES), "pages")
