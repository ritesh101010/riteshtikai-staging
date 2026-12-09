#!/usr/bin/env python3
"""Taalknop NL / EN (voorstel D) en de Engelse pagina's.

1. Zet de taalknop en de hreflang-links in de Nederlandse pagina's (als ze er nog niet staan).
2. Maakt /en/, /en/ai-audit/ en /en/ai-nieuws/ uit de Nederlandse pagina's met de vertalingen hieronder.

Draai dit opnieuw na elke wijziging aan een Nederlandse pagina (ook na bouw_audit_live.py).
Een vertaling die niet meer past, geeft een fout: dan is de Nederlandse tekst veranderd.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://riteshtikai.com"

TAAL_CSS = """
  /* Taalknop NL / EN */
  @property --hoek{syntax:"<angle>";inherits:false;initial-value:0deg}
  .taal{position:relative;display:inline-flex;flex:none;order:1;margin-left:24px;padding:4px;border-radius:999px;background:radial-gradient(circle at 50% 35%,rgba(45,27,85,.92),rgba(14,8,32,.92));box-shadow:0 0 18px rgba(155,92,255,.3);transition:box-shadow .4s}
  .taal::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1.5px;background:conic-gradient(from var(--hoek),#5ef2ff,#c49bff,#ffd36e,#5ef2ff);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:taalrand 8s linear infinite;pointer-events:none}
  .taal:hover{box-shadow:0 0 30px rgba(155,92,255,.6)}
  .taal:hover::before{animation-duration:2s}
  .taal a{position:relative;min-width:44px;min-height:36px;margin:0;display:grid;place-items:center;padding:0 12px;border-radius:999px;font-family:Cinzel,serif;font-size:13px;font-weight:600;letter-spacing:.1em;color:#b3a9cc;text-decoration:none;transition:color .25s}
  .taal a[aria-current]{background:linear-gradient(135deg,#fff3c4,#ffd36e 55%,#d9a441);color:#1a1030}
  .taal a:not([aria-current]):hover{color:#f3eeff}
  header > nav{margin-left:auto}
  header .menu-knop{order:2}
  @keyframes taalrand{to{--hoek:360deg}}
  @media (prefers-reduced-motion:reduce){.taal::before{animation:none}.taal,.taal a{transition:none}}
  @media (max-width:BREEKpx){.taal{margin-left:auto;margin-right:12px}}
"""

# pad: (nl-bestand, nl-url, en-url, breekpunt hamburgermenu)
PAGINAS = {
    "home": ("index.html", "/", "/en/", 820),
    "audit": ("ai-audit/index.html", "/ai-audit/", "/en/ai-audit/", 900),
    "nieuws": ("ai-nieuws/index.html", "/ai-nieuws/", "/en/ai-nieuws/", 900),
}


def knop(nl, en, taal):
    huidig = ' aria-current="true"'
    return ('<div class="taal" role="group" aria-label="Taal / Language">'
            f'<a href="{nl}" lang="nl" hreflang="nl" aria-label="Nederlands"{huidig if taal == "nl" else ""}>NL</a>'
            f'<a href="{en}" lang="en" hreflang="en" aria-label="English"{huidig if taal == "en" else ""}>EN</a></div>')


def hreflang(nl, en):
    return (f'<link rel="alternate" hreflang="nl" href="{SITE}{nl}">\n'
            f'<link rel="alternate" hreflang="en" href="{SITE}{en}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{nl}">\n')


def zet_knop(s, nl, en, taal, breek):
    s = re.sub(r'\n?<link rel="alternate" hreflang[^>]*>', '', s)
    s = re.sub(r'<div class="taal" role="group".*?</div>', '', s, flags=re.S)
    s = re.sub(r'\n  /\* Taalknop NL / EN \*/.*?@media \(max-width:\d+px\)\{\.taal\{[^\n]*\n', '\n', s, flags=re.S)
    s = s.replace('</head>', hreflang(nl, en) + '</head>', 1)
    s = s.replace('</style>', TAAL_CSS.replace("BREEK", str(breek)) + '</style>', 1)
    assert s.count('</header>') >= 1
    s = s.replace('</header>', knop(nl, en, taal) + '\n  </header>', 1)
    return s


def vertaal(s, paren, naam):
    for nl, en in paren:
        if nl not in s:
            sys.exit(f"[{naam}] niet gevonden: {nl!r}")
        s = s.replace(nl, en)
    return s


GEDEELD = [
    ('<html lang="nl">', '<html lang="en">'),
    ('"Menu sluiten"', '"Close menu"'),
    ('"Menu openen"', '"Open menu"'),
    ('aria-label="Hoofdmenu"', 'aria-label="Main menu"'),
]

HOME = [
    ('<meta property="og:locale" content="nl_NL">', '<meta property="og:locale" content="en_GB">'),
    ('Ritesh Tikai | Ik leef, ik leer en ik deel het.', 'Ritesh Tikai | I live, I learn and I share it.'),
    (' Bekijk mijn TikToks @tiktoktikai en @tiktoktikai1, volg me op Instagram en LinkedIn, of stuur een DM.',
     ' Watch my TikToks @tiktoktikai and @tiktoktikai1, follow me on Instagram and LinkedIn, or send a DM.'),
    ('Ritesh Tikai maakt video\'s over AI, wellness, reizen en alles wat hij onderweg tegenkomt, op TikTok (@tiktoktikai en @tiktoktikai1) en Instagram (@riteshtikai).',
     'Ritesh Tikai makes videos about AI, wellness, travel and everything he comes across along the way, on TikTok (@tiktoktikai and @tiktoktikai1) and Instagram (@riteshtikai).'),
    ('"Kunstmatige intelligentie"', '"Artificial intelligence"'),
    ('"Reizen"]', '"Travel"]'),
    (f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{SITE}/en/">'),
    (f'<meta property="og:url" content="{SITE}/">', f'<meta property="og:url" content="{SITE}/en/">'),
    ('>Naar inhoud<', '>Skip to content<'),
    ('Ritesh Tikai, naar boven', 'Ritesh Tikai, back to top'),
    ('>Vrienden</a>', '>Friends</a>'),
    ('>AI-audit</a>', '>AI audit</a>'),
    ('"Deel deze site"', '"Share this site"'),
    ('"Volg op TikTok"', '"Follow on TikTok"'),
    ('"Volg op Instagram"', '"Follow on Instagram"'),
    ('Volg me op TikTok', 'Follow me on TikTok'),
    ('>Meer</button>', '>More</button>'),
    ('href="/ai-audit/"', 'href="/en/ai-audit/"'),
    ('>AI-nieuws</a>', '>AI news</a>'),
    ('href="/ai-nieuws/"', 'href="/en/ai-nieuws/"'),
    ('✦ Hoi, ik ben Ritesh Tikai', '✦ Hi, I\'m Ritesh Tikai'),
    ('Ritesh Tikai: ik leef, ik leer en ik deel het.', 'Ritesh Tikai: I live, I learn and I share it.'),
    ('<span class="shine">Ik</span>', '<span class="shine">I</span>'),
    ('<span class="shine">leef,</span>', '<span class="shine">live,</span>'),
    ('<span class="shine">ik</span>', '<span class="shine">I</span>'),
    ('<span class="shine">leer</span>', '<span class="shine">learn</span>'),
    ('<span class="shine">en</span>', '<span class="shine">and</span>'),
    ('"deel het."', '"share it."'),
    ('>deel het.<', '>share it.<'),
    ('"film het."', '"film it."'),
    ('"ervaar het."', '"experience it."'),
    ('"reis verder."', '"travel on."'),
    ('Over AI, wellness, reizen en alles wat ik onderweg tegenkom.', 'About AI, wellness, travel and everything I come across along the way.'),
    ('Volg mijn avontuur', 'Follow my adventure'),
    ('Wat kan AI voor jou doen?', 'What can AI do for you?'),
    ('AI in het MKB, met certificaat.', 'AI for small business, with certificate.'),
    ('Korte modules, je eigen tempo.', 'Short modules, at your own pace. The academy is in Dutch.'),
    ('Leer AI gebruiken <span', 'Learn to use AI <span'),
    ('<li><b>Praktisch</b>Voorbeelden uit klantcontact, marketing en administratie</li>', '<li><b>Practical</b>Examples from customer contact, marketing and admin</li>'),
    ('<li><b>Direct toepasbaar</b>Elke module eindigt met een opdracht voor je eigen bedrijf</li>', '<li><b>Ready to use</b>Each module ends with an assignment for your own business</li>'),
    ('<li><b>Op LinkedIn</b>Zet je certificaat met één klik op je profiel</li>', '<li><b>On LinkedIn</b>Add your certificate to your profile in one click</li>'),
    ('Wat kan AI voor je doen?', 'What can AI do for you?'),
    ('Video van Ritesh Tikai:', 'Video by Ritesh Tikai:'),
    ('AI geeft je de kans om te creëren', 'AI gives you the chance to create'),
    ('AI-workshop bij de Faculty of Impact', 'AI workshop at the Faculty of Impact'),
    ('Wat is jamu? Een eeuwenoude Indonesische recept!', 'What is jamu? An ancient Indonesian recipe!'),
    ('Wat is jamu?', 'What is jamu?'),
    ('Elke keuze bepaalt wie jij wordt', 'Every choice shapes who you become'),
    ('Qualitytime met jezelf en je mensen', 'Quality time with yourself and your people'),
    ('Blijven genieten, ook na verlies', 'Keep enjoying life, even after loss'),
    ('"Tijd voor <span style=\\"white-space:nowrap\\">Relat-AI</span> therapie!"', '"Time for <span style=\\"white-space:nowrap\\">Relat-AI</span> therapy!"'),
    ('Jarig op dezelfde dag als Naruto', 'Same birthday as Naruto'),
    ('"POV: je kidnapt een AI-expert"', '"POV: you kidnap an AI expert"'),
    ('Jouw Pilatesles afgepakt door een AI-assistent', 'Your Pilates class taken by an AI assistant'),
    ('Geluid aan', 'Sound on'),
    ('Geluid uit', 'Sound off'),
    ('Pauzeer animatie', 'Pause animation'),
    ('Speel animatie', 'Play animation'),
    ('>Over mij<', '>About me<'),
    ('[Twee zinnen over wie je bent, waar je vandaan komt en wat je drijft.]', '[Two sentences about who you are, where you come from and what drives you.]'),
    ('<h3>Wie</h3><p>[woonplaats, achtergrond]', '<h3>Who</h3><p>[home town, background]'),
    ('<h3>Wat</h3><p>AI uitproberen, uitleggen en er video\'s over maken.', '<h3>What</h3><p>Trying out AI, explaining it and making videos about it.'),
    ('<h3>Waarom</h3><p>[wat je hoopt dat mensen meenemen]', '<h3>Why</h3><p>[what you hope people take away]'),
    ('>Op TikTok<', '>On TikTok<'),
    ('Twee kanalen: mijn leven, en AI met een knipoog.', 'Two channels: my life, and AI with a wink.'),
    ('Filter video\'s op kanaal', 'Filter videos by channel'),
    ('>Alles<', '>All<'),
    ('Persoonlijk', 'Personal'),
    ('<b>Werk</b>', '<b>Work</b>'),
    ('Volg @', 'Follow @'),
    ('Vorige video\'s', 'Previous videos'),
    ('Volgende video\'s', 'Next videos'),
    ('TikTok-video\'s', 'TikTok videos'),
    ('>Op Instagram<', '>On Instagram<'),
    ('Reizen, eten en het leven tussendoor.', 'Travel, food and life in between.'),
    ('Vorige Instagram-foto\'s', 'Previous Instagram photos'),
    ('Volgende Instagram-foto\'s', 'Next Instagram photos'),
    ('Instagram-foto\'s', 'Instagram photos'),
    ('Ritesh Tikai op Instagram:', 'Ritesh Tikai on Instagram:'),
    ('Altijd aan het leren', 'Always learning'),
    ('Mijn AI-certificaten.', 'My AI certificates.'),
    ('aria-label="Certificaten"', 'aria-label="Certificates"'),
    ('✦ Nieuwste', '✦ Latest'),
    ('nov 2026', 'Nov 2026'),
    ('jul 2026', 'Jul 2026'),
    ('jun 2026', 'Jun 2026'),
    ('<span>AI-certificaten</span>', '<span>AI certificates</span>'),
    ('✦ Reeks', '✦ Series'),
    ('dec 2026', 'Dec 2026'),
    ('Bekijk ze allemaal', 'See them all'),
    ('Ik kijk mee naar je werk en laat zien waar AI je tijd, geld of hoofdpijn bespaart.', 'I look at your work and show you where AI saves you time, money or headaches.'),
    ('Snelle scan · vrijblijvend', 'Quick scan · no obligation'),
    ('Uitgebreid rapport · op aanvraag', 'In-depth report · on request'),
    ('<b>Vrijblijvend</b>Je zit nergens aan vast', '<b>No obligation</b>You\'re not tied to anything'),
    ('<b>Praktisch</b>Tips die je dezelfde week toepast', '<b>Practical</b>Tips you can use the same week'),
    ('Je praat met mij, niet met een chatbot', 'You talk to me, not to a chatbot'),
    ('Mijn vrienden, hun dromen', 'My friends, their dreams'),
    ('Ik zie ze groeien en ik ben supertrots!', 'I watch them grow and I\'m super proud!'),
    ('Filter vrienden op categorie', 'Filter friends by category'),
    ('Vorige vrienden', 'Previous friends'),
    ('Volgende vrienden', 'Next friends'),
    ('aria-label="Vrienden"', 'aria-label="Friends"'),
    ('" vrienden getoond"', '" friends shown"'),
    ('" video\'s getoond"', '" videos shown"'),
    ('Functionele, plantaardige dranken op basis van eeuwenoude Indonesische jamu.', 'Functional, plant-based drinks based on centuries-old Indonesian jamu.'),
    ('Trainingen, workshops en keynotes voor de mentale gezondheid van jongeren.', 'Trainings, workshops and keynotes on the mental health of young people.'),
    ('Platform voor middelbare scholen om de mentale gezondheid van leerlingen te meten en te versterken.', 'Platform for secondary schools to measure and strengthen the mental health of their students.'),
    ('Verzwaarde knuffels: zachte vriendjes voor onrustige momenten en slaperige avonden.', 'Weighted cuddly toys: soft friends for restless moments and sleepy evenings.'),
    ('Creatief collectief op het snijvlak van strategie en high-end design.', 'Creative collective where strategy meets high-end design.'),
    ('Krachtige video\'s, social media-strategie en slimme marketing voor ambitieuze bedrijven.', 'Powerful videos, social media strategy and smart marketing for ambitious companies.'),
    ('Technologiestudio en investeringsholding: bouwt software, adviseert over tech en investeert in founders.', 'Technology studio and investment holding: builds software, advises on tech and invests in founders.'),
    ('Dé dating-app voor festivalliefhebbers: match vooraf, ontmoet elkaar op het festival.', 'The dating app for festival lovers: match beforehand, meet at the festival.'),
    ('AI-notulen: actiepunten en samenvattingen zodra je meeting klaar is.', 'AI meeting notes: action items and summaries as soon as your meeting ends.'),
    ('Upload je huur-, koop- of arbeidscontract en snap in gewone taal wat je tekent.', 'Upload your rental, purchase or employment contract and understand in plain language what you are signing.'),
    ('Analyses van de grootste gokken op AI: gigantische datacenters, eigen rekenkracht en de race naar superintelligentie.', 'Analyses of the biggest bets on AI: giant data centres, own computing power and the race to superintelligence.'),
    ('Koppelt ondernemers gratis aan de juiste accountant of boekhouder: binnen 48 uur tot 3 offertes.', 'Connects entrepreneurs with the right accountant or bookkeeper for free: up to 3 quotes within 48 hours.'),
    ('Private events en entertainment uit Amsterdam, wereldwijd: vol energie en onvergetelijk.', 'Private events and entertainment from Amsterdam, worldwide: full of energy and unforgettable.'),
    ('Dé Costa Rica-specialist: rondreizen op maat, weg van de massa.', 'The Costa Rica specialist: tailor-made tours, away from the crowds.'),
    ('Ontwerpt onvergetelijke belevingen, met een besloten members club op uitnodiging.', 'Designs unforgettable experiences, with a private members club by invitation.'),
    ('Naar welk account?', 'Which account?'),
    ('Stuur me daar een bericht via de knop Bericht op mijn profiel.', 'Send me a message there with the Message button on my profile.'),
    ('aria-label="Sluiten"', 'aria-label="Close"'),
    ('Zeg gerust <span style="white-space:nowrap">h-ai!</span>', 'Feel free to say <span style="white-space:nowrap">h-ai!</span>'),
    ('Kies wat bij je past. Ik reageer meestal binnen een dag.', 'Pick what suits you. I usually reply within a day.'),
    ('Stuur me een DM', 'Send me a DM'),
    ('om gezellig te kletsen', 'for a friendly chat'),
    ('Bericht op LinkedIn', 'Message on LinkedIn'),
    ('om te dromen over ondernemen', 'to dream about business'),
    ('Bericht op TikTok', 'Message on TikTok'),
    ('persoonlijk of werk', 'personal or work'),
    ('Open het Instagram-profiel van @riteshtikai', 'Open the Instagram profile of @riteshtikai'),
    ('Actief op Instagram', 'Active on Instagram'),
    ('Hoi! 👋 Leuk dat je langskomt.', 'Hi! 👋 Nice of you to drop by.'),
    ('Waar kan ik je mee helpen?', 'How can I help you?'),
    ('Hoi Ritesh! Ik heb een vraag over…', 'Hi Ritesh! I have a question about…'),
    ('>Bericht…<', '>Message…<'),
    ('>Verstuur<', '>Send<'),
    ('aria-label="Sociale media"', 'aria-label="Social media"'),
    ('"Meer categorieën"', '"More categories"'),
    ('"Vorige categorieën"', '"Previous categories"'),
]

AUDIT = [
    ('<meta property="og:locale" content="nl_NL">', '<meta property="og:locale" content="en_GB">'),
    ('<title>AI-audit | Ritesh Tikai</title>', '<title>AI audit | Ritesh Tikai</title>'),
    ('Laat je bedrijf scannen op kansen met AI. De snelle scan is vrijblijvend; het uitgebreide rapport met uitleg in persoon op aanvraag.',
     'Have your business scanned for AI opportunities. The quick scan comes with no obligation; the in-depth report, explained in person, is available on request.'),
    ('AI-audit | Wat kan AI voor jou doen?', 'AI audit | What can AI do for you?'),
    ('Ontdek wat AI voor jou kan doen. De snelle scan is vrijblijvend; het uitgebreide rapport met uitleg in persoon op aanvraag.',
     'Discover what AI can do for you. The quick scan comes with no obligation; the in-depth report, explained in person, is available on request.'),
    (f'<link rel="canonical" href="{SITE}/ai-audit/">', f'<link rel="canonical" href="{SITE}/en/ai-audit/">'),
    (f'<meta property="og:url" content="{SITE}/ai-audit/">', f'<meta property="og:url" content="{SITE}/en/ai-audit/">'),
    ('"serviceType":"AI-audit voor ondernemers"', '"serviceType":"AI audit for entrepreneurs"'),
    (f'"url":"{SITE}/ai-audit/"', f'"url":"{SITE}/en/ai-audit/"'),
    ('"name":"Snelle scan","description":"Vrijblijvend"', '"name":"Quick scan","description":"No obligation"'),
    ('"name":"Uitgebreid rapport","description":"Op aanvraag: rapport en uitleg in persoon"', '"name":"In-depth report","description":"On request: report and explanation in person"'),
    ('Ritesh Tikai, naar de homepage', 'Ritesh Tikai, to the homepage'),
    ('href="/"', 'href="/en/"'),
    ('href="/#', 'href="/en/#'),
    ('href="/ai-nieuws/"', 'href="/en/ai-nieuws/"'),
    ('>Vrienden</a>', '>Friends</a>'),
    ('>AI-nieuws</a>', '>AI news</a>'),
    ('✦ AI-audit', '✦ AI audit'),
    ('Wat kan AI <em>voor jou</em> doen?', 'What can AI do <em>for you</em>?'),
    ('Ik laat zien waar AI je tijd en geld bespaart.', 'I show you where AI saves you time and money.'),
    ('aria-label="Waarom een scan"', 'aria-label="Why a scan"'),
    ('Vrijblijvend', 'No obligation'),
    ('Je zit nergens aan vast', 'You\'re not tied to anything'),
    ('Praktisch', 'Practical'),
    ('Tips die je dezelfde week toepast', 'Tips you can use the same week'),
    ('Persoonlijk', 'Personal'),
    ('Je praat met mij, niet met een chatbot', 'You talk to me, not to a chatbot'),
    ('Vraag een vrijblijvende scan aan', 'Request a no-obligation scan'),
    ('Video van Ritesh Tikai: POV, je kidnapt een AI-expert', 'Video by Ritesh Tikai: POV, you kidnap an AI expert'),
    ('Speel video af met geluid', 'Play video with sound'),
    ('Zo werkt het', 'How it works'),
    ('STAP ', 'STEP '),
    ('Snelle scan', 'Quick scan'),
    ('Kort gesprek, online of bij een kop koffie. Je krijgt de drie grootste kansen.', 'A short chat, online or over a cup of coffee. You get the three biggest opportunities.'),
    ('Uitgebreid rapport', 'In-depth report'),
    ('Op aanvraag', 'On request'),
    ('Diepgaande analyse met stappenplan, uitgelegd in persoon aan jou en je team.', 'In-depth analysis with a step-by-step plan, explained in person to you and your team.'),
    ('Bouwen', 'Build'),
    ('Op maat', 'Tailor-made'),
    ('Een AI oplossing die past bij jouw onderneming.', 'An AI solution that fits your business.'),
    ('Benieuwd wat AI <em>voor jou</em> kan doen?', 'Curious what AI can do <em>for you</em>?'),
    ('Vraag het rapport aan', 'Request the report'),
]

NIEUWS = [
    ('<title>AI-nieuws | Ritesh Tikai</title>', '<title>AI news | Ritesh Tikai</title>'),
    ('Elke ochtend om 07:00 het AI-nieuws van de dag, geselecteerd door Ritesh Tikai: grappig, Nederlands, internationaal, voor ondernemers en de nieuwste tools.',
     'Every morning at 07:00, the AI news of the day, selected by Ritesh Tikai: funny, Dutch, international, for entrepreneurs and the latest tools.'),
    ('AI-nieuws van vandaag | Ritesh Tikai', 'Today\'s AI news | Ritesh Tikai'),
    ('Elke ochtend om 07:00 het AI-nieuws van de dag: grappig, Nederlands, internationaal, voor ondernemers en de nieuwste tools.',
     'Every morning at 07:00, the AI news of the day: funny, Dutch, international, for entrepreneurs and the latest tools.'),
    (f'<link rel="canonical" href="{SITE}/ai-nieuws/">', f'<link rel="canonical" href="{SITE}/en/ai-nieuws/">'),
    (f'<meta property="og:url" content="{SITE}/ai-nieuws/">', f'<meta property="og:url" content="{SITE}/en/ai-nieuws/">'),
    ('Ritesh Tikai, naar de homepage', 'Ritesh Tikai, to the homepage'),
    ('href="/"', 'href="/en/"'),
    ('href="/#', 'href="/en/#'),
    ('AI-nieuws <span>van vandaag</span>', 'AI news <span>for today</span>'),
    ('Elke ochtend om 07:00 vers. Een mix van grappig, Nederlands en internationaal AI-nieuws, tips voor ondernemers en de nieuwste tools.',
     'Fresh every morning at 07:00. A mix of funny, Dutch and international AI news, tips for entrepreneurs and the latest tools.'),
    ('aria-label="Filter op onderwerp"', 'aria-label="Filter by topic"'),
    ('Koppen en links via Google Nieuws. Klik door om het volledige artikel bij de bron te lezen.',
     'Headlines and links via Google News. Click through to read the full article at the source.'),
    ('" min geleden"', '" min ago"'),
    ('" uur geleden"', '" hours ago"'),
    ('"gisteren"', '"yesterday"'),
    ('" dagen geleden"', '" days ago"'),
    ('" berichten getoond"', '" items shown"'),
    ('"Bijgewerkt "', '"Updated "'),
    ('"nl-NL"', '"en-GB"'),
    ('fetch("ai-nieuws.json"', 'fetch("/ai-nieuws/ai-nieuws.json"'),
    ('const KLEUR = {', 'const EN = { alles: "All", grappig: "Funny", nederland: "Dutch", internationaal: "World", ondernemers: "Business", tools: "Tools" };\nconst KLEUR = {'),
    ('el("span", "label", b.cat.kort)', 'el("span", "label", EN[b.cat.id] || b.cat.kort)'),
    ('document.createTextNode(c.kort)', 'document.createTextNode(EN[c.id] || c.kort)'),
]


def main():
    vert = {"home": HOME, "audit": AUDIT, "nieuws": NIEUWS}
    for naam, (pad, nl, en, breek) in PAGINAS.items():
        p = os.path.join(ROOT, pad)
        s = zet_knop(open(p, encoding="utf-8").read(), nl, en, "nl", breek)
        open(p, "w", encoding="utf-8").write(s)

        kaal = re.sub(r'<div class="taal" role="group".*?</div>', '', s, flags=re.S)
        e = vertaal(kaal, GEDEELD + vert[naam], naam)
        e = re.sub(r'(["\'(])media/', r'\1/media/', e)          # relatieve paden werken niet vanuit /en/
        e = re.sub(r'"(\d+),(\d)k"', r'"\1.\2k"', e)            # 6,4k -> 6.4k
        e = zet_knop(e, nl, en, "en", breek)
        assert '—' not in e
        uit = os.path.join(ROOT, "en", os.path.relpath(p, ROOT))
        os.makedirs(os.path.dirname(uit), exist_ok=True)
        open(uit, "w", encoding="utf-8").write(e)
        print("geschreven", os.path.relpath(uit, ROOT))


if __name__ == "__main__":
    main()
