"""Trava de fatos + gerador do texto proprio das paginas de SERVICO e de PROJETO.
uso: python scripts/conteudo/gera_paginas.py                    -> confere tudo e grava lib/localPages.generated.ts
     python scripts/conteudo/gera_paginas.py --check service:vinyl-siding project:exterior-siding-bellingham
Arquivos: data/local/services/<slug>.json e data/local/projects/<slug>.json, com
  meta (<=160), answer (2-3 frases), sections [{heading, paragraphs[]}], faqs [{q, a}], sources.
  servico: 3-5 sections, 3-5 faqs, 600-950 palavras.  projeto: 2-4 sections, 0-3 faqs, 330-600 palavras.
Mesmas proibicoes da trava das cidades (gera.py). Numero so se estiver na ficha da pagina (ficha_pagina.py),
menos os de marketing antigo (anos de vida util, dias, cores, garantia)."""
import sys, os, re, json, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gera, ficha, ficha_pagina  # noqa

LIM = {"service": dict(sec=(3, 5), faq=(3, 5), words=(600, 950)),
       "project": dict(sec=(2, 4), faq=(0, 3), words=(330, 600))}
SERVICE_NUMS = {"1186", "3679", "7793", "c1186", "d3679", "d7793"}
EXTRA_BANNED = [r"\bspeciali[sz]e", r"\bgold standard\b", r"\bfive[- ]to[- ]seven\b", r"\b40\+? colors\b"]


def allowed(kind, slug, d):
    acc = set(gera.GLOBAL_NUMS) | SERVICE_NUMS
    if kind == "project":
        b = ficha_pagina.project_block(slug)
        b = re.sub(r"\d+-year[^.]*warranty", "", b)
        gera.nums_in(b, acc)
        city = re.search(r'city:\s*"([^"]+)"', b).group(1)
        for s in ficha.slugs():
            if ficha.city_entry(s)["name"] == city:
                acc |= gera.allowed_numbers(s, d)
    gera.nums_in(list((d.get("derived") or {}).keys()), acc)
    return {a.replace(",", "") for a in acc}


def check(kind, slug):
    p = os.path.join(R, "data/local", kind + "s", slug + ".json")
    errs = []
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        return [f"JSON invalido: {e}"], None
    L = LIM[kind]
    for k in ["meta", "answer", "sections", "sources"]:
        if not d.get(k): errs.append(f"falta {k}")
    if errs: return errs, d
    d.setdefault("faqs", [])
    if len(d["meta"]) > 160: errs.append(f"meta com {len(d['meta'])} letras (max 160)")
    if not (L["sec"][0] <= len(d["sections"]) <= L["sec"][1]): errs.append(f"{len(d['sections'])} sections {L['sec']}")
    if not (L["faq"][0] <= len(d["faqs"]) <= L["faq"][1]): errs.append(f"{len(d['faqs'])} faqs {L['faq']}")
    parts = [d["answer"]]
    for s in d["sections"]:
        parts.append(s["heading"]); parts += s["paragraphs"]
    for f in d["faqs"]:
        parts += [f["q"], f["a"]]
    body = "\n".join(parts)
    n = len(gera.words(gera.plain(body)))
    if not (L["words"][0] <= n <= L["words"][1]): errs.append(f"{n} palavras {L['words']}")
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)
    for _, href in links:
        if href.split("#")[0].rstrip("/") not in gera.VALID and href != "/":
            errs.append(f"link para pagina que nao existe: {href}")
    if not links: errs.append("falta pelo menos 1 link interno")
    full = gera.plain(body) + "\n" + d["meta"] + "\n" + d["sources"]
    for b in gera.BANNED + EXTRA_BANNED:
        m = re.search(b, full, re.I)
        if m: errs.append(f"proibido: '{m.group(0)}' ... {full[max(0, m.start()-50):m.end()+30]!r}")
    if re.search(r"\$\s?\d", full): errs.append("valor em dinheiro")
    ok = allowed(kind, slug, d)
    pb = gera.plain(body)
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", pb):
        v = m.group(0).replace(",", "").rstrip(".")
        if v not in ok and v.rstrip("0").rstrip(".") not in ok:
            errs.append(f"numero fora da ficha: {m.group(0)} ... {pb[max(0, m.start()-40):m.end()+20]!r}")
    return errs, d


def build(good):
    out = ["// GERADO por scripts/conteudo/gera_paginas.py a partir de data/local/{services,projects}/*.json. Nao editar a mao.",
           "export interface LocalPage { meta: string; answer: string; sections: { heading: string; paragraphs: string[] }[]; faqs: { q: string; a: string }[]; sources: string; }"]
    for kind in ["service", "project"]:
        out.append(f"export const local{kind.capitalize()}s: Record<string, LocalPage> = {{")
        for k, s in sorted(good):
            if k != kind: continue
            d = json.load(open(os.path.join(R, "data/local", kind + "s", s + ".json"), encoding="utf-8"))
            keep = {k2: d.get(k2, []) for k2 in ["meta", "answer", "sections", "faqs", "sources"]}
            out.append(f"  {json.dumps(s)}: {json.dumps(keep, ensure_ascii=False)},")
        out.append("};")
    open(os.path.join(R, "lib/localPages.generated.ts"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--check" in a:
        todo = [tuple(x.split(":", 1)) for x in a[a.index("--check") + 1:]]
    else:
        todo = [(k, os.path.basename(f)[:-5]) for k in ["service", "project"]
                for f in glob.glob(os.path.join(R, "data/local", k + "s", "*.json"))]
    good, bad = [], 0
    for k, s in todo:
        errs, _ = check(k, s)
        if errs:
            bad += 1; print(f"REPROVADA {k}:{s}:"); [print("   -", e) for e in errs]
        else:
            good.append((k, s))
    print(f"aprovadas na trava: {len(good)} de {len(todo)}")
    if "--check" not in a:
        build(good); print("gravado lib/localPages.generated.ts com", len(good), "paginas")
    sys.exit(1 if bad else 0)
