"""Ficha de fatos de uma pagina de SERVICO ou de PROJETO (lista fechada para o redator).
uso: python scripts/conteudo/ficha_pagina.py service <slug>
     python scripts/conteudo/ficha_pagina.py project <slug>
Servico: texto atual do servico (data/services.ts ou data/services/<slug>.ts) + bloco de norma da pagina.
  Valem SO: nome do material, normas ASTM citadas, fatos de oficio. NAO valem (texto antigo de marketing):
  vida util em anos, prazo em dias, numero de cores, garantia, 'industry gold standard', economia de energia em %.
Projeto: bloco da obra em data/projects.ts (titulo, cidade, servico, descricao, legendas e alt das fotos).
  Vale o que a descricao e as legendas das fotos mostram. Garantia de fabricante e 'specializes' NAO valem.
  Se a obra for numa das 109 cidades, a ficha da cidade vem junto (ficha.py)."""
import sys, os, re, json, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ficha  # noqa

SERVICES = ["siding", "hardie-plank-siding", "vinyl-siding", "cedar-shake-siding", "clapboard-siding",
            "board-and-batten-siding", "insulated-siding", "engineered-wood-siding", "commercial-siding",
            "siding-window-installation"]


def service_text(slug):
    if slug == "siding":
        t = open(os.path.join(R, "data/services.ts"), encoding="utf-8").read()
        i = t.index('slug: "siding"'); j = t.index("\n  },\n", i)
        body = t[i:j]
    else:
        body = open(os.path.join(R, "data/services", slug + ".ts"), encoding="utf-8").read()
    pg = open(os.path.join(R, "app/services/[slug]/page.tsx"), encoding="utf-8").read()
    m = re.search(r'"?%s"?:\s*\{\s*title:\s*"([^"]+)",\s*body:\s*<>(.*?)</>' % re.escape(slug), pg, re.S)
    std = (m.group(1) + ": " + re.sub(r"<[^>]+>", "", m.group(2))) if m else ""
    return body, std


def project_block(slug):
    t = open(os.path.join(R, "data/projects.ts"), encoding="utf-8").read()
    i = t.index('slug: "%s"' % slug)
    j = t.find("\n  {\n    slug:", i)
    if j < 0: j = t.index("\n];", i)
    return t[i:j]


if __name__ == "__main__":
    kind, slug = sys.argv[1], sys.argv[2]
    if kind == "service":
        body, std = service_text(slug)
        print("=== SERVICO", slug, "url /services/" + slug)
        print("=== bloco de norma (vale):", std)
        print("=== texto atual (so fatos de material/norma/oficio valem; ver regras no topo):")
        print(body)
    else:
        b = project_block(slug)
        print("=== PROJETO", slug, "url /projects/" + slug)
        print(b)
        city = re.search(r'city:\s*"([^"]+)"', b).group(1)
        cs = [s for s in ficha.slugs() if ficha.city_entry(s)["name"] == city]
        if cs:
            print("=== ficha da cidade", cs[0])
            meas = json.load(open(ficha.MEAS, encoding="utf-8"))
            print(json.dumps({"sitePublished": ficha.city_entry(cs[0]), "measured": meas.get(cs[0]),
                              "milesFromBellinghamOffice": ficha.dist(cs[0])}, indent=1, ensure_ascii=False))
