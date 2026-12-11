#!/usr/bin/env python3
"""Builds index.html (English) and it/index.html (Italian) from one template. Edit the text here, then run:
python3 build.py"""
import json
from html import escape

BASE = "https://zxmc1100.github.io/ultimate-notes/"
STORE = "https://apps.apple.com/app/id6821194922"

EN = dict(
    lang="en", path="", up="", store=STORE, badge="en-us", badge_alt="Download on the App Store", share="share-en.png",
    title="Ultimate Notes: free handwritten notes for iPad, iPhone and Mac",
    description="Handwritten notes on iPad, iPhone and Mac. Search your handwriting, PDFs to study on, pages that grow as you write, live sync through your own iCloud Drive. Free, no ads, no account.",
    og_description="Free, no ads, no account. PDFs to study on, handwriting search, sync through your own iCloud Drive.",
    ld_description="Free handwritten notes app for iPad, iPhone and Mac. No ads, no account, no subscription. PDFs to study on, handwriting search, sync through your own iCloud Drive.",
    currency="USD", nav=("Features", "Questions", "Compare", "Support", "Get"), other=("Italiano", "it/"),
    h1="Handwrite everything.",
    sub="Free on iPad, iPhone and Mac. No ads, no account.",
    hero_alt=("A handwritten note about derivatives on iPad", "The same note on iPhone"),
    photo_alt="Writing notes with Apple Pencil on iPad in Ultimate Notes", lineup_alt=("The same handwritten note open on Mac", "The note on iPad, under the floating bar", "The note on iPhone"), devices_h="Your handwriting, on every device.",
    chapters=[
        dict(h="Every tool in one bar.",
             p=["Pens, highlighter, eraser, lasso, ruler and your colors, in the title bar. Tap a tool again for its thickness, line and colors.",
                "Hold the pen still at the end of a stroke for a clean line, circle or arrow. Scribble over something to delete it."],
             img=("ipad-bar.jpg", "The slim pen bar floating over handwritten notes"),
             tiles=[([("ink-light.jpg", "Handwritten lecture notes in black on white paper"), ("ink-dark.jpg", "The same notes in white on dark paper")], "One pen for light and dark", "Black on white, white on black, automatically. Highlights dim on dark paper."),
                    ([("lasso.jpg", "Handwritten lines circled by the lasso, with its menu")], "Copy and paste anything", "Lasso your writing and paste it in another note, or on another of your devices.")]),
        dict(h="PDFs made for studying.",
             p=["Turn lecture slides or a whole book into pages to write on. Side notes give every slide room for your own."],
             img=("pdf-workbook.jpg", "Handwritten solutions and highlights on a PDF workbook"),
             tiles=[([("pdf-contents.jpg", "Navigate's window with Contents and Overview, listing the chapters of a PDF workbook")], "Chapters, bookmarks and every page, in one window", "Navigate: Contents and Overview together."),
                    ([("pdf-dark.jpg", "A lecture slide shown dark, with a highlight and handwritten side notes")], "Dark PDFs at night", "Darken PDFs turns white slides dark, without touching the file.")]),
        dict(h="Read, search, organize.", square=True,                  # three side by side, each with its title (owner 2026-12-11)
             tiles=[([("read.jpg", "Read mode in the Paper look, with the Reading window open")], "Read in comfort", ""),
                    ([("find-handwriting.jpg", "Searching for space finds the word three times in handwritten notes")], "Search your handwriting", ""),
                    ([("organize.jpg", "Folders and groups of notes")], "Organized your way", "")]),
        dict(h="Sync that just works.",
             p=["Your notes on iPad, iPhone and Mac through your own iCloud Drive: no sign-up, nothing to host, nothing to pay.",
                "On the same Wi‑Fi or hotspot, a change arrives in about a second, even on the page you have open."],
             img=("sync-panel.jpg", "The sync panel listing an iPhone nearby"), narrow=True),
    ],
    private_h="Your notes are yours.",
    private=[("No account.", "Nothing to sign up for, nothing to sign in to."),
             ("No tracking.", "No ads, no analytics, no data collected. Nothing is sent to us."),
             ("Your iCloud Drive.", "Notes stay on your devices and in your own iCloud. Deleted ones wait 60 days in the Recycle Bin.")],
    list_h="Everything’s included. Free.",
    list_p="No subscription, no locked features, no ads. All of it, on every device.",
    groups=[
        ("Write", [("Pages that grow", "The page grows down and to the right as you write. No page breaks."),
                   ("Clean shapes", "Hold the pen still at the end of a stroke: lines, circles, arrows and boxes."),
                   ("Erase part of a line", "An eraser for the bit you touch, or for whole strokes."),
                   ("Scribble to delete", "Scribble over something and it’s gone."),
                   ("Apple Pencil double-tap", "The eraser or your last tool, as set in your iPad’s Apple Pencil settings."),
                   ("Finger or mouse", "Write without an Apple Pencil too."),
                   ("Type anywhere", "Text boxes anywhere on the page, or a whole page of text in Text mode."),
                   ("Highlighter, three ways", "Freehand, along a straight line, or filling a shape you drew, in the shade you pick."),
                   ("Layers", "Bring pictures, text or lassoed ink over the others, or send them under.")]),
        ("PDFs", [("Side notes", "Room beside every slide for your own notes."),
                  ("Chapters and bookmarks", "In Contents, and kept when you share as PDF."),
                  ("Read mode", "Paper, E-ink or Night, warmer or dimmer, the bar hidden. Pages side by side, with find."),
                  ("Books", "EPUB books become notes, with their chapters and links."),
                  ("Notes from other apps", "Goodnotes, Notability and Xournal++ files come in with their handwriting as ink to edit."),
                  ("Dark PDFs", "White slides turn dark at night."),
                  ("PDF copies in Files", "Each note can keep a PDF of itself, readable anywhere.")]),
        ("Find and organize", [("Search everything", "Folders, notes and the words in them: typed, in PDFs, written by hand."),
                               ("Links between notes", "Type >> to link a note, a group or a bookmark."),
                               ("Navigate", "Contents and every page in one window. Hold a spot to bookmark or link it."),
                               ("Select several", "Move or delete many notes at once."),
                               ("Widgets", "Your latest note, or all of them, on the Home Screen."),
                               ("Recycle Bin", "Deleted notes wait 60 days, on every device.")]),
        ("Everywhere", [("iPad, iPhone and Mac", "The same app and the same tools on each."),
                        ("Sync without an account", "Your own iCloud Drive, about a second between devices nearby."),
                        ("Paired devices only", "Devices pair with a code, so no one else can connect."),
                        ("Five languages", "English, Italian, German, Spanish and French.")]),
    ],
    faq_h="Questions",
    faq=[("Is there a free notes app for iPad with no ads?", "Yes: Ultimate Notes is free on iPad, iPhone and Mac, with no ads, no subscription, no in-app purchases and no account. Handwriting, PDFs, search and sync are all included."),
         ("Is Ultimate Notes free?", "Yes. Every feature is included on iPad, iPhone and Mac: no subscription, no in-app purchases, no ads."),
         ("Do I need an account?", "No. There is nothing to sign up for. Your notes sync through your own iCloud Drive."),
         ("Does it work without an Apple Pencil?", "Yes. Write and draw with a finger on iPad and iPhone, or with the mouse or trackpad on Mac."),
         ("Can I write on PDFs and lecture slides?", "Yes. Import a PDF or a book and write on its pages, with room beside each slide for side notes. Share as PDF keeps chapters and bookmarks."),
         ("Can I bring my notes from Goodnotes or Notability?", "Yes. Ultimate Notes opens .goodnotes, Notability .note and Xournal++ .xopp files: pages, text and pictures come over, and your handwriting stays ink you can edit. From any other app, export a PDF and import it to keep writing on every page."),
         ("Can it search my handwriting?", "Yes. Search finds words you wrote by hand, in typed text and in PDFs. Handwriting is read on your device; nothing leaves it."),
         ("What data does it collect?", "None. No tracking, no analytics, nothing sent to us. Your notes stay on your devices and in your iCloud Drive."),
         ("Which devices and languages?", "iPad and iPhone with iPadOS or iOS 18 or later, and Mac with macOS 15 or later. The app is in English, Italian, German, Spanish and French.")],
    end_h="Start writing.", end_p="Free on the App Store for iPad, iPhone and Mac.",
    legal="Apple, the Apple logo, iPad, iPhone, Mac and Apple Pencil are trademarks of Apple Inc., registered in the U.S. and other countries. App Store is a service mark of Apple Inc.",
    support=("support.html", "Support"), privacy=("privacy.html", "Privacy"), compare=("compare/", "Compare note apps"),
)

IT = dict(
    lang="it", path="it/", up="../", store="https://apps.apple.com/it/app/id6821194922", badge="it-it",
    badge_alt="Scarica su App Store", share="share-it.png",
    title="Ultimate Notes: appunti scritti a mano gratis per iPad, iPhone e Mac",
    description="Appunti scritti a mano su iPad, iPhone e Mac. Cerca nella tua scrittura, PDF su cui studiare, pagine che crescono mentre scrivi, sync dal vivo con il tuo iCloud Drive. Gratis, senza pubblicità, senza account.",
    og_description="Gratis, senza pubblicità, senza account. PDF su cui studiare, ricerca nella scrittura a mano, sync con il tuo iCloud Drive.",
    ld_description="App gratuita per appunti scritti a mano su iPad, iPhone e Mac. Senza pubblicità, senza account, senza abbonamento. PDF su cui studiare, ricerca nella scrittura a mano, sync con il tuo iCloud Drive.",
    currency="EUR", nav=("Funzioni", "Domande", "Confronto", "Assistenza", "Ottieni"), other=("English", ""),
    h1="Scrivi tutto a mano.",
    sub="Gratis su iPad, iPhone e Mac. Senza pubblicità, senza account.",
    hero_alt=("Una nota scritta a mano sulle derivate su iPad", "La stessa nota su iPhone"),
    photo_alt="Appunti scritti con Apple Pencil su iPad in Ultimate Notes", lineup_alt=("La stessa nota scritta a mano aperta su Mac", "La nota su iPad, sotto la barra sospesa", "La nota su iPhone"), devices_h="La tua scrittura, su ogni dispositivo.",
    chapters=[
        dict(h="Ogni strumento in una barra.",
             p=["Penne, evidenziatore, gomma, lazo, righello e i tuoi colori, nella barra del titolo. Tocca di nuovo uno strumento per spessore, linea e colori.",
                "Tieni ferma la penna alla fine di un tratto per una linea, un cerchio o una freccia puliti. Scarabocchia sopra qualcosa per cancellarlo."],
             img=("ipad-bar.jpg", "La barra delle penne sottile, sospesa sopra appunti scritti a mano"),
             tiles=[([("ink-light.jpg", "Appunti di lezione scritti a mano, neri su carta bianca"), ("ink-dark.jpg", "Gli stessi appunti, bianchi su carta scura")], "Una penna per chiaro e scuro", "Nero su bianco, bianco su nero, in automatico. Gli evidenziatori si attenuano sulla carta scura."),
                    ([("lasso.jpg", "Righe scritte a mano cerchiate dal lazo, con il suo menu")], "Copia e incolla tutto", "Prendi la tua scrittura con il lazo e incollala in un'altra nota, o su un altro dei tuoi dispositivi.")]),
        dict(h="PDF fatti per studiare.",
             p=["Trasforma le slide di una lezione o un libro intero in pagine su cui scrivere. Le note a lato danno a ogni slide spazio per le tue."],
             img=("pdf-workbook.jpg", "Soluzioni scritte a mano ed evidenziature su un eserciziario PDF"),
             tiles=[([("pdf-contents.jpg", "La finestra Naviga con Sommario e Panoramica, con i capitoli di un eserciziario PDF")], "Capitoli, segnalibri e tutte le pagine, in una finestra", "Naviga: Sommario e Panoramica insieme."),
                    ([("pdf-dark.jpg", "Una slide di una lezione resa scura, con un evidenziatore e note a lato scritte a mano")], "PDF scuri di sera", "Scurisci i PDF rende scure le slide bianche, senza toccare il file.")]),
        dict(h="Leggi, cerca, organizza.", square=True,
             tiles=[([("read.jpg", "Modalità lettura con l'aspetto Carta e la finestra Lettura aperta")], "Leggi senza fatica", ""),
                    ([("find-handwriting.jpg", "La ricerca di space trova la parola tre volte negli appunti scritti a mano")], "Cerca nella scrittura a mano", ""),
                    ([("organize.jpg", "Cartelle e gruppi di note")], "Organizzato a modo tuo", "")]),
        dict(h="Sync che funziona e basta.",
             p=["Le tue note su iPad, iPhone e Mac con il tuo iCloud Drive: niente iscrizione, niente da ospitare, niente da pagare.",
                "Sulla stessa Wi‑Fi o hotspot, una modifica arriva in circa un secondo, anche sulla pagina aperta."],
             img=("sync-panel.jpg", "Il pannello di sync con un iPhone vicino"), narrow=True),
    ],
    private_h="Le tue note sono tue.",
    private=[("Nessun account.", "Niente a cui iscriversi, niente in cui accedere."),
             ("Nessun tracciamento.", "Niente pubblicità, niente statistiche, nessun dato raccolto. Niente viene inviato a noi."),
             ("Il tuo iCloud Drive.", "Le note restano sui tuoi dispositivi e nel tuo iCloud. Quelle eliminate aspettano 60 giorni nel Cestino.")],
    list_h="Tutto incluso. Gratis.",
    list_p="Niente abbonamento, niente funzioni bloccate, niente pubblicità. Tutto, su ogni dispositivo.",
    groups=[
        ("Scrivere", [("Pagine che crescono", "La pagina cresce in basso e a destra mentre scrivi. Niente salti pagina."),
                      ("Forme pulite", "Tieni ferma la penna alla fine di un tratto: linee, cerchi, frecce e riquadri."),
                      ("Cancella parte di una linea", "Una gomma per il pezzo che tocchi, o per tratti interi."),
                      ("Scarabocchia per cancellare", "Scarabocchia sopra qualcosa e sparisce."),
                      ("Doppio tocco di Apple Pencil", "La gomma o l'ultimo strumento, come impostato nelle impostazioni di Apple Pencil dell'iPad."),
                      ("Dito o mouse", "Scrivi anche senza Apple Pencil."),
                      ("Scrivi con la tastiera ovunque", "Caselle di testo ovunque sulla pagina, o una pagina intera di testo in Modalità testo."),
                      ("Evidenziatore, in tre modi", "A mano libera, lungo una linea dritta, o riempiendo una forma che hai disegnato, nella tonalità che scegli."),
                      ("Livelli", "Porta immagini, testo o inchiostro preso con il lazo sopra gli altri, o mandali sotto.")]),
        ("PDF", [("Note a lato", "Spazio accanto a ogni slide per le tue note."),
                 ("Capitoli e segnalibri", "Nel Sommario, e tenuti quando condividi come PDF."),
                 ("Modalità lettura", "Carta, E-ink o Notte, più calda o più scura, senza barra. Pagine affiancate, con la ricerca."),
                 ("Libri", "I libri EPUB diventano note, con i loro capitoli e link."),
                 ("Note da altre app", "I file di Goodnotes, Notability e Xournal++ arrivano con la scrittura a mano come inchiostro modificabile."),
                 ("PDF scuri", "Le slide bianche diventano scure di sera."),
                 ("Copie PDF in File", "Ogni nota può tenere un PDF di sé, leggibile ovunque.")]),
        ("Trovare e organizzare", [("Cerca ovunque", "Cartelle, note e le parole dentro: digitate, nei PDF, scritte a mano."),
                                   ("Link tra note", "Scrivi >> per collegare una nota, un gruppo o un segnalibro."),
                                   ("Naviga", "Sommario e tutte le pagine in una finestra. Tieni premuto un punto per aggiungere un segnalibro o un link."),
                                   ("Seleziona più note", "Sposta o elimina molte note insieme."),
                                   ("Widget", "La tua ultima nota, o tutte, nella schermata Home."),
                                   ("Cestino", "Le note eliminate aspettano 60 giorni, su ogni dispositivo.")]),
        ("Ovunque", [("iPad, iPhone e Mac", "La stessa app e gli stessi strumenti su ognuno."),
                     ("Sync senza account", "Il tuo iCloud Drive, circa un secondo tra dispositivi vicini."),
                     ("Solo dispositivi abbinati", "I dispositivi si abbinano con un codice, così nessun altro può collegarsi."),
                     ("Cinque lingue", "Italiano, inglese, tedesco, spagnolo e francese.")]),
    ],
    faq_h="Domande",
    faq=[("Esiste un'app per appunti su iPad gratis e senza pubblicità?", "Sì: Ultimate Notes è gratis su iPad, iPhone e Mac, senza pubblicità, senza abbonamento, senza acquisti in-app e senza account. Scrittura a mano, PDF, ricerca e sync sono tutti inclusi."),
         ("Ultimate Notes è gratis?", "Sì. Tutte le funzioni sono incluse su iPad, iPhone e Mac: niente abbonamento, niente acquisti in-app, niente pubblicità."),
         ("Serve un account?", "No. Non c'è niente a cui iscriversi. Le note si sincronizzano con il tuo iCloud Drive."),
         ("Funziona senza Apple Pencil?", "Sì. Scrivi e disegna con il dito su iPad e iPhone, o con mouse e trackpad su Mac."),
         ("Posso scrivere su PDF e slide delle lezioni?", "Sì. Importa un PDF o un libro e scrivi sulle sue pagine, con spazio accanto a ogni slide per le note a lato. Condividi come PDF tiene capitoli e segnalibri."),
         ("Posso portare le note da Goodnotes o Notability?", "Sì. Ultimate Notes apre i file .goodnotes, .note di Notability e .xopp di Xournal++: pagine, testo e immagini arrivano con loro, e la tua scrittura resta inchiostro modificabile. Da qualsiasi altra app, esporta un PDF e importalo per continuare a scrivere su ogni pagina."),
         ("Cerca nella mia scrittura a mano?", "Sì. La ricerca trova le parole scritte a mano, nel testo digitato e nei PDF. La scrittura è letta sul tuo dispositivo; niente esce da lì."),
         ("Quali dati raccoglie?", "Nessuno. Niente tracciamento, niente statistiche, niente inviato a noi. Le tue note restano sui tuoi dispositivi e nel tuo iCloud Drive."),
         ("Su quali dispositivi e in quali lingue?", "iPad e iPhone con iPadOS o iOS 18 o successivi, e Mac con macOS 15 o successivi. L'app è in italiano, inglese, tedesco, spagnolo e francese.")],
    end_h="Inizia a scrivere.", end_p="Gratis su App Store per iPad, iPhone e Mac.",
    legal="Apple, il logo Apple, iPad, iPhone, Mac e Apple Pencil sono marchi di Apple Inc., registrati negli Stati Uniti e in altri Paesi. App Store è un marchio di servizio di Apple Inc.",
    support=("support.html#it", "Assistenza"), privacy=("privacy.html#it", "Privacy"), compare=("it/compare/", "Confronta le app per appunti"),
)


def e(s):
    return escape(s, quote=True)


def page(t):
    up = t["up"]
    img = lambda name: f"{up}img/{name}"
    ld_app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Ultimate Notes",
              "description": t["ld_description"], "applicationCategory": "ProductivityApplication",
              "operatingSystem": "iPadOS 18, iOS 18, macOS 15", "url": BASE + t["path"], "downloadUrl": t["store"],
              "installUrl": t["store"], "image": BASE + "icon.png", "screenshot": BASE + "img/hero-ipad.jpg",
              "inLanguage": ["en", "it", "de", "es", "fr"], "isAccessibleForFree": True,
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": t["currency"]}}
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    # Apple's official badges (toolbox.marketingtools.apple.com), kept here: black on light pages, white on dark.
    badge = (f'<a class="badge" href="{t["store"]}"><picture>'
             f'<source srcset="{up}img/app-store-white-{t["badge"]}.svg" media="(prefers-color-scheme: dark)">'
             f'<img src="{up}img/app-store-black-{t["badge"]}.svg" alt="{e(t["badge_alt"])}" width="156" height="52"></picture></a>')
    nav = t["nav"]

    chapters = []
    for i, c in enumerate(t["chapters"]):
        tiles = ""
        if c.get("tiles"):
            cells = []
            for imgs, h, p in c["tiles"]:
                pics = "".join(f'<img class="shot" src="{img(s)}" alt="{e(a)}" loading="lazy">' for s, a in imgs)
                cells.append(f'<figure><div class="pics{" split" if len(imgs) == 2 else ""}">{pics}</div><figcaption><h3>{e(h)}</h3></figcaption></figure>')
            tiles = f'\n    <div class="tiles n{len(cells)}{" square" if c.get("square") else ""}">{"".join(cells)}</div>'
        src, alt = c.get("img", ("", ""))
        main = f'<img class="shot hero-shot{' narrow' if c.get('narrow') else ''}" src="{img(src)}" alt="{e(alt)}" loading="lazy">' if src else ""
        if c.get("phones"):                                      # one compact row: the picture, then the phones (owner 2026-12-11)
            main = '<div class="row">' + f'<img class="shot panel" src="{img(src)}" alt="{e(alt)}" loading="lazy">' + "".join(
                f'<img class="shot phone" src="{img(s)}" alt="{e(a)}" loading="lazy">' for s, a in c["phones"]) + '</div>'
        chapters.append(f'''<section class="chapter{'' if i % 2 else ' alt'}">
  <div class="inner">
    <h2>{e(c["h"])}</h2>
    {main}{tiles}
  </div>
</section>''')

    private = "".join(f"<div><h3>{e(h)}</h3></div>" for h, p in t["private"])
    groups = "".join(
        f'<div class="group"><h3>{e(name)}</h3><ul>' + "".join(f"<li><strong>{e(h)}</strong><span>{e(p)}</span></li>" for h, p in rows)
        + "</ul></div>" for name, rows in t["groups"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    home = "./" if t["lang"] == "it" else "index.html"

    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["description"])}">
<link rel="canonical" href="{BASE}{t["path"]}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="it" href="{BASE}it/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta name="apple-itunes-app" content="app-id=6821194922">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ultimate Notes">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["og_description"])}">
<meta property="og:image" content="{BASE}img/{t["share"]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{BASE}{t["path"]}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld_app, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>
<link rel="stylesheet" href="{up}style.css">
<link rel="icon" href="{up}icon.png">
<link rel="apple-touch-icon" href="{up}icon.png">
</head>
<body class="home">
<nav class="bar" aria-label="Ultimate Notes">
  <div class="bar-inner">
    <a class="name" href="{home}"><img src="{up}icon.png" alt="">Ultimate Notes</a>
    <div class="links">
      <a href="#features">{e(nav[0])}</a>
      <a href="#questions">{e(nav[1])}</a>
      <a href="{up}{t["compare"][0]}">{e(nav[2])}</a>
      <a href="{up}{t["support"][0]}">{e(nav[3])}</a>
      <a class="get" href="{t["store"]}">{e(nav[4])}</a>
    </div>
  </div>
</nav>
<script>
(() => {{  // the bar clear over the photo, solid once the page scrolls past it
  const bar = document.querySelector(".bar"); bar.classList.add("clear");
  addEventListener("DOMContentLoaded", () => {{
    const hero = document.querySelector(".hero.photo"), set = () => bar.classList.toggle("clear", hero.getBoundingClientRect().bottom > 52);
    addEventListener("scroll", set, {{ passive: true }}); addEventListener("resize", set); set();
  }});
}})();
</script>

<header class="hero photo">
  <img class="photo" src="{img("hero-photo.jpg")}" alt="{e(t["photo_alt"])}" width="2400" height="1500">
  <div class="over">
    <h1>{e(t["h1"])}</h1>
    <p class="sub">{e(t["sub"])}</p>
    <a class="badge" href="{t["store"]}"><img src="{up}img/app-store-white-{t["badge"]}.svg" alt="{e(t["badge_alt"])}" width="156" height="52"></a>
  </div>
</header>

<section class="chapter alt devices-band">
  <div class="inner">
    <h2>{e(t["devices_h"])}</h2>
    <div class="lineup">
      <div class="mac"><div class="lid"><div class="screen"><img src="{img("mac-lab01.jpg")}" alt="{e(t["lineup_alt"][0])}" loading="lazy"><i class="notch"></i></div></div><div class="base"></div></div>
      <div class="ipad"><div class="screen"><img src="{img("ipad-lab01.jpg")}" alt="{e(t["lineup_alt"][1])}" loading="lazy"></div></div>
      <div class="iphone"><div class="screen"><img src="{img("phone-lab01.jpg")}" alt="{e(t["lineup_alt"][2])}" loading="lazy"><i class="island"></i></div></div>
    </div>
  </div>
</section>

{chr(10).join(chapters)}

<section class="private">
  <div class="inner">
    <h2>{e(t["private_h"])}</h2>
    <div class="columns">{private}</div>
  </div>
</section>

<section class="included" id="features">
  <div class="inner">
    <h2>{e(t["list_h"])}</h2>
    <div class="groups">{groups}</div>
  </div>
</section>

<section class="questions" id="questions">
  <div class="inner">
    <h2>{e(t["faq_h"])}</h2>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="end">
  <img class="app-icon" src="{up}icon.png" alt="" width="88" height="88" loading="lazy">
  <h2>{e(t["end_h"])}</h2>
  <p class="sub">{e(t["end_p"])}</p>
  {badge}
</section>

<footer class="foot">
  <div class="inner">
    <nav>
      <a href="{up}{t["other"][1]}" hreflang="{"it" if t["lang"] == "en" else "en"}">{e(t["other"][0])}</a>
      <a href="{up}{t["support"][0]}">{e(t["support"][1])}</a>
      <a href="{up}{t["privacy"][0]}">{e(t["privacy"][1])}</a>
      <a href="{up}{t["compare"][0]}">{e(t["compare"][1])}</a>
    </nav>
    <p>{e(t["legal"])}</p>
  </div>
</footer>
</body>
</html>
'''


# The comparison page: short answers, one per app, only what each app's own App Store page says (no prices).
# Re-read apps.apple.com/<us|it>/app/id<ID> before changing a fact, and update CHECKED.
CHECKED = {"en": "December 2026", "it": "dicembre 2026"}
APPS = [  # (name, {lang: Ultimate Notes or this?})
    ("Apple Notes", {
        "en": "Apple Notes comes with every iPad, iPhone and Mac, mixes typed notes, checklists and drawings, and is on Apple Watch too. Ultimate Notes is made for handwriting: pages that grow as you write, PDFs and lecture slides turned into pages with room for side notes, chapters and bookmarks, and Read mode. Both are free, with no ads, and sync through iCloud.",
        "it": "Note di Apple è inclusa in ogni iPad, iPhone e Mac, mescola testo, liste e disegni, e c'è anche su Apple Watch. Ultimate Notes è fatta per scrivere a mano: pagine che crescono mentre scrivi, PDF e slide delle lezioni trasformati in pagine con spazio per le note a lato, capitoli e segnalibri, e la Modalità lettura. Entrambe sono gratis, senza pubblicità, e si sincronizzano con iCloud."}),
    ("Goodnotes", {
        "en": "Goodnotes is the best-known handwriting app, with AI features, a store of templates and stickers, and paid plans. Ultimate Notes is free with every feature. Switching? Ultimate Notes opens .goodnotes files, and your handwriting stays ink you can edit.",
        "it": "Goodnotes è l'app per scrivere a mano più conosciuta, con funzioni di IA, un negozio di modelli e adesivi, e piani a pagamento. Ultimate Notes è gratis con ogni funzione. Vuoi cambiare? Ultimate Notes apre i file .goodnotes, e la tua scrittura resta inchiostro modificabile."}),
    ("Notability", {
        "en": "Notability records audio while you write, with transcripts, and has paid plans. If you record lectures, it does what Ultimate Notes doesn't. If you don't, Ultimate Notes gives you handwriting, PDFs, search and sync for free, and opens Notability's .note files.",
        "it": "Notability registra l'audio mentre scrivi, con le trascrizioni, e ha piani a pagamento. Se registri le lezioni, fa quello che Ultimate Notes non fa. Se no, Ultimate Notes ti dà scrittura a mano, PDF, ricerca e sync gratis, e apre i file .note di Notability."}),
    ("Noteful", {
        "en": "Noteful is a free download with a paid Pro upgrade. Ultimate Notes has nothing to unlock and collects no data.",
        "it": "Noteful è un download gratuito con un aggiornamento Pro a pagamento. Ultimate Notes non ha niente da sbloccare e non raccoglie dati."}),
    ("Microsoft OneNote", {
        "en": "OneNote is part of Microsoft 365, runs on Windows and Android too, and you sign in with a Microsoft account. Ultimate Notes runs on Apple devices only and needs no account: your notes sync through your own iCloud Drive.",
        "it": "OneNote fa parte di Microsoft 365, funziona anche su Windows e Android, e si accede con un account Microsoft. Ultimate Notes funziona solo sui dispositivi Apple e non chiede account: le note si sincronizzano con il tuo iCloud Drive."}),
    ("Freenotes", {
        "en": "Freenotes is a free download with paid plans and ads. Ultimate Notes has no ads and nothing to buy.",
        "it": "Freenotes è un download gratuito con piani a pagamento e pubblicità. Ultimate Notes non ha pubblicità e niente da comprare."}),
    ("CollaNote", {
        "en": "CollaNote offers 25+ pens and a paid Premium. Ultimate Notes is free with every feature.",
        "it": "CollaNote offre più di 25 penne e un Premium a pagamento. Ultimate Notes è gratis con ogni funzione."}),
]
COMPARE = {
    "en": dict(path="compare/", lang="en", other=("Italiano", "it/compare/"), home="",
               title="Ultimate Notes or Goodnotes, Notability, Apple Notes, OneNote? Note apps for iPad compared",
               description="How Ultimate Notes, the free handwriting app with no ads and no account, compares with Apple Notes, Goodnotes, Notability, Noteful, OneNote, Freenotes and CollaNote.",
               h1="Note apps for iPad, compared.",
               lead="Ultimate Notes is free on iPad, iPhone and Mac, with every feature, no ads and no account. Here is how it differs from the note apps people use most.",
               vs="Ultimate Notes or {name}?",
               move_h="Bring your notes",
               move="Ultimate Notes opens notebooks from Goodnotes (.goodnotes), Notability (.note) and Xournal++ (.xopp): pages, text and pictures come over, and your handwriting stays ink you can edit; a few extras may not. Export the notebook from the app you use now, then open the file with Ultimate Notes, or add a page and choose Import. From any other app, export a PDF and import it: you can write on every page.",
               get="Get Ultimate Notes, free", store=STORE,
               legal="Based on each app's App Store page, {date}. Goodnotes, Notability, Noteful, Microsoft OneNote, Microsoft 365, Freenotes, CollaNote and Xournal++ are trademarks of their owners; Ultimate Notes is not affiliated with them. Apple, iPad, iPhone, Mac and Apple Watch are trademarks of Apple Inc."),
    "it": dict(path="it/compare/", lang="it", other=("English", "compare/"), home="it/",
               title="Ultimate Notes o Goodnotes, Notability, Note di Apple, OneNote? App per appunti su iPad a confronto",
               description="Come si confronta Ultimate Notes, l'app gratuita per scrivere a mano senza pubblicità e senza account, con Note di Apple, Goodnotes, Notability, Noteful, OneNote, Freenotes e CollaNote.",
               h1="App per appunti su iPad, a confronto.",
               lead="Ultimate Notes è gratis su iPad, iPhone e Mac, con ogni funzione, senza pubblicità e senza account. Ecco in cosa è diversa dalle app per appunti più usate.",
               vs="Ultimate Notes o {name}?",
               move_h="Porta le tue note",
               move="Ultimate Notes apre i quaderni di Goodnotes (.goodnotes), Notability (.note) e Xournal++ (.xopp): pagine, testo e immagini arrivano con loro, e la tua scrittura resta inchiostro modificabile; qualche extra può mancare. Esporta il quaderno dall'app che usi ora, poi apri il file con Ultimate Notes, o aggiungi una pagina e scegli Importa. Da qualsiasi altra app, esporta un PDF e importalo: puoi scrivere su ogni pagina.",
               get="Scarica Ultimate Notes, gratis", store="https://apps.apple.com/it/app/id6821194922",
               legal="In base alla pagina App Store di ogni app, {date}. Goodnotes, Notability, Noteful, Microsoft OneNote, Microsoft 365, Freenotes, CollaNote e Xournal++ sono marchi dei rispettivi proprietari; Ultimate Notes non è affiliata con loro. Apple, iPad, iPhone, Mac e Apple Watch sono marchi di Apple Inc."),
}
NAMES_IT = {"Apple Notes": "Note di Apple"}


def compare_page(c):
    lang, up = c["lang"], "../" * c["path"].count("/")
    name = lambda n: NAMES_IT.get(n, n) if lang == "it" else n
    vs = [(c["vs"].format(name=name(n)), d[lang]) for n, d in APPS]
    sections = "\n".join(f"<h2>{e(q)}</h2>\n<p>{e(a)}</p>" for q, a in vs)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                         for q, a in vs + [(c["move_h"], c["move"])]]}
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c["title"])}</title>
<meta name="description" content="{e(c["description"])}">
<link rel="canonical" href="{BASE}{c["path"]}">
<link rel="alternate" hreflang="en" href="{BASE}compare/">
<link rel="alternate" hreflang="it" href="{BASE}it/compare/">
<link rel="alternate" hreflang="x-default" href="{BASE}compare/">
<meta name="apple-itunes-app" content="app-id=6821194922">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Ultimate Notes">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:description" content="{e(c["description"])}">
<meta property="og:image" content="{BASE}img/share-{lang}.png">
<meta property="og:url" content="{BASE}{c["path"]}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="{up}style.css">
<link rel="icon" href="{up}icon.png">
</head>
<body>
<main>
<a class="brand" href="{up}{c["home"]}"><img src="{up}icon.png" alt="">Ultimate Notes</a>

<h1>{e(c["h1"])}</h1>
<p class="lead">{e(c["lead"])}</p>

{sections}

<h2>{e(c["move_h"])}</h2>
<p>{e(c["move"])}</p>

<p class="get-line"><a href="{c["store"]}">{e(c["get"])}</a></p>

<hr>
<nav><a href="{up}{c["other"][1]}" hreflang="{"it" if lang == "en" else "en"}">{e(c["other"][0])}</a><a href="{up}{c["home"]}">Ultimate Notes</a></nav>
<p class="date">{e(c["legal"].format(date=CHECKED[lang]))}</p>
</main>
</body>
</html>
"""

for t, out in ((EN, "index.html"), (IT, "it/index.html")):
    open(out, "w").write(page(t))
    print("wrote", out)

import os
for c in COMPARE.values():
    os.makedirs(c["path"], exist_ok=True)
    open(c["path"] + "index.html", "w").write(compare_page(c))
    print("wrote", c["path"] + "index.html")
