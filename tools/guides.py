#!/usr/bin/env python3
"""Generate guide pages (docs/<lang>/<slug>/index.html) and refresh sitemap.xml.
Content lives in tools/guides_content.py. Run from the repository root: python3 tools/guides.py"""
import re, sys
import importlib.util, json, os, html, datetime
from stamp import stamp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("tmsite", os.path.join(ROOT, "tools", "site.py"))
S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)
_spec2 = importlib.util.spec_from_file_location("tmcontent", os.path.join(ROOT, "tools", "guides_content.py"))
C = importlib.util.module_from_spec(_spec2); _spec2.loader.exec_module(C)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import plus_tool

# Article look 12/2026: tools/ui.css (shared with the home page) + tools/article.css.
ART_CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "article.css")).read()

L = {
 "vi": dict(home="../", homename="Trang chủ", guides="Hướng dẫn", updated="Cập nhật", tldr="Tóm tắt nhanh",
            toc="Trong bài", faq="Câu hỏi thường gặp", src="Nguồn tham khảo", rel="Đọc thêm",
            cta_h="Dọn Mac miễn phí, hợp pháp", cta_p="Dọn dẹp miễn phí, lõi mã nguồn mở, có tiếng Việt. Mọi thứ luôn vào Thùng rác trước, bạn tự quyết.",
            cta_btn="Tải <span class=\"hs\">Tidymint</span><span class=\"hm\">về</span>", cta_more="Xem cách cài", inst="#cai-dat",
            nav=[("../#tinh-nang","Tính năng"),("../huong-dan/","Hướng dẫn"),("../plus/","Plus"),("../#hoi-dap","Hỏi đáp"),(S.GH,"GitHub")]),
 "en": dict(home="../", homename="Home", guides="Guides", updated="Updated", tldr="Quick answer",
            toc="On this page", faq="FAQ", src="Sources", rel="Read next",
            cta_h="Clean your Mac for free", cta_p="Free to clean, with an open-source core. Everything always goes to the Trash first, so you stay in control.",
            cta_btn="Download <span class=\"hs\">Tidymint</span>", cta_more="How to install", inst="#install",
            nav=[("../#features","Features"),("../guides/","Guides"),("../plus/","Plus"),("../#faq","FAQ"),(S.GH,"GitHub")]),
}

# Labels of layout A (context/61 §4).
LA = {
 "vi": dict(dl="Tải Tidymint", faq="Câu hỏi thường gặp", more="Bài hướng dẫn khác", answer="Trả lời ngắn:", tip="Mẹo:"),
 "en": dict(dl="Download Tidymint", faq="Frequently asked questions", more="More guides", answer="The short answer:", tip="Pro tip:"),
}

TLOG_CSS ='.tlog .relv .ver{font-size:16px;white-space:nowrap}.tlog .relv summary{align-items:baseline}.tlog .relv p{margin:0 0 16px}'

def log_details(body):
    """Transparency log: one closed <details> per entry. Summary = date + first sentence, the rest opens on click."""
    m = re.search(r'(<h2 id="(?:nhat-ky|log)">.*?</h2>\s*<p>.*?</p>\s*)<ul>(.*?)</ul>', body, re.S)
    if not m: return body
    out = []
    for it in re.split(r'<li>', m.group(2))[1:]:
        it = it.replace('</li>', '').strip()
        d = re.match(r'<b>(.*?)</b>:\s*(.*)', it, re.S)
        if not d: out.append('<p>%s</p>' % it); continue
        head, _, rest = d.group(2).partition('. ')
        if head.count('<') != head.count('>') or '<a' in head and '</a>' not in head: head, rest = re.sub(r'<[^>]+>', '', d.group(2))[:90], d.group(2)
        out.append('<details class="relv"><summary><span class="ver">%s</span><span class="small">%s</span></summary><p>%s</p></details>'
                   % (d.group(1), head.rstrip('.'), rest.strip() or d.group(2)))
    return body[:m.start()] + m.group(1) + '<style>' + TLOG_CSS + '</style><div class="tlog">' + ''.join(out) + '</div>' + body[m.end():]

# While the sale runs (site.SALE) these price sentences in the guides' text give the sale price; each must be found.
SALE_TEXT = [
]
SALE_USED = set()

# Clips play only while in view; with "reduce motion" they stay paused and get controls.
TIPS_JS = ('<script>(function(){var v=document.querySelectorAll(".tcard video"),calm=matchMedia("(prefers-reduced-motion: reduce)").matches;'
           'v.forEach(function(x){if(calm){x.autoplay=false;x.pause();x.controls=true}});'
           'if(calm||!("IntersectionObserver" in window))return;var io=new IntersectionObserver(function(es){es.forEach(function(e){'
           'if(e.isIntersecting){e.target.play().catch(function(){})}else{e.target.pause()}})},{threshold:.25});v.forEach(function(x){io.observe(x)})})();</script>')

TC = {"vi": dict(more="Xem thêm", plus="Plus"), "en": dict(more="More", plus="Plus")}

def tips_group(gr, root, k):
    """One group of layout C: (id, bold part, grey part, tips). A tip: (name, one line, more HTML, clip or None, Plus?)."""
    gid, bold, grey, tips = gr
    cards = []
    for name, line, more, clip, plus in tips:
        med = ('<div class="tmed"><video src="%svideos/%s" autoplay loop muted playsinline preload="metadata" width="1280" height="720" '
               'aria-label="%s"></video></div>' % (root, clip, html.escape(re.sub("<[^>]+>", "", name), quote=True))) if clip else ""
        pill = ' <span class="tplus">%s</span>' % TC[k]["plus"] if plus else ""
        cards.append('<div class="tcard">%s<div class="tin"><h3>%s%s</h3><p>%s</p><details><summary aria-label="%s"><span aria-hidden="true">+</span></summary>%s</details></div></div>'
                     % (med, name, pill, line, TC[k]["more"], more))
    return '<section class="tgrp"><h2 id="%s"><b>%s</b> <span class="g">%s</span></h2><div class="tcards">%s</div></section>' % (gid, bold, grey, "".join(cards))

def guide(g):
    s = _guide(g)
    if S.SALE:
        for old, new in SALE_TEXT:
            if old in s:
                s = s.replace(old, new); SALE_USED.add(old)
    return s

def _guide(g):
    g = plus_tool.extend(g)      # the four tools' Free and Plus
    k = g["lang"]; t = S.T[k]; l = L[k]
    pre = "vi/" if k == "vi" else ""
    url = "https://tidymint.app/%s%s/" % (pre, g["slug"])
    root = "../../" if k == "vi" else "../"          # path to site root for assets
    home = "../" if k == "vi" else "../"             # path to this language's home page
    alt = g.get("alt")                               # counterpart guide url path, if any
    # No counterpart in the other language: go to that language's guides hub, not the home page.
    if k == "vi":
        vi_href, en_href = "./", ("../../" + alt + "/" if alt else "../../guides/")
    else:
        vi_href, en_href = ("../vi/" + alt + "/" if alt else "../vi/huong-dan/"), "./"
    vi_on, en_on = ('class="on" ', '') if k == "vi" else ('', 'class="on" ')
    nav = "".join('<a href="%s">%s</a>' % (h, n) for h, n in l["nav"])
    toc = "".join('<li><a href="#%s">%s</a></li>' % (i, n) for i, n in g["toc"])
    faq = '<div class="faq">' + "".join('<details><summary>%s<span class="pm" aria-hidden="true">+</span></summary><p>%s</p></details>' % (html.escape(q), a) for q, a in g["faq"]) + '</div>'
    srcs = "".join('<li><a href="%s" rel="nofollow">%s</a></li>' % (u, n) for n, u in g["sources"])
    rel = "".join('<a href="%s">%s <span class="arr r">→</span></a>' % (u, n) for n, u in g.get("related", [])).replace("{HOME}", home)
    cta = ('<div class="box"><img class="bico" src="' + root + 'icon.png" alt="" width="56" height="56"><h3>%s</h3><p>%s</p><div class="cta box-cta"><a class="btn primary" href="%s">%s <span class="arr">↓</span></a>'
           '<a class="btn ghost" href="%s%s">%s</a></div></div>') % (l["cta_h"], l["cta_p"], S.DL, l["cta_btn"], home, l["inst"], l["cta_more"])
    # "Manual vs Tidymint" box and the download box: once per page, where the body has {CTA} (or at the end if it has none).
    # Both used to be added in the body and again at the end, so every disk/apps guide showed them twice.
    mvt = ""
    if g.get("topic", "disk") in ("disk", "apps"):
        vh, vrows = VS[k]
        mvt = ('<div class="mvt"><h3>%s</h3><div class="tbl"><table><tr><th></th><th>%s</th><th>Tidymint</th></tr>%s</table></div></div>'
               % (vh, vrows[0], "".join('<tr><td><b>%s</b></td><td data-l="%s">%s</td><td class="y" data-l="Tidymint">%s</td></tr>' % (r[0], vrows[0], r[1], r[2]) for r in vrows[1:])))
    body = g["body"]
    # Download box once per page too: in the body when it has {CTA}, otherwise at the end.
    tail_cta = "" if "{CTA}" in body else mvt + cta
    cta = mvt + cta
    if "{SAFETY_RULES}" in body:
        import safety_gen
        body = body.replace("{SAFETY_RULES}", safety_gen.html_for(k))
    body = body.replace("{CTA}", cta).replace("{DL}", S.DL).replace("{HOME}", home)
    if g["slug"] in ("an-toan", "safety"): body = log_details(body)
    fcols = "".join('<div><h3>%s</h3>%s</div>' % (h, "".join('<a href="%s">%s</a>' % ((home + u) if not u.startswith(("http","mailto")) else u, n) for u, n in links)) for h, links in t["f_cols"])
    strip = lambda s: html.unescape(__import__("re").sub("<[^>]+>", "", s))
    ld = [
      {"@context":"https://schema.org","@type":"Article","headline":g["h1"],"description":g["desc"],"inLanguage":k,
       "datePublished":g["date"],"dateModified":g["date"],"mainEntityOfPage":url,"image":"https://tidymint.app/smart.jpg",
       "author":{"@type":"Organization","name":"Tidymint","url":"https://tidymint.app/"},
       "publisher":{"@type":"Organization","name":"Tidymint","logo":{"@type":"ImageObject","url":"https://tidymint.app/icon-512.png"},"sameAs":[u for _, u, _ in S.SOCIAL]}},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q, a in g["faq"]]},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":l["homename"],"item":"https://tidymint.app/" + pre},
        {"@type":"ListItem","position":2,"name":g["crumb"],"item":url}]},
    ]
    hub = g.get("hub", False)
    head_extra = g.get("lead", "") if hub else ('<p class="meta">%s: %s · %s</p><div class="tldr"><span class="k">%s</span><p>%s</p></div>'
        '<div class="toc" role="navigation" aria-label="%s"><b>%s</b><ol>%s</ol></div>') % (l["updated"], "{DSTR}", g["read"], l["tldr"], g["tldr"], l["toc"], l["toc"], toc)
    tail = cta if hub else '<h2 id="faq">%s</h2>%s<div class="mqs">%s</div>%s<h2>%s</h2><ul class="src">%s</ul>' % (l["faq"], faq, S.marquee(t, root), tail_cta, l["src"], srcs)
    if hub:
        ld = [ld[2], {"@context":"https://schema.org","@type":"CollectionPage","name":g["h1"],"description":g["desc"],"url":url,"inLanguage":k}]
    hreflang = '<link rel="alternate" hreflang="%s" href="%s">' % (k, url)
    if alt:
        ok = "en" if k == "vi" else "vi"
        hreflang += '<link rel="alternate" hreflang="%s" href="https://tidymint.app/%s%s/">' % (ok, "vi/" if ok == "vi" else "", alt)
    d = datetime.date.fromisoformat(g["date"])
    dstr = d.strftime("%d/%m/%Y") if k == "vi" else d.strftime("%B %-d, %Y")
    head_extra = head_extra.replace("{DSTR}", dstr)
    # Layout A (context/61 §4, copied from Raycast Guides, 18/12/2026): line under the H1, "Updated" date, a sticky
    # left column with the contents and a download card, FAQ as open questions, "More guides" cards, HowTo schema.
    art_open, art_close = '<article class="art">', '</article>'
    if g.get("layout") == "A":
        a = LA[k]
        head_extra = '<p class="dek">%s</p><p class="meta">%s %s</p>' % (g["dek"], l["updated"], dstr)
        side = ('<aside class="side" aria-label="%s"><b>%s</b><ol>%s</ol><div class="scard"><img src="%sicon.png" alt="" width="40" height="40">'
                '<p>%s</p><a class="btn primary" href="%s">%s</a></div></aside>') % (l["toc"], l["toc"], toc, root, g["side"], S.DL, a["dl"])
        # FAQ: the shared folded card (style guide §4 and §5, Chú chốt 18/12/2026), not Raycast's open questions.
        tail = ('<h2 id="faq">%s</h2>%s<div class="mqs">%s</div>%s<h2>%s</h2><ul class="src">%s</ul>'
                % (l["faq"], faq, S.marquee(t, root), cta[len(mvt):], l["src"], srcs))
        rel = "".join('<a href="%s"><span class="gt">%s</span><span class="gd">%s</span></a>' % (u.replace("{HOME}", home), n, dd)
                      for n, u, dd in g.get("more", []))
        l = dict(l, rel=a["more"])
        art_open = '<div class="lay-a">%s<article class="art a">' % side
        art_close = '</article></div>'
        if g.get("howto"):
            name, steps = g["howto"]
            ld.append({"@context":"https://schema.org","@type":"HowTo","name":name,"inLanguage":k,
                       "step":[{"@type":"HowToStep","position":i + 1,"text":strip(s)} for i, s in enumerate(steps)]})
    # Layout C (context/61 §4, copied from Dropover Tips, 18/12/2026): a line under the H1, tip groups with a two-part
    # heading (bold, then grey), a row of cards per group (name, one line, a short muted looping clip, "+" for more),
    # then the download card. No FAQ, no contents list, as on the model page.
    if g.get("layout") == "C":
        head_extra = '<p class="dek">%s</p><p class="meta">%s %s</p>' % (g["dek"], l["updated"], dstr)
        body = "".join(tips_group(gr, root, k) for gr in g["groups"]).replace("{HOME}", home) + TIPS_JS
        ld = [x for x in ld if x["@type"] != "FAQPage"]
        box = ('<div class="box"><img class="bico" src="%sicon.png" alt="" width="56" height="56"><h3>%s</h3><p>%s</p><div class="cta box-cta">'
               '<a class="btn primary" href="%s">%s <span class="arr">↓</span></a><a class="btn ghost" href="%s">%s</a></div></div>'
               % (root, g["box"][0], g["box"][1], S.DL, LA[k]["dl"], g["box"][3].replace("{HOME}", home), g["box"][2]))
        tail = box
        rel = "".join('<a href="%s"><span class="gt">%s</span><span class="gd">%s</span></a>' % (u.replace("{HOME}", home), n, dd)
                      for n, u, dd in g.get("more", []))
        l = dict(l, rel=LA[k]["more"])
        art_open, art_close = '<article class="art c">', '</article>'
    return f'''<!doctype html>
<html lang="{k}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{S.THEME_HEAD}
<title>{g["title"]}</title>
<meta name="description" content="{g["desc"]}">
<link rel="canonical" href="{url}">
{hreflang}
{S.head_icons(root)}
<meta property="og:type" content="{"website" if hub else "article"}">
<meta property="og:title" content="{g["title"]}">
<meta property="og:description" content="{g["desc"]}">
<meta property="og:image" content="https://tidymint.app/{"vi/" if k == "vi" else ""}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
var tmC=null,tmN=false;try{{tmC=localStorage.getItem('tm-consent');var nt=new URLSearchParams(location.search).get('notrack');if(nt==='1')localStorage.setItem('tm-notrack','1');if(nt==='0')localStorage.removeItem('tm-notrack');if(localStorage.getItem('tm-notrack')==='1')tmN=true}}catch(e){{}}
if(navigator.webdriver)tmN=true;
if(tmN){{window['ga-disable-{S.GA_ID}']=true;document.addEventListener('DOMContentLoaded',function(){{var b=document.createElement('div');b.id='tm-nt';b.textContent='notrack';b.style.cssText='position:fixed;left:8px;bottom:8px;z-index:9999;font:11px/1 -apple-system,sans-serif;padding:4px 7px;border-radius:6px;background:rgba(0,0,0,.55);color:#fff;pointer-events:none';document.body.appendChild(b)}})}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:tmC==='yes'?'granted':'denied',wait_for_update:500}});
gtag('js',new Date());gtag('config','{S.GA_ID}');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={S.GA_ID}"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{S.SALE_HEAD}<style>{S.UI_CSS}{ART_CSS}</style>
</head>
<body id="top">
{S.sale_bar(k, home)}<div class="topnav"><div class="wrap"><nav>
  <a class="brand" href="{home}"><img class="lg-d" src="{root}logo.svg" alt="" width="36" height="36"><img class="lg-l" src="{root}logo-light.svg" alt="" width="36" height="36"><span>Tidy<span class="mint">mint</span></span></a>
  <div class="navr"><div class="links">{nav}</div><a class="btn primary navcta" href="{S.DL}">{t["navcta"]}</a>{S.theme_switch(k)}<div class="lang" role="group" aria-label="{t["aria_lang"]}"><a {vi_on}href="{vi_href}" data-l="vi">VI</a><a {en_on}href="{en_href}" data-l="en">EN</a></div><button class="mbtn" id="mbtn" type="button" aria-label="Menu" aria-expanded="false">☰</button></div>
</nav></div></div>
<div class="wrap">
{art_open}
  <p class="crumb"><a href="{home}">{l["homename"]}</a> › {g["crumb"]}</p>
  <h1>{g["h1"]}</h1>
  {head_extra}
  <div class="{"hubbody" if hub else "body"}">{body}</div>
  {tail}
  {"<h2>%s</h2><div class=\"rel\">%s</div>" % (l["rel"], rel) if rel else ""}
{art_close}
<div class="topbar"><a href="#top" id="toTop">↑ {t["top"]}</a></div>
<div class="fcols">
  <div><a class="brand" href="{home}"><img class="lg-d" src="{root}logo.svg" alt="" width="36" height="36"><img class="lg-l" src="{root}logo-light.svg" alt="" width="36" height="36"><span>Tidy<span class="mint">mint</span></span></a><p>{t["f_blurb"]}</p>{S.social(t["follow"])}</div>
  {fcols}
</div>
<footer><span>{t["copy"]}{S.legal_line(t, home)}{t["extra_footer"]} · <button class="linkbtn" id="ckOpen" type="button">{t["ck_link"]}</button></span></footer>
</div>
<button class="up" id="up" type="button" aria-label="{t["top"]}" title="{t["top"]}">↑</button>
<div class="ck" id="ck" role="dialog" aria-live="polite" aria-label="Cookies"><p>{t["ck_text"]} <a href="{S.GH}/blob/main/PRIVACY.md">{t["ck_more"]}</a></p><div class="row"><button class="yes" id="ckY" type="button">{t["ck_yes"]}</button><button id="ckN" type="button">{t["ck_no"]}</button></div></div>
<script>
(function(){{var b=document.getElementById('mbtn'),n=document.querySelector('.topnav');function close(){{n.classList.remove('open');b.setAttribute('aria-expanded',false);b.textContent='☰'}}b.addEventListener('click',function(e){{e.stopPropagation();var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰'}});n.querySelectorAll('.links a').forEach(function(a){{a.addEventListener('click',close)}});document.addEventListener('click',function(e){{if(n.classList.contains('open')&&!n.contains(e.target))close()}});document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&n.classList.contains('open')){{close();b.focus()}}}})}})();
(function(){{var n=document.querySelector('.topnav'),t=false;function u(){{t=false;n.classList.toggle('stuck',scrollY>8)}}addEventListener('scroll',function(){{if(!t){{t=true;requestAnimationFrame(u)}}}},{{passive:true}});u()}})();
document.querySelectorAll('.lang a').forEach(a=>a.addEventListener('click',()=>{{try{{localStorage.setItem('tm-lang',a.dataset.l)}}catch(e){{}}}}));
(function(){{var up=document.getElementById('up'),bar=document.getElementById('toTop'),barIn=false,tick=false;
function top(e){{if(e)e.preventDefault();scrollTo({{top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}})}}
up.addEventListener('click',top);bar.addEventListener('click',top);
function upd(){{tick=false;up.classList.toggle('show',scrollY>600&&!barIn)}}
if('IntersectionObserver' in window)new IntersectionObserver(function(es){{barIn=es[0].isIntersecting;upd()}}).observe(bar);
addEventListener('scroll',function(){{if(!tick){{tick=true;requestAnimationFrame(upd)}}}},{{passive:true}});upd();}})();
(function(){{var ck=document.getElementById('ck');
function show(v){{ck.classList.toggle('show',v)}}
function set(v){{try{{localStorage.setItem('tm-consent',v)}}catch(e){{}};gtag('consent','update',{{analytics_storage:v==='yes'?'granted':'denied'}});show(false)}}
document.getElementById('ckY').onclick=function(){{set('yes')}};document.getElementById('ckN').onclick=function(){{set('no')}};
document.getElementById('ckOpen').onclick=function(){{show(true)}};
if(!tmC)show(true);
document.querySelectorAll('a[href*="releases/latest/download"]').forEach(function(a){{a.addEventListener('click',function(){{gtag('event','download_click',{{link_url:a.href,page_lang:document.documentElement.lang,page_type:'guide'}})}})}});
if((location.pathname.indexOf('/install/')>-1||location.pathname.indexOf('/cai-dat/')>-1)&&'IntersectionObserver' in window){{var seen={{}};var io=new IntersectionObserver(function(es){{es.forEach(function(e){{var n=e.target.id.replace(/[^0-9]/g,'');if(e.isIntersecting&&n&&!seen[n]){{seen[n]=1;gtag('event','install_step',{{step:+n,page_lang:document.documentElement.lang}})}}}})}},{{threshold:0.6}});document.querySelectorAll('h2[id]').forEach(function(h){{io.observe(h)}})}}
document.querySelectorAll('a[href*="github.com/sponsors/"]').forEach(function(a){{a.addEventListener('click',function(){{gtag('event','sponsor_click',{{link_url:a.href,page_lang:document.documentElement.lang,page_type:'guide',link_location:a.closest('footer')?'footer':'page'}})}})}});
document.querySelectorAll('a[data-help]').forEach(function(a){{a.addEventListener('click',function(){{gtag('event','free_help_click',{{help_type:a.getAttribute('data-help'),page_lang:document.documentElement.lang}})}})}});}})();
</script>
<script>
(function(){{var vi=document.documentElement.lang==='vi',L=vi?'Sao chép':'Copy',D=vi?'Đã chép':'Copied',
C='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>',
K='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
function btn(get){{var b=document.createElement('button');b.type='button';b.className='cpb';b.innerHTML=C;b.title=L;b.setAttribute('aria-label',L);
b.addEventListener('click',function(){{var t=get();function done(){{b.innerHTML=K;b.classList.add('ok');b.title=D;setTimeout(function(){{b.innerHTML=C;b.classList.remove('ok');b.title=L}},1500)}}
if(navigator.clipboard)navigator.clipboard.writeText(t).then(done);else{{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();done()}}}});return b}}
document.querySelectorAll('.art pre').forEach(function(p){{var w=document.createElement('div');w.className='cpw';p.parentNode.insertBefore(w,p);w.appendChild(p);w.appendChild(btn(function(){{return p.innerText.trim()}}))}});
document.querySelectorAll('.art code.cp').forEach(function(c){{var w=document.createElement('span');w.className='cpi';c.parentNode.insertBefore(w,c);w.appendChild(c);w.appendChild(btn(function(){{return c.innerText.trim()}}))}});}})();
</script>
</body>
</html>
'''

def sitemap(guides):
    today = max([g["date"] for g in guides] + ["2026-10-26"])
    rows = ['  <url><loc>https://tidymint.app/</loc><lastmod>%s</lastmod>'
            '<xhtml:link rel="alternate" hreflang="en" href="https://tidymint.app/"/>'
            '<xhtml:link rel="alternate" hreflang="vi" href="https://tidymint.app/vi/"/></url>' % today,
            '  <url><loc>https://tidymint.app/vi/</loc><lastmod>%s</lastmod>'
            '<xhtml:link rel="alternate" hreflang="en" href="https://tidymint.app/"/>'
            '<xhtml:link rel="alternate" hreflang="vi" href="https://tidymint.app/vi/"/></url>' % today]
    rows += ['  <url><loc>https://tidymint.app/guides/</loc><lastmod>%s</lastmod></url>' % today,
             '  <url><loc>https://tidymint.app/vi/huong-dan/</loc><lastmod>%s</lastmod></url>' % today,
             '  <url><loc>https://tidymint.app/changelog/</loc><lastmod>%s</lastmod></url>' % today,
             '  <url><loc>https://tidymint.app/vi/lich-su-cap-nhat/</loc><lastmod>%s</lastmod></url>' % today,
             '  <url><loc>https://tidymint.app/sponsor/</loc><lastmod>2026-10-30</lastmod></url>',
             '  <url><loc>https://tidymint.app/vi/ung-ho/</loc><lastmod>2026-10-30</lastmod></url>']
    if plus_tool.P.READY:    # until the checkout links are in, the Plus page is noindex and stays out
        rows += ['  <url><loc>https://tidymint.app/%splus/</loc><lastmod>%s</lastmod>'
                 '<xhtml:link rel="alternate" hreflang="en" href="https://tidymint.app/plus/"/>'
                 '<xhtml:link rel="alternate" hreflang="vi" href="https://tidymint.app/vi/plus/"/></url>' % (p, today) for p in ("", "vi/")]
    for g in guides:
        pre = "vi/" if g["lang"] == "vi" else ""
        rows.append('  <url><loc>https://tidymint.app/%s%s/</loc><lastmod>%s</lastmod></url>' % (pre, g["slug"], g["date"]))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")

HUB = {
 "vi": dict(slug="huong-dan", title="Hướng dẫn Mac: dọn ổ, cửa sổ, menu bar, copy dán | Tidymint", crumb="Hướng dẫn",
            h1="Hướng dẫn giữ máy Mac gọn gàng", desc="Hướng dẫn Mac dễ hiểu, có nguồn chính thức: lấy lại dung lượng, dọn theo từng app, xếp cửa sổ, gọn menu bar, kéo thả file, copy dán và lịch sử clipboard.",
            lead='<p class="lead" style="margin-top:6px">Bài viết dễ hiểu, có nguồn chính thức, chỉ cách làm tay trước rồi mới gợi ý công cụ.</p>'),
 "en": dict(slug="guides", title="Mac Guides: Storage, Windows, Menu Bar, Clipboard | Tidymint", crumb="Guides",
            h1="Guides to a tidy Mac", desc="Plain-language Mac guides with official sources: free up storage, clean app by app, tile windows, tidy the menu bar, drag and drop files, copy and paste.",
            lead='<p class="lead" style="margin-top:6px">Plain-language guides with official sources. Manual steps first, tools second.</p>'),
}
# "Manual vs Tidymint" box, shown before the download box on disk and app guides.
VS = {
 "vi": ("Làm tay hay dùng Tidymint?", ["Làm tay",
   ("Tốc độ", "Mở từng thư mục ẩn, gõ lệnh trong Terminal", "Một lần quét, kết quả chia nhóm theo dung lượng"),
   ("Nhìn tổng quát", "Mỗi lần chỉ thấy một thư mục", "Bản đồ ổ đĩa vẽ cả thư mục người dùng, thư mục nào nặng nhất"),
   ("Hiểu cấu trúc máy", "Tên thư mục khó hiểu như Caches, DerivedData", "Ghi chú dễ hiểu cho các thư mục hay gặp"),
   ("Không lo xoá nhầm", "Xoá nhầm là mất, không có đường lùi", "Chọn sẵn phần an toàn, phần còn lại bạn tự quyết, luôn vào Thùng rác, có thể hoàn tác"),
   ("Chi phí", "Miễn phí, tốn thời gian", "Dọn dẹp miễn phí, lõi mã nguồn mở")]),
 "en": ("Doing it by hand vs. Tidymint", ["By hand",
   ("Speed", "Open hidden folders one by one, type Terminal commands", "One scan, results grouped by size"),
   ("The big picture", "You see one folder at a time", "Space Lens maps your whole home folder, heaviest folders first"),
   ("Understanding your Mac", "Cryptic folder names like Caches and DerivedData", "Plain-language notes for common folders"),
   ("No accidental deletes", "A wrong delete is gone for good", "Safe items pre-selected, the rest left to you, always to the Trash first, with Undo"),
   ("Cost", "Free, but it takes time", "Free to clean, open-source core")]),
}

# Guide topics, in display order. A guide without "topic" lands in "disk".
TOPICS = [
    ("start", "Bắt đầu", "Getting started"),
    ("disk", "Hiểu ổ đĩa Mac", "Understanding your Mac's disk"),
    ("apps", "Dọn theo từng app", "App by app"),
    ("compare", "So sánh app dọn máy", "Cleaner apps compared"),
]
# Guides hub sections (Chú chốt 18/12/2026): one per Tidymint area. Each section lists its guides in this
# order (EN slugs; a VI guide follows its "alt"), then any other guide of the section, newest first.
# A guide not listed falls back to its topic: disk, apps, compare; "start" goes to "about".
HUB_SHOW = 6
SECTIONS = [
    ("about", "Bắt đầu với Tidymint", "Getting started with Tidymint",
     ["install", "safety", "tidymint-privacy", "system-app-protection-override-mac", "mac-keyboard-shortcuts", "how-to-undo-on-mac"]),
    ("disk", "Ổ đĩa và dọn dẹp", "Disk space and cleanup",
     ["free-up-space-mac", "clear-system-data-mac", "clear-cache-mac", "mac-storage-keeps-filling-up", "find-large-files-mac",
      "check-storage-mac", "uninstall-apps-mac", "empty-trash-mac", "show-hidden-files-mac", "clear-downloads-mac",
      "delete-iphone-backups-mac", "clear-icloud-storage-mac", "delete-time-machine-backups-mac", "purgeable-space-mac", "optimize-storage-mac", "time-machine-local-snapshots-mac",
      "remove-duplicate-files-mac", "clean-developer-files-mac", "stop-apps-opening-at-startup-mac", "recover-deleted-google-drive-files"]),
    ("apps", "Dọn theo từng app", "App by app",
     ["adobe-storage-mac", "adobe-experimentation-folder", "uninstall-chrome-mac", "uninstall-zoom-mac", "clear-outlook-cache-mac", "clear-vscode-cache-mac",
      "delete-local-ai-models-mac", "clear-slack-cache-mac",
      "telegram-whatsapp-storage-mac", "capcut-storage-mac"]),
    ("drop", "Kéo thả và file (Mintdrop)", "Drag and drop, files (Mintdrop)",
     ["mintdrop-drop-shelf-mac", "mintdrop-tips", "drag-and-drop-mac", "convert-heic-to-jpg-mac", "convert-images-to-jpg-mac", "combine-pdf-mac", "compress-pdf-mac", "select-multiple-files-mac", "rename-files-mac",
      "resize-image-mac", "zip-files-mac", "compress-video-mac", "convert-mov-to-mp4-mac", "drag-and-drop-not-working-mac"]),
    ("clip", "Copy, dán (Mintclip)", "Copy and paste (Mintclip)",
     ["mintclip-clipboard-history-mac", "mintclip-tips", "how-to-copy-and-paste-on-mac", "how-to-right-click-on-mac", "where-is-the-clipboard-on-mac",
      "how-to-screenshot-mac", "screenshot-to-clipboard-mac", "where-are-screenshots-saved-mac", "copy-text-from-image-mac", "copy-file-path-mac", "paste-without-formatting-mac",
      "text-replacement-mac", "emoji-keyboard-mac", "universal-clipboard-not-working-mac", "copy-paste-not-working-mac"]),
    ("window", "Cửa sổ (Mintangle)", "Windows (Mintangle)",
     ["mintangle-window-tiling-mac", "mintangle-tips", "switch-between-windows-mac", "full-screen-mac", "switch-desktops-mac", "close-minimize-windows-mac", "hide-dock-mac",
      "move-window-to-another-monitor-mac"]),
    ("menubar", "Menu bar và tốc độ máy (Mintbar)", "Menu bar and speed (Mintbar)",
     ["mintbar-tidy-menu-bar-mac", "mintbar-tips", "customize-menu-bar-mac", "menu-bar-icons-hidden-notch-mac", "show-cpu-memory-menu-bar-mac", "mac-running-slow", "force-quit-mac", "macbook-frozen",
      "free-up-ram-mac"]),
    ("compare", "So sánh app", "Apps compared",
     ["cleanmymac-alternative", "clipboard-managers-mac", "menu-bar-apps-mac", "window-manager-mac", "drop-shelf-apps-mac",
      "is-cleanmymac-safe", "disk-space-analyzer-mac", "mac-uninstaller-apps", "onyx-mac"]),
]
def hub_section(g):
    key = g["slug"] if g["lang"] == "en" else g.get("alt", "")
    for sid, _, _, slugs in SECTIONS:
        if key in slugs: return sid, slugs.index(key)
    t = g.get("topic", "disk")
    return ("about" if t == "start" else t), 999
SEARCH_JS = """<script>
(function(){var q=document.getElementById('gq');if(!q)return;var hub=q.closest('.art')||document.body;
var cards=[].slice.call(document.querySelectorAll('.rel a[data-t]'));
var secs=[].slice.call(document.querySelectorAll('.gsec'));var none=document.getElementById('gnone');
[].slice.call(document.querySelectorAll('.gall')).forEach(function(b){b.addEventListener('click',function(){
var s=b.closest('.gsec');var o=s.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');
b.firstChild.nodeValue=o?b.getAttribute('data-less'):b.getAttribute('data-more');});});
function norm(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/\u0111/g,'d');}
q.addEventListener('input',function(){var v=norm(q.value.trim());var n=0;hub.classList.toggle('gsearching',!!v);
cards.forEach(function(c){var hit=!v||norm(c.getAttribute('data-t')).indexOf(v)>-1;c.style.display=hit?'':'none';if(hit)n++;});
secs.forEach(function(s){s.style.display=s.querySelector('.rel a:not([style*="none"])')?'':'none';});
if(none)none.style.display=n?'none':'';});})();
</script>"""
def hubpage(k):
    h = dict(HUB[k]); items = [g for g in C.GUIDES if g["lang"] == k]
    ph = "Tìm bài: Zalo, System Data, Adobe..." if k == "vi" else "Search guides: Zalo, System Data, Adobe..."
    body = '<p class="gsearch"><input id="gq" type="search" placeholder="%s" aria-label="%s"></p>' % (ph, ph)
    groups = []
    for sid, tvi, ten, _ in SECTIONS:
        grp = [g for g in items if hub_section(g)[0] == sid]
        grp.sort(key=lambda g: (hub_section(g)[1], "".join(chr(0x10FFFF - ord(ch)) for ch in g["date"])))
        if grp: groups.append((sid, tvi if k == "vi" else ten, grp))
    body += '<nav class="gjump" aria-label="%s">%s</nav>' % ("Các mục" if k == "vi" else "Sections",
            "".join('<a href="#%s">%s <span>%d</span></a>' % (sid, name, len(grp)) for sid, name, grp in groups))
    body += '<p id="gnone" class="small" style="display:none">%s</p>' % ("Không có bài nào khớp." if k == "vi" else "No guide matches.")
    more = "Xem thêm" if k == "vi" else "Read more"
    for sid, name, grp in groups:
        cards = "".join('<a href="../%s/" data-t="%s"%s><b class="gt">%s</b><span class="gd">%s</span><span class="gm">%s <span class="arr">→</span></span></a>'
                        % (g["slug"], html.escape(g["h1"] + " " + g["desc"], quote=True), ' class="gx"' if i >= HUB_SHOW else "",
                           g["h1"], g["desc"], more) for i, g in enumerate(grp))
        btn = ""
        if len(grp) > HUB_SHOW:
            m = ("Xem tất cả %d bài" if k == "vi" else "Show all %d guides") % len(grp)
            l = "Thu gọn" if k == "vi" else "Show fewer"
            btn = '<p class="gmore"><button type="button" class="gall" aria-expanded="false" data-more="%s" data-less="%s">%s</button></p>' % (m, l, m)
        body += '<div class="gsec" id="%s"><h2>%s</h2><div class="rel gcards">%s</div>%s</div>' % (sid, name, cards, btn)
    body += SEARCH_JS
    h.update(lang=k, date=max(g["date"] for g in C.GUIDES), hub=True, read="", tldr="", toc=[], faq=[], sources=[],
             body=body, alt=("guides" if k == "vi" else "huong-dan"))
    return h

CL = {
 "vi": dict(slug="lich-su-cap-nhat", title="Lịch sử cập nhật Tidymint", crumb="Lịch sử cập nhật",
            h1="Lịch sử cập nhật", desc="Những gì thay đổi qua từng bản Tidymint, bản mới nhất ở trên cùng.",
            next="Đang làm cho bản", dl="Tải bản mới nhất", alt="changelog"),
 "en": dict(slug="changelog", title="Tidymint Changelog", crumb="Changelog",
            h1="Changelog", desc="What changed in each Tidymint release, newest first.",
            next="In progress for", dl="Download the latest", alt="lich-su-cap-nhat"),
}
RL = {"new": ("New", "Mới", "New, off by default", "Mới, tắt sẵn"),
      "imp": ("Improved", "Cải thiện", "New look", "Diện mạo mới", "Safer", "An toàn hơn", "Show instead of hide", "Hiện thay vì ẩn"),
      "fix": ("Fix", "Fixed", "Sửa lỗi", "Sửa")}
def rlabel(x):
    # "New: text" -> tag + text; lines without a known label stay as they are.
    head, sep, rest = x.partition(": ")
    for c, names in RL.items():
        if sep and head in names:
            return '<span class="rl %s">%s</span>%s' % (c, head, rest[:1].upper() + rest[1:])
    return x
def changelogpage(k):
    import changelog as CLG
    h = dict(CL[k]); parts = []
    # One collapsible block per release; only the newest starts open.
    for i, r in enumerate(CLG.RELEASES):
        d = datetime.date.fromisoformat(r["date"]) if r["date"] else None
        ds = (d.strftime("%d/%m/%Y") if k == "vi" else d.strftime("%B %-d, %Y")) if d else ""
        n = len(r[k]); cnt = ("%d thay đổi" % n) if k == "vi" else ("%d change%s" % (n, "" if n == 1 else "s"))
        head = "%s %s" % (h["next"], r["ver"]) if r["status"] == "next" else r["ver"]
        vt = ""
        if r.get("vt"):
            v = r["vt"]; vd = datetime.date.fromisoformat(v["date"])
            link = '<a href="https://www.virustotal.com/gui/file/%s">VirusTotal %s</a>' % (v["sha"], v["score"])
            short = v["sha"][:8] + "…" + v["sha"][-4:]
            vt = ('<p class="vt">Quét virus: %s, quét %s · SHA-256 <code>%s</code></p>' % (link, vd.strftime("%d/%m/%Y"), short)) if k == "vi" else \
                 ('<p class="vt">Virus scan: %s, scanned %s · SHA-256 <code>%s</code></p>' % (link, vd.strftime("%B %-d, %Y"), short))
        parts.append('<details class="relv" id="v%s"%s><summary><span class="ver">%s</span><span class="small">%s · %s</span></summary>%s<ul>%s</ul>%s</details>'
                     % (r["ver"].replace(".", ""), " open" if i == 0 else "", head, ds, cnt, ('<p class="rintro">%s</p>' % r["intro"][k]) if r.get("intro") else "", "".join("<li>%s</li>" % rlabel(x) for x in r[k]), vt))
    body = "".join(parts) + '<p><a class="btn" href="%s">%s</a></p>' % (S.DL, h["dl"])
    dates = [r["date"] for r in CLG.RELEASES if r["date"]]
    h.update(lang=k, date=max(dates), hub=True, read="", tldr="", toc=[], faq=[], sources=[], body=body, lead="")
    return h

SP = {
 "vi": dict(slug="ung-ho", title="Ủng hộ Tidymint", crumb="Ủng hộ dự án", h1="Ủng hộ Tidymint", alt="sponsor",
   desc="Dọn dẹp bằng Tidymint miễn phí. Ủng hộ là tự nguyện, không mở khoá thêm tính năng nào.",
   status=("Đã mở nhận ủng hộ", "Ủng hộ qua GitHub Sponsors, hằng tháng hoặc một lần, số tiền tuỳ bạn (từ 1 USD). Mục tiêu: 12 USD mỗi tháng, đủ trả tài khoản Apple Developer và tên miền mỗi năm."),
   sponsor="Ủng hộ trên GitHub",
   h_use="Tiền ủng hộ dùng vào đâu",
   use=["<b>Tài khoản Apple Developer, 99 USD mỗi năm.</b> Phí duy trì chữ ký: nhờ nó, mỗi bản mới được ký và Apple công chứng, tải về chỉ cần bấm Mở.",
        "<b>Phần còn lại</b> (nếu có) trả tên miền tidymint.app và thời gian làm bản mới."],
   h_top="3 cách giúp miễn phí, mỗi cách 30 giây",
   top=["<b>Gắn sao trên GitHub.</b> Số sao là thứ người ta xem đầu tiên ở một dự án có lõi mã nguồn mở.",
        "<b>Bấm thích trên AlternativeTo.</b> Lượt thích đưa Tidymint lên cao trong danh sách app miễn phí thay CleanMyMac.",
        "<b>Viết đánh giá trên MacUpdate.</b> Vài dòng thật lòng, khen hay chê đều được, giúp người sau biết app thế nào."],
   top_btn=["Gắn sao trên GitHub", "Thích trên AlternativeTo", "Đánh giá trên MacUpdate"],
   h_money="Ủng hộ bằng tiền",
   h_free="Cách giúp khác",
   free=["<b>Báo lỗi hoặc gợi ý.</b> Mở mục Issues trên GitHub, hoặc dùng mục Liên hệ ngay trong app.",
         "<b>Gửi cho người cần.</b> Một người bạn đang kêu máy đầy là đủ.",
         "<b>Gợi ý app cần dọn.</b> Mở mục Issues trên GitHub, ghi tên app và thư mục nó chiếm nhiều dung lượng. Tidymint sẽ đo trên máy thật rồi mới thêm vào."],
   h_promise="Tidymint cam kết",
   promise=["Không quảng cáo. Dọn dẹp miễn phí.",
            "Người ủng hộ và người không ủng hộ dùng cùng một app. Ủng hộ không kèm Tidymint Plus, Plus bán riêng.",
            "Mỗi năm công khai số tiền nhận được và đã chi vào đâu."],
   star="Gắn sao trên GitHub", issue="Báo lỗi trên GitHub"),
 "en": dict(slug="sponsor", title="Sponsor Tidymint", crumb="Sponsor", h1="Sponsor Tidymint", alt="ung-ho",
   desc="Cleaning with Tidymint is free and will stay free. Sponsoring is optional and unlocks nothing extra.",
   status=("Open for sponsorship", "Sponsor through GitHub Sponsors, monthly or once, any amount from $1. The goal is $12 a month, enough to cover the Apple Developer account and the domain each year."),
   sponsor="Sponsor on GitHub",
   h_use="Where the money goes",
   use=["<b>The Apple Developer account, $99 a year.</b> It keeps the signature going: each new version can be signed and notarized, so opening a download takes one click on Open.",
        "<b>Anything left over</b> pays for the tidymint.app domain and time spent on new versions."],
   h_top="Three free ways to help, 30 seconds each",
   top=["<b>Star it on GitHub.</b> Stars are the first thing people look at on a project with an open-source core.",
        "<b>Like it on AlternativeTo.</b> Likes move Tidymint up the list of free CleanMyMac alternatives.",
        "<b>Review it on MacUpdate.</b> A few honest lines, good or bad, tell the next person what to expect."],
   top_btn=["Star on GitHub", "Like on AlternativeTo", "Review on MacUpdate"],
   h_money="Sponsor the project",
   h_free="Other ways to help",
   free=["<b>Report a bug or suggest something.</b> Open an issue on GitHub, or use Contact inside the app.",
         "<b>Send it to someone who needs it.</b> One friend complaining about a full Mac is enough.",
         "<b>Suggest an app to clean.</b> Open an issue on GitHub with the app name and the folder that takes up space. Tidymint measures it on a real Mac before adding it."],
   h_promise="What Tidymint promises",
   promise=["No ads. Free to clean.",
            "Sponsors and non-sponsors use the same app. Sponsoring doesn't include Tidymint Plus, which is sold separately.",
            "Each year we publish what came in and where it went."],
   star="Star on GitHub", issue="Report a bug on GitHub"),
}
SPONSOR = "https://github.com/sponsors/HaiTrung-Workspace"
FREE_HELP = [("github_star", "https://github.com/HaiTrung-Workspace/tidymint"),
             ("alternativeto_like", "https://alternativeto.net/software/tidymint/about/"),
             ("macupdate_review", "https://tidymint.macupdate.com/")]
def sponsorpage(k):
    h = dict(SP[k]); ul = lambda xs: "<ul>%s</ul>" % "".join("<li>%s</li>" % x for x in xs)
    s1, s2 = h["status"]
    btns = "".join('<a class="btn %s" data-help="%s" href="%s" target="_blank" rel="noopener">%s</a>' % ("primary" if i == 0 else "ghost", key, url, h["top_btn"][i])
                   for i, (key, url) in enumerate(FREE_HELP))
    body = ('<div class="body"><h2 id="free" style="scroll-margin-top:90px">%s</h2>%s<p class="cta">%s</p>'
            '<h2>%s</h2><div class="tldr"><span class="k">%s</span><p>%s</p></div>'
            '<p class="cta"><a class="btn primary" href="%s">%s <span class="arr">→</span></a></p>'
            '<h2>%s</h2>%s<h2>%s</h2>%s<p class="cta"><a class="btn ghost" href="%s/issues">%s</a></p>'
            '<h2>%s</h2>%s</div>') % (h["h_top"], ul(h["top"]), btns, h["h_money"], s1, s2, SPONSOR, h["sponsor"], h["h_use"], ul(h["use"]), h["h_free"], ul(h["free"]), S.GH, h["issue"], h["h_promise"], ul(h["promise"]))
    h.update(lang=k, date="2026-10-30", hub=True, read="", tldr="", toc=[], faq=[], sources=[], body=body,
             lead='<p class="lead">%s</p>' % h["desc"])
    return h

# Terms of Tidymint Plus and the open-source licences (14/12/2026). The words live in tools/legal/ (terms-en.md,
# terms-vi.md, approved by the owner); the licence texts are copied as they are (LICENSE, libwebp COPYING and PATENTS).
LEGAL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "legal")
LG = {
 "vi": dict(seller=dict(slug="thong-tin-nguoi-ban", alt="seller", title="Thông tin người bán Tidymint", crumb="Thông tin người bán", date="2026-12-18",
                        desc="Ai làm chủ tidymint.app, ai nhận tiền khi bạn mua Tidymint Plus, gửi góp ý và khiếu nại ở đâu."),
            terms=dict(slug="dieu-khoan", alt="terms", title="Điều khoản sử dụng Tidymint Plus", crumb="Điều khoản", date="2026-12-14",
                       desc="Điều khoản khi mua và dùng Tidymint Plus: quyền dùng key, dùng thử, cập nhật, hoàn tiền trong 14 ngày."),
            lic=dict(slug="giay-phep", alt="licenses", title="Giấy phép mã nguồn mở của Tidymint", crumb="Giấy phép", date="2026-12-14",
                     h1="Giấy phép mã nguồn mở",
                     desc="Giấy phép MIT của lõi dọn dẹp và giấy phép của libwebp mà Mintdrop dùng.",
                     intro="Lõi dọn dẹp của Tidymint là mã nguồn mở theo giấy phép MIT. Mintdrop dùng libwebp 1.6.0 để chuyển ảnh sang WebP. libwebp là của dự án WebM, bản quyền 2010 Google Inc., chia sẻ theo giấy phép BSD 3 điều khoản kèm quyền sáng chế. Nguyên văn giấy phép (tiếng Anh) ở dưới.")),
 "en": dict(seller=dict(slug="seller", alt="thong-tin-nguoi-ban", title="Tidymint Seller Info", crumb="Seller info", date="2026-12-18",
                        desc="Who runs tidymint.app, who takes your payment for Tidymint Plus, and where to send questions or complaints."),
            terms=dict(slug="terms", alt="dieu-khoan", title="Tidymint Plus Terms", crumb="Terms", date="2026-12-14",
                       desc="The terms for buying and using Tidymint Plus: your key, the trial, updates, and the 14-day refund."),
            lic=dict(slug="licenses", alt="giay-phep", title="Tidymint Open-Source Licences", crumb="Licences", date="2026-12-14",
                     h1="Open-source licences",
                     desc="The MIT License of the cleaning core, and the licence of libwebp, which Mintdrop uses.",
                     intro="Tidymint's cleaning core is open source under the MIT License. To convert images to WebP, Mintdrop uses libwebp 1.6.0 from the WebM Project, copyright 2010 Google Inc., shared under the BSD 3-clause licence with an additional patent grant. The full texts follow.")),
}
def legal_links(s):
    """Bare addresses in the approved words become links; the words themselves stay as written."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\b([\w.+-]+@[\w-]+\.[\w.]+\w)", r'<a href="mailto:\1">\1</a>', s)
    site = lambda m: '<a href="https://%s%s">%s</a>' % (m.group(1), "/" if m.group(1).startswith("tidymint.app/") else "", m.group(1))
    return re.sub(r"(?<![\w/@.])((?:tidymint\.app|polar\.sh)(?:/[\w/-]*[\w-])?)", site, s)
def termspage(k, which="terms"):
    """Terms (tools/legal/terms-*.md) and the seller info page (seller-*.md, 18/12/2026): same approved-words format."""
    h = dict(LG[k][which]); lines = [x.rstrip() for x in open(os.path.join(LEGAL_DIR, "%s-%s.md" % (which, k)), encoding="utf-8")]
    lines = [x for x in lines if x.strip()]
    title = lines[0].strip("*"); updated = lines[1]
    out, ul = [], []
    def flush():
        if ul: out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % x for x in ul)); ul.clear()
    for x in lines[2:]:
        m = re.fullmatch(r"\*\*(\d+)\. (.+)\*\*", x)
        if m: flush(); out.append('<h2 id="s%s" style="scroll-margin-top:90px">%s</h2>' % (m.group(1), html.escape(m.group(2))))   # the page numbers each h2 itself
        elif x.startswith("- "): ul.append(legal_links(x[2:]))
        else: flush(); out.append("<p>%s</p>" % legal_links(x))
    flush()
    h.update(lang=k, h1=title, hub=True, read="", tldr="", toc=[], faq=[], sources=[], body='<div class="body">%s</div>' % "".join(out),
             lead='<p class="lead">%s</p>' % html.escape(updated))
    return h
def licensespage(k):
    h = dict(LG[k]["lic"]); root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    texts = [("Tidymint (MIT License)", os.path.join(root, "LICENSE")),
             ("libwebp 1.6.0: COPYING", os.path.join(LEGAL_DIR, "libwebp-COPYING")),
             ("libwebp 1.6.0: PATENTS", os.path.join(LEGAL_DIR, "libwebp-PATENTS"))]
    body = "".join('<h2>%s</h2><pre style="white-space:pre-wrap;font-size:13px;line-height:1.5">%s</pre>' % (html.escape(n), html.escape(open(p, encoding="utf-8").read().strip()))
                   for n, p in texts)
    h.update(lang=k, hub=True, read="", tldr="", toc=[], faq=[], sources=[], body='<div class="body">%s</div>' % body,
             lead='<p class="lead">%s</p>' % html.escape(h["intro"]))
    return h

if __name__ == "__main__":
    for k in ("vi", "en"):
        for h in (termspage(k), licensespage(k), termspage(k, "seller")):
            out = os.path.join(ROOT, "docs", "vi" if k == "vi" else "", h["slug"], "index.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w").write(stamp(guide(h), out, ROOT)); print("wrote", os.path.relpath(out, ROOT))
    for k in ("vi", "en"):
        h = sponsorpage(k)
        out = os.path.join(ROOT, "docs", "vi" if k == "vi" else "", h["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w").write(stamp(guide(h), out, ROOT)); print("wrote", os.path.relpath(out, ROOT))
    for k in ("vi", "en"):
        h = changelogpage(k)
        out = os.path.join(ROOT, "docs", "vi" if k == "vi" else "", h["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w").write(stamp(guide(h), out, ROOT)); print("wrote", os.path.relpath(out, ROOT))
    for k in ("vi", "en"):
        h = hubpage(k)
        out = os.path.join(ROOT, "docs", "vi" if k == "vi" else "", h["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w").write(stamp(guide(h), out, ROOT)); print("wrote", os.path.relpath(out, ROOT))
    for g in C.GUIDES:
        out = os.path.join(ROOT, "docs", "vi" if g["lang"] == "vi" else "", g["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        page = stamp(guide(g), out, ROOT)
        # Guard: blocks that must appear once per page. A second copy has slipped in before (manual vs Tidymint box).
        for mark, name in (('<div class="mvt">', "manual vs Tidymint box"), ('<div class="mqs">', "slogan strip"), ('<img class="bico"', "download box")):
            if page.count(mark) > 1:
                sys.exit("STOP: %s appears %d times on %s" % (name, page.count(mark), os.path.relpath(out, ROOT)))
        open(out, "w").write(page)
        print("wrote", os.path.relpath(out, ROOT))
    open(os.path.join(ROOT, "docs", "sitemap.xml"), "w").write(sitemap(C.GUIDES))
    if S.SALE and len(SALE_USED) != len(SALE_TEXT):
        sys.exit("STOP: sale price sentence not found in any guide: %s" % [o for o, _ in SALE_TEXT if o not in SALE_USED])
    print("wrote docs/sitemap.xml")
