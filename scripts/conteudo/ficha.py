"""Ficha de fatos de uma cidade (lista fechada para o redator).
uso: python scripts/conteudo/ficha.py <slug>
Fontes: data/cities.ts (texto ja publicado e verificado em out/2026), data/cityDistances.ts,
waterfront-conteudo/data/facts/_measured.json (Census ACS, MassGIS, 780 CMR, MACRIS, NOAA, USGS)."""
import sys, re, json, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MEAS = os.path.expanduser("~/repos/waterfront-conteudo/data/facts/_measured.json")

def city_entry(slug):
    t = open(os.path.join(R, "data/cities.ts"), encoding="utf-8").read()
    i = t.index('slug: "%s"' % slug)
    block = t[i: t.index("\n  },", i)]
    d = {}
    for k in ["name", "county", "population", "homeStyle", "sidingNote", "uniqueFact", "description", "category"]:
        m = re.search(k + r':\s*"([^"]*)"', block)
        if m: d[k] = m.group(1)
    m = re.search(r"neighboringCities:\s*\[([^\]]*)\]", block)
    d["neighbors"] = re.findall(r'"([^"]+)"', m.group(1)) if m else []
    return d

def dist(slug):
    t = open(os.path.join(R, "data/cityDistances.ts"), encoding="utf-8").read()
    m = re.search(r'"%s":\s*(\d+)' % re.escape(slug), t)
    return int(m.group(1)) if m else None

def projects():
    t = open(os.path.join(R, "data/projects.ts"), encoding="utf-8").read()
    return re.findall(r'slug:\s*"([^"]+)",\s*title:\s*"([^"]+)",\s*city:\s*"([^"]+)"', t)

def slugs():
    t = open(os.path.join(R, "data/cities.ts"), encoding="utf-8").read()
    return re.findall(r'slug:\s*"([^"]+)"', t)

if __name__ == "__main__":
    s = sys.argv[1]
    meas = json.load(open(MEAS, encoding="utf-8"))
    c = city_entry(s)
    out = {"slug": s, "url": "/massachusetts/" + s, "milesFromBellinghamOffice": dist(s),
           "sitePublished_verifiedOct2026": c,
           "measured": meas.get(s),
           "projectsInThisTown": [p for p in projects() if p[2] == c.get("name")],
           "allProjects_slug_title": [(p[0], p[1]) for p in projects()]}
    print(json.dumps(out, indent=1, ensure_ascii=False))
