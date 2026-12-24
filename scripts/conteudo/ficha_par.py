"""Ficha de uma pagina CIDADE x SERVICO (lista fechada para o redator).
uso: python scripts/conteudo/ficha_par.py <cidade> <servico>
Mostra: fatos da cidade (mesma ficha de ficha.py), norma do servico (vale) e o que JA ESTA PUBLICADO
na pagina da cidade e na pagina do servico (titulos e resposta): NAO repetir essas frases nem esses angulos."""
import sys, os, json
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ficha, ficha_pagina  # noqa


def resumo(path):
    if not os.path.exists(path): return None
    d = json.load(open(path, encoding="utf-8"))
    return {"answer": d.get("answer"), "headings": [s["heading"] for s in d.get("sections", [])],
            "faq_questions": [f["q"] for f in d.get("faqs", [])]}


if __name__ == "__main__":
    city, svc = sys.argv[1], sys.argv[2]
    meas = json.load(open(ficha.MEAS, encoding="utf-8"))
    c = ficha.city_entry(city)
    _, std = ficha_pagina.service_text(svc)
    out = {
        "url": f"/massachusetts/{city}/{svc}",
        "links_obrigatorios": [f"/massachusetts/{city}", f"/services/{svc}"],
        "milesFromBellinghamOffice": ficha.dist(city),
        "sitePublished_verifiedOct2026": c,
        "measured": meas.get(city),
        "projectsInThisTown": [p for p in ficha.projects() if p[2] == c.get("name")],
        "allProjects_slug_title": [(p[0], p[1]) for p in ficha.projects()],
        "service_standard_block_VALE": std,
        "JA_PUBLICADO_pagina_da_cidade_NAO_REPETIR": resumo(os.path.join(R, "data/local/cities", city + ".json")),
        "JA_PUBLICADO_pagina_do_servico_NAO_REPETIR": resumo(os.path.join(R, "data/local/services", svc + ".json")),
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))
