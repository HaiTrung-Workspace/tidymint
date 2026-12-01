#!/usr/bin/env python3
"""Generate docs/index.html (English) and docs/vi/index.html (Vietnamese) from one template.
Run from the repository root: python3 tools/site.py"""
import json, os, html
from stamp import stamp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = "https://github.com/HaiTrung-Workspace/tidymint"
DL = GH + "/releases/latest/download/Tidymint.zip"
GA_ID = "G-19HEJDJPN3"
# Web icons: Lucide (ISC), paired one-to-one with the app's SF Symbols. Table: assets/icons/icons_pairs.py (project docs).
SHOT_H = {"mintdrop.jpg": 891, "mintclip.jpg": 1050}  # screenshots whose height differs from 1079 (window 1210x790 on a 40 pt backdrop margin, saved 1600 wide)
ICONS = {'smart': '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/><path d="M20 3v4"/><path d="M22 5h-4"/><path d="M4 17v2"/><path d="M5 18H3"/>', 'byapp': '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>', 'apps': '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"/><path d="M12 22V12"/><path d="m3.3 7 7.703 4.734a2 2 0 0 0 1.994 0L20.7 7"/><path d="m7.5 4.27 9 5.15"/>', 'lens': '<path d="M21 12c.552 0 1.005-.449.95-.998a10 10 0 0 0-8.953-8.951c-.55-.055-.998.398-.998.95v8a1 1 0 0 0 1 1z"/><path d="M21.21 15.89A10 10 0 1 1 8 2.83"/>', 'large': '<circle cx="12" cy="5" r="3"/><path d="M6.5 8a2 2 0 0 0-1.905 1.46L2.1 18.5A2 2 0 0 0 4 21h16a2 2 0 0 0 1.925-2.54L19.4 9.5A2 2 0 0 0 17.48 8Z"/>', 'dupes': '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>', 'undo': '<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5a5.5 5.5 0 0 1-5.5 5.5H11"/>', 'startup': '<path d="M12 2v10"/><path d="M18.4 6.6a9 9 0 1 1-12.77.04"/>', 'menubar': '<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>', 'source': '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>', 'privacy': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>', 'changelog': '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l4 2"/>', 'listed': '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>', 'free': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>', 'ai': '<rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9" rx="1"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>', 'dev': '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>', 'video': '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M7 3v18"/><path d="M3 7.5h4"/><path d="M3 12h18"/><path d="M3 16.5h4"/><path d="M17 3v18"/><path d="M17 7.5h4"/><path d="M17 16.5h4"/>', 'unknown': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>', 'bug': '<circle cx="12" cy="12" r="10"/><line x1="12" x2="12" y1="8" y2="12"/><line x1="12" x2="12.01" y1="16" y2="16"/>', 'check': '<path d="M20 6 9 17l-5-5"/>', 'languages': '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>', 'office': '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>', 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'}
ICONS["leaf"] = '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>'
ICONS["tiling"] = '<rect width="7" height="18" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/>'
ICONS["shelf"] = '<polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>'
ICONS["clip"] = '<path d="m16 6-8.414 8.586a2 2 0 0 0 2.829 2.829l8.414-8.586a4 4 0 1 0-5.657-5.657l-8.379 8.551a6 6 0 1 0 8.485 8.485l8.379-8.551"/>'  # Lucide paperclip (Mintclip)
ICONS["menubar"] = '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/>'
ICONS["download"] = '<path d="M12 15V3"/><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/>'  # Lucide download
# Two rows: row 1 = the most recognised lists (16/11/2026). Add a name only once its listing is live.
LISTED_LINKS = [[("awesome-mac", "https://github.com/jaywcjlove/awesome-mac"), ("AlternativeTo", "https://alternativeto.net/software/tidymint/about/"),
                 ("MacUpdate", "https://tidymint.macupdate.com/"), ("SaaSHub", "https://www.saashub.com/tidymint"), ("MacPip", "https://macpip.com/apps/tidymint")],
                [("MacNative", "https://macnative.io/apps/tidymint"), ("OpenMacApps", "https://openmacapps.com/apps/tidymint/"),
                 ("Open Source Alternatives", "https://www.opensourcealternatives.to/item/tidymint"), ("JustMacApps", "https://justmacapps.com/apps/tidymint"),
                 ("awesome-swift-macos-apps", "https://github.com/jaywcjlove/awesome-swift-macos-apps")]]
def icon(k, size=22):
    return '<svg viewBox="0 0 24 24" width="%d" height="%d" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (size, size, ICONS[k])
ENDPOINT = "https://script.google.com/macros/s/AKfycbz07aYQ8kI0u0OV842dt-LxeN5TedqfOzNvhmuVAPmgXdcIGtpzI-GNwLE_kiUMiGDKag/exec"
# Brand accounts. Logos: Simple Icons (CC0), LinkedIn from Lucide (ISC), drawn filled.
SOCIAL = [("github", GH, "GitHub"),
          ("facebook", "https://www.facebook.com/tidymintapp", "Facebook"),
          ("x", "https://x.com/tidymintapp", "X"),
          ("instagram", "https://www.instagram.com/tidymint.app/", "Instagram"),
          ("linkedin", "https://www.linkedin.com/company/tidymint/", "LinkedIn")]
SOCIAL_SVG = {'github': '<path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/>', 'facebook': '<path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/>', 'x': '<path d="M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"/>', 'instagram': '<path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/>', 'linkedin': '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>'}
def social(follow):
    return '<div class="soc" aria-label="%s">%s</div>' % (follow, "".join(
        '<a href="%s" target="_blank" rel="me noopener" aria-label="%s" title="%s"><svg viewBox="0 0 24 24" width="17" height="17" fill="currentColor" aria-hidden="true">%s</svg></a>' % (u, n, n, SOCIAL_SVG[k]) for k, u, n in SOCIAL))
def head_icons(root):
    return ('<link rel="icon" href="%sfavicon.ico" sizes="32x32">\n<link rel="icon" href="%sfavicon.svg" type="image/svg+xml">\n'
            '<link rel="apple-touch-icon" href="%sapple-touch-icon.png">\n<link rel="manifest" href="%ssite.webmanifest">\n<meta name="theme-color" content="#030c09">') % (root, root, root, root)
# Lists that include Tidymint, shown in the 'Listed in' trust card. Add a name only once its listing is live.
BADGES = [
    '<a class="bdg"@T@ href="https://macpip.com/apps/tidymint?ref=badge"><img src="{img}badge-macpip.svg" alt="#1 of the day on MacPip, Nov 6, 2026" width="138" height="44" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://alternativeto.net/software/tidymint/about/?utm_source=badge&amp;utm_medium=referral" target="_blank" rel="noopener"><img src="{img}badge-alternativeto.svg" alt="Tidymint | AlternativeTo" width="244" height="83" decoding="async"></a>',
    '<a class="bdg sh"@T@ href="https://github.com/jaywcjlove/awesome-mac" target="_blank" rel="noopener"><img src="{img}badge-awesome.svg" alt="Mentioned in awesome-mac" width="110" height="20" decoding="async"></a>',
    '<a class="bdg chip"@T@ href="https://tidymint.macupdate.com/" target="_blank" rel="noopener"><span>Listed on</span>MacUpdate</a>',
    '<a class="bdg sh"@T@ href="https://www.opensourcealternatives.to" target="_blank" rel="noopener"><img src="{img}badge-osa.svg" alt="As seen on Open Source Alternatives" width="270" height="20" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://macnative.io/apps/tidymint?utm_source=macnative-badge&amp;utm_medium=referral" target="_blank" rel="noopener"><img src="https://macnative.io/badge?kind=listed&amp;theme=dark&amp;slug=tidymint&amp;small=1" alt="Listed on MacNative" width="168" height="44" loading="lazy"></a>',
    '<a class="bdg"@T@ href="https://www.saashub.com/tidymint" target="_blank" rel="noopener"><img src="{img}badge-saashub.png" alt="Approved on SaaSHub" width="132" height="44" decoding="async"></a>',
    '<a class="bdg sh"@T@ href="https://openmacapps.com/apps/tidymint/" target="_blank" rel="noopener"><img src="{img}badge-openmacapps.svg" alt="Listed on OpenMacApps" width="171" height="20" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://justmacapps.com/apps/tidymint" data-justmacapps="ec66c372-c4f8-4d19-a44c-58a1f38c7def" target="_blank" rel="noopener"><img src="{img}badge-justmacapps.svg" alt="Listed on JustMacApps" width="189" height="44" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://megalaun.ch/" target="_blank" rel="noopener"><img src="{img}badge-megalaunch.svg" alt="Featured on MegaLaunch" width="171" height="44" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://toolindex.net/?ref=badge" target="_blank" rel="nofollow noopener"><img src="{img}badge-toolindex.svg" alt="Listed on Tool Index" width="163" height="44" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://postyourstartup.com/startup/tidymint?ref=badge" target="_blank" rel="noopener"><img src="{img}badge-postyourstartup.svg" alt="Featured on PostYourStartup" width="170" height="44" decoding="async"></a>',
    '<a class="bdg"@T@ href="https://saasearch.io/product/tidymint?utm_source=badge&amp;utm_medium=referral&amp;utm_campaign=verified_badge&amp;ref=saasearch" target="_blank" rel="noopener"><img src="{img}badge-saasearch.png" alt="Verified on SaaSearch" width="224" height="44" decoding="async"></a>',
    '<a class="bdg sh"@T@ href="https://github.com/jaywcjlove/awesome-swift-macos-apps" target="_blank" rel="noopener"><img src="{img}badge-awesome-flat.svg" alt="Mentioned in awesome-swift-macos-apps" width="110" height="20" decoding="async"></a>',
]
LISTED = '<span class="lst">' + '<span class="sep"> · </span>'.join('<span class="r">%s</span>' % ' · '.join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, n) for n, u in row) for row in LISTED_LINKS) + '</span>'
ORG = {"@context":"https://schema.org","@type":"Organization","name":"Tidymint","url":"https://tidymint.app/","logo":"https://tidymint.app/icon-512.png","sameAs":[u for _, u, _ in SOCIAL]}
BASE_CSS = open(os.path.join(ROOT, "tools", "site.css")).read()
EXTRA_CSS = """
.topnav{position:sticky;top:0;z-index:10;background:#030c09e6;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid #ffffff12}
nav{display:flex;align-items:center;justify-content:space-between;padding:12px 0}
.navr{display:flex;align-items:center;gap:22px}
.lang{display:inline-flex;border:1px solid #ffffff33;border-radius:8px;padding:2px;gap:2px;font-size:13px;font-weight:600}
.lang a{padding:3px 9px;border-radius:6px;color:var(--sub)}.lang a:hover{text-decoration:none;color:var(--text)}.lang a.on{background:#ffffff26;color:var(--text)}
.navcta{padding:7px 14px;font-size:14px}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.vs .col{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px}
.vs .col.good{border-color:#2fd39f66;background:linear-gradient(160deg,#145c4766,#10302780)}
.vs h3{margin:0 0 12px;font-size:20px}.vs ul{list-style:none;padding:0;margin:0}.vs li{padding:8px 0 8px 30px;position:relative;color:var(--sub);border-top:1px solid var(--line)}
.vs li:before{position:absolute;left:4px;top:8px;font-weight:700}.vs .bad li:before{content:"✕";color:#ff7a7a}.vs .good li:before{content:"✓";color:var(--leaf)}
.tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--leaf);margin-bottom:8px}
.def{display:grid;grid-template-columns:1.2fr 1fr;gap:36px;align-items:center}
.def p{color:var(--sub)}.def ul{color:var(--sub);padding-left:20px}
.how{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:stretch;gap:12px;counter-reset:h}.how .arr{flex:none;width:36px;height:36px;background:none;border:0;color:var(--leaf);opacity:.75;display:flex;align-items:center;justify-content:center;justify-self:center;align-self:center}.how .arr svg{width:20px;height:20px}
.card .hd{display:flex;align-items:center;gap:12px;margin-bottom:10px}.card .hd b{margin:0;font-size:17px}
.how .card{counter-increment:h}.how .hd{display:block;margin-bottom:4px}.how .n{display:block;font-size:34px;font-weight:800;line-height:1;color:#2fd39f44;margin-bottom:6px;letter-spacing:-1px}.how .n:before{content:"0" counter(h)}.how .hd b{font-size:18px}
.ico{flex:none;display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:10px;color:var(--leaf);background:#2fd39f14;border:1px solid #2fd39f33}.ico svg{display:block}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:0 18px;margin-bottom:10px}
summary{cursor:pointer;padding:16px 0;font-weight:600;list-style:none}summary::-webkit-details-marker{display:none}summary:after{content:"+";float:right;color:var(--leaf);font-size:20px;line-height:1}details[open] summary:after{content:"−"}details:not([class])>summary{display:flex;align-items:center;gap:12px}details:not([class])>summary:after{flex:none;margin-left:auto}
details p{color:var(--sub);margin:0 0 16px}
.ins{display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:start}.tl{list-style:none;margin:0;padding:0;position:relative}.tl:before{content:"";position:absolute;left:19px;top:20px;bottom:20px;width:2px;background:var(--line)}.tl li{position:relative;padding:0 0 28px 60px;color:var(--sub)}.tl li:last-child{padding-bottom:0}.tl .n{position:absolute;left:4px;top:0;width:32px;height:32px;border-radius:50%;background:var(--mint2);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}.tl h3{margin:4px 0 4px;font-size:18px;color:var(--text)}.tl p{margin:0}.tl b{color:var(--text)}.opt{font-size:13px;color:var(--sub);border:1px solid var(--line);border-radius:999px;padding:1px 8px;margin-left:8px;font-weight:500;vertical-align:middle}
.steps{counter-reset:s;list-style:none;padding:0;margin:0 0 20px}.steps li{counter-increment:s;position:relative;padding:14px 16px 14px 58px;margin-bottom:10px;background:var(--card);border:1px solid var(--line);border-radius:12px;color:var(--sub)}.steps li b{color:var(--text)}.steps li:before{content:counter(s);position:absolute;left:16px;top:14px;width:28px;height:28px;border-radius:50%;background:var(--mint2);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.note{background:#ffb02014;border:1px solid #ffb02055;border-radius:12px;padding:14px 16px;color:var(--sub);font-size:15px;margin-bottom:20px}
.fcols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:24px;padding:36px 0 20px;border-top:1px solid var(--line)}
.fcols h3{margin:0 0 10px;font-size:14px;color:var(--text)}.fcols .brand{display:flex;align-items:center;gap:10px;padding:0;font-size:18px;color:var(--text)}.fcols .brand:hover{text-decoration:none}.fcols a{display:block;color:var(--sub);font-size:14px;padding:3px 0}.fcols p{color:var(--sub);font-size:14px;margin:8px 0 0}
footer{border-top:0;padding:0 0 28px}
.soc{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.fcols .soc a{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;padding:0;border-radius:50%;border:1px solid #ffffff26;color:var(--sub)}
@media (hover:hover){.fcols .soc a:hover{color:var(--leaf);border-color:#2fd39faa;background-color:#ffffff0d;text-decoration:none}}
@media (max-width:820px){.def,.fcols{grid-template-columns:1fr}.ins{grid-template-columns:1fr;gap:24px}.grid{grid-template-columns:repeat(3,1fr);gap:10px}.grid.uses{grid-template-columns:1fr 1fr}.grid .card{padding:14px}.grid .card span{font-size:14px}.grid .card .hd b{font-size:15px}.vs{gap:12px}.vs .col{padding:18px}.vs h3{font-size:18px}.how{gap:8px}.how .arr{width:26px;height:26px}.how .arr svg{width:14px;height:14px}.how .card{padding:16px}.how .card>span{font-size:14px}.how .n{font-size:30px}.navcta{display:none}}
@media (max-width:600px){.vs,.how,.grid,.grid.uses{grid-template-columns:1fr}.how .arr svg{transform:rotate(90deg)}#how,#cach-dung{text-align:center}.how{justify-items:center}.how .card{text-align:center;width:100%;max-width:260px;padding:18px 20px}.how .card .hd{margin-bottom:4px}.how .card>span{text-wrap:balance;display:block}.how .arr{width:30px;height:30px}.how .arr svg{width:16px;height:16px}#features .grid,#tinh-nang .grid{gap:0;border-top:1px solid var(--line)}#features .grid .card,#tinh-nang .grid .card{display:grid;grid-template-columns:36px 1fr;column-gap:12px;row-gap:2px;background:none;border:0;border-bottom:1px solid var(--line);border-radius:0;padding:12px 0}#features .grid .card .hd,#tinh-nang .grid .card .hd{display:contents}#features .grid .card .ico,#tinh-nang .grid .card .ico{width:36px;height:36px;grid-row:1/3;align-self:center}#features .grid .card .hd b,#tinh-nang .grid .card .hd b{align-self:center;font-size:15px}#features .grid .card>span,#tinh-nang .grid .card>span{grid-column:2;font-size:13.5px;line-height:1.4}}

/* Hover only on things that can be clicked. Nothing moves its box on hover (moving boxes made the
   pointer slip off the edge and flicker); feedback is a glow ring, border and background change. */
.btn,.topbar a,.lang a,details,nav .links a,.fcols a{transition:box-shadow .18s ease,border-color .18s ease,background-color .18s ease,color .18s ease}
.btn:hover{filter:none}
@media (hover:hover){
 .btn.primary:hover{box-shadow:0 0 0 3px #2fd39f40,0 10px 26px #0f8f6866}
 .btn.ghost:hover{border-color:#2fd39faa;background-color:#ffffff0d}
 .topbar a:hover{border-color:#2fd39faa;background-color:#ffffff0d;box-shadow:0 0 0 3px #2fd39f26}
 details:hover{border-color:#2fd39f66}
 nav .links a:hover{color:var(--text);text-decoration:none}.fcols a:hover{color:var(--text);text-decoration:underline;text-underline-offset:3px}
footer span a{color:var(--leaf);text-decoration:underline;text-decoration-color:#ffffff40;text-underline-offset:3px}footer span a:hover{text-decoration-color:var(--leaf)}
 .lang a:hover{background-color:#ffffff14}
 .up:hover{border-color:#2fd39f;box-shadow:0 14px 36px #0f8f6866}
}
.btn:active,.topbar a:active{filter:brightness(.92)}
.arr{display:inline-block;transition:transform .18s ease}a:hover .arr{transform:translateY(3px)}a:hover .arr.r{transform:translateX(4px)}
.topbar{text-align:center;padding:8px 0 28px}
.topbar a{display:inline-flex;align-items:center;gap:8px;padding:10px 20px;border-radius:999px;border:1px solid #ffffff33;color:var(--text);font-size:14px;font-weight:600}
.topbar a:hover{text-decoration:none}
.up{position:fixed;left:50%;bottom:22px;transform:translate(-50%,90px);opacity:0;pointer-events:none;z-index:20;display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;padding:0;border-radius:50%;border:1px solid #2fd39f66;background:#0b2620f2;color:var(--text);font-family:inherit;font-size:18px;font-weight:600;box-shadow:0 12px 30px #0008;cursor:pointer;transition:transform .25s ease,opacity .25s ease,box-shadow .18s ease,border-color .18s ease}
.up.show{transform:translate(-50%,0);opacity:1;pointer-events:auto}
.up.show:active{transform:translate(-50%,0) scale(.98)}
summary{user-select:none}
.ck{position:fixed;left:16px;bottom:16px;z-index:30;max-width:380px;background:#0b2620f7;border:1px solid #2fd39f55;border-radius:14px;padding:14px 16px;box-shadow:0 12px 30px #0009;font-size:14px;color:var(--sub);display:none}
.ck.show{display:block}.ck p{margin:0 0 10px}.ck .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.ck button{font:600 14px/1 inherit;font-family:inherit;padding:9px 16px;border-radius:999px;cursor:pointer;border:1px solid #ffffff33;background:transparent;color:var(--text)}
.ck button.yes{background:linear-gradient(90deg,var(--mint),var(--mint2));border:0;color:#fff}
.linkbtn{background:none;border:0;padding:0;color:var(--sub);font:inherit;cursor:pointer;text-decoration:underline}
@media (max-width:820px){.ck{left:12px;right:12px;max-width:none}}
.topnav nav{clip-path:none;box-shadow:none;background:transparent;position:static}
.mbtn{display:none;background:none;border:1px solid #ffffff33;border-radius:8px;color:var(--text);font:600 18px/1 inherit;font-family:inherit;width:38px;height:34px;cursor:pointer;align-items:center;justify-content:center}
@media (max-width:820px){.mbtn{display:inline-flex}.navr{gap:10px}
 .topnav.open nav .links{display:flex;flex-direction:column;gap:0;position:absolute;top:100%;left:0;right:0;background:#030c09;padding:6px 20px 14px;z-index:30;border-bottom:1px solid #ffffff1a;box-shadow:0 18px 30px #0008}
 .topnav.open nav .links a{padding:13px 0;border-bottom:1px solid #ffffff12;color:var(--text);font-size:16px}.topnav.open nav .links a:last-child{border-bottom:0}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

HOME_CSS = """
.fpv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;max-width:900px;margin:0 auto}
.fpv .col{display:flex;flex-direction:column;padding:28px;border:1px solid var(--line);border-radius:20px;background:var(--card)}
.fpv .col.pl{border-color:#2fd39f88;background:linear-gradient(160deg,#0f3d30,#08201a)}
.fpv h3{margin:0;font-size:20px}
.fpv .amt{margin:10px 0 0;font-size:40px;font-weight:700;line-height:1.15;letter-spacing:-.02em;white-space:nowrap}
.fpv .amt-note{margin:4px 0 16px;color:var(--sub);font-size:14px}
.fpv .pts{list-style:none;margin:0 0 22px;padding:0}
.fpv .pts li{display:flex;gap:10px;align-items:flex-start;padding:5px 0}
.fpv .pts svg{flex:none;color:var(--leaf);margin-top:5px}
.fpv .btn{margin-top:auto;height:56px;padding-top:0;padding-bottom:0;align-items:center;justify-content:center;white-space:nowrap}
.sechead h2 .mt{color:var(--leaf)}
.plus-more{font-weight:600;white-space:nowrap}
@media (max-width:820px){.fpv{grid-template-columns:minmax(0,1fr);gap:14px}.fpv .col{padding:22px 20px}}
/* Homepage long-form layout (10/2026). Homepage only: guides use EXTRA_CSS. */
.hero{padding:72px 0 8px}
.hero .eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:var(--leaf);background:#2fd39f14;border:1px solid #2fd39f40;border-radius:999px;padding:5px 12px;margin-bottom:22px}
.hero .eyebrow i{width:7px;height:7px;border-radius:50%;background:var(--leaf);box-shadow:0 0 10px var(--leaf)}
.hero h1{font-size:clamp(38px,6.4vw,72px)}
.btn.lg{padding:16px 30px;font-size:17px}
.micro{margin-top:14px;font-size:13px;color:var(--sub)}.dlc{color:var(--mint,#5ff0c0);font-weight:600;white-space:nowrap}.dlc svg{vertical-align:-2px;margin-right:4px}
.trust{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:44px auto 0;max-width:1040px}
.trust div{display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;padding:16px 10px;border-radius:14px;background:#ffffff06;border:1px solid var(--line);font-size:14px;color:var(--sub)}
.trust b{color:var(--text);font-size:15px}
.trust .ico{width:38px;height:38px}
.trust.n6{grid-template-columns:repeat(3,1fr);max-width:860px}
.trust .lst a{white-space:nowrap;color:var(--leaf);text-decoration:underline;text-decoration-color:#ffffff40;text-underline-offset:3px}.trust .lst a:hover{text-decoration-color:var(--leaf)}
.trust.n5{grid-template-columns:repeat(4,1fr);max-width:1040px}.trust.n6{grid-template-columns:repeat(5,1fr);max-width:1040px}
.trust>div.lstc{grid-column:1/-1;flex-direction:row;flex-wrap:wrap;justify-content:center;gap:10px 12px;padding:22px 20px 20px}.trust>div.lstc .ico{width:30px;height:30px}.trust>div.lstc b{margin-right:4px}.trust>div.lstc .lst{flex-basis:100%;min-width:0;white-space:normal;line-height:1.9;text-wrap:balance}.trust>div.lstc .lst .r{display:block}.trust>div.lstc .lst .sep{display:none}
.shot{position:relative}
.shot:before{content:"";position:absolute;inset:8% 10% -4%;background:radial-gradient(closest-side,#2fd39f55,transparent);filter:blur(40px);z-index:-1}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.stat{padding:26px 24px;border-radius:18px;background:linear-gradient(160deg,#145c4740,#0c231c99);border:1px solid var(--line)}
.stat .big{display:block;font-size:clamp(34px,4.5vw,48px);font-weight:800;letter-spacing:-.02em;line-height:1;background:linear-gradient(90deg,var(--leaf),var(--mint));-webkit-background-clip:text;background-clip:text;color:transparent;margin-bottom:10px}
.stat b{display:block;margin-bottom:4px}@media (min-width:821px){.pain{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start}.stats .pain .q{display:flex;flex-direction:column;justify-content:center}}.pain .q{display:block;font-size:17px;font-style:italic;color:var(--text);line-height:1.45;padding-bottom:14px;margin-bottom:14px;border-bottom:1px solid var(--line)}.pain b{color:var(--leaf);font-size:18px}.stat span{color:var(--sub);font-size:15px}
.sechead{text-align:center;max-width:720px;margin:0 auto 48px}.sechead .lead{margin:0 auto}
/* Mintbar's row: the real menu bar before, after and with a group open */
.bars figure{position:relative;margin:0 0 18px}.bars figure:last-child{margin:0}
.bars figcaption{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--sub);margin:0 0 8px}
.bars .after figcaption{color:var(--leaf)}
.bars img{display:block;border-radius:12px;box-shadow:0 20px 50px #0008}
/* on a phone only the right two thirds, where the icons are, so they stay readable */
@media (max-width:600px){.bars img{aspect-ratio:600/60;object-fit:cover;object-position:right}.bars .fan img{aspect-ratio:600/250}}
.fx{display:grid;grid-template-columns:1fr 1.25fr;gap:56px;align-items:center;padding:44px 0;border-top:1px solid #ffffff0d}
.fx:first-of-type{border-top:0}
.fx.flip .fx-t{order:2}
.fx .ico{width:46px;height:46px;border-radius:12px;margin-bottom:16px}
.fx h3{font-size:clamp(24px,2.8vw,32px);line-height:1.15;letter-spacing:-.01em;margin:0 0 12px}
.fx p{color:var(--sub);margin:0 0 16px;font-size:17px}
.fx ul{list-style:none;padding:0;margin:0 0 18px}.fx li{display:flex;gap:10px;align-items:flex-start;color:var(--sub);padding:5px 0}.fx li svg{flex:none;margin-top:4px;color:var(--leaf)}
.fx .more{font-weight:600;font-size:15px}
.fx .fine{font-size:14px;margin:0 0 12px;opacity:.85}
.grid.disk .card .more,.grid.disk .card a{display:block;margin-top:8px;font-weight:600;font-size:14px}
.grid.uses a.card{text-decoration:none;color:inherit}.grid.uses.areas{grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}.grid.uses.areas .card{padding:18px}.grid.uses.areas .hd{flex-direction:column;align-items:flex-start;gap:10px}@media (max-width:1000px){.grid.uses.areas{grid-template-columns:repeat(3,1fr)}}@media (max-width:820px){.grid.uses.areas{grid-template-columns:1fr 1fr}}@media (max-width:600px){.grid.uses.areas{grid-template-columns:1fr}}
.endcard .cta .btn{white-space:nowrap}
.endcard .cta{display:grid;grid-template-columns:150px minmax(0,1fr);gap:10px}.endcard .cta .ghost{order:-1}.endcard form{display:grid;grid-template-columns:minmax(0,1fr) 150px;gap:10px}.endcard .cta .btn,.endcard form .btn{width:100%;justify-content:center;padding:0 12px}.endcard input{width:100%}
.fx-i{position:relative}
.fx-i img{width:100%;height:auto;border-radius:16px;border:1px solid var(--line);box-shadow:0 30px 70px #000a}
.fx-i:before{content:"";position:absolute;inset:10%;background:radial-gradient(closest-side,#2fd39f40,transparent);filter:blur(36px);z-index:-1}
.strip.two{grid-template-columns:repeat(2,1fr);margin-top:12px}.striph{margin:28px 0 12px;font-size:15px;color:var(--mut,inherit);opacity:.8}.strip a{white-space:nowrap}
.strip{display:grid;grid-template-columns:repeat(3,1fr);margin-top:28px;background:var(--card);border:1px solid var(--line);border-radius:14px}
.strip div{display:flex;gap:12px;align-items:flex-start;padding:16px 18px;border-left:1px solid var(--line)}.strip div:first-child{border-left:0}
.strip p{margin:0}.strip .ico{width:36px;height:36px}.strip b{display:block;color:var(--text);font-size:15px;margin-bottom:2px}.strip p span{display:block;color:var(--sub);font-size:14px;line-height:1.45}
.band{position:relative;overflow:hidden;text-align:center;padding:56px 28px;border-radius:24px;background:radial-gradient(700px 300px at 50% 0%,#2fd39f33,transparent),linear-gradient(160deg,#0f3d30,#08201a);border:1px solid #2fd39f40}
.band img{width:72px;height:72px;margin-bottom:14px}
.band h2{font-size:clamp(28px,3.8vw,44px)}.band p{color:var(--sub);max-width:560px;margin:0 auto 26px}
.endcard{display:grid;grid-template-columns:minmax(0,1fr) 1px minmax(0,1fr);grid-template-rows:repeat(4,auto);column-gap:56px;text-align:left;padding:48px 56px}
.endcard .col{display:grid;grid-row:1/5;grid-template-rows:subgrid;align-items:start}
.endcard .sep{grid-row:1/5;background:#2fd39f33}
.endcard .ttl{display:flex;align-items:center;align-self:center;gap:14px;margin:0 0 12px}
.endcard .ttl img{width:48px;height:48px;margin:0}
.endcard h2{font-size:clamp(26px,3vw,34px);line-height:1.15;margin:0}
.endcard p{margin:0 0 24px;max-width:none}
.dlhint{margin:10px 0 0;font-size:14px;line-height:1.5;color:var(--sub)}.dlhint a{color:inherit;text-decoration:underline}.endcard .cta,.endcard form{display:grid;gap:10px;align-items:center;margin:0}
.endcard .btn.lg,.endcard form .btn,.endcard input{height:56px;box-sizing:border-box}
.endcard form{flex-wrap:nowrap}
.endcard form .btn{padding:0 26px}
.endcard input{flex:1;min-width:0;padding:0 18px;border-radius:999px;border:1px solid #ffffff33;background:#00000040;color:var(--text);font-size:16px}
.endcard .endnote{margin-top:14px}.endcard .endnote .small{margin:0;font-size:14px}.endcard #msg{font-size:15px}.endcard #msg:not(:empty){margin:0 0 8px}
@media (max-width:1000px){.endcard{grid-template-columns:minmax(0,1fr);grid-template-rows:none;padding:40px 44px}.endcard .col{display:block;grid-row:auto}.endcard .sep{grid-row:auto;height:1px;margin:32px 0}.endcard .ttl{min-height:0}}
@media (max-width:820px){.endcard{grid-template-columns:minmax(0,1fr);grid-template-rows:none;padding:36px 22px}.endcard .col{display:block;grid-row:auto}.endcard .sep{grid-row:auto;height:1px;margin:32px 0}.endcard .ttl{min-height:0}.endcard .cta{display:grid;grid-template-columns:112px minmax(0,1fr);gap:10px}.endcard form{display:grid;grid-template-columns:minmax(0,1fr) 112px;gap:10px}.endcard .cta .ghost{order:-1}.endcard .cta .btn,.endcard form .btn{width:100%;padding:0 12px;font-size:16px;white-space:nowrap;justify-content:center}.endcard .btn.lg,.endcard form .btn,.endcard input{height:52px}.endcard input{width:100%;padding:0 14px;font-size:15px}}
@media (max-width:359px){.open.open{grid-template-columns:minmax(0,1fr)}}
@media (max-width:400px){.endcard .cta{grid-template-columns:96px minmax(0,1fr)}.endcard form{grid-template-columns:minmax(0,1fr) 96px}.endcard .cta .btn,.endcard form .btn{font-size:15px;padding:0 8px}}
.open{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.open a.card{color:var(--text);display:block}.open a.card:hover{text-decoration:none;border-color:#2fd39f88}
.open .card>span{display:block;margin-top:4px}
.specs{display:grid;grid-template-columns:repeat(6,1fr);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.specs div{padding:18px 16px;border-left:1px solid var(--line)}.specs div:first-child{border-left:0}
.specs small{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--sub);margin-bottom:4px}
.specs b{font-size:15px}
@media (max-width:980px){.trust.n5{grid-template-columns:repeat(2,1fr);max-width:640px}.trust.n6{grid-template-columns:repeat(3,1fr)}.open{grid-template-columns:1fr 1fr}.specs{grid-template-columns:repeat(3,1fr)}.specs div:nth-child(4){border-left:0}.specs div:nth-child(n+4){border-top:1px solid var(--line)}}
@media (max-width:820px){.fx{grid-template-columns:1fr;gap:24px;padding:32px 0}.fx.flip .fx-t{order:0}.stats{grid-template-columns:1fr}.strip div{padding:14px}}
@media (max-width:600px){.trust,.trust.n6{grid-template-columns:repeat(2,minmax(0,1fr))}.trust.n6>div:nth-child(5){grid-column:1/-1}.trust>div.lstc{flex-direction:column;flex-wrap:nowrap;gap:8px;padding:16px 10px}.trust>div.lstc .lst{white-space:normal;flex-basis:auto;line-height:1.6}.trust>div.lstc .lst .r{display:inline}.trust>div.lstc .lst .sep{display:inline}.open,.specs{grid-template-columns:repeat(2,minmax(0,1fr))}.specs div{border-left:0;border-top:1px solid var(--line)}.specs div:nth-child(-n+2){border-top:0}.specs div:nth-child(even){border-left:1px solid var(--line)}.band{padding:40px 18px}
 .strip,.strip.two{grid-template-columns:1fr}.strip div{border-left:0;border-top:1px solid var(--line);padding:12px 14px}.strip div:first-child{border-top:0}}
"""

# Light theme (29/11/2026, Chú): colours read from toolindex.net's CSS (white page, forest green 166534, gradient to 059669,
# cards tinted 166534 at 5-10%, soft shadows), no logo, text or layout taken. Dark stays the default look's colours.
# The switch Light / Dark / System sits in the nav; System (the default) follows prefers-color-scheme; the choice is kept
# in localStorage "tm-theme". The head script sets html[data-theme] before the page paints, so there is no flash.
THEME_CSS = """
html{color-scheme:dark}
.thm{display:inline-flex;border:1px solid #ffffff33;border-radius:8px;padding:2px;gap:2px}
.thm button{display:inline-flex;align-items:center;justify-content:center;width:28px;height:24px;padding:0;border:0;border-radius:6px;background:none;color:var(--sub);cursor:pointer;transition:background-color .15s cubic-bezier(.4,0,.2,1),color .15s cubic-bezier(.4,0,.2,1)}
.thm button[aria-pressed=true]{background:#ffffff26;color:var(--text)}
@media (hover:hover){.thm button:hover{color:var(--text);background-color:#ffffff14}}
@media (max-width:1100px){.thm button:not([aria-pressed=true]){display:none}}
nav .links a,.navcta{white-space:nowrap}
/* Clickable cards lift on hover, as on toolindex.net (29/11/2026, Chú). The box that takes the pointer does not leave it:
   a strip under the card (::after) moves up with it and fills the gap, so the pointer never slips off the bottom edge
   (why nothing moved on hover before, see EXTRA_CSS). Title turns green, the icon grows and tilts, the arrow nudges. */
a.card,.rel a{position:relative;transition:transform .5s cubic-bezier(.4,0,.2,1),box-shadow .5s cubic-bezier(.4,0,.2,1),border-color .2s ease}
a.card::after,.rel a::after{content:"";position:absolute;left:0;right:0;top:100%;height:10px}
a.card .ico{transition:transform .5s cubic-bezier(.4,0,.2,1)}
a.card b,.rel a .gt{transition:color .15s cubic-bezier(.4,0,.2,1)}
@media (hover:hover){
 a.card:hover,.rel a:hover{transform:translateY(-8px);box-shadow:0 22px 44px -12px #000a;text-decoration:none}
 html[data-theme=light] body a.card:hover,html[data-theme=light] body .rel a:hover{box-shadow:0 25px 50px -12px #16653440}
 a.card:hover b,.rel a:hover .gt{color:var(--leaf)}
 a.card:hover .ico{transform:scale(1.1) rotate(6deg)}
}
@media (prefers-reduced-motion:reduce){a.card:hover,.rel a:hover,a.card:hover .ico{transform:none}}
/* Buttons, as on toolindex.net (29/11/2026, Chú): the main button lifts 2 px with a deeper green shadow and no ring;
   the outline button turns its text and border green. Same gap strip as the cards, so the edge never flickers. */
.btn{position:relative;transition:transform .2s cubic-bezier(.4,0,.2,1),box-shadow .2s cubic-bezier(.4,0,.2,1),border-color .2s ease,background-color .2s ease,color .2s ease}
.btn::after{content:"";position:absolute;left:0;right:0;top:100%;height:4px}
@media (hover:hover){
 body .btn.primary:hover{transform:translateY(-2px);box-shadow:0 12px 24px -6px #0f8f68aa}
 html[data-theme=light] body .btn.primary:hover{box-shadow:0 20px 25px -5px #1665344d,0 8px 10px -6px #1665344d}
 body .btn.ghost:hover{color:var(--leaf);border-color:#2fd39f80;background-color:#2fd39f0d;box-shadow:none}
 html[data-theme=light] body .btn.ghost:hover{color:var(--leaf);border-color:#1665344d;background-color:#fff;box-shadow:0 1px 2px #00000008}
 body .btn:active{transform:none}
}
@media (prefers-reduced-motion:reduce){body .btn.primary:hover{transform:none}}
/* Chips and small buttons on every page (Plus page tool tabs, Free / Plus switch and Replay, Back to top): hover like the
   outline button, text and border green, no glow ring; the round Back to top button lifts like the main button. */
.demo-tab,.demo-sw button,.again,.topbar a{transition:color .2s ease,border-color .2s ease,background-color .2s ease,box-shadow .2s ease}
@media (hover:hover){
 body .demo-tab:not([aria-selected=true]):hover,body .demo-sw button:not([aria-pressed=true]):hover,body .again:hover,body .topbar a:hover{color:var(--leaf);border-color:#2fd39f80;background-color:#2fd39f0d;box-shadow:none}
 html[data-theme=light] body .demo-tab:not([aria-selected=true]):hover,html[data-theme=light] body .demo-sw button:not([aria-pressed=true]):hover,html[data-theme=light] body .again:hover,html[data-theme=light] body .topbar a:hover{border-color:#1665344d;background-color:#fff}
 body .up.show:hover{transform:translate(-50%,-2px)}
}
@media (prefers-reduced-motion:reduce){body .up.show:hover{transform:translate(-50%,0)}}
@media (min-width:1101px){.topnav nav{position:relative}.topnav nav .links{position:absolute;left:50%;transform:translateX(-50%)}}
@L{color-scheme:light;--bg:#ffffff;--bg2:#f6faf8;--card:#ffffff;--line:#e5e5e5;--text:#0a0a0a;--sub:#525252;--mint:#047857;--mint2:#166534;--leaf:#166534;--tint:#1665340d;--tint2:#1665341a;--edge:#16653433;--shadow:0 10px 15px -3px #0000000d,0 4px 6px -4px #0000000d}
@L body{background:linear-gradient(#fff,#fff,#f0fdf433) fixed,#fff}
.mesh{display:none}
@L .mesh{display:block;position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none}
.mesh i{position:absolute;border-radius:50%;filter:blur(max(64px,5vw));transform:translate(-50%,var(--y,0px));transition:transform .1s ease-out;will-change:transform}
.mesh i:nth-child(1){width:max(700px,54.7vw);height:max(700px,54.7vw);left:-10%;top:0;background:#16653433}
.mesh i:nth-child(2){width:max(500px,39.1vw);height:max(500px,39.1vw);left:85%;top:5%;background:#0d948826}
.mesh i:nth-child(3){width:max(550px,43.0vw);height:max(550px,43.0vw);left:95%;top:25%;background:#34d3991a}
.mesh i:nth-child(4){width:max(400px,31.2vw);height:max(400px,31.2vw);left:70%;top:48%;background:#0d94881a}
.mesh i:nth-child(5){width:max(450px,35.2vw);height:max(450px,35.2vw);left:90%;top:72%;background:#16653426}
.mesh i:nth-child(6){width:max(400px,31.2vw);height:max(400px,31.2vw);left:-5%;top:92%;background:#34d3991a}
@media (prefers-reduced-motion:reduce){.mesh i{transition:none}}
@L .thm,@L .lang,@L .mbtn,@L .demo-sw{border-color:var(--line)}
@L .thm button[aria-pressed=true],@L .lang a.on,@L .demo-sw button[aria-pressed=true]{background:var(--tint2);color:var(--leaf)}
@media (hover:hover){@L .thm button:hover,@L .lang a:hover{background-color:var(--tint)}}
@L .topnav{background:#ffffffd9;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom-color:var(--line)}
@L .btn.primary,@L .ck button.yes{background:linear-gradient(90deg,var(--mint2),var(--mint));box-shadow:0 4px 6px -1px #1665344d,0 2px 4px -2px #1665344d}
@L .btn.ghost{border-color:var(--line);background:#fff;color:var(--text);box-shadow:0 1px 2px #00000008}
@L .topbar a{border-color:var(--line);background:#fff}
@media (hover:hover){
 @L .btn.primary:hover{box-shadow:0 0 0 3px #16653426,0 10px 15px -3px #16653440}
 @L .btn.ghost:hover,@L .topbar a:hover{border-color:var(--edge);background-color:var(--bg2);box-shadow:0 0 0 3px #1665341a}
 @L details:hover,@L .open a.card:hover,@L .rel a:hover{border-color:var(--edge);box-shadow:0 10px 15px -3px #1665340d,0 4px 6px -4px #1665340d}
 @L .fcols .soc a:hover{border-color:var(--edge);background-color:var(--tint)}
 @L .up:hover{border-color:var(--leaf);box-shadow:0 10px 15px -3px #16653440}
}
@L .card,@L details,@L .toc,@L .rel a,@L .vs .col,@L .fpv .col,@L .plan,@L .strip,@L .trust div,@L .steps li{background:#fff;border-color:var(--line);box-shadow:var(--shadow)}
@L .trust>div.lstc{box-shadow:var(--shadow)}
@L .vs .col.good,@L .fpv .col.pl,@L .plan.full,@L .stat,@L .tldr,@L .signup,@L .box,@L .band{background:radial-gradient(600px 240px at 50% 0%,#34d3991f,transparent),linear-gradient(135deg,#1665340f,#0d94880d,#0596690f),#fff;border-color:var(--edge);box-shadow:0 10px 15px -3px #1665340d,0 4px 6px -4px #1665340d}
@L .hero h1 span,@L .stat .big{background-image:linear-gradient(90deg,#166534,#059669,#0d9488)}
.card .ico{color:var(--leaf)}
@L .ico,@L .pair-arrow{background:var(--tint);border-color:#16653426}
@L .hero .eyebrow,@L .relv li .rl.new,@L .plan .only{background:var(--tint);border-color:var(--edge)}
@L .hero .eyebrow i{box-shadow:0 0 8px #34d399}
@L .how .n{color:#16653438}
@L .vs .bad li:before{color:#dc2626}
@L .art td.n{color:#b91c1c}
@L .note,@L .warn{background:#fffbeb;border-color:#fcd34d}
@L pre{background:#f6faf8;border-color:var(--line);color:#14532d}
@L .art p,@L .art li,@L .art th,@L .art td{color:#404040}
@L .art th{background:#fafafa;color:var(--text)}
@L .signup input,@L .endcard input,@L .gsearch input{background:#fff;border-color:var(--line);color:var(--text)}
@L .signup input:focus,@L .endcard input:focus,@L .gsearch input:focus{border-color:var(--leaf);outline:none}
@L .cpb{background:#fafafa}
@L .up,@L .ck{background:#fffffff2;border-color:var(--line);box-shadow:0 10px 15px -3px #0000001a,0 4px 6px -4px #0000001a;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
@L .ck button{border-color:var(--line)}
@L .fcols .soc a{border-color:var(--line)}
@L footer span a,@L .trust .lst a{text-decoration-color:#16653440}
@L .fx{border-top-color:#0000000d}
@L .endcard .sep{background:var(--edge)}
@L .shot:before,@L .fx-i:before,@L .fig-app:before{background:radial-gradient(closest-side,#34d39947,transparent)}
@L .shot img,@L .fx-i img,@L .fig-app img{box-shadow:0 24px 50px -12px #0f3d3040}
@L .bars img{box-shadow:0 14px 30px -10px #0f3d3033}
@L .mq .r2 a.chip{background:#fff;border-color:var(--line)}
@L .sums,@L .plan .freenote,@L .colhead .b,@L .singles:before,@L .demo-tab[aria-selected=true]{background:var(--tint)}
@L .sub .r:not(.h){border-top-color:var(--line)}
@L .demo-v .again{border-color:var(--line)}
@media (max-width:820px){@L .topnav.open nav .links{background:#fff;border-bottom-color:var(--line);box-shadow:0 18px 30px #0000001a}@L .topnav.open nav .links a{border-bottom-color:var(--line)}}
@media (max-width:600px){@L #features .grid .card,@L #tinh-nang .grid .card{background:none;box-shadow:none}}
""".replace("@L", "html[data-theme=light]")
MESH = '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>'
THEME_HEAD = """<script>(function(){var d=document.documentElement,q=matchMedia('(prefers-color-scheme: light)');
function get(){try{return localStorage.getItem('tm-theme')||'system'}catch(e){return 'system'}}
function apply(m){d.setAttribute('data-theme',m==='system'?(q.matches?'light':'dark'):m);var b=document.querySelectorAll('.thm button');for(var i=0;i<b.length;i++)b[i].setAttribute('aria-pressed',b[i].getAttribute('data-m')===m);
var p=document.querySelectorAll('source[data-light]');for(i=0;i<p.length;i++)p[i].media=m==='system'?'(prefers-color-scheme: light)':(m==='light'?'all':'not all')}
apply(get());if(q.addEventListener)q.addEventListener('change',function(){if(get()==='system')apply('system')});
document.addEventListener('DOMContentLoaded',function(){apply(get());
var ms=document.querySelectorAll('.mesh i'),k=[.05,.08,.04,.05,.04,.07],tk=0;
if(ms.length&&!matchMedia('(prefers-reduced-motion: reduce)').matches)addEventListener('scroll',function(){if(tk)return;tk=requestAnimationFrame(function(){tk=0;var y=Math.min(scrollY,3000);for(var i=0;i<ms.length;i++)ms[i].style.setProperty('--y',-Math.round(y*k[i])+'px')})},{passive:true});document.querySelectorAll('.thm button').forEach(function(b){b.addEventListener('click',function(){var m=b.getAttribute('data-m'),o=['system','light','dark'];
if(matchMedia('(max-width:1100px)').matches)m=o[(o.indexOf(get())+1)%3];
try{if(m==='system')localStorage.removeItem('tm-theme');else localStorage.setItem('tm-theme',m)}catch(e){}apply(m)})})})})();</script>"""
_THM_SVG = {
 "light": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "dark": '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
 "system": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
}
def theme_switch(k):
    names = {"en": ("Theme", {"light": "Light", "dark": "Dark", "system": "System"}),
             "vi": ("Giao diện", {"light": "Sáng", "dark": "Tối", "system": "Theo hệ thống"})}[k]
    return '<div class="thm" role="group" aria-label="%s">%s</div>' % (names[0], "".join(
        '<button type="button" data-m="%s" aria-label="%s" title="%s"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></button>'
        % (m, names[1][m], names[1][m], _THM_SVG[m]) for m in ("light", "dark", "system")))

T = {
"en": dict(
  lang="en", path="", other="vi/", title="Free Mac Cleaner That Also Tidies Your Menu Bar | Tidymint",
  desc="Free to clean, open-source core. Clear caches, find duplicates, remove apps fully, group menu bar icons, snap windows. Trash first, with Undo.",
  nav=[("#features","Features"),("#how","How it works"),("guides/","Guides"),("#faq","FAQ"),(GH,"GitHub")], navcta="Download",
  eyebrow=("#new", 'New in 0.6.0: Mintbar tidies your menu bar'),
  h1='Your Mac is full.<br><span>Let’s find out why.</span>',
  sub="A free, open-source Mac cleaner. See exactly what fills your disk, free up gigabytes, and undo any clean: everything goes to the Trash first.",
  cta1="Download free", cta2="How to install", cta_how="See how it works",
  micro='macOS 14 or later · Apple silicon and Intel · Version <span class="ver">{v}</span>{dl}',
  dl_word='downloads', dl_sep=',',
  trust=[("privacy","Privacy protected","Works offline, no account, files stay on your Mac"),("free","Free cleaner","No account, no subscription"),("undo","Undo a wrong clean","Everything goes to the Trash, undo in one click"),("source","Open-source core","The cleaning code is public under the MIT licence<br><a href=\"safety/\">See the evidence →</a>"),("listed","Listed in",LISTED)],
  # "New in" block under the hero. Update by hand at the next feature release (patch releases keep it).
  bar_cap=("Before","After: gathered into two groups"),
  bar_cap3="Click a group: its apps open right below",
  bar_alt3="Clicking the Tools group opens its four apps right below the menu bar, with the pointer on Google Drive",
  bar_alt=("Mac menu bar crowded with app icons before Mintbar","The same menu bar with Mintbar on: the apps sit behind two group icons, AI and Tools"),
  pain_tag="Sound familiar?", pain_h="Three common worries, and how we solve them",
  pains=[("“Cleaners want a subscription, and cracked copies carry malware.”","Free to clean","No account, no trial. Download it from GitHub, no crack needed."),("“What if it deletes something I need?”","You get it back, nothing lost","Everything goes to the Trash, nothing is erased. One click puts the whole last clean back where it was."),("“I need four apps just to see what fills my disk.”","One app, twelve tools","Disk map, uninstaller, large files and duplicates in one place, plus window tiling, a drop shelf and a tidy menu bar.")],
  fx=[("smart","Clean Now","Free up space in one click","One scan finds caches, logs, old installers and the libraries of projects you left behind, sorted by size. Nothing moves until you press Clean.",["Grouped and explained in plain words","Safe items pre-selected, the rest left to you","Apple system caches are never touched"],None,"cleanup.jpg","Clean Now scan results grouped by type and size"),
      ("apps","Uninstaller","Uninstall apps, leftovers included","Dragging an app to the Trash leaves its caches and support files behind. Tidymint removes those too.",["Finds caches, preferences and support files","Anything holding a database is left to you","Everything always goes to the Trash first"],None,"apps.jpg","Tidymint uninstaller listing apps with their leftover files"),
      ("lens","Space Lens","See what is really eating your disk","A bubble map of your whole drive. Bigger bubble, bigger folder. Click to dig in.",["Plain notes for common folders","Shows System Data you cannot see in Finder","Great for “full, no idea why”"],("clear-system-data-mac/","What is System Data?"),"lens.jpg","Space Lens bubble map showing which folders fill a Mac disk"),
      ("large","Large Files","Find the big, forgotten files","Old exports, disk images and downloads you forgot about. Sort by size or by last opened.",["Everything over 100 MB in one list","Never pre-selected, you pick what goes","Full path shown, so you know where each file came from"],None,"large.jpg","Tidymint large files list sorted by size, nothing selected"),
      ("dupes","Duplicates","Remove duplicates without breaking projects","Files are matched by content and one copy is always kept. Copies still used by a script in your project folders are flagged and skipped.",["Matched by content, not by name","One copy always kept","Files your projects use are protected"],None,"dupes.jpg","Tidymint duplicate file finder with the copy to keep marked"),
      ("byapp","Clean by App","Clean app by app, keep what matters","Browsers, chat apps and video editors pile up gigabytes of cache. Clean them one app at a time.",["Chrome, Slack, VS Code, Telegram, CapCut, plus local AI models (Ollama, LM Studio, Hugging Face)","Caches ticked, messages and logins never read or touched","Chat photos and files grouped by month, you choose what stays"],None,"byapp.jpg","Clean by App showing browser caches pre-selected and chat photos by month")],
  minis=[("undo","Undo","Every clean is recorded. One click puts the last run back while it is still in the Trash."),("startup","Startup Items","See every app running in the background, with a flag on odd names or locations."),("leaf","Menu bar monitor","A mint leaf in the menu bar fills as your disk fills, next to free GB. Alerts when disk or memory runs low. Light enough to leave running all day.")],
  tools=[("tiling","Mintangle","Put every window in its place with one shortcut","Snap a window to a half or a corner of the screen, by shortcut or by dragging it to a screen edge.",["Keys for the four corners, which macOS shortcuts leave out","Same keys as Rectangle","Off by default, asks for Accessibility only when you turn it on"],("mintangle-window-tiling-mac/","How Mintangle works"),"mintangle.jpg","Mintangle page listing window shortcuts for halves and corners"),
         ("shelf","Mintdrop","Gather files from anywhere on one shelf","A small shelf that floats on your screen. Drop up to 5 files from several folders onto it, then drag each one out where it belongs.",["Shake while dragging, or press ⌃⌥S","Drag a file out where it belongs, with Undo","Only remembers paths, never copies a file"],("mintdrop-drop-shelf-mac/","How Mintdrop works"),"mintdrop.jpg","Mintdrop shelf floating over Tidymint with four files on it"),
         ("menubar","Mintbar","A tidy menu bar, with every icon one click away","Gather menu bar icons behind one group icon you choose. Click the group to fan its apps out, then click an app to open its menu.",["Two groups of up to 4 apps","One of 12 icons for each group","Off by default; macOS asks for permission only when you turn it on"],("mintbar-tidy-menu-bar-mac/","How Mintbar works"),"mintbar.jpg","Mintbar page listing menu bar apps in two groups, AI and Connection")],
  more_h="Beyond cleaning: three tools for everyday work, all off until you turn them on",
  more=[("tiling","Mintangle","Arrange windows with shortcuts, or by dragging a window to an edge or corner.","mintangle-window-tiling-mac/","How it works"),("shelf","Mintdrop","A drop shelf: shake the pointer while dragging to collect files from several places, then drag each one out.","mintdrop-drop-shelf-mac/","How it works"),("menubar","Mintbar","A tidy menu bar: gather icons behind one group icon, click to fan the apps out.","mintbar-tidy-menu-bar-mac/","How it works")],
  band_h="Twelve tools. One small, free app.", band_p="No account, no subscription, no ads. Download it, scan, and see what you get back.",
  open_tag="Built in the open", open_h="Nothing hidden, nothing to sign up for", open_lead="Tidymint is a small project with an open-source cleaning core. You can read that code, follow every release and report a bug in public.",
  open=[("source",GH,"Source code","Read the cleaning code on GitHub."),("changelog","changelog/","Changelog","What changed in each version."),("privacy",GH+"/blob/main/PRIVACY.md","Privacy","Private by design: works offline, no account, your files never leave your Mac."),("bug",GH+"/issues","Report a bug","Issues are public and answered.")],
  specs=[("Requires","macOS 14+"),("Chips","Apple silicon, Intel"),("Price","Free"),("Licence","MIT"),("Latest",'v<span class="ver">{v}</span>'),("Source",'<a href="%s">GitHub</a>' % GH)],
  faq_tag="FAQ",
  shot_alt="Tidymint home page after a scan: what is safe to clean, grouped and sized", byapp_alt="Clean by App showing browser caches pre-selected and chat photos by month", lens_alt="Space Lens bubble map showing which folders fill a Mac disk", dupes_alt="Tidymint duplicate file finder with the copy to keep marked", cleanup_alt="Tidymint cleanup details listing caches and logs by size", vs_more='Full comparison: <a href="cleanmymac-alternative/">free CleanMyMac alternatives</a> · Guide: <a href="clear-system-data-mac/">how to clear System Data on Mac</a>',
  vs_tag="Why Tidymint", vs_h="A cleaner you can actually trust",
  vs_bad_h="Typical paid cleaners", vs_bad=["Paid licence or subscription, major upgrades often cost extra","Closed source: you cannot see what it deletes","Some push a purchase with alarming warnings","Cracked copies are a common way to get malware"],
  vs_good_h="Tidymint", vs_good=["Free, with no account and no subscription","Open-source cleaning core (MIT): anyone can read it","No scare alerts, no “free up RAM” button","Only moves items to the Trash, you empty it yourself"],
  def_tag="Good to know", def_h="What is “System Data” on a Mac?",
  def_p="In <b>System Settings › General › Storage</b>, macOS groups everything it cannot sort into a category called <b>System Data</b>. It often grows to tens of gigabytes and is hard to inspect from Finder.",
  def_li=["App and browser caches, logs and temporary files","Leftovers from apps you already deleted","Local Time Machine snapshots and old installers","For AI work: model weights and package caches"],
  def_p2="Tidymint shows which of these have grown large on your Mac and moves safe caches, logs and app leftovers to the Trash. Time Machine snapshots are left to macOS, which removes them when space runs low.",
  mq_items=["Free to clean","Open-source core","Files stay on your Mac","Undo a wrong clean"], mq_lbl="Listed in",
  how_tag="How it works", how_h="Three steps, you stay in control",
  how=[("Scan","One click scans caches, logs and large files."),("Review","Everything grouped, sized and explained."),("Clean","Selected items go to the Trash, with Undo.")],
  feat_tag="Features", feat_h="Everything you need to win back space",
  feat_lead="Six tools for the jobs that fill a Mac, plus a few small helpers. Each one shows you first and cleans only when you say so.",
  use_tag="Made for", use_h="Who fills their Mac the fastest",
  uses=[("ai","AI work","Model weights, Hugging Face and Ollama caches, generated images."),("dev","Developers","node_modules, npm and Homebrew caches, old builds."),("video","Video and photo","Exports, render drafts and duplicate assets."),("unknown","Full, no idea why","System Data and “Other” swell: caches, Time Machine snapshots, old iPhone backups.")],
  faq_h="Before you download",
  faq=[("Is Tidymint really free?","Cleaning is free, with no account and no subscription. The cleaning core is open source under the MIT licence."),
       ("Is it safe?","Tidymint only moves items to the Trash and Undo puts the last clean back. Photos, Mail, keychains, cloud folders and Apple system caches are never touched."),
       ("Where do I download it safely?","Only from tidymint.app or the GitHub releases page. Tidymint has no other website and no app store listing. Anything else is not us."),
       ("How do I open Tidymint the first time?","Double-click it, then click Open when macOS asks. Tidymint is signed with Developer ID and notarized by Apple."),
       ("Does it send my data anywhere?","Never your files, file names or what you type and copy. The app checks for updates by itself and adds a few usage numbers once a day. Details are on the Privacy page."),
       ("How does the duplicate check protect my projects?","Add your project folders once in Settings. Before deleting duplicates, Tidymint searches those folders: any file still named in a script or skill is flagged in red and unticked. Without project folders the app reminds you first."),
       ("How is it different from CleanMyMac?","Cleaning is free and the core is open source. Beyond disk space, Tidymint also groups menu bar icons, snaps windows and keeps the files you’re working on close. It has no scanner of its own and relies on the protection built into macOS (XProtect, Gatekeeper); CleanMyMac bundles its own and charges a subscription."),
       ("Does it have a “free up RAM” button?","No. macOS manages memory on its own, and forcing it empty tends to make a Mac slower, not faster. If you turn it on, the menu bar icon simply tells you when more than 90% of memory is in use."),
       ("Which Macs are supported?","macOS 14 or later, on both Apple silicon and Intel."),
       ("Is there a Windows or iPhone version?","No. Tidymint is made for macOS only. iPhone: no, iOS does not let apps clean other apps' data.")],
  inst_h="Install", inst_lead="macOS 14 or later, Apple silicon and Intel.",
  inst_note="Tidymint is signed with Developer ID and notarized by Apple.",
  inst=[("Download",'Click <a href="%s">Download Tidymint</a>, open <b>Tidymint.zip</b> in Downloads and drag <b>Tidymint</b> to <b>Applications</b>.' % DL),
        ("First launch",'Double-click Tidymint, then click <b>Open</b> when macOS asks. <a href="install/">Step-by-step guide with screenshots</a>.'),
        ("Full Disk Access <span class=\"opt\">optional</span>",'In Privacy &amp; Security, open <b>Full Disk Access</b> and turn on Tidymint, so Mail, Messages and Library are measured too. <a href="install/#s6">How</a>.')],
  inst_small='Steps from Apple: <a href="https://support.apple.com/102445">Safely open apps on your Mac</a>. Source code and build steps are on <a href="%s">GitHub</a>.' % GH,
  sign_h="Get updates", sign_p="Mac tips and new releases, at most one email a month.", sign_ph="name@example.com", sign_btn="Subscribe",
  consent="Get the latest updates. Unsubscribe any time.",
  end_h='Keep your Mac in <span class="mt">mint condition.</span>', end_btn2="Guide", end_p="Free, open source, and everything always goes to the Trash first.",
  tagline="Keep your Mac in mint condition.",
  f_blurb="Free, open-source Mac cleaner. Official site: tidymint.app, downloads only from GitHub.",
  f_cols=[("Product",[("#features","Features"),("#how","How it works"),("#install","Install"),("changelog/","Changelog"),(GH+"/releases","Releases"),("sponsor/","Sponsor")]),
          ("Guides",[("install/","Install step by step"),("mac-storage-keeps-filling-up/","Mac keeps filling up"),("clear-system-data-mac/","Clear System Data"),("adobe-storage-mac/","Adobe taking up space"),("free-up-space-mac/","Free up space on Mac"),("cleanmymac-alternative/","CleanMyMac alternative"),(GH+"/issues","Report a bug")]),
          ("Legal",[("safety/","Safety and transparency"),(GH+"/blob/main/PRIVACY.md","Privacy"),(GH+"/blob/main/LICENSE","MIT License"),("mailto:hello@tidymint.app","hello@tidymint.app")])],
  copy="© 2026 Tidymint", extra_footer="", follow="Follow Tidymint",
  msg=dict(bad="Please enter a valid email.",sending="Sending...",ok="Thanks! You are on the list.",err="Could not send right now. Please try again later."),
  src="website", img="", shot="", aria_lang="Language", top="Back to top",
  ck_text="This website uses Google Analytics cookies to count visits.", ck_yes="Accept", ck_no="Decline", ck_link="Cookie settings", ck_more="Privacy"),
"vi": dict(
  lang="vi", path="vi/", other="../", title="Dọn dẹp MacBook miễn phí, thay CleanMyMac | Tidymint",
  desc="Dọn dẹp MacBook miễn phí: xoá bộ nhớ đệm Zalo, Chrome, CapCut, gỡ app sạch, tìm file trùng. Mã nguồn mở, tiếng Việt, mọi thứ luôn vào Thùng rác trước.",
  nav=[("#tinh-nang","Tính năng"),("#cach-dung","Cách dùng"),("huong-dan/","Hướng dẫn"),("#hoi-dap","Hỏi đáp"),(GH,"GitHub")], navcta="Tải về",
  eyebrow=("#moi", 'Mới ở bản 0.6.0: Mintbar gọn menu bar'),
  h1='MacBook đầy ổ?<br><span>Xem ngay thứ gì chiếm chỗ.</span>',
  sub="Zalo, Cốc Cốc, CapCut ngốn hàng GB? Tidymint dọn đúng phần rác, giữ nguyên tin nhắn và file công việc: miễn phí, mã nguồn mở, mọi thứ chỉ vào Thùng rác, có thể hoàn tác.",
  cta1="Tải miễn phí", cta2="Hướng dẫn cài", cta_how="Xem cách dùng",
  micro='macOS 14 trở lên · Chip Apple silicon và Intel · Bản <span class="ver">{v}</span>{dl}',
  dl_word='lượt tải', dl_sep='.',
  trust=[("languages","Tiếng Việt đầy đủ","App, web và hướng dẫn"),("free","Dọn dẹp miễn phí","Không tài khoản, không thuê bao"),("privacy","Bảo vệ quyền riêng tư","Không cần mạng, không tài khoản, file không rời máy"),("undo","Dọn nhầm vẫn lấy lại được","Mọi thứ chỉ vào Thùng rác, hoàn tác bằng một cú bấm"),("source","Lõi mã nguồn mở","Mã phần dọn dẹp công khai theo giấy phép MIT<br><a href=\"an-toan/\">Xem bằng chứng →</a>"),("listed","Có tên trong",LISTED)],
  bar_cap=("Trước","Sau: gom vào hai nhóm"),
  bar_cap3="Bấm icon nhóm: app mở ra ngay bên dưới",
  bar_alt3="Bấm nhóm Tools, bốn app mở ra ngay dưới menu bar, con trỏ đang chỉ vào Google Drive",
  bar_alt=("Menu bar Mac chật kín icon app trước khi dùng Mintbar","Cùng menu bar khi bật Mintbar: các app nằm sau hai icon nhóm AI và Tools"),
  pain_tag="Nghe quen không?", pain_h="Ba nỗi lo hay gặp và cách giải quyết",
  pains=[("“Zalo ăn hết ổ, mà xoá thì sợ mất tin nhắn, mất ảnh chứng từ.”","Dọn mà không mất tin nhắn","Chỉ bộ nhớ đệm được chọn sẵn. Tin nhắn, đăng nhập khoá lại; ảnh, file xếp theo tháng để bạn tự chọn."),("“App dọn máy toàn thu phí năm, mà tải bản crack thì sợ dính mã độc.”","Dọn dẹp miễn phí, khỏi crack","Không tài khoản, không dùng thử. Tải thẳng từ GitHub, mã phần dọn dẹp ai cũng xem được."),("“Lỡ xoá nhầm file quan trọng thì sao?”","Lấy lại được, không mất gì","Mọi thứ chỉ vào Thùng rác, không xoá vĩnh viễn. Một cú bấm trả cả lần dọn vừa rồi về chỗ cũ.")],
  fx=[("byapp","Dọn theo ứng dụng","Dọn Zalo, Cốc Cốc, CapCut mà không mất tin nhắn","App chat, trình duyệt, app dựng video tích tụ hàng GB. Tidymint biết từng app cất gì ở đâu, dọn riêng từng app một.",["Zalo, Cốc Cốc, CapCut, Chrome, Telegram, Slack… và mô hình AI chạy trên máy (Ollama, LM Studio)","Bộ nhớ đệm chọn sẵn, tin nhắn và đăng nhập app tuyệt đối không đọc hay đụng tới","Ảnh, file tin nhắn xếp theo tháng, bạn tự chọn bỏ hoặc giữ tháng nào"],("zalo-chiem-dung-luong-macbook/","Zalo chiếm dung lượng MacBook"),"byapp.jpg","Dọn theo ứng dụng: bộ nhớ đệm Zalo chọn sẵn, ảnh tin nhắn xếp theo tháng"),
      ("smart","Dọn ngay","Dọn một cú click chuột","Một lần quét thấy ngay bộ nhớ đệm, nhật ký, file cài cũ và thư viện của dự án bỏ quên, xếp theo dung lượng. Không gì bị dọn cho tới khi bạn bấm Dọn.",["Nhóm rõ ràng, giải thích dễ hiểu","Phần an toàn chọn sẵn, phần còn lại để bạn quyết","Không động tới bộ nhớ đệm hệ thống của Apple"],None,"cleanup.jpg","Kết quả Dọn ngay chia nhóm theo loại và dung lượng"),
      ("lens","Bản đồ ổ đĩa","Thấy rõ cái gì đang ăn ổ","Bản đồ bong bóng của cả ổ. Bong bóng càng to, thư mục càng nặng. Bấm vào để xem chi tiết.",["Giải thích các thư mục hay gặp","Thấy cả Dữ liệu hệ thống mà Finder không cho xem","Hợp khi máy đầy mà không rõ vì sao"],("mac-tu-day-o/","Vì sao Mac tự đầy ổ?"),"lens.jpg","Bản đồ bong bóng cho thấy thư mục nào chiếm ổ MacBook"),
      ("apps","Gỡ app","Gỡ app sạch, cả phần sót lại","Kéo app vào Thùng rác vẫn sót bộ nhớ đệm và file hỗ trợ. Tidymint gỡ luôn phần đó.",["Tìm bộ nhớ đệm, file cài đặt, file hỗ trợ","App có database bên trong thì để bạn quyết","Mọi thứ luôn vào Thùng rác trước"],("xoa-ung-dung-macbook/","Cách xoá app sạch hoàn toàn"),"apps.jpg","Gỡ app Zalo cùng dữ liệu và bộ nhớ đệm trong Library"),
      ("large","File lớn","Tìm file lớn bị bỏ quên","File xuất cũ, file ảnh đĩa, đồ tải về rồi quên. Xếp theo dung lượng hoặc theo lần mở cuối.",["Mọi file trên 100 MB trong một danh sách","Không chọn sẵn, bạn tự chọn file nào bỏ","Hiện đường dẫn đầy đủ, biết rõ nguồn gốc từng file"],None,"large.jpg","Danh sách file lớn trên MacBook xếp theo dung lượng, chưa chọn file nào"),
      ("dupes","File trùng","Xoá file trùng mà không lo hỏng dự án","So theo nội dung, luôn giữ lại một bản. Bản nào script trong thư mục dự án còn dùng sẽ được đánh dấu và bỏ qua.",["So nội dung, không so tên","Luôn giữ lại một bản","File dự án còn dùng được bảo vệ"],None,"dupes.jpg","Tìm file trùng trên MacBook, đánh dấu bản giữ lại")],
  minis=[("undo","Hoàn tác","Mỗi lần dọn đều được ghi lại. Đổi ý thì một cú bấm trả lần dọn gần nhất về chỗ cũ."),("startup","Khởi động cùng máy","Biết rõ từng ứng dụng đang chạy ngầm, đánh dấu tên hay vị trí bất thường."),("leaf","Menu bar","Chiếc lá trên menu bar đầy dần theo ổ, kèm số GB còn trống. Báo khi ổ hay RAM sắp đầy. Để Tidymint chạy nền không lo ngốn dung lượng.")],
  tools=[("tiling","Mintangle","Xếp mọi cửa sổ vào đúng chỗ chỉ với một phím bấm","Đặt cửa sổ vào nửa màn hình hoặc một góc bằng một phím tắt, hoặc khi bạn kéo cửa sổ vào mép màn hình.",["Có phím cho bốn góc, thứ phím tắt của macOS không có","Bộ phím giống Rectangle","Mặc định tắt, chỉ khi bạn bật thì macOS mới hỏi quyền Trợ năng"],("mintangle-xep-cua-so-mac/","Cách dùng Mintangle"),"mintangle.jpg","Trang Mintangle liệt kê phím tắt xếp cửa sổ: nửa màn hình và góc"),
         ("shelf","Mintdrop","Gom file từ nhiều nơi về một kệ","Một chiếc kệ nhỏ nổi trên màn hình. Thả tối đa 5 file từ nhiều thư mục vào, rồi kéo từng file ra đúng chỗ cần.",["Lắc chuột khi kéo file, hoặc nhấn ⌃⌥S","Kéo file ra đúng chỗ cần, có Hoàn tác","Kệ chỉ nhớ đường dẫn, không chép file nào"],("mintdrop-ke-tha-file-mac/","Cách dùng Mintdrop"),"mintdrop.jpg","Kệ Mintdrop nổi trên Tidymint, đang giữ bốn file"),
         ("menubar","Mintbar","Menu bar gọn lại, icon nào cần vẫn chỉ một cú bấm","Gom icon trên menu bar vào sau một icon nhóm do bạn chọn. Bấm icon nhóm, các app mở ra ngay bên dưới; rồi bấm một app để mở menu của nó.",["Hai nhóm, mỗi nhóm tối đa 4 app","Chọn một trong 12 icon cho mỗi nhóm","Mặc định tắt, chỉ khi bạn bật thì macOS mới hỏi quyền"],("mintbar-gon-thanh-menu-mac/","Cách dùng Mintbar"),"mintbar.jpg","Trang Mintbar liệt kê các app trên menu bar trong hai nhóm AI và Kết nối")],
  more_h="Ngoài việc dọn: ba công cụ cho việc hằng ngày, tắt sẵn, bạn bật mới chạy",
  more=[("tiling","Mintangle","Xếp cửa sổ bằng phím tắt, hoặc kéo cửa sổ vào cạnh hay góc màn hình.","mintangle-xep-cua-so-mac/","Xem cách dùng"),("shelf","Mintdrop","Kệ thả file: lắc chuột khi đang kéo để gom file từ nhiều nơi, rồi kéo từng file ra chỗ cần.","mintdrop-ke-tha-file-mac/","Xem cách dùng"),("menubar","Mintbar","Menu bar gọn: gom icon vào sau một icon nhóm, bấm để xoè các app ra.","mintbar-gon-thanh-menu-mac/","Xem cách dùng")],
  band_h="Mười hai công cụ. Một app nhỏ, miễn phí.", band_p="Không tài khoản, không thuê bao, không quảng cáo. Tải về, quét thử, xem giải phóng được bao nhiêu.",
  open_tag="Làm công khai", open_h="Không giấu gì, không phải đăng ký", open_lead="Tidymint là một dự án nhỏ, phần dọn dẹp là mã nguồn mở. Bạn đọc được phần code đó, theo dõi từng bản phát hành và báo lỗi công khai.",
  open=[("source",GH,"Mã nguồn","Đọc mã phần dọn dẹp trên GitHub."),("changelog","lich-su-cap-nhat/","Lịch sử cập nhật","Mỗi bản thay đổi những gì."),("privacy",GH+"/blob/main/PRIVACY.md","Quyền riêng tư","Bảo vệ quyền riêng tư: không cần mạng, không tài khoản, file không rời máy."),("bug",GH+"/issues","Báo lỗi","Lỗi được báo công khai và có người trả lời.")],
  specs=[("Cần","macOS 14+"),("Chip","Apple, Intel"),("Giá","Miễn phí"),("Giấy phép","MIT"),("Bản mới nhất",'v<span class="ver">{v}</span>'),("Mã nguồn",'<a href="%s">GitHub</a>' % GH)],
  faq_tag="Hỏi đáp",
  shot_alt="Trang đầu Tidymint sau khi quét: phần an toàn để dọn, chia nhóm và ghi dung lượng", byapp_alt="Dọn theo ứng dụng: bộ nhớ đệm Zalo chọn sẵn, ảnh tin nhắn xếp theo tháng", lens_alt="Bản đồ bong bóng cho thấy thư mục nào chiếm ổ MacBook", dupes_alt="Tìm file trùng trên MacBook, đánh dấu bản giữ lại", cleanup_alt="Chi tiết dọn dẹp: bộ nhớ đệm và nhật ký xếp theo dung lượng", vs_more='So sánh chi tiết: <a href="cleanmymac-mien-phi/">CleanMyMac miễn phí? Lựa chọn hợp pháp</a> · Hướng dẫn: <a href="xoa-ung-dung-macbook/">cách xoá ứng dụng trên MacBook sạch hoàn toàn</a>',
  vs_tag="Vì sao chọn Tidymint", vs_h="Dọn thoải mái, không sợ xoá nhầm",
  vs_bad_h="App dọn dẹp trả phí thường gặp", vs_bad=["Trả tiền bản quyền hoặc thuê bao, lên đời bản lớn thường tốn thêm","Mã nguồn đóng: không biết app xoá những gì","Có app dùng cảnh báo hù doạ để giục mua","Bản crack là đường lây mã độc rất phổ biến"],
  vs_good_h="Tidymint", vs_good=["Miễn phí, không cần tài khoản, không thuê bao","Lõi dọn dẹp mã nguồn mở (MIT): ai cũng đọc được","Không hù doạ, không có nút “giải phóng RAM” cho có","Chỉ chuyển vào Thùng rác, bạn tự đổ"],
  def_tag="Nên biết", def_h="“Dữ liệu hệ thống” trên Mac là gì?",
  def_p="Trong <b>Cài đặt hệ thống › Cài đặt chung › Dung lượng</b>, macOS gom mọi thứ không xếp được vào mục <b>Dữ liệu hệ thống</b> (System Data). Mục này hay phình lên hàng chục GB và khó xem bằng Finder.",
  def_li=["Bộ nhớ đệm, nhật ký, file tạm của app và trình duyệt","Phần sót lại của app đã xoá","Bản chụp Time Machine trên máy và file cài đặt cũ","Với người làm AI: file model và bộ nhớ đệm thư viện"],
  def_p2="Tidymint chỉ ra mục nào đang phình to trên máy bạn và đưa bộ nhớ đệm, nhật ký, phần sót của app vào Thùng rác. Bản chụp Time Machine thì để macOS tự lo, máy sẽ tự xoá khi thiếu chỗ.",
  mq_items=["Dọn dẹp miễn phí","Lõi mã nguồn mở","File không rời máy","Dọn nhầm? Có thể hoàn tác."], mq_lbl="Có tên trong",
  how_tag="Cách dùng", how_h="Ba bước, bạn luôn là người quyết",
  how=[("Quét","Một cú bấm quét bộ nhớ đệm, nhật ký, file lớn."),("Xem lại","Mọi thứ được nhóm, đo và giải thích rõ."),("Dọn","Phần đã chọn vào Thùng rác, hoàn tác được.")],
  feat_tag="Tính năng", feat_h="Đủ công cụ để lấy lại dung lượng",
  feat_lead="Sáu công cụ cho những thứ hay làm đầy máy, thêm vài tiện ích nhỏ. Công cụ nào cũng cho bạn xem trước, chỉ dọn khi bạn chọn.",
  use_tag="Dành cho", use_h="Ai hay đầy ổ nhất",
  uses=[("office","Dân văn phòng","Zalo, Outlook, Slack đầy ảnh và file đính kèm."),("video","Làm video, ảnh","CapCut, file xuất, bản nháp render, ảnh trùng."),("dev","Lập trình viên","node_modules, npm, Homebrew, bản build cũ, model AI."),("unknown","Đầy ổ, không rõ vì sao","Dữ liệu hệ thống và “Khác” phình to: bộ nhớ đệm, snapshot Time Machine, sao lưu iPhone cũ.")],
  faq_h="Trước khi tải về",
  faq=[("Tidymint có miễn phí thật không?","Phần dọn dẹp miễn phí, không tài khoản, không thuê bao. Lõi dọn dẹp là mã nguồn mở theo giấy phép MIT."),
       ("Có an toàn không?","Tidymint chỉ chuyển vào Thùng rác, Hoàn tác trả lại lần dọn vừa rồi. Ảnh, Mail, mật khẩu, thư mục đám mây và bộ nhớ đệm hệ thống không bao giờ bị động tới."),
       ("Dọn Zalo có mất tin nhắn không?","Không. Tidymint chỉ chọn sẵn bộ nhớ đệm, thứ Zalo tự tạo lại. Tin nhắn và dữ liệu đăng nhập thì Tidymint tuyệt đối không đọc hay đụng tới. Ảnh, video, file trong tin nhắn xếp theo tháng, chỉ vào Thùng rác khi bạn tự chọn. App nhắc tắt Zalo trước khi dọn."),
       ("Tải ở đâu cho an toàn?","Chỉ tải từ tidymint.app hoặc trang phát hành trên GitHub. Tidymint không có trang web nào khác. Thấy ở chỗ khác thì không phải của chúng tôi. Đừng tải bản crack của app dọn máy: đó là đường lây mã độc đánh cắp mật khẩu hay gặp trên Mac."),
       ("Lần đầu mở Tidymint thế nào?","Bấm đúp, rồi bấm Mở khi macOS hỏi. Tidymint có chữ ký Developer ID và được Apple công chứng."),
       ("App có gửi dữ liệu của tôi đi không?","Không gửi file, tên file hay những gì bạn gõ và copy. App tự kiểm bản mới, mỗi ngày kèm vài số liệu sử dụng. Chi tiết ở trang Quyền riêng tư."),
       ("Kiểm tra file trùng bảo vệ dự án thế nào?","Khai thư mục dự án một lần ở Cài đặt. Trước khi xoá file trùng, Tidymint tìm trong các thư mục đó: file nào còn được script hay skill gọi tên sẽ gắn nhãn đỏ và bỏ tick. Chưa khai thư mục thì app nhắc trước."),
       ("Khác gì CleanMyMac?","Dọn dẹp miễn phí, lõi mã nguồn mở. Ngoài dọn ổ đĩa, Tidymint còn gom icon menu bar, xếp cửa sổ và giữ file đang làm trong tầm tay. App không có bộ quét riêng mà dựa vào lớp bảo vệ sẵn của macOS (XProtect, Gatekeeper); CleanMyMac có bộ quét riêng và thu phí thuê bao."),
       ("Có nút “giải phóng RAM” không?","Không. macOS tự quản lý bộ nhớ, ép xả RAM thường làm máy chậm hơn chứ không nhanh hơn. Nếu bật, icon trên menu bar chỉ báo khi RAM dùng trên 90%."),
       ("Chạy trên máy nào?","macOS 14 trở lên, cả máy chip Apple silicon lẫn chip Intel."),
       ("Có bản Windows hay iPhone không?","Không. Tidymint chỉ làm cho macOS. iPhone cũng không: iOS không cho app dọn dữ liệu của app khác.")],
  inst_h="Cài đặt", inst_lead="Cần macOS 14 trở lên, chạy được cả máy chip Apple silicon và chip Intel.",
  inst_note="Tidymint có chữ ký Developer ID và được Apple công chứng.",
  inst=[("Tải về",'Bấm <a href="%s">Tải Tidymint</a>, mở <b>Tidymint.zip</b> trong Downloads, kéo <b>Tidymint</b> vào thư mục <b>Ứng dụng</b> (Applications).' % DL),
        ("Mở lần đầu",'Nhấp đúp Tidymint, rồi bấm <b>Mở</b> khi macOS hỏi. <a href="cai-dat/">Hướng dẫn từng bước có ảnh</a>.'),
        ("Truy cập toàn bộ ổ đĩa <span class=\"opt\">không bắt buộc</span>",'Trong Quyền riêng tư &amp; Bảo mật, mở <b>Truy cập toàn bộ ổ đĩa</b> và bật Tidymint để quét được cả Mail, Tin nhắn, Library. <a href="cai-dat/#s6">Xem cách làm</a>.')],
  inst_small='Các bước mở app theo hướng dẫn chính thức của Apple: <a href="https://support.apple.com/102445">Mở app an toàn trên máy Mac</a>. Mã phần dọn dẹp công khai trên <a href="%s">GitHub</a>.' % GH,
  sign_h="Nhận tin khi có bản mới", sign_p="Mẹo giữ máy gọn và thông báo phiên bản mới, mỗi tháng tối đa một thư.", sign_ph="ten@example.com", sign_btn="Đăng ký",
  consent="Nhận thông tin cập nhật mới nhất. Huỷ bất kỳ lúc nào.",
  end_h='Giữ MacBook luôn <span class="mt">như mới.</span>', end_btn2="Hướng dẫn", end_p="Miễn phí, mã nguồn mở, mọi thứ luôn vào Thùng rác trước.",
  tagline="Keep your Mac in mint condition.",
  f_blurb="Ứng dụng dọn dẹp MacBook miễn phí, mã nguồn mở. Trang chính thức duy nhất: tidymint.app, tải chỉ từ GitHub.",
  f_cols=[("Sản phẩm",[("#tinh-nang","Tính năng"),("#cach-dung","Cách dùng"),("#cai-dat","Cài đặt"),("lich-su-cap-nhat/","Lịch sử cập nhật"),(GH+"/releases","Các phiên bản"),("ung-ho/","Ủng hộ dự án")]),
          ("Hướng dẫn",[("cai-dat/","Cài đặt từng bước"),("mac-tu-day-o/","Mac tự đầy ổ"),("zalo-chiem-dung-luong-macbook/","Zalo chiếm dung lượng"),("adobe-chiem-dung-luong-mac/","Adobe chiếm dung lượng"),("cleanmymac-mien-phi/","CleanMyMac miễn phí?"),("xoa-ung-dung-macbook/","Xoá ứng dụng trên MacBook"),(GH,"Mã nguồn"),(GH+"/issues","Báo lỗi")]),
          ("Pháp lý",[("an-toan/","An toàn và minh bạch"),(GH+"/blob/main/PRIVACY.md","Quyền riêng tư"),(GH+"/blob/main/LICENSE","Giấy phép MIT"),("mailto:hello@tidymint.app","hello@tidymint.app")])],
  follow="Theo dõi Tidymint", copy="© 2026 Tidymint", extra_footer=' · Cùng tác giả: <a href="https://concao.org/?utm_source=tidymint&amp;utm_medium=web&amp;utm_campaign=footer">Cồn Cào</a>',
  msg=dict(bad="Email chưa đúng.",sending="Đang gửi...",ok="Cảm ơn bạn! Đã đăng ký.",err="Chưa gửi được, bạn thử lại sau nhé."),
  src="website-vi", img="../", shot="", aria_lang="Ngôn ngữ", top="Lên đầu trang",
  ck_text="Website dùng cookie Google Analytics để đếm lượt truy cập.", ck_yes="Đồng ý", ck_no="Từ chối", ck_link="Cài đặt cookie", ck_more="Quyền riêng tư"),
}
# Home page copy rewritten per context/27 (brand voice v2) and context/42 (website writing), approved on canvas 15/11/2026.
# Mint = tidy in five areas: disk, menu bar, windows, drag and drop, copy and paste (Mintclip, from its release on).
T["vi"].update(dict(
  nav=[("#tinh-nang","Tính năng"),("huong-dan/","Hướng dẫn"),("#hoi-dap","Hỏi đáp"),(GH,"GitHub")],
  title="Dọn MacBook, gỡ app sạch, chia đôi màn hình | Tidymint",
  desc="Dọn dẹp miễn phí, thay CleanMyMac: gỡ app sạch, xoá bộ nhớ đệm Zalo, Chrome. Gom icon thanh menu, chia đôi màn hình. Dọn nhầm vẫn hoàn tác được.",
  eyebrow=("#moi", "Mới ở 0.6.0: Mintbar gom icon menu bar"),
  h1='Ổ đĩa thoáng. Gọn menu.<br><span>Cửa sổ đúng chỗ.</span>',
  sub="Tidymint dọn dung lượng, gom icon menu bar, xếp cửa sổ, giữ file đang làm và những gì bạn vừa copy trong tầm tay. Để MacBook luôn như mới.",
  cta1="Tải Tidymint", cta_how="Xem cách dùng",
  reassure="Dọn dẹp miễn phí · Không tài khoản · Có tiếng Việt",
  trust=[("free","Dọn dẹp miễn phí","Không tài khoản, không thuê bao."),("privacy","Bảo vệ quyền riêng tư","Không cần mạng, file không rời máy."),("undo","Dọn nhầm vẫn lấy lại được","Mọi thứ chỉ vào Thùng rác, hoàn tác bằng một cú bấm."),("source","Lõi mã nguồn mở","Mã phần dọn dẹp công khai theo giấy phép MIT.<br><a href=\"an-toan/\">Xem bằng chứng →</a>"),("listed","Có tên trong",LISTED)],
  bar_alt=("Menu bar trên Mac chật kín icon app trước khi dùng Mintbar","Cùng menu bar khi bật Mintbar: các app nằm sau hai icon nhóm AI và Tools"),
  area_tag="Tính năng", area_h="Gọn từ ổ đĩa tới màn hình", area_lead="Bừa bộn chỗ nào? Gọn gàng chỗ đó.",
  areas=[("lens","Gọn ổ đĩa","Sáu công cụ dọn, có Hoàn tác.","#don-o-dia"),("menubar","Gọn menu","Mintbar gom icon vào nhóm.","#mintbar"),("tiling","Gọn cửa sổ","Mintangle xếp cửa sổ bằng một phím.","#mintangle"),("shelf","Gọn kéo thả","Mintdrop giữ file tạm trên một chiếc kệ.","#mintdrop"),("clip","Gọn copy","Mintclip giữ những gì bạn copy.","#mintclip")],
  disk_id="don-o-dia", disk_tag="Gọn ổ đĩa", disk_h="Lấy lại dung lượng", disk_lead="Không gì bị dọn cho tới khi bạn bấm Dọn.",
  disk=[("byapp","Dọn Zalo mà không mất tin nhắn","Tin nhắn và đăng nhập được khoá, không đụng tới.",("zalo-chiem-dung-luong-macbook/","Zalo chiếm dung lượng MacBook")),
        ("smart","Quét một lần, thấy hết","Phần an toàn chọn sẵn, còn lại bạn quyết.",None),
        ("lens","Cả ổ đĩa, một hình","Bong bóng càng to, thư mục càng nặng.",("mac-tu-day-o/","Vì sao Mac tự đầy ổ?")),
        ("apps","Gỡ app, không sót gì","Gỡ luôn bộ nhớ đệm và file đi kèm.",("xoa-ung-dung-macbook/","Cách xoá app sạch hoàn toàn")),
        ("large","Tìm thứ đang chiếm ổ","Mọi file trên 100 MB trong một danh sách.",None),
        ("dupes","Xoá file trùng mà không lo hỏng dự án","Luôn giữ một bản, file dự án được bảo vệ.",None)],
  minis=[("undo","Hoàn tác","Một cú bấm trả lần dọn về chỗ cũ."),("startup","Khởi động cùng máy","Kiểm tra app nào đang chạy ngầm."),("leaf","Theo dõi ổ đĩa","Icon menu bar cập nhật thực tế tình trạng ổ.")],
  tools=[("menubar","Gọn menu · Mintbar","Tối ưu menu bar","Mintbar gom icon theo nhóm, một bấm để xem thêm.",["Hết lo tai thỏ","Bấm là mở","Nhóm theo việc"],("mintbar-gon-thanh-menu-mac/","Cách dùng Mintbar"),None,None,"2 nhóm, mỗi nhóm 4 app. Bật thì macOS mới hỏi quyền.","mintbar"),
         ("tiling","Gọn cửa sổ · Mintangle","Hết kéo tay chỉnh cỡ","Mintangle xếp cửa sổ bằng một phím tắt hoặc một cú kéo.",["Một phím, nửa màn hình","Kéo vào mép là xếp","4 góc, 4 cửa sổ"],("mintangle-xep-cua-so-mac/","Cách dùng Mintangle"),"mintangle.jpg","Trang Mintangle liệt kê phím tắt xếp cửa sổ: nửa màn hình và góc","11 thao tác cơ bản. Bật thì macOS mới hỏi quyền Trợ năng.","mintangle"),
         ("shelf","Gọn kéo thả · Mintdrop","Gom một nơi. Thả đúng chỗ.","Kệ nhỏ nổi trên màn hình, thả vào rồi kéo ra nơi cần.",["Lắc là có kệ","Xem nhanh trong kệ","Kéo nhầm? Có thể hoàn tác."],("mintdrop-ke-tha-file-mac/","Cách dùng Mintdrop"),"mintdrop.jpg","Kệ Mintdrop nổi trên Tidymint, đang giữ bốn file","Kệ chỉ nhớ đường dẫn, không chép file.","mintdrop"),
         ("clip","Gọn copy · Mintclip","Copy rồi, tìm lại được.","Mintclip giữ những gì bạn copy tới khi bạn xoá, bấm là dán lại.",["Bấm là dán, không cần ⌘V","Gõ là tìm, cả chữ trong ảnh","Bỏ qua trình quản lý mật khẩu"],("mintclip-lich-su-clipboard-mac/","Cách dùng Mintclip"),"mintclip.jpg","Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu","Tắt sẵn, chạy từ macOS 14. Bật thì macOS hỏi quyền dán từ app khác. Lưu trên máy, không gửi đi đâu.","mintclip")],
  pain_h="Ba nỗi lo và cách giải quyết",
  pains=[("“Dọn ổ một app, menu bar một app, cửa sổ lại app khác.”","Một app, năm việc","Ổ đĩa, menu bar, cửa sổ, kéo thả và copy dán."),
         ("“Zalo ăn hết ổ, mà xoá thì sợ mất tin nhắn, mất ảnh chứng từ.”","Dọn mà không mất tin nhắn","Chỉ dọn bộ nhớ đệm, tin nhắn vẫn khoá."),
         ("“Lỡ xoá nhầm file quan trọng thì sao?”","Lấy lại được, không mất gì","Chưa đổ Thùng rác là chưa mất gì.")],
  vs_h="Ít app hơn. Không mất gì.",
  vs_bad_h="Mỗi việc một app riêng",
  vs_bad=["Năm app để cài, cập nhật, cấp quyền","Trả tiền bản quyền hoặc thuê bao, lên đời bản lớn thường tốn thêm","Mã nguồn đóng: không biết app xoá những gì","Có app dùng cảnh báo hù doạ để giục mua"],
  vs_good=["Ổ đĩa, menu bar, cửa sổ, kéo thả, copy dán trong một app","Dọn dẹp miễn phí, không tài khoản, không thuê bao","Lõi dọn dẹp mã nguồn mở (MIT): ai cũng đọc được","Chỉ chuyển vào Thùng rác, bạn tự đổ"],
  use_h="Ai cần máy gọn nhất",
  uses=[("office","Dân văn phòng","Zalo, Outlook, Slack đầy ảnh và file đính kèm."),("video","Làm video, ảnh","CapCut, file xuất, bản nháp render, ảnh trùng."),("dev","Lập trình viên","node_modules, Homebrew, bản build cũ, model AI."),("menubar","Làm cả ngày trên Mac","Menu bar chật icon, cửa sổ chồng nhau, file nằm rải rác.")],
  open=[("source",GH,"Mã nguồn","Đọc mã phần dọn dẹp trên GitHub."),("changelog","lich-su-cap-nhat/","Lịch sử cập nhật","Mỗi bản thay đổi những gì."),("privacy",GH+"/blob/main/PRIVACY.md","Quyền riêng tư","Không cần mạng, không tài khoản, file không rời máy."),("bug",GH+"/issues","Báo lỗi","Lỗi được báo công khai và có người trả lời.")],
  faq=[("Tidymint có miễn phí không?","Dọn dẹp miễn phí, không tài khoản, không thuê bao. Lõi dọn dẹp là mã nguồn mở theo giấy phép MIT."),
       ("Ngoài dọn dẹp, Tidymint làm được gì?","Gom icon menu bar (Mintbar), xếp cửa sổ bằng phím tắt hay một cú kéo (Mintangle), giữ file trên kệ nhỏ khi kéo thả (Mintdrop), giữ những gì bạn copy để dán lại (Mintclip). Mỗi công cụ tắt sẵn, bạn bật mới chạy."),
       ("Có an toàn không?","Tidymint chỉ chuyển vào Thùng rác, không xoá vĩnh viễn. Dọn xong vẫn bấm Hoàn tác được."),
       ("Dọn Zalo có mất tin nhắn không?","Không. Tin nhắn và đăng nhập bị khoá, Tidymint không đọc hay đụng tới."),
       ("Cách chia đôi màn hình MacBook?","Bật Mintangle, nhấn phím tắt hoặc kéo cửa sổ vào mép màn hình, cửa sổ vào nửa màn hình hay một góc."),
       ("Cách xóa ứng dụng trên MacBook sạch hoàn toàn?","Mở Gỡ app, chọn app. App và mọi file đi kèm hiện ra trước, bạn xem rồi mới chuyển vào Thùng rác."),
       ("Cách xoá bộ nhớ đệm trên MacBook?","Mở Dọn ngay. Bộ nhớ đệm an toàn được chọn sẵn, tin nhắn và đăng nhập được khoá."),
       ("Mintbar có giúp với tai thỏ không?","Có. Gom bớt icon vào nhóm, menu bar lại đủ chỗ. Bấm icon nhóm là mở các app bên trong."),
       ("Sao Mintbar, Mintangle xin quyền?","Để đọc menu bar và di chuyển cửa sổ. macOS chỉ hỏi khi bạn bật. Những gì trên màn hình không rời máy. Chi tiết ở trang An toàn."),
       ("Lần đầu mở Tidymint thế nào?","Bấm đúp, rồi bấm Mở khi macOS hỏi. Tidymint có chữ ký Developer ID và được Apple công chứng."),
       T["vi"]["faq"][3], T["vi"]["faq"][5],
       ("Chạy trên máy nào?","macOS 14 trở lên, cả chip Apple silicon lẫn Intel. Không có bản Windows hay iPhone.")],
  inst_h="Cài đặt", inst_title="Bốn bước, một phút.", inst_sum="Tải về, kéo vào Ứng dụng, mở và bấm Mở. Cần macOS 14 trở lên.", inst_link=("cai-dat/","Cài đặt từng bước, có ảnh"),
  end_p="Dọn dẹp miễn phí, lõi mã nguồn mở, mọi thứ luôn vào Thùng rác trước.", end_btn2="Hướng dẫn", end_btn2_href="huong-dan/",
  f_blurb="App giữ MacBook gọn gàng: dọn dung lượng, gọn menu bar, xếp cửa sổ, kéo thả gọn, copy dán gọn. Trang chính thức duy nhất: tidymint.app, tải chỉ từ GitHub.",
  f_cols=[("Sản phẩm",[("#tinh-nang","Tính năng"),("#cai-dat","Cài đặt"),("lich-su-cap-nhat/","Lịch sử cập nhật"),(GH+"/releases","Các phiên bản"),("ung-ho/","Ủng hộ dự án")])] + T["vi"]["f_cols"][1:],
))
T["en"].update(dict(
  nav=[("#features","Features"),("guides/","Guides"),("#faq","FAQ"),(GH,"GitHub")],
  eyebrow=("#new", "New in 0.6.0: Mintbar groups your menu bar icons"),
  h1='More space. A calmer menu bar.<br><span>Windows in place.</span>',
  sub="Tidymint frees up disk space, groups your menu bar icons, snaps windows and keeps the files you’re working on, and what you just copied, close. One small app to keep your Mac in mint condition.",
  cta1="Download Tidymint", cta_how="See how it works",
  reassure="Free to clean · No account · No ads",
  trust=[("free","Free to clean","No account, no subscription."),("privacy","Privacy protected","Works offline, your files stay put."),("undo","Undo a wrong clean","Everything goes to the Trash, undo in one click."),("source","Open-source core","The cleaning code is public under the MIT licence.<br><a href=\"safety/\">See the proof →</a>"),("listed","Listed in",LISTED)],
  area_tag="Features", area_h="Tidy from disk to desktop", area_lead="Messy somewhere? Tidy it up.",
  areas=[("lens","A tidy disk","Six cleaning tools, with Undo.","#disk"),("menubar","A tidy menu bar","Mintbar groups your icons.","#mintbar"),("tiling","Tidy windows","Mintangle snaps windows with one key.","#mintangle"),("shelf","Tidy drag and drop","Mintdrop holds files on a shelf.","#mintdrop"),("clip","Tidy copy and paste","Mintclip keeps what you copy.","#mintclip")],
  disk_id="disk", disk_tag="A tidy disk", disk_h="Get your space back", disk_lead="Nothing goes until you click Clean.",
  disk=[("byapp","Clean apps, keep your chats","Caches go. Chats and logins stay locked.",None),
        ("smart","One scan, all of it","Safe items pre-selected, you decide the rest.",None),
        ("lens","Your whole disk, one view","Bigger bubble, heavier folder.",("mac-storage-keeps-filling-up/","Why your Mac fills up")),
        ("apps","Remove apps, leftovers too","Caches and support files go with it.",None),
        ("large","Find what fills your disk","Every file over 100 MB in one list.",None),
        ("dupes","Remove duplicates, keep your projects safe","One copy always kept, project files protected.",None)],
  minis=[("undo","Undo","One click puts the last clean back."),("startup","Login items","Check what runs in the background."),("leaf","Disk at a glance","The menu bar icon shows live disk status.")],
  tools=[("menubar","A tidy menu bar · Mintbar","A better menu bar","Mintbar groups your icons. One click shows the rest.",["Notch? No problem","Click to open","Grouped by task"],("mintbar-tidy-menu-bar-mac/","How Mintbar works"),None,None,"2 groups, 4 apps each. macOS asks for permission only when you turn it on.","mintbar"),
         ("tiling","Tidy windows · Mintangle","No more dragging to resize","Mintangle snaps windows with one shortcut or one drag.",["One key, half the screen","Drag to the edge, done","4 corners, 4 windows"],("mintangle-window-tiling-mac/","How Mintangle works"),"mintangle.jpg","Mintangle page listing window shortcuts for halves and corners","11 basic actions. macOS asks for Accessibility only when you turn it on.","mintangle"),
         ("shelf","Tidy drag and drop · Mintdrop","Gather in one place. Drop where it goes.","A small floating shelf. Drop files in, drag them out.",["Shake for a shelf","Quick Look on the shelf","Dropped it wrong? Undo."],("mintdrop-drop-shelf-mac/","How Mintdrop works"),"mintdrop.jpg","Mintdrop shelf floating over Tidymint with four files on it","The shelf remembers paths, it never copies files.","mintdrop"),
         ("clip","Tidy copy and paste · Mintclip","Copied once, found again.","Mintclip keeps what you copy until you delete it, one click pastes it back.",["Click to paste, no ⌘V needed","Type to find it, even text in images","Password managers are skipped"],("mintclip-clipboard-history-mac/","How Mintclip works"),"mintclip.jpg","The Mintclip list floating over Tidymint’s Mintclip page, holding text, links, an image and a colour code","Off by default, runs on macOS 14 and later. macOS asks once to allow pasting from other apps. Kept on your Mac, nothing is sent.","mintclip")],
  title="Mac Cleaner, Menu Bar Manager and Window Snapping | Tidymint",
  desc="Free to clean. Uninstall apps fully, clear caches, group menu bar icons, snap windows, keep files on a shelf. Every clean can be undone.",
  pain_h="Three worries, and how we solve them",
  pains=[("“Five apps just to keep one Mac tidy.”","One app, five jobs","Disk, menu bar, windows, drag and drop, copy and paste."),
         ("“My chat app fills the disk, but I’m scared to lose messages.”","Clean without losing chats","Only caches go, chats stay locked."),
         ("“What if I delete something important?”","Get it back, lose nothing","Nothing is gone until you empty the Trash.")],
  vs_h="Fewer apps. Nothing lost.",
  vs_bad_h="A separate app for each job",
  vs_bad=["Five apps to install, update and grant access","Paid licence or subscription, major upgrades often cost extra","Closed source: you cannot see what it deletes","Some push a purchase with alarming warnings"],
  vs_good=["Disk, menu bar, windows, drag and drop, copy and paste in one app","Free to clean, no account, no subscription","Open-source cleaning core (MIT): anyone can read it","Only moves things to the Trash, you empty it"],
  use_h="Who needs a tidy Mac most",
  uses=[("office","Office work","Chat and mail apps full of photos and attachments."),("video","Video and photo","Exports, render drafts, duplicate photos."),("dev","Developers","node_modules, Homebrew, old builds, AI models."),("menubar","All day on a Mac","A crowded menu bar, stacked windows, files everywhere.")],
  faq=[("Is Tidymint free?","Cleaning is free, with no account and no subscription. The cleaning core is open source under the MIT licence."),
       ("What does it do besides cleaning?","It groups menu bar icons (Mintbar), snaps windows with a shortcut or a drag (Mintangle) holds files on a small shelf while you drag (Mintdrop) and keeps what you copy so you can paste it again (Mintclip). Each one stays off until you turn it on."),
       ("Is it safe?","Tidymint only moves things to the Trash, never deletes for good. You can Undo after cleaning."),
       ("How do I split screen on Mac?","Turn on Mintangle, then press a shortcut or drag a window to the screen edge. It snaps to half the screen or a corner."),
       ("How do I uninstall an app on Mac completely?","Open Uninstaller and pick the app. It shows the app and every leftover file first, then moves them to the Trash."),
       ("How do I clear cache on Mac?","Open Clean Now. Safe caches are pre-selected; chats and logins stay locked."),
       ("Does Mintbar help with the notch?","Yes. Group a few icons and the rest fit beside the notch. Click a group to open its apps."),
       ("Why do Mintbar and Mintangle ask for permissions?","To read the menu bar and move windows. macOS asks only when you turn them on. What is on your screen never leaves your Mac. Details are on the Safety page."),
       ("How do I open Tidymint the first time?","Double-click it, then click Open when macOS asks. Tidymint is signed with Developer ID and notarized by Apple."),
       T["en"]["faq"][2], T["en"]["faq"][4],
       ("Which Macs are supported?","macOS 14 or later, on Apple silicon and Intel. There is no Windows or iPhone version.")],
  inst_h="Install", inst_title="Four steps, one minute.", inst_sum="Download, drag to Applications, open it and click Open. Needs macOS 14 or later.", inst_link=("install/","Step-by-step install, with screenshots"),
  end_p="Free to clean, open-source core, and everything goes to the Trash first.", end_btn2="Guides", end_btn2_href="guides/",
  f_blurb="Keeps your Mac tidy: disk space, menu bar, windows, drag and drop, copy and paste. The only official site is tidymint.app; downloads come only from GitHub.",
  f_cols=[("Product",[("#features","Features"),("#install","Install"),("changelog/","Changelog"),(GH+"/releases","Releases"),("sponsor/","Sponsor")])] + T["en"]["f_cols"][1:],
))

# The release that opens sales (22/11/2026): Plus on the homepage, and the lines that stopped being true with it
# (trial and key need the network, the daily check carries usage counts and has no switch, the app is not all open source).
def _q(k, change=(), after=None, add=None):
    """The FAQ with answers replaced by question, and one question added after another. Stops on a question that is gone."""
    out, left = [], dict(change)
    for q, a in T[k]["faq"]:
        out.append((q, left.pop(q, a)))
        if q == after:
            out.append(add); after = None
    if left or after:
        raise SystemExit("STOP: homepage FAQ question not found: %s" % (after or list(left)))
    return out

def _with_plus(k, label):
    n = list(T[k]["nav"])
    n.insert(2, ("plus/", "Plus"))   # after Guides
    (h, links), *rest = T[k]["f_cols"]
    return dict(nav=n, f_cols=[(h, [links[0], ("plus/", label)] + links[1:])] + rest)

def _tools(k, more, clip_p, clip_fine):
    out = []
    for ic, tg, h3, p_, bl, link, im, alt, fine, aid in T[k]["tools"]:
        if aid == "mintclip":
            p_, fine = clip_p, clip_fine
        out.append((ic, tg, h3, p_, bl, link, im, alt, '%s <a class="plus-more" href="plus/?tu=%s">%s\u00a0\u2192</a>' % (fine, aid, more), aid))
    return out

T["vi"].update(dict(
  **_with_plus("vi", "Tidymint Plus"),
  eyebrow=("plus/", "Mới: Mintclip và Tidymint Plus"),
  trust=[(a, b, "Dọn không cần mạng, file không rời máy.") if a == "privacy" else (a, b, c) for a, b, c in T["vi"]["trust"]],
  open=[(a, h, b, "Dọn không cần mạng, không tài khoản, file không rời máy.") if a == "privacy" else (a, h, b, c) for a, h, b, c in T["vi"]["open"]],
  tools=_tools("vi", "Mở thêm với Plus", "Mintclip giữ 100 mục bạn copy gần nhất, bấm là dán lại.",
               "Bật thì macOS hỏi quyền dán từ app khác. Lưu trên máy của bạn."),
  vs_bad=["Năm app để cài, cập nhật, cấp quyền", "Mua từng app hoặc trả thuê bao"] + T["vi"]["vs_bad"][2:],
  vs_good=[T["vi"]["vs_good"][0], "Dọn dẹp miễn phí. Plus mua một lần, không thuê bao"] + T["vi"]["vs_good"][2:-1] + ["Dọn là vào Thùng rác, có Hoàn tác"],
  fp=dict(id="mien-phi-va-plus", h='Dùng miễn phí. <span class="mt">Thêm khi cần.</span>',
    lead="Dọn dẹp miễn phí trọn vẹn. Plus dành cho lúc bạn cần công cụ Mint làm nhiều hơn.",
    free_h="Miễn phí", free_price="0 USD", free_note="Không hết hạn",
    free=["Dọn dẹp đầy đủ, có Hoàn tác", "Phần cơ bản của Mintangle, Mintclip, Mintbar, Mintdrop", "Không tài khoản, không thẻ"],
    plus_h="Tidymint Plus", plus_price="Từ 3,99 USD", plus_note="Mỗi công cụ. Trọn gói 10,99 USD.",
    plus=["Thêm tính năng cho Mintangle, Mintclip, Mintbar, Mintdrop", "Thêm Mintsort, sắp gọn Tải về và Desktop", "Mua một lần, dùng thử 14 ngày"],
    free_btn="Tải Tidymint", plus_btn="Xem Tidymint Plus"),
  faq=_q("vi", change={
      "Có an toàn không?": "Dọn là chuyển vào Thùng rác, bấm Hoàn tác được. Chỉ xoá hẳn khi bạn đổ Thùng rác, hoặc khi bạn bật Tự dọn Thùng rác của gói Plus (tắt sẵn).",
      "Tidymint có miễn phí không?": "Có. Dọn dẹp miễn phí trọn vẹn. Mintangle, Mintclip, Mintbar và Mintdrop có phần miễn phí, không hết hạn. Phần trả tiền là Tidymint Plus.",
      "Ngoài dọn dẹp, Tidymint làm được gì?": "Gom icon menu bar (Mintbar), xếp cửa sổ bằng phím tắt hay một cú kéo (Mintangle), giữ file trên kệ khi kéo thả (Mintdrop), giữ những gì bạn copy để dán lại (Mintclip). Plus có thêm Mintsort để sắp gọn Tải về và Desktop.",
      "App có gửi dữ liệu của tôi đi không?": "Không gửi file, tên file hay những gì bạn gõ và copy. App tự kiểm bản mới, mỗi ngày kèm vài số liệu sử dụng. Dùng thử và key chỉ cần nhận ra máy Mac của bạn. Đồng bộ iCloud của Plus tắt sẵn. Chi tiết ở trang Quyền riêng tư."},
    after="Tidymint có miễn phí không?",
    add=("Tidymint Plus có gì?", "Plus mở thêm tính năng cho các công cụ Mint và có thêm Mintsort. Mua một lần: 3,99 USD mỗi công cụ, hoặc 10,99 USD trọn gói, kèm tự dọn Thùng rác và đồng bộ cài đặt. Dùng thử 14 ngày, không cần thẻ.")),
))
T["en"].update(dict(
  **_with_plus("en", "Tidymint Plus"),
  eyebrow=("plus/", "New: Mintclip and Tidymint Plus"),
  trust=[(a, b, "Cleans offline, your files stay put.") if a == "privacy" else (a, b, c) for a, b, c in T["en"]["trust"]],
  open=[(a, h, b, "Cleans offline, no account, your files never leave your Mac.") if a == "privacy" else (a, h, b, c) for a, h, b, c in T["en"]["open"]],
  tools=_tools("en", "More with Plus", "Mintclip keeps your last 100 copies. One click pastes one back.",
               "macOS asks to allow pasting from other apps when you turn it on. Kept on your Mac."),
  vs_bad=["Five apps to install, update and grant access", "Pay for each app, or subscribe"] + T["en"]["vs_bad"][2:],
  vs_good=[T["en"]["vs_good"][0], "Free to clean. Plus is pay once, no subscription"] + T["en"]["vs_good"][2:-1] + ["Cleaning goes to the Trash, with Undo"],
  fp=dict(id="free-and-plus", h='Use it free. <span class="mt">Add when you need.</span>',
    lead="Cleaning is completely free. Plus is for when you need the Mint tools to do more.",
    free_h="Free", free_price="$0", free_note="No time limit",
    free=["Full cleaning, with Undo", "The basics of Mintangle, Mintclip, Mintbar and Mintdrop", "No account, no card"],
    plus_h="Tidymint Plus", plus_price="From $3.99", plus_note="Per tool. All five for $10.99.",
    plus=["More features in Mintangle, Mintclip, Mintbar and Mintdrop", "Adds Mintsort to tidy Downloads and Desktop", "Pay once, try it for 14 days"],
    free_btn="Download Tidymint", plus_btn="See Tidymint Plus"),
  faq=_q("en", change={
      "Is it safe?": "Cleaning moves things to the Trash, and you can Undo. Nothing is deleted for good unless you empty the Trash or turn on Trash rules in the full Plus set (off by default).",
      "Is Tidymint free?": "Yes. Cleaning is completely free. Mintangle, Mintclip, Mintbar and Mintdrop each have a free part with no time limit. The paid part is Tidymint Plus.",
      "What does it do besides cleaning?": "It groups menu bar icons (Mintbar), snaps windows with a shortcut or a drag (Mintangle), holds files on a shelf while you drag (Mintdrop) and keeps what you copy so you can paste it again (Mintclip). Plus adds Mintsort to tidy Downloads and Desktop.",
      "Does it send my data anywhere?": "Never your files, file names or what you type and copy. The app checks for updates by itself and adds a few usage numbers once a day. The trial and a key only need to recognize your Mac. iCloud sync in Plus is off until you turn it on. Details are on the Privacy page."},
    after="Is Tidymint free?",
    add=("What is Tidymint Plus?", "Plus adds features to the Mint tools, and Mintsort. Pay once: $3.99 per tool, or $10.99 for all five, which also brings Trash rules and settings sync. Try it for 14 days, no card needed.")),
))

IDS = {"en": dict(f="features", h="how", q="faq", i="install", s="signup"),
       "vi": dict(f="tinh-nang", h="cach-dung", q="hoi-dap", i="cai-dat", s="dang-ky")}

def marquee(t, img=None):
    img = t["img"] if img is None else img
    dot = '<span class="dot" aria-hidden="true">%s</span>' % icon("leaf", 20)
    g1 = '<div class="grp"@H@><span class="big">Keep your Mac in <span>mint condition.</span></span>' + dot + "".join('<span class="it"><span class="ic" aria-hidden="true">%s</span>%s</span>' % (icon(k, 20), x) for k, x in zip(("free", "source", "privacy", "undo"), t["mq_items"])) + dot + '</div>'
    g2 = '<div class="grp"@H@><span class="lbl">' + t["mq_lbl"] + '</span>' + "".join(b.replace("{img}", img) for b in BADGES) + '</div>'
    hid = lambda g: g.replace("@H@", ' aria-hidden="true"').replace("@T@", ' tabindex="-1"')
    vis = lambda g: g.replace("@H@", "").replace("@T@", "")
    mq = '<div class="mq"><div class="row">' + vis(g1) + hid(g1) + '</div><div class="row r2">' + vis(g2) + hid(g2) * 2 + '</div></div>'
    return mq

def page(k):
    t = T[k]; i = IDS[k]; img = t["img"]; shot = t["shot"]
    dlhint = json.dumps({"en": "Downloading Tidymint.zip. <a href=\"install/\">See how to install →</a>", "vi": "Đang tải Tidymint.zip. <a href=\"cai-dat/\">Xem cách cài →</a>"}[k])
    url = "https://tidymint.app/" + t["path"]
    ld = [
      {"@context":"https://schema.org","@type":"SoftwareApplication","name":"Tidymint","operatingSystem":"macOS 14 or later",
       "applicationCategory":"UtilitiesApplication","offers":[{"@type":"Offer","name":"Tidymint","price":"0","priceCurrency":"USD"},
                 {"@type":"Offer","name":"Tidymint Plus, 1 tool","price":"3.99","priceCurrency":"USD","url":url + "plus/"},
                 {"@type":"Offer","name":"Tidymint Plus, 5 tools","price":"10.99","priceCurrency":"USD","url":url + "plus/"}],
       "downloadUrl":DL,"url":url,"inLanguage":["en","vi"],"image":"https://tidymint.app/icon.png","publisher":{"@type":"Organization","name":"Tidymint","url":"https://tidymint.app/"}},
      ORG,
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faq"]]},
    ]
    nav = "".join('<a href="%s">%s</a>' % (h, l) for h, l in t["nav"])
    vi_on, en_on = ('class="on" ', '') if k == "vi" else ('', 'class="on" ')
    vi_href, en_href = ("./", "../") if k == "vi" else ("vi/", "./")
    ver = open(os.path.join(ROOT, "docs", "version.txt")).read().strip()
    dlp = os.path.join(ROOT, "docs", "downloads.txt")
    dln = open(dlp).read().strip() if os.path.exists(dlp) else ""
    dl = (' · <span class="dlc" data-sep="%s">%s<b class="dln">%s</b> %s</span>' % (t["dl_word"] and t["dl_sep"], icon("download", 14), "{:,}".format(int(dln)).replace(",", t["dl_sep"]), t["dl_word"])) if dln.isdigit() else ""
    V = lambda x: x.replace("{v}", ver).replace("{dl}", dl)
    ok = icon("check", 16)
    trust = "".join('<div%s><span class="ico">%s</span><b>%s</b>%s</div>' % (' class="lstc"' if a == "listed" else "", icon(a), b, c) for a, b, c in t["trust"])
    pains = "".join('<div class="stat pain"><span class="q">%s</span><b>%s</b><span>%s</span></div>' % x for x in t["pains"])
    fxrow = lambda rows, off=0: "".join('<div class="fx%s"><div class="fx-t"><span class="ico">%s</span><span class="tag">%s</span><h3>%s</h3><p>%s</p><ul>%s</ul>%s</div><div class="fx-i"><img src="%s%s" alt="%s" loading="lazy" width="1600" height="%d"></div></div>'
                 % (" flip" if n % 2 else "", icon(ic), tg, h3, p_, "".join("<li>%s<span>%s</span></li>" % (ok, b) for b in bl),
                    ('<a class="more" href="%s">%s <span class="arr r">→</span></a>' % more) if more else "", shot, im, alt, SHOT_H.get(im, 1079))
                 for n, (ic, tg, h3, p_, bl, more, im, alt) in enumerate(rows, off))
    bar = lambda cls, cap, f, alt, h: ('<figure%s><figcaption>%s</figcaption><img src="%s%s" alt="%s" width="900" height="%d" loading="lazy"></figure>'
                 % (cls, cap, img, f, alt, h))
    bars = ('<div class="fx-i bars">'
            + bar("", t["bar_cap"][0], "mintbar-before.jpg", t["bar_alt"][0], 60)
            + bar(' class="after"', t["bar_cap"][1], "mintbar-after.jpg", t["bar_alt"][1], 60)
            + bar(' class="after fan"', t["bar_cap3"], "mintbar-fan.jpg", t["bar_alt3"], 250) + '</div>')
    pic = lambda im, alt: bars if im is None else ('<div class="fx-i"><img src="%s%s" alt="%s" loading="lazy" width="1600" height="%d"></div>'
                 % (shot, im, alt, SHOT_H.get(im, 1079)))
    toolrow = lambda rows: "".join('<div class="fx%s" id="%s"><div class="fx-t"><span class="ico">%s</span><span class="tag">%s</span><h3>%s</h3><p>%s</p><ul>%s</ul><p class="fine">%s</p>%s</div>%s</div>'
                 % (" flip" if n % 2 else "", aid, icon(ic), tg, h3, p_, "".join("<li>%s<span>%s</span></li>" % (ok, b) for b in bl), fine,
                    ('<a class="more" href="%s">%s <span class="arr r">→</span></a>' % more) if more else "", pic(im, alt))
                 for n, (ic, tg, h3, p_, bl, more, im, alt, fine, aid) in enumerate(rows))
    tools = toolrow(t["tools"])
    areas = "".join('<a class="card" href="%s"><div class="hd"><span class="ico">%s</span><b>%s</b></div><span>%s</span></a>' % (h, icon(a), b, c) for a, b, c, h in t["areas"])
    disk = "".join('<div class="card"><div class="hd"><span class="ico">%s</span><b>%s</b></div><span>%s</span>%s</div>' % (icon(a), b, c, ('<a class="more" href="%s">%s →</a>' % l) if l else "") for a, b, c, l in t["disk"])
    more = "".join('<div><span class="ico">%s</span><p><b>%s</b><span>%s <a href="%s">%s →</a></span></p></div>' % (icon(a), b, c, d, e) for a, b, c, d, e in t["more"])
    minis = "".join('<div class="card"><div class="hd"><span class="ico">%s</span><b>%s</b></div><span>%s</span></div>' % (icon(a), b, c) for a, b, c in t["minis"])
    opn = "".join('<a class="card" href="%s"><div class="hd"><span class="ico">%s</span><b>%s</b></div><span class="small">%s</span></a>' % (h, icon(a), b, c) for a, h, b, c in t["open"])
    specs = "".join("<div><small>%s</small><b>%s</b></div>" % (a, V(b)) for a, b in t["specs"])
    uses = "".join('<div class="card"><div class="hd"><span class="ico">%s</span><b>%s</b></div><span>%s</span></div>' % (icon(k), h, d) for k, h, d in t["uses"])
    arr = '<span class="arr" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></span>'
    arr = '<span class="arr" aria-hidden="true">%s</span>' % icon("arrow", 20)
    how = arr.join('<div class="card"><div class="hd"><span class="n"></span><b>%s</b></div><span>%s</span></div>' % h for h in t["how"])
    mq = marquee(t)
    faq = "".join('<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), html.escape(a)) for q, a in t["faq"])
    inst = "".join('<li><span class="n">%d</span><h3>%s</h3><p>%s</p></li>' % (k+1, a, b.replace("{img}", img)) for k, (a, b) in enumerate(t["inst"]))
    fcols = "".join('<div><h3>%s</h3>%s</div>' % (h, "".join('<a href="%s">%s</a>' % l for l in links)) for h, links in t["f_cols"])
    m = t["msg"]
    fp = t["fp"]
    fpcol = lambda cls, h, price, note, items, btn: ('<div class="col%s"><h3>%s</h3><p class="amt">%s</p><p class="amt-note">%s</p><ul class="pts">%s</ul>%s</div>'
                 % (cls, h, price, note, "".join("<li>%s<span>%s</span></li>" % (ok, x) for x in items), btn))
    fpv = (fpcol("", fp["free_h"], fp["free_price"], fp["free_note"], fp["free"], '<a class="btn ghost lg" href="%s">%s <span class="arr">↓</span></a>' % (DL, fp["free_btn"]))
           + fpcol(" pl", fp["plus_h"], fp["plus_price"], fp["plus_note"], fp["plus"], '<a class="btn primary lg" href="plus/">%s <span class="arr r">→</span></a>' % fp["plus_btn"]))
    redirect = "" if k == "vi" else "try{if(!localStorage.getItem('tm-lang')&&/^vi\\b/i.test(navigator.language||'')&&!location.hash)location.replace('vi/')}catch(e){}\n"
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{THEME_HEAD}
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="https://tidymint.app/">
<link rel="alternate" hreflang="vi" href="https://tidymint.app/vi/">
<link rel="alternate" hreflang="x-default" href="https://tidymint.app/">
{head_icons(img)}
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="https://tidymint.app/{"vi/" if k == "vi" else ""}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
var tmC=null,tmN=false;try{{tmC=localStorage.getItem('tm-consent');var nt=new URLSearchParams(location.search).get('notrack');if(nt==='1')localStorage.setItem('tm-notrack','1');if(nt==='0')localStorage.removeItem('tm-notrack');if(localStorage.getItem('tm-notrack')==='1')tmN=true}}catch(e){{}}
if(navigator.webdriver)tmN=true;
if(tmN){{window['ga-disable-{GA_ID}']=true;document.addEventListener('DOMContentLoaded',function(){{var b=document.createElement('div');b.id='tm-nt';b.textContent='notrack';b.style.cssText='position:fixed;left:8px;bottom:8px;z-index:9999;font:11px/1 -apple-system,sans-serif;padding:4px 7px;border-radius:6px;background:rgba(0,0,0,.55);color:#fff;pointer-events:none';document.body.appendChild(b)}})}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:tmC==='yes'?'granted':'denied',wait_for_update:500}});
gtag('js',new Date());gtag('config','{GA_ID}');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{BASE_CSS}{EXTRA_CSS}{HOME_CSS}{THEME_CSS}</style>
</head>
<body id="top">
{MESH}
<div class="topnav"><div class="wrap"><nav>
  <a class="brand" href="./"><img src="{img}logo.svg" alt="" width="36" height="36"><span>Tidy<span class="mint">mint</span></span></a>
  <div class="navr"><div class="links">{nav}</div><a class="btn primary navcta" href="#{i["i"]}">{t["navcta"]}</a>{theme_switch(k)}<div class="lang" role="group" aria-label="{t["aria_lang"]}"><a {vi_on}href="{vi_href}" data-l="vi">VI</a><a {en_on}href="{en_href}" data-l="en">EN</a></div><button class="mbtn" id="mbtn" type="button" aria-label="Menu" aria-expanded="false">☰</button></div>
</nav></div></div>
<div class="wrap">

<header class="hero">
  <a class="eyebrow" href="{t["eyebrow"][0]}"><i></i>{V(t["eyebrow"][1])} <span class="arr r">→</span></a>
  <h1>{t["h1"]}</h1>
  <p>{t["sub"]}</p>
  <div class="cta"><a class="btn primary lg" href="{DL}">{t["cta1"]} <span class="arr">↓</span></a><a class="btn ghost lg" href="#{i["f"]}">{t["cta_how"]}</a></div>
  <div class="micro">{t["reassure"]}</div>
  <div class="micro">{V(t["micro"])}</div>
  <div class="trust n{len(t["trust"])}">{trust}</div>
  <div class="shot"><img src="{shot}smart.jpg" alt="{t["shot_alt"]}" width="1600" height="1079"></div>
</header>

<section id="{i["f"]}" style="padding-top:24px">
  <div class="sechead"><span class="tag">{t["area_tag"]}</span><h2>{t["area_h"]}</h2><p class="lead">{t["area_lead"]}</p></div>
  <div class="grid uses areas">{areas}</div>
</section>

<section id="{t["disk_id"]}">
  <div class="sechead"><span class="tag">{t["disk_tag"]}</span><h2>{t["disk_h"]}</h2><p class="lead">{t["disk_lead"]}</p></div>
  <div class="grid disk">{disk}{minis}</div>
</section>

<section style="padding-top:24px">
  {tools}
</section>

<section>
  <div class="sechead"><span class="tag">{t["pain_tag"]}</span><h2>{t["pain_h"]}</h2></div>
  <div class="stats">{pains}</div>
</section>

<section class="mqs">{mq}</section>

<section>
  <div class="sechead"><span class="tag">{t["vs_tag"]}</span><h2>{t["vs_h"]}</h2></div>
  <div class="vs">
    <div class="col bad"><h3>{t["vs_bad_h"]}</h3><ul>{"".join("<li>%s</li>" % x for x in t["vs_bad"])}</ul></div>
    <div class="col good"><h3>{t["vs_good_h"]}</h3><ul>{"".join("<li>%s</li>" % x for x in t["vs_good"])}</ul></div>
  </div>
  <p class="small" style="margin-top:14px;text-align:center">{t["vs_more"]}</p>
</section>

<section id="{fp["id"]}">
  <div class="sechead" style="margin-bottom:26px"><h2>{fp["h"]}</h2><p class="lead">{fp["lead"]}</p></div>
  <div class="fpv">{fpv}</div>
</section>

<section>
  <div class="sechead"><span class="tag">{t["use_tag"]}</span><h2>{t["use_h"]}</h2></div>
  <div class="grid uses">{uses}</div>
</section>

<section>
  <div class="sechead"><span class="tag">{t["open_tag"]}</span><h2>{t["open_h"]}</h2><p class="lead">{t["open_lead"]}</p></div>
  <div class="open">{opn}</div>
</section>

<section id="{i["q"]}">
  <div class="sechead" style="margin-bottom:24px"><span class="tag">{t["faq_tag"]}</span><h2>{t["faq_h"]}</h2></div>
  <div style="margin-top:20px">{faq}</div>
</section>

<section id="{i["i"]}">
  <div class="sechead"><span class="tag">{t["inst_h"]}</span><h2>{t["inst_title"]}</h2><p class="lead">{t["inst_sum"]}</p></div>
  <p style="text-align:center"><a class="more" href="{t["inst_link"][0]}">{t["inst_link"][1]} <span class="arr r">→</span></a></p>
</section>

<section style="padding-top:24px">
  <div class="band endcard">
    <div class="col">
      <div class="ttl"><h2>{t["end_h"]}</h2></div>
      <p>{t["end_p"]}</p>
      <div class="cta"><a class="btn primary lg" href="{DL}">{t["cta1"]} <span class="arr">↓</span></a><a class="btn ghost lg" href="{t["end_btn2_href"]}">{t["end_btn2"]}</a></div>
      <div></div>
    </div>
    <div class="sep"></div>
    <div class="col" id="{i["s"]}">
      <div class="ttl"><h2>{t["sign_h"]}</h2></div>
      <p>{t["sign_p"]}</p>
      <form id="f"><input type="email" id="email" required placeholder="{t["sign_ph"]}" autocomplete="email"><button class="btn primary" type="submit">{t["sign_btn"]}</button></form>
      <div class="endnote"><div id="msg"></div><p class="small">{t["consent"]}</p></div>
    </div>
  </div>
</section>

<div class="topbar"><a href="#top" id="toTop">↑ {t["top"]}</a></div>
<div class="fcols">
  <div><a class="brand" href="./"><img src="{img}logo.svg" alt="" width="36" height="36"><span>Tidy<span class="mint">mint</span></span></a><p class="tagline">{t["tagline"]}</p><p>{t["f_blurb"]}</p>{social(t["follow"])}</div>
  {fcols}
</div>
<footer><span>{t["copy"]}{t["extra_footer"]} · <button class="linkbtn" id="ckOpen" type="button">{t["ck_link"]}</button></span></footer>
</div>
<button class="up" id="up" type="button" aria-label="{t["top"]}" title="{t["top"]}">↑</button>
<div class="ck" id="ck" role="dialog" aria-live="polite" aria-label="Cookies"><p>{t["ck_text"]} <a href="{GH}/blob/main/PRIVACY.md">{t["ck_more"]}</a></p><div class="row"><button class="yes" id="ckY" type="button">{t["ck_yes"]}</button><button id="ckN" type="button">{t["ck_no"]}</button></div></div>
<script>
(function(){{var b=document.getElementById('mbtn'),n=document.querySelector('.topnav');function close(){{n.classList.remove('open');b.setAttribute('aria-expanded',false);b.textContent='☰'}}b.addEventListener('click',function(e){{e.stopPropagation();var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰'}});n.querySelectorAll('.links a').forEach(function(a){{a.addEventListener('click',close)}});document.addEventListener('click',function(e){{if(n.classList.contains('open')&&!n.contains(e.target))close()}});document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&n.classList.contains('open')){{close();b.focus()}}}})}})();
document.querySelectorAll('.lang a').forEach(a=>a.addEventListener('click',()=>{{try{{localStorage.setItem('tm-lang',a.dataset.l)}}catch(e){{}}}}));
{redirect}(function(){{var up=document.getElementById('up'),bar=document.getElementById('toTop'),barIn=false,tick=false;
function top(e){{if(e)e.preventDefault();scrollTo({{top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}})}}
up.addEventListener('click',top);bar.addEventListener('click',top);
function upd(){{tick=false;up.classList.toggle('show',scrollY>600&&!barIn)}}
if('IntersectionObserver' in window)new IntersectionObserver(function(es){{barIn=es[0].isIntersecting;upd()}}).observe(bar);
addEventListener('scroll',function(){{if(!tick){{tick=true;requestAnimationFrame(upd)}}}},{{passive:true}});upd();}})();
(function(){{var ck=document.getElementById('ck'),up=document.getElementById('up');
function show(v){{ck.classList.toggle('show',v)}}
function set(v){{try{{localStorage.setItem('tm-consent',v)}}catch(e){{}};gtag('consent','update',{{analytics_storage:v==='yes'?'granted':'denied'}});show(false)}}
document.getElementById('ckY').onclick=function(){{set('yes')}};document.getElementById('ckN').onclick=function(){{set('no')}};
document.getElementById('ckOpen').onclick=function(){{show(true)}};
if(!tmC)show(true);
document.querySelectorAll('a[href*="releases/latest/download"]').forEach(function(a){{a.addEventListener('click',function(){{gtag('event','download_click',{{link_url:a.href,page_lang:document.documentElement.lang}});var p=a.closest('.cta')||a.parentNode;if(!p.parentNode.querySelector('.dlhint')){{var d=document.createElement('p');d.className='dlhint';d.setAttribute('role','status');d.innerHTML={dlhint};p.insertAdjacentElement('afterend',d)}}}})}});
document.querySelectorAll('a[href*="github.com/sponsors/"]').forEach(function(a){{a.addEventListener('click',function(){{gtag('event','sponsor_click',{{link_url:a.href,page_lang:document.documentElement.lang,link_location:a.closest('footer')?'footer':'page'}})}})}});}})();
(function(){{if(!document.querySelector(".dlc"))return;function show(n){{n=(n||"").trim();if(!/^\\d+$/.test(n))return false;document.querySelectorAll(".dlc").forEach(function(e){{e.querySelector(".dln").textContent=n.replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,e.dataset.sep)}});return true}}function local(){{fetch("{img}downloads.txt",{{cache:"no-store"}}).then(function(r){{return r.ok?r.text():null}}).then(show).catch(function(){{}})}}fetch("https://update.tidymint.app/downloads").then(function(r){{return r.ok?r.text():null}}).then(function(n){{if(!show(n))local()}}).catch(local)}})();
fetch("{img}version.txt",{{cache:"no-store"}}).then(function(r){{return r.ok?r.text():null}}).then(function(v){{v=(v||"").trim();if(/^\\d+(\\.\\d+)+$/.test(v))document.querySelectorAll(".ver").forEach(function(e){{e.textContent=v}})}}).catch(function(){{}});
const ENDPOINT = "{ENDPOINT}";
document.getElementById('f').addEventListener('submit', async (e) => {{
  e.preventDefault();
  const email = document.getElementById('email').value.trim();
  const msg = document.getElementById('msg');
  if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(email)) {{ msg.textContent = '{m["bad"]}'; return; }}
  msg.textContent = '{m["sending"]}';
  const body = JSON.stringify({{ source: '{t["src"]}', type: 'newsletter', email, message: '', newsletter: 'yes',
    consent: '{t["consent"]}', consentVersion: '2026-10', lang: navigator.language || '' }});
  try {{
    await fetch(ENDPOINT, {{ method: 'POST', mode: 'no-cors', headers: {{ 'Content-Type': 'text/plain;charset=utf-8' }}, body }});
    msg.textContent = '{m["ok"]}'; e.target.reset();
  }} catch (err) {{ msg.textContent = '{m["err"]}'; }}
}});
</script>
</body>
</html>
'''

if __name__ == "__main__":
    for k, out in (("en", "docs/index.html"), ("vi", "docs/vi/index.html")):
        with open(os.path.join(ROOT, out), "w") as f:
            f.write(stamp(page(k), os.path.join(ROOT, out), ROOT))
        print("wrote", out)
