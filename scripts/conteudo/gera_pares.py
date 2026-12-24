"""Trava de fatos + gerador do texto proprio das paginas CIDADE x SERVICO (fase 3, 23/12/2026).
uso: python scripts/conteudo/gera_pares.py                       -> confere todos e grava lib/localCityServices.generated.ts
                                                                     + lib/cityServicePairs.generated.json (lista publicada)
     python scripts/conteudo/gera_pares.py --check acton__vinyl-siding maynard__siding
Arquivo: data/local/city-services/<cidade>__<servico>.json com
  meta (<=160), answer (2-3 frases), sections [{heading, paragraphs[]}] (3 a 5), faqs [{q, a}] (exatamente 3),
  sources (linha curta), derived {"numero": "conta"} (opcional).
Tamanho: 450 a 720 palavras (answer + secoes + FAQ). Links: obrigatorio 1 para /massachusetts/<cidade> e 1 para /services/<servico>.
Mesmas proibicoes da trava das cidades (gera.py) + as de servico (gera_paginas.py). Numero so da ficha da cidade
(ficha.py) ou das normas do servico (ASTM C1186, D3679, D7793)."""
import sys, os, re, json, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gera, ficha, gera_paginas  # noqa

DIR = os.path.join(R, "data/local/city-services")
WORDS = (450, 720)


def split(key):
    c, s = key.split("__", 1)
    return c, s


def all_keys():
    return sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(DIR, "*.json")))


def check(key, valid_pairs):
    errs = []
    try:
        city, svc = split(key)
    except ValueError:
        return ["nome do arquivo deve ser <cidade>__<servico>.json"], None
    if city not in gera.SLUGS: errs.append(f"cidade nao existe: {city}")
    if svc not in gera.SERVICES: errs.append(f"servico nao existe: {svc}")
    try:
        d = json.load(open(os.path.join(DIR, key + ".json"), encoding="utf-8"))
    except Exception as e:
        return errs + [f"JSON invalido: {e}"], None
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
    pb = gera.plain(body)
    n = len(gera.words(pb))
    if not (WORDS[0] <= n <= WORDS[1]): errs.append(f"{n} palavras {WORDS}")
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)
    for _, href in links:
        h = href.split("#")[0].rstrip("/")
        if h not in gera.VALID and h not in valid_pairs and href != "/":
            errs.append(f"link para pagina que nao existe: {href}")
    hrefs = {h.split("#")[0].rstrip("/") for _, h in links}
    if f"/massachusetts/{city}" not in hrefs: errs.append(f"falta link para /massachusetts/{city}")
    if f"/services/{svc}" not in hrefs: errs.append(f"falta link para /services/{svc}")
    full = pb + "\n" + d["meta"] + "\n" + d["sources"]
    for b in gera.BANNED + gera_paginas.EXTRA_BANNED:
        m = re.search(b, full, re.I)
        if m: errs.append(f"proibido: '{m.group(0)}' ... {full[max(0, m.start()-50):m.end()+30]!r}")
    mv = (gera.MEAS.get(city) or {}).get("medianHomeValue")
    for m in re.finditer(r"\$\s?([\d,\.]+)(\s?(?:k|thousand|million))?", full, re.I):
        v = m.group(1).replace(",", "")
        try:
            val = float(v) * (1000 if (m.group(2) or "").strip().lower() in ("k", "thousand") else 1e6 if m.group(2) else 1)
        except ValueError:
            val = -1
        if not mv or abs(val - mv) > 0.03 * mv:
            errs.append(f"valor em dinheiro fora da ficha: {m.group(0)}")
    ok = gera.allowed_numbers(city, d) | gera_paginas.SERVICE_NUMS
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", pb):
        v = m.group(0).replace(",", "").rstrip(".")
        if v not in ok and v.rstrip("0").rstrip(".") not in ok:
            errs.append(f"numero fora da ficha: {m.group(0)} ... {pb[max(0, m.start()-40):m.end()+20]!r}")
    return errs, d


def build(good):
    out = ["// GERADO por scripts/conteudo/gera_pares.py a partir de data/local/city-services/*.json. Nao editar a mao.",
           "export interface LocalCityService { meta: string; answer: string; sections: { heading: string; paragraphs: string[] }[]; faqs: { q: string; a: string }[]; sources: string; }",
           "export const localCityServices: Record<string, LocalCityService> = {"]
    for k in sorted(good):
        d = json.load(open(os.path.join(DIR, k + ".json"), encoding="utf-8"))
        keep = {x: d[x] for x in ["meta", "answer", "sections", "faqs", "sources"]}
        out.append(f"  {json.dumps(k)}: {json.dumps(keep, ensure_ascii=False)},")
    out.append("};")
    open(os.path.join(R, "lib/localCityServices.generated.ts"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    json.dump(sorted(good), open(os.path.join(R, "lib/cityServicePairs.generated.json"), "w", encoding="utf-8", newline="\n"), indent=0)


if __name__ == "__main__":
    a = sys.argv[1:]
    keys = all_keys()
    valid_pairs = {"/massachusetts/" + k.replace("__", "/") for k in keys}
    todo = a[a.index("--check") + 1:] if "--check" in a else keys
    good, bad = [], 0
    for k in todo:
        errs, _ = check(k, valid_pairs)
        if errs:
            bad += 1; print(f"REPROVADA {k}:"); [print("   -", e) for e in errs]
        else:
            good.append(k)
    print(f"aprovadas na trava: {len(good)} de {len(todo)}")
    if "--check" not in a:
        build(good); print("gravado lib/localCityServices.generated.ts com", len(good), "pares")
    sys.exit(1 if bad else 0)
