# Brief do redator: páginas de cidade da Alfa Construction (fase 2, 22/12/2026)

Site: alfapaintingcarpentry.com (Alfa Construction Inc, siding residencial e comercial em Massachusetts).
Página: `/massachusetts/<slug>`, H1 fixo "Siding contractor in <City>, MA" (não muda).
Meta da Rhai: cada página mais de 90% única (pior par < 10%, 3-gramas de palavras, Jaccard, contra TODAS as páginas do site),
"com muitos detalhes e profissionalismo", texto de especialista, sem enchimento, sem frase de robô.

## O que você entrega
Um arquivo por cidade: `data/local/cities/<slug>.json` (UTF-8), em inglês americano:
```json
{
  "meta": "até 155 letras, cita a cidade, diz o que a página responde",
  "answer": "2 a 3 frases que respondem sozinhas 'siding contractor in <City>' com o fato mais forte da cidade",
  "sections": [ {"heading": "...", "paragraphs": ["...", "..."]} ],
  "faqs": [ {"q": "...", "a": "..."}, {"q": "...", "a": "..."}, {"q": "...", "a": "..."} ],
  "sources": "linha curta, ex.: Census ACS 2020-24 (B25034, B25024); MACRIS via MassGIS; NOAA 1991-2020; 780 CMR",
  "derived": {"2980": "2702 detached + 278 attached"}
}
```
- 3 a 5 seções; total (answer + seções + FAQ) de **650 a 900 palavras**.
- Exatamente 3 FAQs, próprias da cidade (nada de "Do you serve X?" ou "Who issues the permit?" genérico).
- Links no texto: `[texto](/caminho)`. Obrigatório pelo menos 1 link para um serviço (`/services/hardie-plank-siding`,
  `/services/vinyl-siding`, `/services/cedar-shake-siding`, `/services/clapboard-siding`, `/services/board-and-batten-siding`,
  `/services/insulated-siding`, `/services/engineered-wood-siding`, `/services/commercial-siding`, `/services/siding`).
  Pode linkar 1-2 cidades vizinhas (`/massachusetts/<slug>`) e uma obra (`/projects/<slug>`) quando fizer sentido.

## Fatos: lista fechada
Rode `python scripts/conteudo/ficha.py <slug>` (na pasta ~/repos/alfa). Só vale o que está lá:
- `measured`: casas e décadas de construção, tipo de prédio, aquecimento, valor mediano, concessionária, código de energia,
  neve/vento de projeto (780 CMR), inventário histórico (MACRIS: estilos, distritos, ano mais antigo), clima (NOAA), altitude, distância do mar.
- `sitePublished_verifiedOct2026`: descrição, estilo das casas, nota local, vizinhas (já publicados e conferidos).
- Distância do escritório de Bellingham (`milesFromBellinghamOffice`).
- Obras reais da empresa (`allProjects_slug_title`), só cite obra pelo que o título diz; não invente cidade da obra.
Empresa (só isto): Alfa Construction Inc, 34 Pearl Street, Bellingham; desde 2006; dono Fabio; registro MA Home Improvement
Contractor HIC #192348; equipe fala inglês e português; orçamento grátis, por escrito e item por item; atende seg-sáb.
Regras estaduais com fonte (use no máximo 1 frase curta cada, com palavras SUAS, só onde muda a obra daquela cidade):
EPA RRP (casa antes de 1978 = práticas lead-safe ao mexer em pintura), MassDEP 310 CMR 7.15 (telha/siding de amianto-cimento),
alvará do building department + contratante registrado HIC (780 CMR / M.G.L. c.142A).
Conhecimento do ofício (sem número): camadas da parede, house wrap/WRB, fita e flashing de janela, kick-out flashing,
rainscreen/ripado, starter strip, J-channel, cantoneiras, fixação em montante, folga de dilatação do vinil, cedro e umidade,
fibrocimento e corte com poeira de sílica (controle de pó), clapboard: "reveal"/exposição, cornija e guarnições, etc. Use como
especialista; não atribua números (fixação, espessura, prazo) que não estejam na ficha.

## Proibido (a trava `gera.py` reprova)
Número que não está na ficha (exceto 1 a 12; conta feita vai em `derived`); qualquer preço ou dinheiro (só o valor mediano das casas
da ficha); garantia/warranty; best, #1, top-rated, estrelas, avaliações; "licensed", "insured" (diga "registered Home Improvement
Contractor (HIC #192348)" se precisar); contagem de obras; "GHL"; travessão (— ou –) e "!"; clichês: nestled, boasts, charming,
vibrant, bustling, seamless, elevate, peace of mind, dream home, look no further, top-notch, testament, rest assured, hassle-free.
Não prometa prazo, não invente prática da empresa (escreva como orientação: "ask for…", "a written estimate should list…").
Não escreva o telefone no texto.

## Como ficar ÚNICO (o mais importante)
1. Comece pela pergunta: "o que nesta cidade muda a obra de siding?" Escolha os 2-3 fatos mais fortes DESTA cidade e construa
   a página em volta deles (ex.: 68% das casas antes de 1940 + inventário Greek Revival; ou 30% em prédios de 2-4 famílias;
   ou 160 noites de geada a 900 pés de altitude; ou casas de 1990-2000 com o primeiro vinil já cansado).
2. Títulos das seções escritos para a cidade (nunca "Why choose us", "Our process", "Materials we install"). Ordem e quantidade de
   seções DIFERENTES entre as suas cidades. Abertura e fecho diferentes em cada página.
3. Não repita frases entre as suas páginas, nem com outra redação parecida. Releia as suas páginas lado a lado.
4. Regra estadual: 1 frase, só se a cidade tiver muita casa antiga; reescreva com outras palavras em cada página.
5. Lista de fontes curta (conta como texto).
6. Varie o material recomendado conforme o fato (clapboard em fibrocimento p/ casas históricas, cedar shake, vinil isolado em
   2-4 famílias, board-and-batten em rural/novo, engenheirada etc.) e explique o PORQUÊ com o fato da cidade.

## Conferência (obrigatória antes de dizer que terminou)
```
cd ~/repos/alfa
python scripts/conteudo/gera.py --check <slug1> <slug2> ...        # trava: 0 reprovadas
python scripts/conteudo/semelhanca.py --only <slug1>,<slug2>,...    # cada página sua < 8%
```
(use `PYTHONIOENCODING=utf-8` no Windows). Se uma página passar de 8%, veja com qual página ela se parece e reescreva os trechos
em comum. Leia cada página como revisor exigente: inventado, promessa, número sem fonte = reescrever.
Não mexa em nenhum outro arquivo, não rode git, npm nem build.
