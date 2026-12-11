#!/usr/bin/env python3
"""Generates the Alora C. Kane site. Four pages, one shared shell."""
import os, base64, json

SITE = "https://alorakanebooks.com/"
CSSV = 4

# Flip to True on the day the site goes live at alorakanebooks.com and rebuild.
# While False every page carries a noindex tag and robots.txt blocks crawlers,
# so the github.io preview address never gets into Google, and the "do not
# publish" draft note stays visible on the newsletter panel.
PUBLISHED = True

YOUTUBE = "https://www.youtube.com/@MidnightCrownStories"
SOCIAL_CARD = "assets/social-card.jpg"   # 1200x630, built from the crown avatar
BUILT = "2026-12-11"                    # sitemap lastmod; bump when content changes

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
 '  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family='
 'Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">')

SHELVES = [
    ("index.html",             "all",      "Everything"),
    ("visual-audiobooks.html", "video",    "Visual audiobooks"),
    ("coloring-books.html",    "coloring", "Coloring books"),
    ("books.html",             "book",     "Books"),
]

# ---------------------------------------------------------------- the stories

STORIES = [
    {
        "slug": "omega",
        "name": "The Omega Who Refused",
        "kicker": "Story eight &middot; Medieval",
        "hook": "No one refuses the Wolf King&rsquo;s summons. Kyrene did.",
        "blurb": "Kyrene is the only omega ever to say no to the Wolf King, so he rides to her ragged border "
                 "village to collect her himself. What he does not know is that behind the orphanage fence, "
                 "a small girl with his eyes has waited six years for the mother who only comes on wash days.",
        "art_alt": "A dark haired king in a silver circlet stands behind a red haired woman with a long braid, candles burning beside them",
        "thumb_alt": "The Omega Who Refused the Wolf King thumbnail",
        "video": {"title": "The Omega Who Refused the Wolf King", "url": "https://youtu.be/-WPDdIJ-11w", "status": "Live"},
        "book": {"url": None, "status": "Planned", "cover": None},
        "coloring": {"url": None, "status": "Planned", "cover": None},
    },
    {
        "slug": "new-years",
        "name": "The New Year&rsquo;s Date",
        "kicker": "Story seven &middot; Modern &middot; New Year&rsquo;s",
        "hook": "She hired a fake date for the New Year's ball. The man who sat down was better than she ordered.",
        "blurb": "Omega artist Sasha Pernell needs a date for the Alpha King's New Year's ball: tall, dark, "
                 "handsome, able to dance, and ready to keep her stepsisters at bay. She hands him her rules. "
                 "He looks delighted. She has no idea she is interviewing the Alpha King himself.",
        "art_alt": "A dark haired woman in a green satin gown and a man in a tuxedo in a candlelit ballroom",
        "thumb_alt": "She Hired a Fake Date for the New Year's Ball thumbnail",
        "video": {"title": "She Hired a Fake Date for the New Year&rsquo;s Ball", "url": "https://youtu.be/-vIFut9ics8", "status": "Live"},
        "book": {"url": None, "status": "Planned", "cover": None},
        "coloring": {"url": None, "status": "Planned", "cover": None},
    },
    {
        "slug": "yuletide",
        "name": "Yuletide",
        "kicker": "Story six &middot; Medieval &middot; Christmas",
        "hook": "He promised she could decorate his house. He forgot to mention the battlements.",
        "blurb": "Noelle Winters has bread in the oven, a garland to finish, and no intention of leaving "
                 "Christmas behind. When a winter storm brings her to Jarrod's castle, she arrives with ribbons, "
                 "a schoolteacher's patience, and a few opinions about how a king might make himself useful.",
        "art_alt": "A couple kiss in a snowy castle courtyard beside a doorway hung with Christmas wreaths",
        "thumb_alt": "The Alpha King Brought a Human Home for Christmas thumbnail",
        "video": {"title": "The Alpha King Brought a Human Home for Christmas", "url": "https://youtu.be/Kkp2Bj1lcsk", "status": "Live"},
        "book": {"url": "index.html#newsletter", "status": "Free", "cover": "christmas-promise-ebook.jpg",
                 "title": "The Alpha King&rsquo;s Christmas Promise",
                 "note": "free for now, when you join the newsletter", "cta": "Free for now: join the newsletter",
                 "line": "The ebook &middot; free for now", "same_tab": True},
        "coloring": {"url": "https://www.amazon.com/dp/B0HQBXXNMH", "status": "Live", "cover": "christmas-promise-coloring.jpg",
                     "digital_url": "https://www.etsy.com/listing/4609408401",
                     "title": "The Alpha King&rsquo;s Christmas Promise"},
    },
    {
        "slug": "masked-ball",
        "name": "The Masked Festival",
        "kicker": "Story one &middot; Medieval",
        "hook": "She thought he was no one. He thought she was nothing. They were both wrong.",
        "blurb": "Katrina goes to the masked festival to be no one for one night. "
                 "Then she tells the alpha king to move.",
        "art_alt": "A masked couple in a candlelit ballroom",
        "art_file": "masked-ball-portrait.png",
        "thumb_alt": "The Masked Festival thumbnail",
        "video": {"title": "She Told Him to Move", "url": "https://youtu.be/tjFr5KzEjAc", "status": "Live"},
        "book": {"url": None, "status": "Coming soon", "cover": None},
        "coloring": {"url": "https://www.amazon.com/dp/B0HLMT5BRQ", "status": "Live", "cover": "masked-festival-coloring.jpg",
                     "digital_url": "https://www.etsy.com/listing/4586570420/the-masked-festival-romantasy-coloring",
                     "title": "The Masked Festival"},
    },
    {
        "slug": "scentless-omega",
        "name": "The Scentless Omega",
        "kicker": "Story two &middot; Medieval",
        "hook": "Two kings would soon fight over her. The girl on the horse didn't know that yet.",
        "blurb": "Ruby rides into Valecrest to perform with her troupe, get paid, and be gone by "
                 "morning. The alpha king has other plans.",
        "art_alt": "A crowned alpha king and a dark haired woman face to face by candlelight",
        "thumb_alt": "The Scentless Omega thumbnail",
        "video": {"title": "He Found the Scentless Omega", "url": "https://youtu.be/WyUdsc8J1sw", "status": "Live"},
        "book": {"url": None, "status": "Planned", "cover": None},
        "coloring": {"url": "https://www.amazon.com/dp/B0HLT8RYZV", "status": "Live", "cover": "scentless-mate-coloring.jpg",
                     "digital_url": "https://www.etsy.com/listing/4586610553/romantasy-coloring-book-for-adults-the",
                     "title": "The Scentless Mate"},
    },
    {
        "slug": "a-to-z",
        "name": "The A to Z",
        "kicker": "Story three &middot; Modern",
        "hook": "She didn't know who she was saving. Until she saw the charm.",
        "blurb": "Years ago, in front of everyone, Zach swore he had not found his mate. Now someone is "
                 "poisoning the king, he is at Amanda's door asking for her help, and the pewter charm "
                 "she gave him is still on his chest.",
        "art_alt": "A medic kneels over an unconscious man wearing a charm, a castle behind them",
        "thumb_alt": "The A to Z thumbnail",
        "video": {"title": "The Dying Stranger She Saved", "url": "https://youtu.be/8X2T5HzNIz4", "status": "Live"},
        "book": {"url": None, "status": "Planned", "cover": None},
        "coloring": {"url": None, "status": "Planned", "cover": None},
    },
    {
        "slug": "cinder",
        "name": "Cinder",
        "kicker": "Story four &middot; Medieval",
        "hook": "Her stepsister told her to go back to her ashes. The king caught her instead.",
        "blurb": "They call her Cinder, the ash girl who tends the bone fires. Her stepmother hides her "
                 "scent with a tonic, and the Alpha King is the one wolf who can smell the lie. "
                 "A Cinderella story, with wolves.",
        "art_alt": "A crowned king carries a blonde woman in a blue ball gown through a candlelit ballroom",
        "thumb_alt": "Her Stepmother Hid Her Scent thumbnail",
        "video": {"title": "Her Stepmother Hid Her Scent", "url": "https://youtu.be/RLSa9n4NTHg", "status": "Live"},
        "book": {"url": None, "status": "Planned", "cover": None},
        "coloring": {"url": "https://www.amazon.com/dp/B0HPLDWX5Q", "status": "Live", "cover": "hidden-mate-coloring.jpg",
                     "digital_url": "https://www.etsy.com/listing/4604394652/cinderella-romantasy-coloring-book-for",
                     "title": "The Alpha King&rsquo;s Hidden Mate"},
    },
    {
        "slug": "ransomed",
        "name": "Ransomed",
        "kicker": "Story five &middot; Medieval",
        "hook": "Five years on a prison island. One chain, one cave, and a king who never paid her ransom.",
        "blurb": "When the crown chose which prisoners to buy back, Shelby's name was not on the list. "
                 "Now the king who left her is standing on her beach with his hand held out. "
                 "She is not grateful. She is furious.",
        "art_alt": "A woman in chains on a stormy island shore",
        "thumb_alt": "He Left Her Chained on a Prison Island thumbnail",
        "video": {"title": "He Left Her Chained on a Prison Island", "url": "https://youtu.be/_rgFtv3YwpI",
                  "url2": "https://youtu.be/fnOx3grqdHY", "status": "Live"},
        "book": {"url": None, "status": "Planned", "cover": None},
        "coloring": {"url": None, "status": "Planned", "cover": None},
    },
]

# ---------------------------------------------------------------- coloring books with no story

# Alora's coloring books that are not drawn from a YouTube story. They show on the
# coloring-books shelf (under "More coloring books") and in a small band on the
# front page. To add one: put its cover in assets/covers (600 wide, JPG), add a
# block here, rebuild.
MORE_COLORING = [
    {
        "title": "Enchanted Underwater Worlds",
        "line": "Trace and color &middot; 35 pictures",
        "cover": "enchanted-underwater-coloring.jpg",
        "alt": "Cover of Enchanted Underwater Worlds, a purple octopus painting a seashell at an easel",
        "url": "https://www.amazon.com/dp/B0HVN3ZL5G",
        "digital_url": "https://www.etsy.com/listing/4637963118/ocean-trace-and-color-printable-coloring",
    },
    {
        "title": "Gothic Elegance",
        "line": "Monochrome &middot; 50 designs",
        "cover": "gothic-elegance-coloring.jpg",
        "alt": "Cover of Gothic Elegance, a gothic woman half dotted and half filled in black, framed by red roses",
        "url": "https://www.amazon.com/dp/B0HT53JVMQ",
        "digital_url": "https://www.etsy.com/listing/4627238296/gothic-monochrome-coloring-book-50-dot",
    },
]

MORE_INTRO = ("Not every coloring book comes from a story. These are for anyone who wants a quiet hour "
              "with a pen: one you trace and color, one you fill with a single black pen.")

def more_tile(m):
    return f'''        <article class="product">
          <div class="p-cover tall"><img src="assets/covers/{m["cover"]}" alt="{m["alt"]}" loading="lazy"></div>
          <h3>{m["title"]}</h3>
          <p class="p-line">{m["line"]}</p>
          <div class="purchase-buttons">
            <a class="button gold" href="{m["url"]}" target="_blank" rel="noopener">Buy on Amazon</a>
            <a class="button etsy" href="{m["digital_url"]}" target="_blank" rel="noopener">Digital on Etsy</a>
          </div>
        </article>'''

def more_block(heading_tag="h2"):
    if not MORE_COLORING:
        return ""
    return (f'\n      <{heading_tag} class="more-heading">More coloring books</{heading_tag}>\n'
            f'      <p class="section-intro">{MORE_INTRO}</p>\n'
            '      <div class="product-grid more-grid">\n\n' + "\n\n".join(more_tile(m) for m in MORE_COLORING) +
            '\n\n      </div>\n')

ICONS = {
 "video": '<svg class="way-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4.5a1 1 0 0 1 1.52-.85l13 7.5a1 1 0 0 1 0 1.7l-13 7.5A1 1 0 0 1 4 19.5z"/></svg>',
 "book": '<svg class="way-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12.6 1.6c.4 3-1.3 4.3-2.8 5.7C8 8.9 6.4 10.5 6.4 13.6a5.9 5.9 0 0 0 11.8 0c0-2.3-1-3.9-2-5.2-.3 1-.9 1.7-1.7 2 .5-2.6-.6-5.6-1.9-8.8z"/><path d="M12 14c1.3 1 1.9 2 1.9 3a1.9 1.9 0 0 1-3.8 0c0-1 .6-2 1.9-3z" fill="#33203a"/></svg>',
 "coloring": '<svg class="way-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M9.2 2.4h5.6a1 1 0 0 1 1 1v3.1H8.2V3.4a1 1 0 0 1 1-1z"/><path d="M8.2 8.1h7.6v9.3l-3.3 4.4a.6.6 0 0 1-1 0L8.2 17.4z"/></svg>',
}

# ---------------------------------------------------------------- shell

PERSON_LD = {
    "@type": "Person",
    "@id": SITE + "#alora",
    "name": "Alora C. Kane",
    "url": SITE,
    "image": SITE + SOCIAL_CARD,
    "jobTitle": "Author",
    "description": "Alora C. Kane writes alpha king and werewolf romance: fated mates, "
                   "rejected omegas and proud alpha males brought to their knees.",
    "email": "mailto:alora@alorakanebooks.com",
    "sameAs": [YOUTUBE],
}

def json_ld(obj):
    data = json.dumps(obj, indent=2, ensure_ascii=False).replace('</', '<\\/')
    return f'<script type="application/ld+json">\n{data}\n</script>'

def head(title, desc, canonical, ld=None):
    robots = ('  <meta name="robots" content="index, follow">' if PUBLISHED
              else '  <meta name="robots" content="noindex, nofollow">')
    ld_block = ("\n  " + "\n  ".join(json_ld(o) for o in ld)) if ld else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="Alora C. Kane">
{robots}
  <link rel="canonical" href="{SITE}{canonical}">
  <link rel="icon" type="image/png" sizes="256x256" href="favicon.png">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <meta name="theme-color" content="#241528">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE}{canonical}">
  <meta property="og:site_name" content="Alora C. Kane">
  <meta property="og:locale" content="en_US">
  <meta property="og:image" content="{SITE}{SOCIAL_CARD}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="A gold crown with a ruby on plum velvet, and the name Alora C. Kane">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}{SOCIAL_CARD}">{ld_block}
  {FONTS}
  <link rel="stylesheet" href="css/style.css?v={CSSV}">
</head>
<body>

  <header class="site-header">
    <a class="wordmark" href="index.html">Alora C. Kane</a>
    <nav>
      <a href="index.html#stories">Stories</a>
      <a href="index.html#about">About</a>
      <a href="index.html#newsletter" class="nav-cta">Newsletter</a>
    </nav>
  </header>

  <main id="top">
'''

FOOTER = '''
  </main>

  <footer class="site-footer">
    <p class="footer-name">Alora C. Kane</p>
    <p>Contact: <a href="mailto:alora@alorakanebooks.com">alora@alorakanebooks.com</a> &middot; <a href="privacy.html">Privacy</a></p>
    <p class="copyright">&copy; 2026 Alora C. Kane. All rights reserved.</p>
  </footer>

  <!-- GoatCounter visitor counter: no cookies, no personal data. Stats at alorakanebooks.goatcounter.com -->
  <script data-goatcounter="https://alorakanebooks.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''

def shelf_bar(current):
    out = ['      <div class="filter-bar" role="navigation" aria-label="Browse by kind">']
    for href, key, label in SHELVES:
        cls = "filter-chip active" if key == current else "filter-chip"
        aria = ' aria-current="page"' if key == current else ''
        out.append(f'        <a class="{cls}" href="{href}"{aria}>{label}</a>')
    out.append('      </div>')
    return "\n".join(out)

# ---------------------------------------------------------------- home

def img_size(rel):
    from PIL import Image
    with Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), rel)) as im:
        return im.size

def way_row(kind, label, note, url, digital_url=None, same_tab=False):
    icon = ICONS[kind]
    if not url and digital_url:
        url, note, digital_url = digital_url, "Digital version on Etsy", None
    if url:
        tgt = '' if same_tab else ' target="_blank" rel="noopener"'
        inner = f'<span class="way-label">{label}</span> <a href="{url}"{tgt}>{note}</a>'
        if digital_url:
            inner += f' or <a href="{digital_url}" target="_blank" rel="noopener">Digital version on Etsy</a>'
        cls = "way ready"
    else:
        inner = f'<span class="way-label">{label}</span> <span class="way-note">{note}</span>'
        cls = "way pending"
    return (f'              <li class="{cls}">\n'
            f'                {icon}\n'
            f'                <span>{inner}</span>\n'
            f'              </li>')

def story_card(s):
    v, b, c = s["video"], s["book"], s["coloring"]
    lazy = "" if s is STORIES[0] else ' loading="lazy"'
    art_file = s.get("art_file", f'{s["slug"]}.jpg')
    w, h = img_size(f'assets/stories/{art_file}')
    if v.get("url2"):
        # a story told in two parts: one row, a link to each part
        video_row = (f'              <li class="way ready">\n'
                     f'                {ICONS["video"]}\n'
                     f'                <span><span class="way-label">Watch it free</span> '
                     f'<em>{v["title"]}</em> on YouTube, in two parts: '
                     f'<a href="{v["url"]}" target="_blank" rel="noopener">Part 1</a> and '
                     f'<a href="{v["url2"]}" target="_blank" rel="noopener">Part 2</a></span>\n'
                     f'              </li>')
    else:
        video_row = way_row("video", "Watch it free",
                f'<em>{v["title"]}</em> &middot; {v["status"].lower()}' if not v["url"]
                else f'<em>{v["title"]}</em> on YouTube', v["url"])
    rows = [
        video_row,
        way_row("book", "Read the book",
                b["status"].lower() if not b["url"] else b.get("note", "on Amazon"), b["url"],
                same_tab=b.get("same_tab", False)),
    ]
    # Color it row only when a coloring book is actually live (owner, 11 Dec 2026:
    # no "planned" coloring lines; it comes back by itself once url is set).
    if c["url"]:
        rows.append(way_row("coloring", "Color it", "coloring book on Amazon", c["url"], c.get("digital_url")))
    return f'''        <article class="story-card">
          <div class="story-art">
            <img src="assets/stories/{art_file}" alt="{s["art_alt"]}" width="{w}" height="{h}"{lazy}>
          </div>
          <div class="story-body">
            <p class="story-kicker">{s["kicker"]}</p>
            <h3>{s["name"]}</h3>
            <p class="story-hook">{s["hook"]}</p>
            <p class="story-blurb">{s["blurb"]}</p>
            <ul class="ways">
{chr(10).join(rows)}
            </ul>
          </div>
        </article>'''

STUB = ''

NEWSLETTER = f'''
    <section id="newsletter" class="newsletter smoke">
      <div class="newsletter-panel">
        <h2>Join the newsletter</h2>
        <p class="offer">A newsletter from time to time, never a flood: news of new stories and coloring books, and free things just for readers on the list.</p>
        <ul class="offer-list">
          <li><strong>A free Christmas ebook when you join:</strong> The Alpha King&rsquo;s Christmas Promise, the full romance, plus five coloring pages to print or color on your tablet</li>
          <li>The books and coloring books behind the stories</li>
          <li>Freebies just for readers on the list</li>
        </ul>
{STUB}
        <form class="signup" id="signup-form">
          <input type="email" id="ml-email" placeholder="your@email.com" aria-label="Email address" required>
          <button type="submit" class="button gold">Join the list</button>
        </form>
        <p class="signup-status" id="ml-status" hidden></p>
        <p class="fine-print">Your privacy matters. Your email address will only be used to send you updates, story news, and the occasional freebie from me. I use a trusted email service to manage this securely. I will never sell or share your information, and you can unsubscribe at any time.</p>
      </div>
    </section>

    <section id="about" class="about">
      <div class="about-inner">
        <h2>About Alora</h2>
        <p>Alora C. Kane writes alpha king and werewolf romance. Fated mates, rejected omegas, secret heirs, and proud alpha males brought to their knees by their sassy, often omega, mates. These are romances, always, with the happy ending that is earned.</p>
        <p>The tales unfold in old-world kingdoms and in the modern day, where the old laws still hold. Every story is original, richly illustrated, and narrated like a fireside tale. Most run over an hour.</p>
        <p>Midnight Crown Stories is one author, not a studio. I write every story myself, then use AI tools to help edit, illustrate, and give each tale its voice. Care takes time, so uploads are rare and worth the wait.</p>
      </div>
    </section>
'''

SIGNUP_JS = '''
  <script>
    var f = document.getElementById('signup-form');
    if (f) {
      f.addEventListener('submit', async function (e) {
        e.preventDefault();
        var status = document.getElementById('ml-status');
        var email = document.getElementById('ml-email').value;
        status.hidden = false;
        status.textContent = 'Sending...';
        try {
          var res = await fetch('https://assets.mailerlite.com/jsonp/2617378/forms/197803070582687706/subscribe', {
            method: 'POST',
            body: new URLSearchParams({
              'fields[email]': email,
              'ml-submit': '1',
              'anticsrf': 'true'
            })
          });
          var data = await res.json();
          if (data.success) {
            f.hidden = true;
            status.textContent = 'Almost there. Check your inbox for a confirmation email and click the button inside. Your free Christmas ebook arrives right after.';
          } else {
            status.textContent = 'That did not go through. Check the address and try again.';
          }
        } catch (err) {
          status.textContent = 'Connection hiccup. Please try again in a moment.';
        }
      });
    }
  </script>
'''

HOME_TITLE = "Alora C. Kane | Alpha King and Werewolf Romance"
HOME_DESC = ("Alpha king and werewolf romance by Alora C. Kane. Free visual audiobooks on YouTube. "
             "Coloring books and the spicier novels on Amazon.")

def build_home():
    ld = [
        {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "#site",
         "url": SITE, "name": "Alora C. Kane",
         "description": HOME_DESC, "inLanguage": "en-US",
         "publisher": {"@id": SITE + "#alora"}},
        dict({"@context": "https://schema.org"}, **PERSON_LD),
    ]
    h = head(HOME_TITLE, HOME_DESC, "", ld)
    h += '''
    <section class="hero smoke">
      <h1>Alora C. Kane</h1>
      <p class="tagline">Old kingdoms and modern ones, where the old laws still hold and proud men are brought to their knees by strong women.</p>
      <p class="genres">Alpha king &middot; werewolf romance &middot; fated mates</p>
    </section>

    <section id="stories" class="stories smoke">
      <h2>Midnight Crown Stories</h2>
      <p class="section-intro">Full length stories, written by me, illustrated and narrated like a fireside tale. Watch them free on YouTube. Buy the coloring books and the spicier versions, where rather more happens.</p>

'''
    h += shelf_bar("all") + "\n\n      <div class=\"story-list\">\n\n"
    h += "\n\n".join(story_card(s) for s in STORIES)
    h += "\n\n      </div>\n"
    h += more_block("h2")
    h += "    </section>\n"
    h += NEWSLETTER + FOOTER.replace("</body>", SIGNUP_JS + "</body>")
    return h

# ---------------------------------------------------------------- shelf pages

def tile(s, kind):
    d = s[kind]
    name = s["name"]
    if kind == "video":
        img = f'<img src="assets/thumbs/{s["slug"]}.jpg" alt="{s["thumb_alt"]}">'
        shape, line = "wide", d["title"]
        cta, href = "Watch on YouTube", d["url"]
    else:
        cover = d.get("cover")
        img = (f'<img src="assets/covers/{cover}" alt="Cover of {d.get("title", s["name"])}">' if cover
               else f'<span>{s["name"]}</span>')
        shape = "tall"
        line = "Coloring book" if kind == "coloring" else d.get("line", "The book")
        name = d.get("title", s["name"])
        cta, href = d.get("cta", "Buy on Amazon"), d["url"]
    empty = "" if (kind == "video" or d.get("cover")) else " empty"
    tgt = '' if d.get("same_tab") else ' target="_blank" rel="noopener"'
    body = (f'<a class="button gold" href="{href}"{tgt}>{cta}</a>'
            if href else f'<p class="p-status">{d["status"]}</p>')
    if kind == "video" and d.get("url2"):
        body = ('<div class="purchase-buttons">\n            '
                f'<a class="button gold" href="{d["url"]}" target="_blank" rel="noopener">Watch Part 1</a>\n            '
                f'<a class="button gold" href="{d["url2"]}" target="_blank" rel="noopener">Watch Part 2</a>\n          </div>')
    if kind == "coloring" and d.get("digital_url"):
        body = ('<div class="purchase-buttons">\n            ' + body +
                f'\n            <a class="button etsy" href="{d["digital_url"]}" '
                'target="_blank" rel="noopener">Digital on Etsy</a>\n          </div>')
    return f'''        <article class="product">
          <div class="p-cover {shape}{empty}">{img}</div>
          <h3>{name}</h3>
          <p class="p-line">{line}</p>
          {body}
        </article>'''

SHELF_COPY = {
 "video": ("Visual audiobooks",
           "Every story, narrated and illustrated, free on YouTube. Most run over an hour.",
           "Nothing is public yet. The channel opens once three stories are ready.",
           "Free visual audiobooks by Alora C. Kane on YouTube: alpha king and werewolf romance, "
           "illustrated and narrated, most over an hour long."),
 "coloring": ("Coloring books",
              "Story coloring books drawn from the stories. Every picture has a caption, so the romance unfolds as you color.",
              "The first coloring book is being drawn now.",
              "Alpha king and werewolf romance story coloring books by Alora C. Kane, plus a monochrome "
              "gothic book and an ocean trace and color book. Paperbacks on Amazon, digital editions on Etsy."),
 "book": ("Books",
          "The books of the stories, where rather more happens.",
          "The first book is being written now.",
          "Alpha king and werewolf romance novels by Alora C. Kane on Amazon: the spicier "
          "versions of the free YouTube stories."),
}

def build_shelf(filename, kind):
    title, intro, nothing, desc = SHELF_COPY[kind]
    live = [s for s in STORIES if (kind == "video" or s[kind].get("cover"))]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage",
           "url": SITE + filename, "name": title, "description": desc,
           "isPartOf": {"@id": SITE + "#site"}, "author": {"@id": SITE + "#alora"},
           "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "Alora C. Kane", "item": SITE},
               {"@type": "ListItem", "position": 2, "name": title, "item": SITE + filename}]}}]
    h = head(f"{title} | Alora C. Kane", desc, filename, ld)
    h += f'''
    <section class="page-hero smoke">
      <h1>{title}</h1>
      <p class="tagline">{intro}</p>
    </section>

    <section class="stories smoke">
{shelf_bar(kind)}

'''
    if live:
        h += '      <div class="product-grid">\n\n'
        h += "\n\n".join(tile(s, kind) for s in live)
        h += '\n\n      </div>\n'
        if kind == "coloring":
            h += more_block("h2")
    else:
        h += f'''      <div class="shelf-empty">
        <p>{nothing}</p>
        <p class="shelf-empty-hint">Join the list and I will tell you the day it lands.</p>
        <a class="button gold" href="index.html#newsletter">Join the newsletter</a>
      </div>
'''
    h += '    </section>\n'
    h += FOOTER
    return h

# ---------------------------------------------------------------- write

def build_404():
    h = head("Page not found | Alora C. Kane", "That page is not here.", "404.html")
    h = h.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    h += '''
    <section class="page-hero smoke">
      <h1>Not here</h1>
      <p class="tagline">That page does not exist, or it moved. The stories are still where they were.</p>
      <p><a class="button gold" href="/">Back to the stories</a></p>
    </section>
'''
    return h + FOOTER

PRIVACY = """
    <section class="page-hero smoke">
      <h1>Privacy</h1>
      <p class="tagline">Short and plain, because there is not much to say.</p>
    </section>

    <section class="about">
      <div class="about-inner">
        <h2>What I collect</h2>
        <p>If you join the newsletter, I collect your email address. That is all. This site has no ads, no tracking pixels, and no cookies.</p>
        <h2>Counting visits</h2>
        <p>I count how many people visit each page with GoatCounter, a small privacy-friendly counter. It uses no cookies and collects nothing that identifies you. I only see totals, like how many people looked at a story page this week.</p>
        <h2>How I use it</h2>
        <p>I use your email address only to send you story news, new releases, and the occasional freebie from me. The newsletter is sent through MailerLite, a trusted email service that stores the list securely on my behalf.</p>
        <h2>What I never do</h2>
        <p>I never sell, rent, or share your email address with anyone else.</p>
        <h2>Leaving</h2>
        <p>Every email has an unsubscribe link at the bottom. One click and you are off the list. You can also write to <a href="mailto:alora@alorakanebooks.com">alora@alorakanebooks.com</a> and ask me to delete your address, and I will.</p>
        <p class="fine-print">Last updated 10 November 2026.</p>
      </div>
    </section>
"""

def build_privacy():
    h = head("Privacy | Alora C. Kane", "How Alora C. Kane handles newsletter email addresses.", "privacy.html")
    return h + PRIVACY + FOOTER


GIFT = """
    <section class="page-hero smoke">
      <h1>Your free Christmas ebook</h1>
      <p class="tagline">Thank you for joining. Here is The Alpha King&rsquo;s Christmas Promise, the full story, plus five pages to color.</p>
    </section>

    <section class="stories smoke">
      <div class="shelf-empty">
        <p><img src="assets/covers/christmas-promise-ebook.jpg" alt="Cover of The Alpha King&rsquo;s Christmas Promise" style="max-width:320px;width:100%;height:auto;border-radius:6px"></p>
        <div class="purchase-buttons">
          <a class="button gold" href="assets/gifts/the-alpha-kings-christmas-promise.epub" download>Ebook (EPUB)</a>
          <a class="button gold" href="assets/gifts/the-alpha-kings-christmas-promise.pdf" target="_blank" rel="noopener">PDF with coloring pages</a>
        </div>
        <p class="shelf-empty-hint">The EPUB opens in Apple Books, Google Play Books and most reading apps. On Kindle, send it with Amazon&rsquo;s Send to Kindle. The PDF has the five coloring pages at the end, full size and ready to print on plain letter paper.</p>
        <div class="purchase-buttons">
          <a class="button etsy" href="assets/gifts/alora-christmas-gift-tablet-pages.zip">Christmas pages for tablets</a>
          <a class="button etsy" href="https://youtu.be/Kkp2Bj1lcsk" target="_blank" rel="noopener">Listen on YouTube</a>
        </div>
      </div>
    </section>
"""

def build_gift():
    h = head("Your free Christmas ebook | Alora C. Kane", "A free Christmas ebook for newsletter readers.", "gift.html")
    h = h.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    return h + GIFT + FOOTER

def build_sitemap():
    rows = "".join(f"  <url><loc>{SITE}{'' if f == 'index.html' else f}</loc><lastmod>{BUILT}</lastmod></url>\n"
                   for f in [f for f, _, _ in SHELVES] + ["privacy.html"])
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + '</urlset>\n')

def build_robots():
    if PUBLISHED:
        return f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n"
    return "User-agent: *\nDisallow: /\n"

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    out = {"index.html": build_home(), "404.html": build_404(),
           "sitemap.xml": build_sitemap(), "robots.txt": build_robots(),
           "privacy.html": build_privacy(), "gift.html": build_gift()}
    for filename, kind, _ in SHELVES[1:]:
        out[filename] = build_shelf(filename, kind)
    for name, text in out.items():
        open(os.path.join(root, name), "w", encoding="utf8").write(text)
    print(("LIVE" if PUBLISHED else "PREVIEW, noindex") + " build: " + ", ".join(out))

if __name__ == "__main__":
    main()
