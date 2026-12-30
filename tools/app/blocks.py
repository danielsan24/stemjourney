"""A booklet's rendered page HTML (tools/render.py, the same HTML that becomes the PDF) -> typed blocks for the app.

Nothing is rewritten: every word stays, in the booklet's order. What changes is only the layout (one column that wraps),
the places to write (they become fields) and the links. tools/app/build_app.py proves the word-for-word match.
"""
import html
import os
import re
import sys

from lxml import etree
from lxml import html as LH

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
for _p in (HERE, os.path.join(ROOT, "tools")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import render  # noqa: E402
import svgfig  # noqa: E402

BLOCKY = {"p", "div", "figure", "table", "ul", "ol", "h1", "h2", "h3", "h4", "style", "section"}
WRITE_CLS = {"wl", "wline", "write-lines"}
KEEP_CLS = {"reader", "nb", "tt", "key", "qkey", "sw", "st", "nw", "bx"}
TICK_FILE = re.compile(r"tick|find|card|choice|guess")
OPEN_FILE = re.compile(r"^(activity|chart|mapmark|colour|color|draw|log|dot|graph|maze|scene|plot)|chart|draw|colour")
BLANK = re.compile(r"_{2,}")
STEP_NO = re.compile(r"^\s*(T?\d{1,2}[a-z]?)\s*[.):]?\s*$")
STEP_LEAD = re.compile(r"^\s*(T?\d{1,2}[a-z]?)(?:[.)]|\s*·)\s")
RULE = re.compile(r"border-bottom")

# how each language writes "page 13", "step 10", "circle 19", "Adventure 19"
WORDS = {
    "en": dict(page=r"pages?|p\.", step=r"steps?", circle=r"circle", adv=r"Adventure", band="–|-"),
    "it": dict(page=r"pagin[ae]|pagg?\.|pp?\.", step=r"pass[oi]", circle=r"cerchio", adv=r"[Aa]vventura"),
    "fr": dict(page=r"pages?|pp?\.", step=r"étapes?", circle=r"cercle", adv=r"[Aa]venture"),
    "es": dict(page=r"páginas?|págs?\.|pp?\.", step=r"pasos?", circle=r"círculo", adv=r"[Aa]ventura"),
    "de": dict(page=r"Seiten?|S\.", step=r"Schritt(?:e|en)?", circle=r"Kreis", adv=r"Abenteuer"),
}
NBSP = "[ \u00a0\u202f]"
TIME = re.compile(rf"(?<![\d.,–-])(\d{{1,2}}){NBSP}?(minuti|minuto|minutes?|minutos?|Minuten?|min|seconds?|secondi|secondo|secondes?|segundos?|Sekunden?|sec|Sek|s)\b(?!\w)")


# words in a picture that are about safety: they are repeated as text with the picture, so that nobody has to scroll or tap
# to meet them. A translated picture counts when the English one does ("aiguille" is also the pointer of a scale).
SAFE = {
    "en": r"grown-?ups?\b|\badults?\b|scissors|needle|\bfood\b|\bnever\b|don['’]t|\bdo not\b|careful|\bstop!|sharp pencil",
    "it": r"\badult[oi]\b|\bgrand[ei]\b|forbici|\bago\b|\baghi\b|\bcibo\b|mangiare|\bmai\b|attenzione|appuntita|\bstop!",
    "fr": r"\badultes?\b|\bgrands?\b|ciseaux|aiguille|manger|\bjamais\b|attention|taillé|pointu|\bstop",
    "es": r"\badult[oa]s?\b|\bmayor(?:es)?\b|tijeras|aguja|\bcomida\b|\bcomer\b|\bnunca\b|cuidado|con punta|afilad|¡(?:para|alto|stop)",
    "de": r"erwachsen|\berw\.|\bgroßen?\b|schere\b|nadel|\bessen\b|lebensmittel|\bnie(?:mals)?\b|vorsicht|spitzer\s+bleistift|\bstopp?!",
}
# lines of an instruction page that come first beside every step: rules, warnings, who does what
CARE = {
    "en": r"\bnever\b|don['’]t|\bdo not\b|\bstop\b|grown-?up|careful|\bonly\b|\bkeep\b|\bsnap|\bcracks?\b|\bfall|\bhot\b|\beyes\b|\bnobody\b|\bno one\b|\bwash|\bwipe|slippery|\bspill"
          r"|out of reach|\bunder 3\b|\bsharp\b|\bpins?\b|needle|kni(?:fe|ves)|scissors|\bfar from\b|\baway\b|\bhands? (?:off|out|back)|\bsink\b",
    "it": r"\bmai\b|\bnon\b|\bferm[aio]\b|fermat|\bstop\b|\bgrand[ei]\b|adult|attenzione|\bsolo\b|\btien[ie]|spezza|\brompe|\bcrepa|\bcad(?:e|ere|ono)\b|\bocchi\b|nessun|\blava|asciuga|scivol"
          r"|portata|sotto i 3|giù le mani|smett|lontan|taglient|appuntit|\baghi\b|\bspill|coltell|forbici|lavello|\bmani\b",
    "fr": r"\bjamais\b|\bne\b|\bn['’]|arrêt|\bstop\b|adulte|\bgrands?\b|attention|seulement|\bgarde|casse|\bfend|fissur|\btomb|\byeux\b|personne|\blave|essuie|gliss"
          r"|portée|moins de 3|\bloin\b|coupant|pointu|recule|aiguille|épingle|couteau|ciseaux|visage|évier|\bmains?\b",
    "es": r"\bnunca\b|\bno\b|\bpara\b|\bparar\b|detente|\bparad?\b|adult|mayor|cuidado|\bsolo\b|\bsujeta|\bmantén|rompe|agrieta|\bcaer|\bcae\b|\bojos\b|nadie|\blava|\bseca|resbal"
          r"|alcance|menores de 3|\balto\b|\blejos|\baleja|afilad|punta|deja de|aguja|alfiler|cuchill|tijeras|fregadero|\bmanos?\b|\bbasta\b",
    "de": r"\bnie\b|niemals|\bnicht\b|\bkein|\bstopp?\b|halt!|aufhören|\bhör\w*\b.{0,30}\bauf\b|erwachsen|\bgroße|vorsicht|\bnur\b|\bhalte|reißt|bricht|\briss|\bfäll|\baugen\b|niemand|\bwasch|\bwisch|rutsch"
          r"|reichweite|unter 3|\bweg\b|\bfern|scharf|spitz|nadel|messer|schere\b|\bhände\b|becken",
}
STRONG = {   # a ban, a stop, a danger: before the other rules
    "en": r"\bnever\b|don['’]t|\bdo not\b|\bstop if\b|\bstop\b[.!:;]|\bcan (?:snap|fall|break|crack)|\bnobody\b|\bno one\b|dizzy|slippery|out of reach|\bunder 3\b|\bno sharp|\bno pins|choking|\bnot near\b"
          r"|\bhands? (?:off|out|back|away)|\bno hands?\b|\bfirst stop\b|eyes? away|\bcracks?\b[^.]{0,40}\?|\bfaces? away|away from (?:the |your )?faces?\b|\bno\b[^.]{0,40}, ever\b",
    "it": r"\bmai\b|\bferm[ai]\b|\bfermat[ei]\b|\bstop\b|nessun|può (?:spezzarsi|cadere|rompersi)|gira la testa|vertigini|scivol|portata|sotto i 3|giù le mani|smett|soffoc|\bnon (?:toccare|aprire|premere|stringere|forzare|avvicinar)"
          r"|mani (?:lontan|fuori|indietro)|si (?:crepa|rompe|spezza)[^.]{0,40}\?|\bfacc(?:ia|e) lontan|lontan\w* da(?:lla|lle|l)? ?(?:tua )?facc(?:ia|e)\b",
    "fr": r"\bjamais\b|\barrêt|\bstop\b|\bpersonne (?:ne|n['’]|devant|derrière|sur|dans|sous)|peut (?:casser|tomber|céder|claquer)|vertige|la tête|gliss|portée|moins de 3|recule|étouff|\bne (?:touche|force|presse|serre|ouvre|regarde|bouge|mets|lance)[^.]{0,30}\bpas\b"
          r"|mains? (?:loin|hors|en arrière)|(?:fend|casse|fissure)[^.]{0,40}\?|\bvisages? loin|loin (?:du|des|de ton|de votre) visages?\b",
    "es": r"\bnunca\b|\bdetente\b|\bpara(?:d)?(?: si|[.!:;])|\balto\b|\bnadie\b|puede (?:romperse|caer|partirse)|mare|resbal|alcance|menores de 3|deja de|atragant|asfix|\bno (?:toques|aprietes|abras|fuerces|mires|muevas|pongas|lances|metas)"
          r"|manos (?:fuera|lejos|atrás)|se (?:agrieta|rompe|parte)[^.]{0,40}\?|\bcaras? lejos|lejos de (?:la|las|tu) caras?\b",
    "de": r"\bnie\b|niemals|\bstopp?\b|halt!|aufhören|\bhör\w*\b.{0,30}\bauf\b|niemand|kann (?:reißen|fallen|brechen)|schwindl|rutsch|reichweite|unter 3|erstick|\bhände (?:weg|fern|raus|zurück)|\bnicht nahe\b|\b(?:fass|drück|öffne|zwing|schau|beweg|berühr)\w*\b[^.]{0,40}\bnicht\b"
          r"|(?:reißt|bricht|riss)[^.]{0,40}\?|\bgesicht(?:er)? weg|gesicht(?:ern)? weg\b",
}
WARN = {"en": r"grown-?up|adult", "it": r"adult|grandi\s*:|\bgrande\s*:", "fr": r"adulte|\bgrands?\s*:", "es": r"adult|mayor", "de": r"erwachsen|\bgroße\s*:"}


YES_NO = r"\b(?:[Yy]es|[Ss]ì|[Oo]ui|[Ss]í|[Jj]a) / (?:no|non|nein)(?: / (?:not sure|non so|pas sûr|no sé|unsicher))?(?!\w)"
# drawings that a family puts things on or measures with: only the print has their true size
TRUE_SIZE = {("OP-2", "activity"), ("DY-5", "bom")}
# empty elements of a booklet that are drawings of its style sheet, not places to tick
ORNAMENT = {"poe"}
TICK = {"tb", "tick"}          # an empty box to tick in the text


def norm(s):
    """the words of a text: blanks, tick boxes and spacing are layout, not words"""
    s = BLANK.sub(" ", s.replace("☐", " "))
    return re.sub(r"[\s\u00a0\u202f\u200b]+", " ", s).strip()


class Builder:
    def __init__(self, exp, loc, lang, ldir, story, ill, numbers, figure_sink, gloss=None, panel_src=None, margins=None, safe_en=None, required=None, grades_en=None):
        """numbers: {episode id: adventure number}; figure_sink(Figure) stores the picture and returns its name;
        gloss(panel number) -> the translated lines of a comic panel; panel_src: the folder with the comic pages to cut"""
        self.exp, self.loc, self.lang, self.ldir = exp, loc, lang, ldir
        self.story, self.ill, self.sink = story, ill, figure_sink
        self.numbers, self.by_no = numbers, {n: i for i, n in numbers.items()}
        self.required, self.grades_en, self.grades = required or [], grades_en or {}, {}       # see grade()
        self.margins, self.safe_en = margins or {}, safe_en        # safe_en: the pictures whose English words are about safety
        self.gloss, self.panel_src = gloss, panel_src or ill
        self.page = 0
        self.count = 0
        self.nolink = 0
        self.fields, self.figs, self.links, self.words = [], set(), [], []

    # ------------------------------------------------------------ source
    def pages(self):
        txt = open(self.story, encoding="utf-8").read()
        self.fm, body = render.split_front_matter(txt)
        keep = render.inline_svg
        render.inline_svg = lambda p, used: f'<svg data-src="{html.escape(os.path.basename(p))}"></svg>'
        try:
            chunks = render.PAGE_RE.split(body)
            base = os.path.dirname(self.story)
            out = []
            for cls, chunk in zip(chunks[1::2], chunks[2::2]):
                h = render.md_to_html(chunk, base, set())
                out.append((cls.strip(), LH.fragment_fromstring(h, create_parent="section")))
            return out
        finally:
            render.inline_svg = keep

    # ------------------------------------------------------------ ids
    def nid(self):
        self.count += 1
        return f"p{self.page}.{self.count}"

    def field(self, kind, **kw):
        self.fcount += 1
        fid = f"{self.cur}.{self.fcount}"
        self.fields.append([fid, kind])
        return fid

    # ------------------------------------------------------------ inline html
    def _esc_text(self, s):
        """text -> html with fields and links"""
        if not s:
            return ""
        out, pos = [], 0
        for m in re.finditer(r"_{2,}|☐|" + YES_NO, s):
            out.append(self._link(s[pos:m.start()]))
            if m.group(0)[0] not in "_☐":            # "yes / no": the printed words, to circle one of them
                out.append(f'<span data-nf="{self.field("choice")}" data-nk="choice">{html.escape(m.group(0))}</span>')
                pos = m.end()
                continue
            k = "check" if m.group(0) == "☐" else "blank"
            out.append(f'<span data-nf="{self.field(k)}" data-nk="{k}"></span>')
            pos = m.end()
        out.append(self._link(s[pos:]))
        return "".join(out)

    def _link(self, s):
        if self.nolink:
            return html.escape(s, quote=False)
        w = WORDS[self.lang]
        rx = (rf"\b(?P<pw>{w['page']}){NBSP}?(?P<p>\d{{1,2}})(?!\d)|\b(?P<sw>{w['step']}){NBSP}(?P<s>\d{{1,2}})(?!\d)"
              rf"|\b(?P<cw>{w['circle']}){NBSP}(?P<c>\d{{1,2}})(?!\d)|\b(?P<aw>{w['adv']}){NBSP}(?P<a>\d{{1,2}})(?!\d)"
              rf"|\b(?P<id>[A-Z]{{2}}[-+]\d)\b")
        out, pos = [], 0
        for m in re.finditer(rx, s):
            to = None
            if m.group("p") and 1 <= int(m.group("p")) <= self.npages:
                to = f"{self.exp}/p{int(m.group('p'))}"
            elif m.group("s"):
                to = f"{self.exp}/step-{int(m.group('s'))}"
                self.links.append(("step", int(m.group("s"))))
            elif m.group("c") and int(m.group("c")) in self.by_no:
                to = f"map/{self.by_no[int(m.group('c'))]}"
            elif m.group("a") and int(m.group("a")) in self.by_no and self.by_no[int(m.group("a"))] != self.exp:
                to = self.by_no[int(m.group("a"))]
            elif m.group("id") and m.group("id") in self.numbers and m.group("id") != self.exp:
                to = m.group("id")
            if to is None:
                continue
            out.append(html.escape(s[pos:m.start()], quote=False))
            out.append(f'<a href="#/{self.ldir}/{to}">{html.escape(m.group(0), quote=False)}</a>')
            pos = m.end()
        out.append(html.escape(s[pos:], quote=False))
        return "".join(out)

    def inline(self, el, text=None):
        """inner html of el, cleaned"""
        out = [self._esc_text(el.text if text is None else text)]
        for ch in el:
            if not isinstance(ch.tag, str):
                out.append(self._esc_text(ch.tail))
                continue
            t = ch.tag
            cls = [c for c in (ch.get("class") or "").split()]
            if t == "svg":
                raw = etree.tostring(ch, encoding="unicode", with_tail=False)
                raw = re.sub(r'\sxmlns(:\w+)?="[^"]*"', "", raw)
                raw = re.sub(r'(width|height)="([\d.]+)mm"', lambda m: f'{m.group(1)}="{float(m.group(2)) * 5:g}"', raw)
                out.append(raw)
            elif t == "br":
                out.append("<br>")
            elif t == "i" and not (ch.text or len(ch)) and "ticks" in (el.getparent().get("class") or "") + (el.get("class") or ""):
                out.append(f'<span data-nf="{self.field("check")}" data-nk="check"></span>')          # a box drawn by the style sheet
            elif t == "span" and not (ch.text or len(ch) or ch.attrib):
                pass          # a bare empty span prints nothing: it only keeps a card's bold help line from opening its paragraph
            elif t in ("span", "i", "b", "em", "u") and not (ch.text or len(ch)) and not set(cls) & ({"wl"} | TICK | ORNAMENT) and not RULE.search(ch.get("style") or ""):
                raise ValueError(f"{self.exp} {self.ldir} page {self.page}: an empty <{t} class={ch.get('class')!r}>: a box to tick, a line to write on, or an ornament? (tools/app/blocks.py)")
            elif t == "span" and (set(cls) & ({"wl"} | TICK) or RULE.search(ch.get("style") or "")) and not (ch.text or len(ch)):
                k = "check" if set(cls) & TICK else "blank"
                big = ' data-size="long"' if k == "blank" else ""
                out.append(f'<span data-nf="{self.field(k)}" data-nk="{k}"{big}></span>')
            else:
                if t in ("strong", "b"):
                    t = "b"
                elif t in ("em", "i"):
                    t = "i"
                elif t == "a" and (ch.get("href") or "").startswith("#"):
                    t = "span"
                elif t not in ("span", "sub", "sup", "code", "small", "li", "ul", "ol"):
                    t = "span"
                kc = [c for c in cls if c in KEEP_CLS]
                a = f' class="{" ".join(kc)}"' if kc else ""
                self.nolink += t == "code"               # "dist/print/OP-1/": a file name, not an adventure
                out.append(f"<{t}{a}>{self.inline(ch)}</{t}>")
                self.nolink -= t == "code"
            out.append(self._esc_text(ch.tail))
        return "".join(out)

    # ------------------------------------------------------------ blocks
    def start(self):
        self.cur = self.nid()
        self.fcount = 0
        return self.cur

    def grade(self, h, key):
        """how much a line of an instruction page is about safety: 2 = a ban, a stop, a danger; 1 = another rule; 0. By its
        words, and, whatever its words are: 2 when the episode's contract requires the line for the safety judge, and
        never less in a translation than the same line has in English"""
        words = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<span class="reader">.*?</span>', "", h)))
        if self.role not in ("instructions", "result") or not words.strip() or re.match(r"\s*[A-D]\s*:", words):       # "A: ..." is an option of a guess
            return 0
        g = 2 if re.search(STRONG[self.lang], words, re.I) else 1 if re.search(CARE[self.lang], words, re.I) else 0
        if self.required and any(self.page in p and re.search(rx, words) for p, rx in self.required):
            g = 2
        g = max(g, self.grades_en.get(key, 0))
        self.grades[key] = g
        return g

    def fig(self, el):
        svg = el.find(".//svg")
        src = svg.get("data-src") if svg is not None else None
        i = self.start()
        if src is None:
            return dict(t="text", id=i, html=self.inline(el))
        cap = el.find(".//figcaption")
        name = src[:-4]
        if self.role_comic and re.fullmatch(r"comic-\d+", name):
            out = []
            for n, f, desc in svgfig.panels(os.path.join(self.panel_src, src)):
                b = dict(t="panel", id=f"panel-{n}", n=n, **self._pic(f, name))
                b["alt"] = desc
                g = self.gloss(n) if self.gloss else []
                if g:
                    b["lines"] = g
                out.append(b)
            return dict(t="comic", id=i, panels=out)
        f = svgfig.figure(os.path.join(self.ill, src), margin=self.margins.get(name, (0, 0)))
        b = dict(t="fig", id=i, name=name, **self._pic(f, name))
        said = svgfig.phrases([t for t in f.every if not t["turned"]])
        cols = []                                   # as one reads them with the page turned: column by column, line by line
        for q in sorted((q for q in f.every if q["turned"]), key=lambda q: -q["x"]):
            if cols and cols[-1][-1]["x"] - q["x"] < 15:
                cols[-1].append(q)
            else:
                cols.append([q])
        turned = " ".join(q["s"] for c in cols for q in sorted(c, key=lambda q: -q["y"]))
        if re.search(r"[^\W\d_]{2}|=", turned):     # printed upside down (the answers of an activity): never repeated the right way up
            b["turned"] = turned
        words = [w for w in dict.fromkeys(said) if re.search(r"[^\W\d_]{2}|\d ?[^\W\d_]", w)]
        if words:
            b["said"] = words
        warn = [w for w in said if re.search(WARN[self.lang], w, re.I)]
        if self.on_cover and (name == "facts" or warn):
            b["facts"] = [dict(s=w, warn=1) for w in warn] + [dict(s=w) for w in said if w not in warn]      # the warning first
        elif self.safe_en is None or name in self.safe_en:
            safe = [w for w in dict.fromkeys(said) if re.search(SAFE[self.lang], w, re.I)]
            if safe:
                b["safe"] = safe
        b["alt"] = f.title
        if f.ticks and TICK_FILE.search(name):
            b["ticks"] = [dict(id=self.field("check"), x=x, y=y, w=w, h=h) for x, y, w, h in sorted(f.ticks, key=lambda t: (round(t[1]), t[0]))]
        b["draw"] = "open" if OPEN_FILE.search(name) else "offer"
        if (self.exp, name) in TRUE_SIZE:
            b["size"] = 1
        cls = [c for c in (el.get("class") or "").split() if c not in ("fig", "comic")]
        if cls:
            b["cls"] = " ".join(cls)
        if cap is not None and (cap.text or "").strip():
            self.start()
            b["cap"] = self.inline(cap)
        return b

    @staticmethod
    def blank(i, w, h, draw="open"):
        """an empty frame that the booklet leaves for a drawing"""
        return dict(t="fig", id=i, name="blank", blank=1, vb=[0, 0, w, h], draw=draw)

    def _pic(self, f, name):
        self.figs.add(self.sink(f))
        x, y, w, h = f.vb
        d = dict(src=f"img/{f.name}.svg", vb=[round(v, 2) for v in f.vb])
        if f.overlay:
            d["text"] = "".join(f.overlay)
            d["mm"] = round(f.min_mm, 2)
        if any(f.inside):
            d["inside"] = [t["s"] for t in f.inside if t]        # words that stay in the drawing, behind a part of it
            d["mm"] = round(min([t["mm"] for t in f.inside if t] + [d.get("mm") or 99]), 2)
        return d

    def blocks(self, el):
        out = []

        def loose(txt):
            if txt and txt.strip():
                out.append(dict(t="text", id=self.start(), html=self._esc_text(txt.strip())))
        loose(el.text)
        run = []           # inline children that stand between blocks (md_in_html leaves some without a <p>)

        def flush():
            if run:
                w = etree.Element("p")
                for r in run:
                    w.append(r)
                if norm("".join(w.itertext())) or w.find(".//svg") is not None or w.xpath(".//span[@class='tb' or @class='wl' or @class='wl long']"):
                    out.append(dict(t="text", id=self.start(), html=self.inline(w).strip()))
                run.clear()
        for ch in list(el):
            if not isinstance(ch.tag, str):
                continue
            if ch.tag not in BLOCKY:
                run.append(ch)
                continue
            flush()
            tail, ch.tail = ch.tail, None
            out += self.block(ch)
            loose(tail)
        flush()
        return out

    def block(self, el):
        t, cls = el.tag, (el.get("class") or "").split()
        if t == "style":
            return []
        if t in ("h1", "h2", "h3", "h4") or "half-title" in cls:
            return [dict(t="head", id=self.start(), level=1 if t == "h1" else 3 if t in ("h3", "h4") else 2, html=self.inline(el))]
        if t == "figure":
            b = self.fig(el)
            return [b]
        if t == "p":
            if el.find("figure") is not None:
                return self.blocks(el)
            b = dict(t="text", id=self.start(), html=self.inline(el).strip())
            g = self.grade(b["html"], b["id"])
            if g:
                b["care"] = g
            for c in ("adv", "poe", "credit"):
                if c in cls:
                    b["cls"] = c
            if "ans" in cls and 'data-nk="blank"' not in b["html"]:
                return [b, dict(t="lines", id=self.start(), rows=2, nf=self.field("lines"))]
            return [b] if b["html"] else []
        if t in ("ul", "ol"):
            lis = [x for x in el if x.tag == "li"]
            items = []
            simple = all(not any(c.tag in BLOCKY and c.tag not in ("ul", "ol", "p") for c in li) for li in lis)
            i = self.start()
            if simple:
                for li in lis:
                    for p in li.findall("p"):      # a loose list: the paragraph marks are layout
                        p.tag = "span"
                    items.append(self.inline(li).strip())
                b = dict(t="list", id=i, items=items)
                g = [self.grade(x, f"{i}/{n}") for n, x in enumerate(items)]
                if any(g):
                    b["cares"] = g
                if t == "ol":
                    b["ol"] = int(el.get("start") or 1)
                return [b]
            return [dict(t="group", id=i, blocks=[b for li in lis for b in self.blocks(li)])]
        if t == "table":
            i = self.start()
            rows = []
            for tr in el.iter("tr"):
                row = []
                for c in tr:
                    if c.tag not in ("td", "th"):
                        continue
                    self.nolink += c.tag == "th"         # a column head such as "wheel 4 (step 4)" names a level, not a build step
                    h = self.inline(c).strip()
                    self.nolink -= c.tag == "th"
                    if c.tag == "td" and re.search(r"\d\s*:$", h):              # "try 1:" and room to write
                        h += f' <span data-nf="{self.field("cell")}" data-nk="cell"></span>'
                    if not h and c.tag == "td" and "draw" in (tr.get("class") or "").split():      # a cell to draw in
                        row.append(dict(h="", fig=self.blank(f"{i}.d{len(row)}", 30, 24, "offer")))
                        continue
                    if not h and c.tag == "td":
                        h = f'<span data-nf="{self.field("cell")}" data-nk="cell"></span>'
                    cell = dict(h=h)
                    if c.tag == "th":
                        cell["th"] = 1
                    for a in ("colspan", "rowspan"):
                        if c.get(a):
                            cell[a] = int(c.get(a))
                    row.append(cell)
                rows.append(row)
            return [dict(t="table", id=i, rows=rows)]
        # div / section
        if "pb" in cls:                                   # three empty frames, each with its name
            i, items = self.start(), []
            for c in el:
                tx = dict(t="text", id=self.start(), html=self.inline(c).strip())
                items.append(dict(blocks=[tx, self.blank(self.start(), 58, 40)]))
            return [dict(t="grid", id=i, kind="grid", items=items)]
        if "cer-lines" in cls:
            for x in el.iter("p"):
                x.set("class", "ans")
        if {"cer", "ruled"} & set(cls):
            for x in el.iter("div"):
                if x is not el and not len(x) and not (x.text or "").strip():
                    x.set("class", "wline")
        if RULE.search(el.get("style") or "") and not any(c.tag in BLOCKY for c in el) and not set(cls) & WRITE_CLS:
            cls = ["wline"] + cls
        empty = not norm("".join(el.itertext())) and el.find(".//svg") is None
        if empty:
            n = len([c for c in cls if c in WRITE_CLS]) or sum(1 for x in el.iter("div") if x is not el and "border-bottom" in (x.get("style") or ""))
            if n or "ruled" in cls or "write" in cls:
                mm = re.search(r"height:\s*([\d.]+)mm", el.get("style") or "")
                rows = max(1, round(float(mm.group(1)) / 9)) if mm else 1
                return [dict(t="lines", id=self.start(), rows=max(rows, n if n > 1 else 1), nf=self.field("lines"))]
            if el.find(".//span[@class='tb']") is not None or "tb" in cls:
                return [dict(t="text", id=self.start(), html=self.inline(el))]
            return []
        if "box" in cls:
            kind = next((c for c in cls if c not in ("box", "compact")), "note")
            i, title = self.start(), ""
            kids = list(el)
            if kids and "box-title" in (kids[0].get("class") or ""):
                title = self.inline(kids[0])
                el.remove(kids[0])
            return [dict(t="box", id=i, kind=kind, title=title, blocks=self.blocks(el))]
        if "nine-twelve" in cls:
            return [dict(t="box", id=self.start(), kind="nine", title="", blocks=self.blocks(el))]
        if "upside" in cls:
            return [dict(t="box", id=self.start(), kind="upside", title="", blocks=self.blocks(el))]
        if cls and cls[0] in WRITE_CLS:             # a writing line that also holds words
            b = dict(t="text", id=self.start(), html=self.inline(el).strip())
            return [b, dict(t="lines", id=self.start(), rows=1, nf=self.field("lines"))]
        kids = [c for c in el if isinstance(c.tag, str) and c.tag != "style"]
        if kids and not any(c.tag in BLOCKY for c in kids) or not kids:
            return [dict(t="text", id=self.start(), html=self.inline(el).strip())]
        cells = [c for c in kids if c.tag == "div"]
        if len(cells) >= 2 and len(cells) == len(kids) and not (el.text or "").strip():
            i = self.start()
            items = []
            for c in cells:
                own = {"box", "nine-twelve", "upside"} | WRITE_CLS
                whole = own & set((c.get("class") or "").split()) or RULE.search(c.get("style") or "") or {"cer", "ruled"} & set(cls)
                bs = self.block(c) if whole else self.blocks(c)
                if bs or "gq" in cls:
                    items.append(dict(blocks=bs))
            if {"cer", "ruled"} & set(cls):
                return [dict(t="group", id=i, blocks=[b for it in items for b in it["blocks"]])]
            kind = ("choice" if set(cls) & {"choice-grid", "guess3", "gq"} else "tiles" if "tiles" in cls
                    else "bubbles" if "bubbles" in cls else "grid")
            if "gq" in cls:                             # a small table drawn as a grid: rows and columns carry the meaning
                return [dict(t="grid", id=i, kind="matrix", cols=self.columns("gq"), items=items)]
            g = dict(t="grid", id=i, kind=kind, items=self.pairs(items))
            return [self.steps_of(g)]
        return self.blocks(el)

    def columns(self, cls):
        """how many columns the page's own style gives to a grid"""
        m = re.search(rf"\.{cls}\{{[^}}]*grid-template-columns:([^;}}]+)", self.style)
        t = re.sub(r"repeat\((\d+),([^)]*)\)", lambda r: " ".join([r.group(2).strip()] * int(r.group(1))), m.group(1))
        return len(t.split())

    @staticmethod
    def pairs(items):
        """picture, words, picture, words: each picture goes into one cell with its words"""
        kind = lambda i: "F" if all(b["t"] == "fig" for b in i["blocks"]) else "T" if all(b["t"] in ("text", "list") for b in i["blocks"]) else "x"
        pat = "".join(kind(i) for i in items)
        if len(items) >= 4 and re.fullmatch(r"(?:FT)+|(?:TF)+", pat):
            return [dict(blocks=a["blocks"] + b["blocks"]) for a, b in zip(items[::2], items[1::2])]
        return items

    # ------------------------------------------------------------ steps
    def lead_no(self, b):
        """the step number a text block starts with, or None"""
        if b["t"] != "text":
            return None
        m = re.match(r"\s*(?:<span class=\"reader\">[^<]*</span>\s*)?<(b|span)(?: class=\"tt\")?>([^<]*)</\1>", b["html"])
        if not m:
            return None
        s = html.unescape(m.group(2))
        k = STEP_NO.match(s) or STEP_LEAD.match(s)
        return k.group(1) if k else None

    def steps_of(self, g):
        found = 0
        for it in g["items"]:
            flat = []
            for b in it["blocks"]:
                flat += self.as_steps(b) if b["t"] == "list" and len(it["blocks"]) == 1 else [b]
            if len(flat) > 1 and it["blocks"][0]["t"] == "list":
                it["blocks"] = flat
            for b in it["blocks"]:
                n = self.lead_no(b)
                if n and "step" not in it:
                    it["step"] = n
                    found += 1
                elif n:
                    it.setdefault("also", []).append(n)
        if found:
            g["kind"] = "steps"
            it = g["items"]
            if len(it) == 2 and "step" not in it[0] and "step" in it[1] and all(b["t"] == "fig" for b in it[0]["blocks"]):
                it[1]["blocks"] = it[0]["blocks"] + it[1]["blocks"]          # one step: its picture in the left cell
                del it[0]
        return g

    def join(self, blocks):
        """step grids that follow each other are one row of steps; writing lines that follow each other are one field"""
        out = []
        for b in blocks:
            for sub in [b] + [i for i in b.get("items") or [] if isinstance(i, dict)]:
                if sub.get("blocks"):
                    sub["blocks"] = self.join(sub["blocks"])
            if b.get("kind") == "grid" and all(i["blocks"] and all(x.get("kind") == "steps" for x in i["blocks"]) for i in b["items"]):
                b["kind"], b["items"] = "steps", [st for i in b["items"] for x in i["blocks"] for st in x["items"]]
            last = out[-1] if out else {}
            if b.get("kind") == "steps" and last.get("kind") == "steps":
                last["items"] += b["items"]
            elif b["t"] == "lines" and last.get("t") == "lines":
                last["rows"] = min(8, last["rows"] + b["rows"])
                self.fields.remove([b["nf"], "lines"])
            else:
                out.append(b)
        return out

    def as_steps(self, b):
        """a list whose every item starts with a step number: one text block for each"""
        items = [dict(t="text", id=f"{b['id']}.{j + 1}i", html=h) for j, h in enumerate(b["items"])]
        return items if len(items) > 1 and all(self.lead_no(x) for x in items) else [b]

    def gather(self, blocks):
        """steps that stand loose on a page (figure, then '**3.** text', or a list) become a steps grid as well"""
        out, k = [], 0
        if self.role == "instructions":
            blocks = [x for b in blocks for x in (self.as_steps(b) if b["t"] == "list" else [b])]
        while k < len(blocks):
            b = blocks[k]
            if b["t"] == "list" and b.get("ol") and len(b["items"]) >= 2 and self.role == "instructions":
                out.append(dict(t="grid", id=b["id"], kind="steps",
                                items=[dict(step=str(b["ol"] + j), blocks=[dict(t="text", id=f"{b['id']}.{j + 1}", html=f"<b>{b['ol'] + j}.</b> {h}")])
                                       for j, h in enumerate(b["items"])]))
            elif self.role == "instructions" and self.lead_no(b):
                items = []
                while k < len(blocks):
                    n = self.lead_no(blocks[k])
                    if n:
                        items.append(dict(step=n, blocks=[blocks[k]]))
                    elif blocks[k]["t"] == "fig" and k + 1 < len(blocks) and self.lead_no(blocks[k + 1]):
                        items.append(dict(step=self.lead_no(blocks[k + 1]), blocks=[blocks[k], blocks[k + 1]]))
                        k += 1
                    else:
                        break
                    k += 1
                if out and out[-1]["t"] == "fig" and len(items[0]["blocks"]) == 1:
                    items[0]["blocks"].insert(0, out.pop())
                out.append(dict(t="grid", id=f"{items[0]['blocks'][0]['id']}g", kind="steps", items=items))
                continue
            else:
                out.append(b)
            k += 1
        return out

    def timers(self, blocks):
        for b in blocks:
            if b.get("kind") == "steps":
                for it in b["items"]:
                    ts = []
                    for x in it["blocks"]:
                        if x["t"] != "text":
                            continue
                        plain = html.unescape(re.sub(r"<[^>]+>", "", x["html"]))
                        for m in TIME.finditer(plain):
                            s = int(m.group(1)) * (1 if m.group(2).lower()[0] == "s" else 60)
                            if s >= 10 and s not in [t["s"] for t in ts]:
                                ts.append(dict(s=s, label=m.group(0)))
                    if ts:
                        it["timers"] = ts[:2]
            for sub in b.get("items") or []:
                if isinstance(sub, dict):
                    self.timers(sub["blocks"])
            if b.get("blocks"):
                self.timers(b["blocks"])

    # ------------------------------------------------------------ the episode
    def build(self, role_of):
        pages = self.pages()
        self.npages = len(pages)
        secs, src_words = [], []
        for n, (cls, sec) in enumerate(pages, 1):
            self.page, self.count = n, 0
            self.role = role_of(n) or "other"
            self.role_comic = "comic" in cls.split()
            self.on_cover = self.role == "cover"
            # every box to tick of the printed page (a sign, or drawn by the style sheet) must become a field
            boxes = sum((x or "").count("☐") for x in sec.itertext()) + len(sec.xpath(".//span[contains(concat(' ',@class,' '),' tb ') or contains(concat(' ',@class,' '),' tick ')]")) + len(sec.xpath(".//*[contains(concat(' ',@class,' '),' ticks ')]//i[not(node())]"))
            had = len(self.fields)
            self.style = " ".join(st.text or "" for st in sec.iter("style"))
            for st in sec.iter("style"):
                st.text = ""
            src_words.append(norm(" ".join(sec.itertext())))
            bl = self.join(self.gather(self.blocks(sec)))
            self.timers(bl)
            made = sum(1 for f in self.fields[had:] if f[1] == "check") - sum(len(b.get("ticks") or []) for b in walk(bl))
            if made != boxes:
                raise ValueError(f"{self.exp} {self.ldir} page {n}: the booklet has {boxes} boxes to tick, the app {made}")
            s = dict(id=f"p{n}", page=n, role=self.role, cls=cls, blocks=bl)
            h = next((b for b in walk(bl) if b["t"] == "head" or b.get("title")), None)
            if h:
                s["title"] = re.sub(r"<[^>]+>", "", h.get("title") or h["html"])
            secs.append(s)
        self.key_steps(secs)
        return secs, src_words

    def key_steps(self, secs):
        """every step gets a key that is its own in the episode ("5", and "5@7" when page 7 starts counting again);
        a link to "step 5" goes to the 5 on the same page, else to the last one before, else to the first one after"""
        at, used = {}, set()
        for s in secs:
            for b in walk(s["blocks"]):
                if b.get("kind") != "steps":
                    continue
                for it in b["items"]:
                    if not it.get("step"):
                        continue
                    k = it["step"]
                    while k in used:
                        k = f"{it['step']}@{s['page']}" if "@" not in k else k + "b"
                    used.add(k)
                    it["key"] = k
                    for n in [it["step"]] + it.get("also", []):
                        at.setdefault(n, []).append((s["page"], k))

        def fix(m, page):
            c = at.get(m.group(2))
            if not c:
                return m.group(3)
            k = next((k for p, k in c if p == page), None) or next((k for p, k in reversed(c) if p < page), None) or c[0][1]
            return f'<a href="{m.group(1)}step-{k}">{m.group(3)}</a>'
        rx = re.compile(r'<a href="(#/[a-z-]+/[^/"]+/)step-(\d+)">([^<]*)</a>')
        for s in secs:
            for b in walk(s["blocks"]):
                for f in ("html", "title", "cap"):
                    if b.get(f):
                        b[f] = rx.sub(lambda m: fix(m, s["page"]), b[f])
                if b["t"] == "list":
                    b["items"] = [rx.sub(lambda m: fix(m, s["page"]), x) for x in b["items"]]
                for r in b.get("rows") or [] if b["t"] == "table" else []:
                    for c in r:
                        c["h"] = rx.sub(lambda m: fix(m, s["page"]), c["h"])


def walk(blocks):
    for b in blocks:
        yield b
        if b.get("blocks"):
            yield from walk(b["blocks"])
        for it in b.get("items") or []:
            if isinstance(it, dict):
                yield from walk(it["blocks"])


def words_of(blocks):
    """the words the app shows for these blocks, in order (without the words inside pictures)"""
    out = []
    for b in blocks:
        for k in ("title", "html", "cap"):
            if b.get(k):
                out.append(b[k])
        if b["t"] == "list":
            out += b["items"]
        if b["t"] == "table":
            out += [c["h"] for r in b["rows"] for c in r]
        if b.get("blocks"):
            out.append(words_of(b["blocks"]))
        for it in b.get("items") or []:
            if isinstance(it, dict):
                out.append(words_of(it["blocks"]))
    return norm(" ".join(html.unescape(re.sub(r"<[^>]+>", "\x00", x)).replace("\x00", "") if "<" in x else html.unescape(x) for x in out))
