"""Trava de fatos + gerador do texto proprio das paginas de cidade.
uso: python scripts/conteudo/gera.py            -> confere todos os JSON e grava lib/localCities.generated.ts
     python scripts/conteudo/gera.py --check a b -> so confere as cidades a, b (nao grava)
Cada pagina: data/local/cities/<slug>.json com
  meta (<=160), answer (2-3 frases), sections [{heading, paragraphs[]}] (3 a 5),
  faqs [{q, a}] (exatamente 3), sources (linha curta), derived {"numero": "conta"} (opcional).
Links no texto: [texto](/caminho). Pelo menos 1 link para /services/<servico>.
A trava reprova: numero fora da ficha, preco, garantia, "best/#1", estrela, licensed/insured,
contagem de obras, frase de robo, travessao, "!", link para pagina que nao existe, tamanho fora da faixa."""
import sys, os, re, json, glob

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ficha  # noqa

MEAS = json.load(open(ficha.MEAS, encoding="utf-8"))
SLUGS = ficha.slugs()
NAMES = {s: ficha.city_entry(s)["name"] for s in SLUGS}
SERVICES = ["siding", "hardie-plank-siding", "vinyl-siding", "cedar-shake-siding", "clapboard-siding",
            "board-and-batten-siding", "insulated-siding", "engineered-wood-siding", "commercial-siding",
            "siding-window-installation"]
PROJECTS = [p[0] for p in ficha.projects()]
BLOG = re.findall(r'slug:\s*"([^"]+)"', open(os.path.join(R, "data/blog.ts"), encoding="utf-8").read())
VALID = {"/", "/services", "/massachusetts", "/contact", "/about", "/projects", "/blog"}
VALID |= {"/services/" + s for s in SERVICES} | {"/projects/" + s for s in PROJECTS}
VALID |= {"/blog/" + s for s in BLOG} | {"/massachusetts/" + s for s in SLUGS}

# numeros que valem em qualquer pagina (empresa e regra estadual com fonte)
GLOBAL_NUMS = {"192348", "2006", "2027", "508", "590", "9193", "1978", "780", "310", "7.15", "40", "745",
               "142a", "2020", "2024", "2019", "34", "02019", "10th", "2026", "1", "2", "3", "4", "5", "6",
               "7", "8", "9", "10", "11", "12"}
BANNED = [
    r"\bguarantee", r"\bwarrant", r"\bbest\b", r"#\s?1\b", r"number one", r"top[- ]rated", r"\bstars?\b",
    r"\b5\.0\b", r"\blicensed\b", r"\binsured\b", r"\bGHL\b", r"gohighlevel", r"\bcheapest\b", r"\blifetime\b",
    r"\bnestled\b", r"\bboasts?\b", r"whether you're", r"look no further", r"unparalleled", r"\bseamless",
    r"\belevate", r"dream home", r"peace of mind", r"top-notch", r"state-of-the-art", r"in conclusion",
    r"\btestament\b", r"\bdelve", r"\btapestry\b", r"rest assured", r"second to none", r"hassle[- ]free",
    r"\bprojects? (?:completed|done) ", r"\bhundreds of\b", r"\bthousands of (?:homes|jobs|projects)",
    r"\bfree estimate within\b", r"\bcharming\b", r"\bvibrant\b", r"\bbustling\b", r"\bit's not\b.*\bit's\b",
    "—", "–", "!",
]


def nums_in(obj, acc):
    if isinstance(obj, dict):
        for k, v in obj.items():
            nums_in(k, acc); nums_in(v, acc)
    elif isinstance(obj, list):
        for v in obj: nums_in(v, acc)
    elif isinstance(obj, bool) or obj is None:
        return
    elif isinstance(obj, (int, float)):
        acc.add(str(obj)); acc.add(f"{obj:,}")
    else:
        for n in re.findall(r"\d[\d,]*(?:\.\d+)?", str(obj)):
            acc.add(n); acc.add(n.replace(",", ""))
    return acc


def allowed_numbers(slug, data):
    acc = set(GLOBAL_NUMS)
    f = json.loads(json.dumps({"c": ficha.city_entry(slug), "m": MEAS.get(slug), "d": ficha.dist(slug)}))
    nums_in(f, acc)
    nums_in(list((data.get("derived") or {}).keys()), acc)
    # decadas da ficha (1940s ... 2020s) e anos das decadas
    for k in ((MEAS.get(slug) or {}).get("housing", {}).get("pctByDecade", {}) or {}):
        m = re.match(r"(\d{4})s", k)
        if m: acc.add(m.group(1))
    return {a.replace(",", "") for a in acc}


def plain(t):
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", t)


def words(t):
    return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", t)


def check(slug):
    p = os.path.join(R, "data/local/cities", slug + ".json")
    errs = []
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        return [f"JSON invalido: {e}"], None
    if slug not in SLUGS: errs.append("slug nao existe em data/cities.ts")
    for k in ["meta", "answer", "sections", "faqs", "sources"]:
        if not d.get(k): errs.append(f"falta {k}")
    if errs: return errs, d
    if len(d["meta"]) > 160: errs.append(f"meta com {len(d['meta'])} letras (max 160)")
    if not (3 <= len(d["sections"]) <= 5): errs.append(f"{len(d['sections'])} sections (3 a 5)")
    if len(d["faqs"]) != 3: errs.append(f"{len(d['faqs'])} faqs (exatamente 3)")
    parts = [d["answer"]]
    for s in d["sections"]:
        parts.append(s["heading"]); parts += s["paragraphs"]
    for f in d["faqs"]:
        parts += [f["q"], f["a"]]
    body = "\n".join(parts)
    n = len(words(plain(body)))
    if not (600 <= n <= 950): errs.append(f"{n} palavras (600 a 950)")
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)
    for _, href in links:
        if href.split("#")[0].rstrip("/") not in VALID and href != "/":
            errs.append(f"link para pagina que nao existe: {href}")
    if not any(h.startswith("/services/") for _, h in links): errs.append("falta link para /services/<servico>")
    full = plain(body) + "\n" + d["meta"] + "\n" + d["sources"]
    for b in BANNED:
        m = re.search(b, full, re.I)
        if m: errs.append(f"proibido: '{m.group(0)}' ... {full[max(0, m.start()-50):m.end()+30]!r}")
    if re.search(r"\$\s?\d", full):
        mv = (MEAS.get(slug) or {}).get("medianHomeValue")
        for m in re.finditer(r"\$\s?([\d,\.]+)(\s?(?:k|thousand|million))?", full, re.I):
            v = m.group(1).replace(",", "")
            try:
                val = float(v) * (1000 if (m.group(2) or "").strip().lower() in ("k", "thousand") else 1e6 if m.group(2) else 1)
            except ValueError:
                val = -1
            if not mv or abs(val - mv) > 0.03 * mv:
                errs.append(f"valor em dinheiro fora da ficha: {m.group(0)}")
    ok = allowed_numbers(slug, d)
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", plain(body)):
        v = m.group(0).replace(",", "").rstrip(".")
        if v not in ok and v.rstrip("0").rstrip(".") not in ok:
            ctx = plain(body)[max(0, m.start()-40):m.end()+20]
            errs.append(f"numero fora da ficha: {m.group(0)} ... {ctx!r}")
    # cidade citada que nao e esta nem vizinha publicada
    me = NAMES.get(slug)
    neigh = set(ficha.city_entry(slug).get("neighbors", [])) | {me, "Bellingham"}
    return errs, d


def ts_str(s):
    return json.dumps(s, ensure_ascii=False)


def build(slugs_ok):
    out = ["// GERADO por scripts/conteudo/gera.py a partir de data/local/cities/*.json. Nao editar a mao.",
           "export interface LocalCity { meta: string; answer: string; sections: { heading: string; paragraphs: string[] }[]; faqs: { q: string; a: string }[]; sources: string; }",
           "export const localCities: Record<string, LocalCity> = {"]
    for s in sorted(slugs_ok):
        d = json.load(open(os.path.join(R, "data/local/cities", s + ".json"), encoding="utf-8"))
        keep = {k: d[k] for k in ["meta", "answer", "sections", "faqs", "sources"]}
        out.append(f"  {ts_str(s)}: {json.dumps(keep, ensure_ascii=False)},")
    out.append("};")
    open(os.path.join(R, "lib/localCities.generated.ts"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    only = a[a.index("--check") + 1:] if "--check" in a else None
    files = sorted(os.path.basename(x)[:-5] for x in glob.glob(os.path.join(R, "data/local/cities/*.json")))
    todo = only or files
    good, bad = [], 0
    for s in todo:
        errs, _ = check(s)
        if errs:
            bad += 1
            print(f"REPROVADA {s}:")
            for e in errs: print("   -", e)
        else:
            good.append(s)
    print(f"aprovadas na trava: {len(good)} de {len(todo)}")
    if not only:
        build(good)
        print("gravado lib/localCities.generated.ts com", len(good), "cidades")
    sys.exit(1 if bad else 0)
