"""Medidor local: pior par (3-gramas de palavras, Jaccard) de cada pagina contra TODAS as do site.
uso: python scripts/conteudo/semelhanca.py [--crawl medidas.json] [--gate 0.10] [--only slug1,slug2] [--top 20]
- Paginas de cidade com data/local/cities/<slug>.json: texto montado como o molde novo mostra
  (H1, resposta, quadro do Censo, secoes, FAQ, fontes, faixa curta do orcamento).
- Demais paginas: texto visivel do rastreio do site no ar (rastreia.py), com a faixa do orcamento ja encurtada.
Mesma conta de ~/repos/_indexacao/ferramentas/rastreia.py."""
import sys, os, re, json, glob, collections

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ficha  # noqa

BASE = "https://alfapaintingcarpentry.com"
a = sys.argv[1:]
crawl = a[a.index("--crawl") + 1] if "--crawl" in a else os.path.expanduser("~/repos/_indexacao/medidas/antes-alfapainting.json")
gate = float(a[a.index("--gate") + 1]) if "--gate" in a else None
only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
top = int(a[a.index("--top") + 1]) if "--top" in a else 15

OLD_CTA = re.compile(r"Tell us about the house\. Fabio calls you back the same day, walks the property and sends an itemized written estimate within 24 hours\. Estimate Free, itemized, in writing License MA HIC #192348 Experience Since 2006 Languages English & Portuguese")
NEW_CTA = "Tell us about the house and Fabio will call you back."

HOUSING = open(os.path.join(R, "data/cityHousing.ts"), encoding="utf-8").read()


def housing(slug):
    m = re.search(r'"%s":\s*\{([^}]*)\}' % re.escape(slug), HOUSING)
    if not m: return None
    d = {}
    for k, v in re.findall(r'"(\w+)":\s*("?[^,\n]+"?)', m.group(1)):
        d[k] = v.strip('"')
    return d


def plain(t):
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", t)


def local_text(slug, d):
    name = ficha.city_entry(slug)["name"]
    out = [f"Siding contractor in {name} , MA", plain(d["answer"]), "Call (508) 590-9193"]
    for s in d["sections"]:
        out.append(s["heading"]); out += [plain(p) for p in s["paragraphs"]]
    h = housing(slug)
    if h:
        out.append(f"Median year built {h.get('medianYearBuilt')} Homes {int(h.get('housingUnits', 0)):,} Built before 1980 {h.get('pctBuiltBefore1980')} % Owner-occupied {h.get('pctOwnerOccupied')} % Census ACS 2020-2024")
    projs = [p for p in ficha.projects() if p[2] == name]
    if projs:
        out.append(f"Our work in {name}"); out += [p[1] for p in projs]
    out.append(f"Questions from {name} homeowners")
    for f in d["faqs"]:
        out += [f["q"], plain(f["a"])]
    out.append("Sources: " + d["sources"])
    out.append(f"Get a free siding estimate in {name} {NEW_CTA} Prefer to talk? Call (508) 590-9193")
    return " ".join(out)



LABEL = dict(re.findall(r'"?([a-z-]+)"?:\s*"([^"]+)"', open(os.path.join(R, "lib/cityServiceLabels.ts"), encoding="utf-8").read()))


def pair_text(c, s, d):
    """Texto visivel do molde cidade x servico (app/massachusetts/[city]/[service]); nav fica de fora."""
    name = ficha.city_entry(c)["name"]; lab = LABEL[s]
    out = [f"{lab} in {name} , MA", plain(d["answer"]), "Call (508) 590-9193"]
    for sec in d["sections"]:
        out.append(sec["heading"]); out += [plain(p) for p in sec["paragraphs"]]
    out.append(f"{lab}: {name} questions")
    for f in d["faqs"]:
        out += [f["q"], plain(f["a"])]
    out.append("Sources: " + d["sources"])
    out.append(f"Get a free siding estimate in {name} {NEW_CTA} Prefer to talk? Call (508) 590-9193")
    return " ".join(out)


def key_of(u):
    p = u.replace(BASE, "")
    if p.startswith("/massachusetts/") and p.count("/") == 3:
        return p.split("/", 2)[2].replace("/", "__")
    return p.rsplit("/", 1)[1]


def block(d):
    out = [plain(d["answer"])]
    for s in d["sections"]:
        out.append(s["heading"]); out += [plain(x) for x in s["paragraphs"]]
    return out


def svc_names():
    names = {}
    for f in [os.path.join(R, "data/services.ts")] + glob.glob(os.path.join(R, "data/services/*.ts")):
        t = open(f, encoding="utf-8").read()
        for m in re.finditer(r'slug:\s*"([^"]+)",\s*name:\s*"([^"]+)",\s*shortName:\s*"([^"]+)"', t):
            names[m.group(1)] = (m.group(2), m.group(3))
    return names


def local_service(slug, d, live):
    """Texto do molde novo de servico: troca do 'About <nome>' ate 'Where we install' pelo texto proprio."""
    name, short = svc_names()[slug]
    i = live.find("About " + name); j = live.find("Where we install")
    tail = live[j:] if j >= 0 else ""
    out = [f"{name} in Massachusetts Full exterior re-sides by Alfa Construction, MA HIC #192348, since 2006. Call (508) 590-9193"]
    out += block(d)

    out.append("Registration & permits MA Home Improvement Contractor HIC #192348; work permitted under 780 CMR.")
    out.append(f"{short} questions")
    for f in d["faqs"]:
        out += [f["q"], plain(f["a"])]
    out.append("Sources: " + d["sources"])
    out.append(tail)
    return " ".join(x for x in out if x)


def local_project(d, live):
    i = live.find("About This Project ")
    js = [k for k in (live.find("Full Photo Documentation"), live.find("More siding projects")) if k > i]
    j = min(js) if js else len(live)
    new = block(d)
    for f in d.get("faqs", []):
        new += [f["q"], plain(f["a"])]
    new.append("Sources: " + d["sources"])
    return live[:i] + " ".join(new) + " " + live[j:]


ABOUT_REV = re.compile(r"Customer Reviews .*?Leave a Review on Google", re.S)


def sh(t):
    w = re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t.lower())
    return {" ".join(w[i:i + 3]) for i in range(len(w) - 2)}


def load():
    c = json.load(open(crawl, encoding="utf-8"))
    pages = {}
    for u, p in c["pages"].items():
        if not p.get("in_sitemap") or p.get("status") != 200 or "text" not in p: continue
        rb = ((p.get("robots") or "") + (p.get("xrobots") or "")).lower()
        if "noindex" in rb: continue
        pages[u] = OLD_CTA.sub(NEW_CTA, p["text"])
    local = set()
    for f in glob.glob(os.path.join(R, "data/local/cities/*.json")):
        s = os.path.basename(f)[:-5]
        try:
            d = json.load(open(f, encoding="utf-8"))
            pages[f"{BASE}/massachusetts/{s}"] = local_text(s, d)
            local.add(f"{BASE}/massachusetts/{s}")
        except Exception as e:
            print("ERRO lendo", s, e)
    for f in glob.glob(os.path.join(R, "data/local/services/*.json")):
        s = os.path.basename(f)[:-5]; u = f"{BASE}/services/{s}"
        if u in pages or s == "siding-window-installation":  # pagina nova: ainda nao esta no rastreio
            pages[u] = local_service(s, json.load(open(f, encoding="utf-8")), pages.get(u, "")); local.add(u)
    for f in glob.glob(os.path.join(R, "data/local/projects/*.json")):
        s = os.path.basename(f)[:-5]; u = f"{BASE}/projects/{s}"
        if u in pages:
            pages[u] = local_project(json.load(open(f, encoding="utf-8")), pages[u]); local.add(u)
    for f in glob.glob(os.path.join(R, "data/local/city-services/*.json")):
        k = os.path.basename(f)[:-5]; c, s = k.split("__", 1)
        try:
            pages[f"{BASE}/massachusetts/{c}/{s}"] = pair_text(c, s, json.load(open(f, encoding="utf-8")))
            local.add(f"{BASE}/massachusetts/{c}/{s}")
        except Exception as e:
            print("ERRO lendo", k, e)
    if f"{BASE}/about" in pages:
        pages[f"{BASE}/about"] = ABOUT_REV.sub("Read what homeowners wrote about us on Google.", pages[f"{BASE}/about"])
    return pages, local


if __name__ == "__main__":
    pages, local = load()
    S = {u: sh(t) for u, t in pages.items()}
    urls = sorted(S)
    inv = collections.defaultdict(list)
    for i, u in enumerate(urls):
        for g in S[u]: inv[g].append(i)
    worst = {u: (0.0, None) for u in urls}
    for i, u in enumerate(urls):
        cnt = collections.Counter()
        for g in S[u]:
            for j in inv[g]:
                if j > i: cnt[j] += 1
        for j, k in cnt.items():
            v = urls[j]
            jac = k / (len(S[u]) + len(S[v]) - k)
            if jac > worst[u][0]: worst[u] = (jac, v)
            if jac > worst[v][0]: worst[v] = (jac, u)
    ok = sum(1 for u in urls if worst[u][0] < 0.10)
    print(f"site: {len(urls)} paginas; passam (<10%): {ok} ({100*ok/len(urls):.0f}%)")
    lw = sorted(((worst[u][0], u, worst[u][1]) for u in local), reverse=True)
    lok = sum(1 for x in lw if x[0] < 0.10)
    print(f"cidades com texto proprio: {len(lw)}; passam: {lok}")
    sel = [x for x in lw if not only or key_of(x[1]) in only]
    for jac, u, v in sel[:top if not only else len(sel)]:
        print(f"  {jac*100:5.1f}%  {u.replace(BASE,'')}  x  {(v or '').replace(BASE,'')}")
    allw = max(worst.items(), key=lambda x: x[1][0])
    print(f"pior par do site: {allw[1][0]*100:.1f}%  {allw[0].replace(BASE,'')} x {(allw[1][1] or '').replace(BASE,'')}")
    json.dump({u.replace(BASE, ''): [round(worst[u][0], 4), (worst[u][1] or '').replace(BASE, '')] for u in urls},
              open(os.path.join(R, "scripts/conteudo/_pares.json"), "w"), indent=0)
    if gate is not None:
        bad = [x for x in lw if x[0] >= gate and (not only or key_of(x[1]) in only)]
        sys.exit(1 if bad else 0)
